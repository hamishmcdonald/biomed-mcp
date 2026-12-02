#!/usr/bin/env python3
"""
Build the passage-level search index used by services/api-mcp.

Source of truth is levin_archive/normalized/*.md (clean text with {{cite}} tags).

Outputs (levin_archive/search/):
  docs.jsonl      one paper per line: metadata + paragraph blocks with cite markers
  units.jsonl     search passages (sentence groups) as offsets into a block
  embeddings.f32  float32 matrix (units x dim), L2-normalised
  meta.json       model / counts

Each cite whose DOI resolves to a paper in the corpus is linked to the passage
in that paper that best matches the citing sentence (the "cited claim").
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import time
from pathlib import Path
from typing import Any, Optional

import numpy as np

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "levin_archive"
NORMALIZED = ARCHIVE / "normalized"
MANIFEST = ARCHIVE / "manifest.json"
OUT = ARCHIVE / "search"
CACHE = ARCHIVE / "search_cache"
DEFAULT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

M_OPEN = "\ue000"
M_CLOSE = "\ue001"
MARKER_RE = re.compile(M_OPEN + r"(\d+)" + M_CLOSE)
MARK_RE = re.compile(M_OPEN + r"(\d+)" + M_CLOSE)
CITE_RE = re.compile(r"\{\{cite\s+([^}]*)\}\}")
ATTR_RE = re.compile(r'([A-Za-z0-9_]+)="((?:[^"\\]|\\.)*)"')
BRACKET_GROUP_RE = re.compile(
    r"[\[(]\s*((?:" + M_OPEN + r"\d+" + M_CLOSE + r"[\s,;–-]*)+)\s*[\])]"
)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
LIST_LINE_RE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")
SKIP_SECTION_RE = re.compile(
    r"^(?:\d+[.)]?\s*)?(references|bibliography|literature cited|works cited|reference list"
    r"|citation manager formats|subject area|footnotes|share)\b",
    re.I,
)
ABBREV = {"al", "fig", "figs", "eq", "eqs", "ref", "refs", "e.g", "i.e", "vs", "cf", "dr", "no", "vol", "approx", "ca"}
SENT_END_RE = re.compile(
    r"[.!?][\"'”’)\]]*"
    r"((?:\s*" + M_OPEN + r"\d+" + M_CLOSE + r"(?:\s*[,;]\s*)?)*)"
    r"(\s+)(?=[A-Z(\[\"“" + M_OPEN + r"])"
)

FORMAT_WEIGHT = {"latex": 1.3, "xml": 1.2, "markdown": 1.0, "pdf": 0.9}
TITLE_TAIL_RE = re.compile(r"\s*,[^,]*,\s*\d+\s*\(.*$")
QUALITY_RANK = {"ok": 0, "warn": 1, "": 2}

UNIT_MAX = 800
UNIT_MIN = 40


def log(msg: str) -> None:
    print(msg, flush=True)


def norm_doi(s: str) -> str:
    s = (s or "").strip().lower()
    s = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", s)
    return s.rstrip("/.;, ")


MARK_GROUP_RE = re.compile(r"\s*(?:" + M_OPEN + r"\d+" + M_CLOSE + r"(?:\s*[,;–-]\s*)?)+")


def plain(text: str) -> str:
    t = MARK_GROUP_RE.sub(" ", text)
    t = re.sub(r"[ \t]+([,.;:])", r"\1", t)
    t = re.sub(r"([,;])(?:\s*[,;])+", r"\1", t)
    return re.sub(r"[ \t]{2,}", " ", t)


MOJIBAKE_RE = re.compile(r"[ÂÃâ][\x80-\xbf€‚ƒ„…†‡ˆ‰Š‹ŒŽ‘’“”•–—˜™š›œžŸ]+")


def fix_mojibake(text: str) -> str:
    """Repair UTF-8 that was decoded as cp1252 (â€œ → “, Ã© → é), one run at a time."""
    if not MOJIBAKE_RE.search(text):
        return text

    def to_byte(c: str) -> bytes:
        o = ord(c)
        # cp1252 leaves 0x81/0x8d/0x8f/0x90/0x9d undefined; those survive as the raw code point.
        if o < 0x80 or 0xA0 <= o < 0x100 or o in (0x81, 0x8D, 0x8F, 0x90, 0x9D):
            return bytes([o])
        return c.encode("cp1252")

    def repair(m: re.Match) -> str:
        s = m.group(0)
        try:
            return b"".join(to_byte(c) for c in s).decode("utf-8")
        except (UnicodeEncodeError, UnicodeDecodeError):
            return s

    return MOJIBAKE_RE.sub(repair, text)


def parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    if not raw.startswith("---"):
        return {}, raw
    end = raw.find("\n---", 3)
    if end < 0:
        return {}, raw
    meta: dict[str, str] = {}
    for line in raw[3:end].splitlines():
        m = re.match(r'^([A-Za-z0-9_]+):\s*"?(.*?)"?\s*$', line)
        if m:
            meta[m.group(1)] = m.group(2).replace('\\"', '"')
    body = raw[end + 4 :]
    return meta, body.lstrip("\n")


def parse_cite(attrs: str) -> dict[str, str]:
    kv = {k: v.replace('\\"', '"') for k, v in ATTR_RE.findall(attrs)}
    out = {}
    for k in ("key", "doi", "pmid", "label", "text"):
        if kv.get(k):
            out[k] = kv[k]
    if out.get("doi"):
        out["doi"] = norm_doi(out["doi"])
    return out


def classify(lines: list[str]) -> str:
    if len(lines) == 1 and HEADING_RE.match(lines[0].strip()):
        return "h"
    if lines[0].lstrip().startswith("```"):
        return "pre"
    if all(l.lstrip().startswith("|") for l in lines if l.strip()):
        return "table"
    if all(LIST_LINE_RE.match(l) for l in lines if l.strip()):
        return "list"
    return "p"


def build_blocks(body: str) -> list[dict[str, Any]]:
    blocks: list[dict[str, Any]] = []
    section = ""
    for raw in re.split(r"\n\s*\n", body):
        raw = raw.strip("\n")
        if not raw.strip():
            continue
        lines = raw.split("\n")
        kind = classify(lines)
        if kind == "h":
            m = HEADING_RE.match(lines[0].strip())
            title = m.group(2).strip().replace("**", "")
            section = title
            blocks.append({"type": "h", "level": len(m.group(1)), "text": title, "section": title, "cites": []})
            continue

        cites: list[dict[str, str]] = []

        def repl(m: re.Match) -> str:
            cites.append(parse_cite(m.group(1)))
            return f"{M_OPEN}{len(cites) - 1}{M_CLOSE}"

        text = CITE_RE.sub(repl, raw)
        if kind == "p":
            text = re.sub(r"\s*\n\s*", " ", text)
        text = BRACKET_GROUP_RE.sub(lambda m: re.sub(r"[\s,;–-]+$", "", m.group(1)), text)
        text = text.replace("**", "").replace("__", "")
        text = re.sub(r"[ \t]{2,}", " ", text).strip()
        if not plain(text).strip() and not cites:
            continue
        prev = blocks[-1] if blocks else None
        # Normalised Markdown puts a blank line between list items; keep one list per run.
        if kind == "list" and prev and prev["type"] == "list" and prev["section"] == section:
            shift = len(prev["cites"])
            if shift:
                text = MARKER_RE.sub(lambda m: f"{M_OPEN}{int(m.group(1)) + shift}{M_CLOSE}", text)
            prev["text"] += "\n" + text
            prev["cites"].extend(cites)
            continue
        blocks.append({"type": kind, "text": text, "section": section, "cites": cites})
    return blocks


def sentence_spans(text: str) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    start = 0
    for m in SENT_END_RE.finditer(text):
        end = m.start(2)
        head = text[start : m.start() + 1]
        word = re.search(r"([A-Za-z.]+)[.!?]$", head)
        if word and word.group(1).lower().rstrip(".") in ABBREV:
            continue
        if len(plain(text[start:end]).strip()) < 25:
            continue
        spans.append((start, end))
        start = m.end(2)
    if start < len(text):
        spans.append((start, len(text)))
    return [s for s in spans if plain(text[s[0] : s[1]]).strip()]


def line_spans(text: str) -> list[tuple[int, int]]:
    spans = []
    pos = 0
    for line in text.split("\n"):
        if line.strip():
            spans.append((pos, pos + len(line)))
        pos += len(line) + 1
    return spans


def group_spans(text: str, spans: list[tuple[int, int]]) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    cur: Optional[list[int]] = None
    for s, e in spans:
        if cur is None:
            cur = [s, e]
        elif len(plain(text[cur[0] : e])) <= UNIT_MAX:
            cur[1] = e
        else:
            out.append((cur[0], cur[1]))
            cur = [s, e]
    if cur is not None:
        out.append((cur[0], cur[1]))
    return out


def block_units(block: dict[str, Any]) -> list[tuple[int, int]]:
    text = block["text"]
    if block["type"] in ("h", "pre"):
        return []
    if block["type"] == "list":
        # One unit per item so short link/menu items are still filtered individually.
        return [(s, e) for s, e in line_spans(text) if searchable(text[s:e], "list")]
    if len(plain(text)) <= UNIT_MAX:
        spans = [(0, len(text))]
    elif block["type"] in ("list", "table"):
        spans = group_spans(text, line_spans(text))
    else:
        spans = group_spans(text, sentence_spans(text))
    return [(s, e) for s, e in spans if searchable(text[s:e], block["type"])]


LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+•↵]|\d+[.)])\s")
SHORT_ITEM = 120
BOILERPLATE_RE = re.compile(
    r"thank you for your interest in spreading the word|your email address is requested"
    r"|author disclosure statements?|orcid record for|^\s*↵|copyright ©|all rights reserved"
    r"|this article is a preprint|cookies? (?:policy|settings)",
    re.I,
)


REFERENCE_ENTRY_RE = re.compile(
    r"^(?:[-*+•]\s*)?(?:\d+[.)]\s*)?"
    r"(?:[A-Z][\w'’\-]+(?:\s[A-Z][\w'’\-]+)?,\s+(?:[A-Z]\.\s*-?)+,?\s*(?:and\s+|&\s+)?){2,}"
    r".{0,80}?\b(?:19|20)\d{2}\b"
)


def searchable(text: str, kind: str) -> bool:
    """Skip one-line link/menu items (press lists, page chrome), reference entries and boilerplate."""
    p = plain(text).strip()
    if len(p) < UNIT_MIN or BOILERPLATE_RE.search(p) or REFERENCE_ENTRY_RE.match(p):
        return False
    if (kind == "list" or LIST_ITEM_RE.match(p)) and len(p) < SHORT_ITEM:
        return False
    return True


def sentence_around(text: str, pos: int) -> str:
    for s, e in sentence_spans(text):
        if s <= pos <= e:
            return plain(text[s:e]).strip()
    return plain(text).strip()[:600]


def load_manifest() -> tuple[dict[str, dict], dict[str, dict]]:
    by_doi: dict[str, dict] = {}
    by_path: dict[str, dict] = {}
    if not MANIFEST.exists():
        return by_doi, by_path
    for e in json.loads(MANIFEST.read_text(encoding="utf-8")).get("entries", []):
        if (e.get("citation_depth") or 0) > 0:
            continue
        d = norm_doi(e.get("doi") or "")
        if d:
            by_doi.setdefault(d, e)
        lp = (e.get("local_path") or "").replace("\\", "/").lower()
        if lp:
            by_path[lp] = e
    return by_doi, by_path


def title_key(t: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (t or "").lower())[:120]


def load_docs() -> list[dict[str, Any]]:
    m_doi, m_path = load_manifest()
    candidates: list[dict[str, Any]] = []
    for p in sorted(NORMALIZED.glob("*.md")):
        if p.name.lower() == "readme.md":
            continue
        fm, body = parse_frontmatter(fix_mojibake(p.read_text(encoding="utf-8", errors="replace")))
        quality = (fm.get("quality") or "").lower()
        if quality == "fail":
            continue
        doi = norm_doi(fm.get("doi") or "")
        src = (fm.get("source_path") or "").replace("\\", "/").lower()
        entry = m_doi.get(doi) if doi else None
        if not entry and src:
            entry = m_path.get(src)
        entry = entry or {}
        blocks = build_blocks(body)
        if not blocks:
            continue
        title = fm.get("title") or entry.get("title") or ""
        if not title:
            h1 = next((b for b in blocks if b["type"] == "h"), None)
            title = h1["text"] if h1 else p.stem
        candidates.append(
            {
                "id": p.stem,
                "title": TITLE_TAIL_RE.sub("", title).strip() or title.strip(),
                "year": (fm.get("year") or entry.get("year") or "").strip(),
                "doi": doi,
                "authors": (entry.get("authors") or "").strip(),
                "content_type": entry.get("content_type") or entry.get("category") or "",
                "source_format": fm.get("source_format") or "",
                "quality": quality,
                "site_url": entry.get("site_url") or entry.get("resolved_url") or "",
                "license": fm.get("license") or "",
                "license_url": fm.get("license_url") or "",
                "license_source": fm.get("license_source") or "",
                "redistribution": fm.get("redistribution") or "unknown",
                "oa_status": fm.get("oa_status") or "",
                "blocks": blocks,
                "_size": len(body),
            }
        )

    docs = [merge_group(g) for g in group_duplicates(candidates)]
    docs.sort(key=lambda d: d["id"])
    log(f"docs: {len(candidates)} candidates -> {len(docs)} after quality filter + dedupe")
    return docs


def dedupe_keys(d: dict[str, Any]) -> list[str]:
    """Copies of one work share a DOI or (for titles long enough to be distinctive) a title."""
    keys = []
    if d["doi"]:
        keys.append("doi:" + d["doi"])
    t = title_key(TITLE_TAIL_RE.sub("", d["title"]))[:80]
    if len(t) >= 30:
        keys.append("t:" + t)
    elif t:
        keys.append(f"t:{t}|{d['year']}|{d['source_format']}|{d['id']}")
    return keys


def group_duplicates(cands: list[dict[str, Any]]) -> list[list[dict[str, Any]]]:
    parent = list(range(len(cands)))

    def find(i: int) -> int:
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    owner: dict[str, int] = {}
    for i, d in enumerate(cands):
        for k in dedupe_keys(d):
            if k in owner:
                parent[find(i)] = find(owner[k])
            else:
                owner[k] = i
    groups: dict[int, list[dict[str, Any]]] = {}
    for i, d in enumerate(cands):
        groups.setdefault(find(i), []).append(d)
    return list(groups.values())


def merge_group(group: list[dict[str, Any]]) -> dict[str, Any]:
    """Keep the most complete clean copy; inherit metadata and DOI aliases from the others."""

    def rank(d: dict[str, Any]) -> tuple:
        return (QUALITY_RANK.get(d["quality"], 2), -d["_size"] * FORMAT_WEIGHT.get(d["source_format"], 0.8))

    group.sort(key=rank)
    best = group[0]
    for other in group[1:]:
        for f in ("doi", "year", "authors", "content_type", "site_url"):
            if not best[f] and other[f]:
                best[f] = other[f]
    best["aliases"] = sorted({o["doi"] for o in group if o["doi"] and o["doi"] != best["doi"]})
    if not best["aliases"]:
        best.pop("aliases")
    for d in group:
        d.pop("_size", None)
    return best


def embed_cached(model: Any, model_name: str, texts: list[str], batch: int) -> np.ndarray:
    """
    Encode texts, reusing vectors from an append-only on-disk cache keyed by
    text hash, so an interrupted build (or a rebuild after adding papers)
    only embeds what is new.
    """
    dim = model.get_sentence_embedding_dimension()
    cache_dir = CACHE / re.sub(r"[^A-Za-z0-9_.-]+", "_", model_name)
    cache_dir.mkdir(parents=True, exist_ok=True)
    keys_path, vecs_path = cache_dir / "keys.txt", cache_dir / "vecs.f32"
    keys: list[str] = keys_path.read_text(encoding="utf-8").split() if keys_path.exists() else []
    vecs = np.fromfile(vecs_path, dtype=np.float32) if vecs_path.exists() else np.zeros(0, np.float32)
    n = min(len(keys), vecs.size // dim)
    keys, vecs = keys[:n], vecs[: n * dim].reshape(n, dim)
    if vecs_path.exists() and vecs_path.stat().st_size != n * dim * 4:
        vecs.tofile(vecs_path)
        keys_path.write_text("".join(k + "\n" for k in keys), encoding="utf-8")
    index = {k: i for i, k in enumerate(keys)}

    hashes = [hashlib.sha1(t.encode("utf-8")).hexdigest() for t in texts]
    todo = sorted({h: t for h, t in zip(hashes, texts) if h not in index}.items(), key=lambda kv: -len(kv[1]))
    log(f"embedding cache: {len(texts) - sum(1 for h in hashes if h not in index)} reused, {len(todo)} to encode")
    new_vecs: list[np.ndarray] = [vecs]
    chunk = batch * 16
    t0 = time.time()
    for i in range(0, len(todo), chunk):
        part = todo[i : i + chunk]
        v = model.encode([t for _, t in part], batch_size=batch, normalize_embeddings=True, convert_to_numpy=True).astype(np.float32)
        with vecs_path.open("ab") as f:
            v.tofile(f)
        with keys_path.open("a", encoding="utf-8", newline="\n") as f:
            f.write("".join(h + "\n" for h, _ in part))
        for h, _ in part:
            index[h] = len(index)
        new_vecs.append(v)
        done = i + len(part)
        rate = done / max(time.time() - t0, 1e-6)
        log(f"  encoded {done}/{len(todo)} ({rate:.1f}/s, ~{(len(todo) - done) / max(rate, 1e-6) / 60:.0f} min left)")
    allv = np.concatenate(new_vecs) if len(new_vecs) > 1 else vecs
    return allv[[index[h] for h in hashes]] if hashes else np.zeros((0, dim), np.float32)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--batch", type=int, default=64)
    ap.add_argument("--out", default=str(OUT), help="output directory")
    ap.add_argument("--max-docs", type=int, default=0, help="only index the first N papers (quick test builds)")
    args = ap.parse_args()
    out = Path(args.out)

    t0 = time.time()
    docs = load_docs()
    if args.max_docs:
        docs = docs[: args.max_docs]

    units: list[dict[str, Any]] = []
    unit_texts: list[str] = []
    units_by_doc: dict[str, list[int]] = {}
    for d in docs:
        skipping = False
        for bi, b in enumerate(d["blocks"]):
            if b["type"] == "h":
                skipping = bool(SKIP_SECTION_RE.match(b["text"]))
                continue
            if skipping:
                continue
            for s, e in block_units(b):
                uid = len(units)
                units.append({"id": uid, "doc": d["id"], "block": bi, "start": s, "end": e})
                unit_texts.append(plain(b["text"][s:e]).strip())
                units_by_doc.setdefault(d["id"], []).append(uid)
    log(f"units: {len(units)}")

    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(args.model)
    log("embedding units...")
    emb = embed_cached(model, args.model, unit_texts, args.batch)

    corpus_by_doi = {}
    for d in docs:
        for doi in [d["doi"], *d.get("aliases", [])]:
            if doi:
                corpus_by_doi.setdefault(doi, d["id"])
    jobs: list[tuple[dict, str]] = []
    sentences: list[str] = []
    for d in docs:
        for b in d["blocks"]:
            for ci, c in enumerate(b["cites"]):
                target = corpus_by_doi.get(c.get("doi", ""))
                if not target:
                    continue
                c["target"] = target
                pos = b["text"].find(f"{M_OPEN}{ci}{M_CLOSE}")
                sent = sentence_around(b["text"], max(pos, 0))
                if len(sent) < 20 or not units_by_doc.get(target):
                    continue
                jobs.append((c, target))
                sentences.append(sent)
    log(f"in-corpus cites to resolve: {len(jobs)}")
    if jobs:
        q = embed_cached(model, args.model, sentences, args.batch)
        for (c, target), qv in zip(jobs, q):
            ids = units_by_doc[target]
            scores = emb[ids] @ qv
            k = int(np.argmax(scores))
            c["claim"] = ids[k]
            c["score"] = round(float(scores[k]), 4)

    out.mkdir(parents=True, exist_ok=True)
    with (out / "docs.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for d in docs:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
    with (out / "units.jsonl").open("w", encoding="utf-8", newline="\n") as f:
        for u in units:
            f.write(json.dumps(u) + "\n")
    emb.tofile(out / "embeddings.f32")
    (out / "meta.json").write_text(
        json.dumps(
            {
                "model": args.model,
                "dim": int(emb.shape[1]) if len(units) else 0,
                "docs": len(docs),
                "units": len(units),
                "claims": len(jobs),
                "built": time.strftime("%Y-%m-%dT%H:%M:%S"),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    log(f"done in {time.time() - t0:.0f}s -> {out}")


if __name__ == "__main__":
    main()
