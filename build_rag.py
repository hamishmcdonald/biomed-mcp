#!/usr/bin/env python3
"""
Build RAG chunk store + hybrid index from approved normalized papers.

Pipeline:
  1. Load levin_archive/rag_approved.json
  2. Split each normalized .md by section, then Kamradt-style semantic chunks
  3. Embed chunks (sentence-transformers)
  4. Write levin_archive/rag/{chunks.jsonl, embeddings.npy, meta.json, bm25.pkl}
"""

from __future__ import annotations

import argparse
import json
import pickle
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Optional

import numpy as np

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "levin_archive"
NORM = ARCHIVE / "normalized"
RAG_DIR = ARCHIVE / "rag"
APPROVED = ARCHIVE / "rag_approved.json"

sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def log(msg: str) -> None:
    print(msg, flush=True)


CITE_RE = re.compile(r"\{\{cite\s+([^}]+)\}\}")
HEADING_RE = re.compile(r"(?m)^(#{1,3})\s+(.+?)\s*$")
SENT_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z\"“(])")


@dataclass
class Chunk:
    chunk_id: str
    paper_id: str
    title: str
    year: str
    doi: str
    source_format: str
    source_path: str
    section: str
    chunk_index: int
    text: str
    cite_keys: list[str]
    char_len: int
    parent_section: str


def parse_front_matter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text
    meta: dict[str, str] = {}
    for line in parts[1].splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        v = v.strip()
        if v.startswith('"') and v.endswith('"'):
            v = v[1:-1]
        meta[k.strip()] = v
    return meta, parts[2]


def strip_cites_for_embed(text: str) -> str:
    def repl(m: re.Match) -> str:
        inner = m.group(1)
        tm = re.search(r'text="([^"]*)"', inner)
        if tm:
            return tm.group(1)
        km = re.search(r'key="([^"]*)"', inner)
        return km.group(1) if km else ""

    return CITE_RE.sub(repl, text)


def extract_cite_keys(text: str) -> list[str]:
    keys = []
    for m in CITE_RE.finditer(text):
        km = re.search(r'key="([^"]*)"', m.group(1))
        if km:
            keys.append(km.group(1))
    return keys


def split_sections(body: str) -> list[tuple[str, str]]:
    """Return list of (section_title, section_text)."""
    matches = list(HEADING_RE.finditer(body))
    if not matches:
        return [("Body", body.strip())]
    sections: list[tuple[str, str]] = []
    # preface before first heading
    if matches[0].start() > 0:
        preface = body[: matches[0].start()].strip()
        if preface:
            sections.append(("Preface", preface))
    for i, m in enumerate(matches):
        title = m.group(2).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(body)
        text = body[start:end].strip()
        if text:
            sections.append((title, text))
    return sections


def split_sentences(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text).strip()
    if not text:
        return []
    # keep short paragraphs intact if no clear sentence breaks
    parts = SENT_SPLIT.split(text)
    out: list[str] = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if len(p) > 1200:
            # hard wrap long run-ons
            while len(p) > 1200:
                cut = p.rfind(" ", 600, 1200)
                if cut < 0:
                    cut = 1200
                out.append(p[:cut].strip())
                p = p[cut:].strip()
            if p:
                out.append(p)
        else:
            out.append(p)
    return out


def cosine(a: np.ndarray, b: np.ndarray) -> float:
    na = np.linalg.norm(a)
    nb = np.linalg.norm(b)
    if na == 0 or nb == 0:
        return 0.0
    return float(np.dot(a, b) / (na * nb))


def _pack_sentences(sentences: list[str], min_chars: int, max_chars: int) -> list[str]:
    """Fixed-size packing (no embedding breakpoints) for huge sections."""
    chunks: list[str] = []
    buf: list[str] = []
    buf_len = 0
    for sent in sentences:
        would = buf_len + (1 if buf else 0) + len(sent)
        if buf and would > max_chars and buf_len >= min_chars:
            chunks.append(" ".join(buf))
            buf = [sent]
            buf_len = len(sent)
        else:
            buf.append(sent)
            buf_len = would
    if buf:
        if chunks and len(" ".join(buf)) < min_chars:
            chunks[-1] = chunks[-1] + " " + " ".join(buf)
        else:
            chunks.append(" ".join(buf))
    return chunks


def semantic_chunk_sentences(
    sentences: list[str],
    embed_fn,
    breakpoint_percentile: float = 90.0,
    min_chars: int = 250,
    max_chars: int = 1800,
    semantic_sentence_cap: int = 120,
) -> list[str]:
    if not sentences:
        return []
    if len(sentences) == 1:
        return sentences

    # Very large sections (multi-MB dumps) make all-pair sentence embeds intractable.
    # Fall back to fixed-size packing so the full corpus rebuild can finish.
    if len(sentences) > semantic_sentence_cap:
        return _pack_sentences(sentences, min_chars=min_chars, max_chars=max_chars)

    embs = embed_fn(sentences)
    dists = []
    for i in range(len(embs) - 1):
        dists.append(1.0 - cosine(embs[i], embs[i + 1]))
    if not dists:
        return [" ".join(sentences)]

    threshold = float(np.percentile(dists, breakpoint_percentile))
    chunks: list[str] = []
    buf: list[str] = [sentences[0]]
    buf_len = len(sentences[0])

    for i, sent in enumerate(sentences[1:], start=1):
        gap = dists[i - 1]
        would = buf_len + 1 + len(sent)
        split_here = False
        if would > max_chars and buf_len >= min_chars:
            split_here = True
        elif gap >= threshold and buf_len >= min_chars:
            split_here = True
        if split_here:
            chunks.append(" ".join(buf))
            buf = [sent]
            buf_len = len(sent)
        else:
            buf.append(sent)
            buf_len = would

    if buf:
        # merge tiny trailing chunk
        if chunks and len(" ".join(buf)) < min_chars:
            chunks[-1] = chunks[-1] + " " + " ".join(buf)
        else:
            chunks.append(" ".join(buf))
    return chunks


def paper_id_from_meta(meta: dict[str, str], path: Path) -> str:
    doi = (meta.get("doi") or "").strip().lower()
    if doi:
        return "doi:" + re.sub(r"[^a-z0-9.]+", "_", doi)
    return "file:" + path.stem[:80]


def chunk_paper(path: Path, embed_fn) -> list[Chunk]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    meta, body = parse_front_matter(raw)
    # drop warning callouts / extracted citation dump for chunking body
    body = re.sub(r"(?ms)^> \*\*WARNING:\*\*.*?(?=\n#|\n##|\Z)", "", body)
    body = re.sub(r"(?ms)^## Extracted citation anchors\s*\n.*", "", body)

    pid = paper_id_from_meta(meta, path)
    title = meta.get("title") or path.stem
    year = meta.get("year") or ""
    doi = meta.get("doi") or ""
    fmt = meta.get("source_format") or ""
    src = meta.get("source_path") or ""

    sections = split_sections(body)
    # Conference-abstract dumps / OCR megabytes produce thousands of tiny sections.
    # Skip semantic breakpoint embeds and pack fixed-size chunks instead.
    use_semantic = len(body) < 250_000 and len(sections) <= 80

    out: list[Chunk] = []
    idx = 0
    for section, sec_text in sections:
        # Reference lists are poor retrieval units; keep a short stub only
        if re.search(r"(?i)^(references|bibliography|acknowledgements?|author contributions|funding|conflicts?)\b", section):
            continue
        clean = strip_cites_for_embed(sec_text)
        sents = split_sentences(clean)
        if use_semantic:
            pieces = semantic_chunk_sentences(sents, embed_fn)
        else:
            pieces = _pack_sentences(sents, min_chars=250, max_chars=1800)
        parent = sec_text[:4000]
        for piece in pieces:
            piece = piece.strip()
            if len(piece) < 80:
                continue
            cite_keys = extract_cite_keys(sec_text)
            local_keys = extract_cite_keys(piece) if "{{cite" in piece else []
            keys = local_keys or cite_keys[:20]
            cid = f"{pid}::c{idx:04d}"
            out.append(
                Chunk(
                    chunk_id=cid,
                    paper_id=pid,
                    title=title,
                    year=year,
                    doi=doi,
                    source_format=fmt,
                    source_path=src,
                    section=section,
                    chunk_index=idx,
                    text=piece,
                    cite_keys=keys,
                    char_len=len(piece),
                    parent_section=parent,
                )
            )
            idx += 1
    return out


def build_bm25(texts: list[str]):
    from rank_bm25 import BM25Okapi

    tokenized = [re.findall(r"[a-z0-9]+", t.lower()) for t in texts]
    return BM25Okapi(tokenized), tokenized


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="sentence-transformers/all-MiniLM-L6-v2")
    parser.add_argument("--limit", type=int, default=0, help="Optional cap for dry runs")
    parser.add_argument("--breakpoint-percentile", type=float, default=90.0)
    parser.add_argument(
        "--all-normalized",
        action="store_true",
        help="Index every normalized .md (except README) instead of rag_approved.json",
    )
    args = parser.parse_args()

    if args.all_normalized:
        files = sorted(p for p in NORM.glob("*.md") if p.name != "README.md")
        log(f"Using --all-normalized: {len(files)} files from {NORM}")
    else:
        if not APPROVED.exists():
            raise SystemExit(f"missing {APPROVED}; run selection/review first")
        approved = json.loads(APPROVED.read_text(encoding="utf-8"))
        files = [NORM / row["file"] for row in approved["approved"]]
        files = [p for p in files if p.exists()]
    if args.limit:
        files = files[: args.limit]

    log(f"Loading embedding model {args.model} ...")
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(args.model)

    def embed_fn(texts: list[str]) -> np.ndarray:
        return np.asarray(model.encode(texts, normalize_embeddings=True, show_progress_bar=False))

    RAG_DIR.mkdir(parents=True, exist_ok=True)
    all_chunks: list[Chunk] = []

    log(f"Chunking {len(files)} papers ...")
    for i, path in enumerate(files, 1):
        try:
            chunks = chunk_paper(path, embed_fn)
            all_chunks.extend(chunks)
            log(f"  [{i}/{len(files)}] {path.name}: {len(chunks)} chunks")
        except Exception as ex:
            log(f"  ERROR {path.name}: {ex}")

    if not all_chunks:
        raise SystemExit("no chunks produced")

    log(f"Embedding {len(all_chunks)} chunks ...")
    texts = [c.text for c in all_chunks]
    embeddings = np.asarray(model.encode(texts, batch_size=64, normalize_embeddings=True, show_progress_bar=True))

    log("Building BM25 ...")
    bm25, _tok = build_bm25(texts)

    chunks_path = RAG_DIR / "chunks.jsonl"
    with chunks_path.open("w", encoding="utf-8") as f:
        for c in all_chunks:
            # store parent_section truncated in jsonl to keep file sane
            d = asdict(c)
            if len(d["parent_section"]) > 4000:
                d["parent_section"] = d["parent_section"][:4000]
            f.write(json.dumps(d, ensure_ascii=False) + "\n")

    emb_path = RAG_DIR / "embeddings.npy"
    np.save(emb_path, embeddings.astype(np.float32))

    with (RAG_DIR / "bm25.pkl").open("wb") as f:
        pickle.dump(bm25, f)

    meta = {
        "model": args.model,
        "papers": len(files),
        "chunks": len(all_chunks),
        "embedding_dim": int(embeddings.shape[1]),
        "breakpoint_percentile": args.breakpoint_percentile,
        "approved_source": str(APPROVED.relative_to(ROOT)),
        "files": {
            "chunks": str(chunks_path.relative_to(ROOT)),
            "embeddings": str(emb_path.relative_to(ROOT)),
            "bm25": "levin_archive/rag/bm25.pkl",
        },
        "avg_chunk_chars": int(np.mean([c.char_len for c in all_chunks])),
        "sections_sample": sorted({c.section for c in all_chunks})[:40],
    }
    (RAG_DIR / "meta.json").write_text(json.dumps(meta, indent=2), encoding="utf-8")
    log(f"Done. papers={meta['papers']} chunks={meta['chunks']} dim={meta['embedding_dim']}")
    log(f"Wrote {RAG_DIR}")


if __name__ == "__main__":
    main()
