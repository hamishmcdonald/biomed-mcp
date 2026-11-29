#!/usr/bin/env python3
"""
Rebuild the corpus status table in README.md from manifest + normalized + RAG state.

Statuses (pipeline furthest step):
  unavailable (...)  — not obtained; subtype notes how / how far search went
  scraped            — source file on disk
  normalised         — normalized .md exists
  verified normalised — review grade ok/warn (or rag-approved)
  embedded           — present in RAG chunks index
"""

from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "levin_archive"
MANIFEST = ARCHIVE / "manifest.json"
NORMALIZED = ARCHIVE / "normalized"
README = ROOT / "README.md"
APPROVED = ARCHIVE / "rag_approved.json"
CHUNKS = ARCHIVE / "rag" / "chunks.jsonl"
REVIEW = ARCHIVE / "normalize_review.json"

START = "<!-- CORPUS_STATUS_START -->"
END = "<!-- CORPUS_STATUS_END -->"


def md_escape(text: str) -> str:
    t = (text or "").replace("\n", " ").replace("|", "\\|").strip()
    t = re.sub(r"\s+", " ", t)
    return t[:180]


def load_embedded_stems() -> set[str]:
    stems: set[str] = set()
    if not CHUNKS.exists():
        return stems
    with CHUNKS.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except Exception:
                continue
            # chunk meta may use paper_id / path / file
            for key in ("path", "file", "paper_id", "source"):
                v = row.get(key) or ""
                if not v:
                    continue
                name = Path(str(v)).name
                if name.endswith(".md"):
                    stems.add(Path(name).stem)
                else:
                    stems.add(name)
            meta = row.get("meta") or {}
            if isinstance(meta, dict):
                for key in ("path", "file", "paper_id"):
                    v = meta.get(key) or ""
                    if v:
                        stems.add(Path(str(v)).stem)
    return stems


def load_approved_stems() -> set[str]:
    if not APPROVED.exists():
        return set()
    data = json.loads(APPROVED.read_text(encoding="utf-8"))
    out = set()
    for item in data.get("approved") or []:
        fn = item.get("file") or ""
        if fn:
            out.add(Path(fn).stem)
    return out


def load_review_grades() -> dict[str, str]:
    """Map normalized stem -> grade (ok/warn/fail)."""
    if not REVIEW.exists():
        return {}
    data = json.loads(REVIEW.read_text(encoding="utf-8"))
    out: dict[str, str] = {}
    # support list or dict shapes
    rows = data.get("papers") or data.get("results") or data.get("files") or data
    if isinstance(rows, dict):
        for k, v in rows.items():
            if isinstance(v, dict):
                out[Path(k).stem] = (v.get("grade") or v.get("quality") or "").lower()
            elif isinstance(v, str):
                out[Path(k).stem] = v.lower()
        return out
    if isinstance(rows, list):
        for item in rows:
            if not isinstance(item, dict):
                continue
            fn = item.get("file") or item.get("path") or item.get("name") or ""
            grade = (item.get("grade") or item.get("quality") or "").lower()
            if fn:
                out[Path(fn).stem] = grade
    return out


def normalized_index() -> dict[str, Path]:
    """Index normalized md by lowercase stem and by doi from front matter when present."""
    by_stem: dict[str, Path] = {}
    for p in NORMALIZED.glob("*.md"):
        if p.name == "README.md":
            continue
        by_stem[p.stem.lower()] = p
    return by_stem


def doi_from_md(path: Path) -> str:
    try:
        head = path.read_text(encoding="utf-8", errors="replace")[:800]
    except Exception:
        return ""
    m = re.search(r'(?im)^doi:\s*"?([^"\n]+)"?', head)
    return (m.group(1).strip().lower().rstrip("/") if m else "")


def match_normalized(entry: dict, by_stem: dict[str, Path], by_doi: dict[str, Path]) -> Path | None:
    doi = (entry.get("doi") or "").strip().lower().rstrip("/")
    if doi and doi in by_doi:
        return by_doi[doi]
    # try reconstruct likely stem tokens from year/author/title
    year = entry.get("year") or ""
    authors = entry.get("authors") or ""
    title = entry.get("title") or ""
    surname = authors.split(",")[0].split()[0] if authors else ""
    words = re.findall(r"[A-Za-z0-9]+", title)[:6]
    guess = "".join(
        (w if w.isdigit() else (w[:1].upper() + w[1:].lower() if len(w) > 1 else w.upper()))
        for w in ([year, surname] + words) if w
    ).lower()
    if guess and guess in by_stem:
        return by_stem[guess]
    # fallback: any stem starting with year+surname
    prefix = "".join(
        (w if w.isdigit() else (w[:1].upper() + w[1:].lower()))
        for w in [year, surname]
        if w
    ).lower()
    if len(prefix) >= 8:
        hits = [p for s, p in by_stem.items() if s.startswith(prefix)]
        if len(hits) == 1:
            return hits[0]
    # local_path stem camel match
    lp = entry.get("local_path") or ""
    if lp:
        stem = Path(lp).stem
        parts = re.findall(r"[A-Za-z0-9]+", stem)
        camel = "".join(
            p if p.isdigit() else (p[:1].upper() + p[1:].lower()) for p in parts
        ).lower()
        if camel in by_stem:
            return by_stem[camel]
    return None


def unavailable_label(entry: dict) -> str:
    st = (entry.get("status") or "").lower()
    notes = (entry.get("notes") or "").strip()
    searched = (
        "site + Unpaywall/OpenAlex/EuropePMC/arXiv/bioRxiv"
        if "Unpaywall" in notes or "no open LaTeX" in notes or st == "paywalled"
        else ""
    )
    if st == "paywalled":
        detail = searched or "OA indexes searched"
        return f"unavailable (paywalled; {detail})"
    if st == "needs_transcript":
        return "unavailable (needs_transcript; media link only)"
    if st == "unavailable_commercial":
        return "unavailable (commercial; no free full text)"
    if st == "failed":
        if "direct_site_fetch_failed" in notes:
            return "unavailable (failed; direct site fetch)"
        if "insufficient identifiers" in notes:
            return "unavailable (failed; insufficient identifiers)"
        return f"unavailable (failed; {notes[:80]})" if notes else "unavailable (failed)"
    if st == "pending":
        return "unavailable (pending; not fetched yet)"
    if notes:
        return f"unavailable ({st or 'unknown'}; {notes[:80]})"
    return f"unavailable ({st or 'unknown'})"


def pipeline_status(
    entry: dict,
    norm_path: Path | None,
    review_grades: dict[str, str],
    approved: set[str],
    embedded: set[str],
) -> str:
    st = (entry.get("status") or "").lower()
    obtained = st in {"latex", "xml", "markdown", "pdf"} and bool(entry.get("local_path"))
    if not obtained:
        return unavailable_label(entry)

    if not norm_path or not norm_path.exists():
        return "scraped"

    stem = norm_path.stem
    if stem in embedded or stem.lower() in {s.lower() for s in embedded}:
        return "embedded"

    grade = review_grades.get(stem) or review_grades.get(stem.lower()) or ""
    # frontmatter quality
    try:
        head = norm_path.read_text(encoding="utf-8", errors="replace")[:600]
        m = re.search(r'(?im)^quality:\s*"?(ok|warn|fail)"?', head)
        if m and not grade:
            grade = m.group(1).lower()
    except Exception:
        pass

    if stem in approved or stem.lower() in {s.lower() for s in approved} or grade in {"ok", "warn"}:
        return "verified normalised"

    return "normalised"


def build_table() -> str:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = list(manifest.get("entries") or [])
    by_stem = normalized_index()
    by_doi: dict[str, Path] = {}
    for p in by_stem.values():
        d = doi_from_md(p)
        if d:
            by_doi[d] = p
    review_grades = load_review_grades()
    approved = load_approved_stems()
    embedded = load_embedded_stems()

    counts: dict[str, int] = {}
    rows: list[tuple[str, str, str, str, str]] = []
    for e in entries:
        title = md_escape(e.get("title") or "")
        author = md_escape(e.get("authors") or "")
        year = md_escape(str(e.get("year") or ""))
        rtype = md_escape(e.get("content_type") or e.get("category") or "")
        norm = match_normalized(e, by_stem, by_doi)
        status = pipeline_status(e, norm, review_grades, approved, embedded)
        # bucket counts by primary token
        key = status.split(" ")[0]
        if status.startswith("unavailable"):
            key = "unavailable"
        elif status == "verified normalised":
            key = "verified normalised"
        counts[key] = counts.get(key, 0) + 1
        rows.append((title, author, year, rtype, status))

    rows.sort(key=lambda r: (r[2], r[0]))

    lines = [
        "## Corpus status",
        "",
        f"Auto-generated by `update_corpus_status.py` from `levin_archive/manifest.json`, "
        f"`normalized/`, review/approval state, and RAG chunks. Entries: **{len(rows)}**.",
        "",
        "### Summary",
        "",
        "| Status | Count |",
        "|---|---:|",
    ]
    order = [
        "embedded",
        "verified normalised",
        "normalised",
        "scraped",
        "unavailable",
    ]
    for k in order:
        if k in counts:
            lines.append(f"| {k} | {counts[k]} |")
    for k, v in sorted(counts.items()):
        if k not in order:
            lines.append(f"| {k} | {v} |")

    lines += [
        "",
        "### Full catalog",
        "",
        "| Title | Author | Publish date | Resource type | Status |",
        "|---|---|---|---|---|",
    ]
    for title, author, year, rtype, status in rows:
        lines.append(f"| {title} | {author} | {year} | {rtype} | {status} |")
    lines.append("")
    return "\n".join(lines)


def upsert_readme(section: str) -> None:
    text = README.read_text(encoding="utf-8") if README.exists() else "# Levin archive / biomed corpus\n\n"
    block = f"{START}\n{section}{END}"
    if START in text and END in text:
        text = re.sub(
            re.escape(START) + r".*?" + re.escape(END),
            block,
            text,
            count=1,
            flags=re.S,
        )
    else:
        text = text.rstrip() + "\n\n" + block + "\n"
    with README.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    section = build_table()
    upsert_readme(section)
    print(f"Updated {README} corpus status table")


if __name__ == "__main__":
    main()
