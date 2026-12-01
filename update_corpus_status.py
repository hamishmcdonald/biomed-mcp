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


def _slash(path_str: str) -> str:
    return (path_str or "").replace("\\", "/").lstrip("./")


def load_embedded_keys() -> dict[str, set[str]]:
    """Keys that identify indexed papers in rag/chunks.jsonl.

    Chunks store paper_id as ``file:<normalized-stem[:80]>`` or ``doi:<slug>``,
    and source_path as the original papers/ path (often Windows-separated).
    """
    paper_ids: set[str] = set()
    source_stems: set[str] = set()
    source_alnum: set[str] = set()
    if not CHUNKS.exists():
        return {"paper_ids": paper_ids, "source_stems": source_stems, "source_alnum": source_alnum}
    with CHUNKS.open(encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                row = json.loads(line)
            except Exception:
                continue
            pid = (row.get("paper_id") or "").strip()
            if pid:
                paper_ids.add(pid)
            for key in ("source_path", "path", "file", "source"):
                v = _slash(str(row.get(key) or ""))
                if not v:
                    continue
                stem = Path(v).stem
                if stem:
                    source_stems.add(stem.lower())
                    source_alnum.add(_alnum_lower(stem))
            # also accept bare normalized md names if ever stored
            for key in ("path", "file"):
                v = _slash(str(row.get(key) or ""))
                if v.endswith(".md"):
                    source_stems.add(Path(v).stem.lower())
    return {"paper_ids": paper_ids, "source_stems": source_stems, "source_alnum": source_alnum}


def is_embedded(norm_path: Path, embedded: dict[str, set[str]]) -> bool:
    """True if this normalized file contributed chunks to the RAG index."""
    stem = norm_path.stem
    paper_ids = embedded.get("paper_ids") or set()
    # build_rag paper_id_from_meta: file:<stem[:80]> or doi:<slug>
    if f"file:{stem}" in paper_ids or f"file:{stem[:80]}" in paper_ids:
        return True
    doi = doi_from_md(norm_path)
    if doi:
        slug = "doi:" + re.sub(r"[^a-z0-9.]+", "_", doi.lower())
        if slug in paper_ids:
            return True
    # Front-matter source_path → chunk source_path
    try:
        head = norm_path.read_text(encoding="utf-8", errors="replace")[:800]
    except Exception:
        head = ""
    m = re.search(r'(?im)^source_path:\s*"?([^"\n]+)"?', head)
    if m:
        src = _slash(m.group(1).strip())
        src_stem = Path(src).stem.lower()
        if src_stem and src_stem in (embedded.get("source_stems") or set()):
            return True
        key = _alnum_lower(Path(src).stem)
        if len(key) >= 12 and key in (embedded.get("source_alnum") or set()):
            return True
        # prefix: normalized stem often appends Format+id to source stem
        if src_stem and stem.lower().startswith(src_stem[: min(len(src_stem), 24)]):
            # only if some indexed source stem shares that prefix
            if any(s.startswith(src_stem[:16]) or src_stem.startswith(s[:16]) for s in (embedded.get("source_stems") or set()) if len(s) >= 12):
                return True
    # Truncated file: paper_id — unique prefix hit among paper_ids
    pref = f"file:{stem[:80]}"
    if any(pid == pref or pid.startswith(pref) for pid in paper_ids):
        return True
    return False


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

    def ingest(rows) -> None:
        if isinstance(rows, list):
            for item in rows:
                if not isinstance(item, dict):
                    continue
                fn = item.get("file") or item.get("path") or item.get("name") or ""
                grade = (item.get("grade") or item.get("quality") or "").lower()
                if fn and grade:
                    out[Path(fn).stem] = grade
                    out[Path(fn).stem.lower()] = grade
        elif isinstance(rows, dict):
            for k, v in rows.items():
                if isinstance(v, dict):
                    grade = (v.get("grade") or v.get("quality") or "").lower()
                    if grade:
                        out[Path(k).stem] = grade
                        out[Path(k).stem.lower()] = grade
                elif isinstance(v, str) and v.lower() in {"ok", "warn", "fail"}:
                    out[Path(k).stem] = v.lower()
                    out[Path(k).stem.lower()] = v.lower()

    # normalize_review.json uses ok/warn/fail lists; also accept papers/results/files
    for key in ("papers", "results", "files", "ok", "warn", "fail"):
        if key in data:
            ingest(data[key])
    if not out:
        ingest(data)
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


def _alnum_lower(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (s or "").lower())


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
    # local_path stem match (exact / prefix / alnum containment)
    # Manifest paths are often Windows-style; normalize before Path.stem.
    lp = _slash(entry.get("local_path") or "")
    if lp:
        stem = Path(lp).stem
        parts = re.findall(r"[A-Za-z0-9]+", stem)
        camel = "".join(
            p if p.isdigit() else (p[:1].upper() + p[1:].lower()) for p in parts
        ).lower()
        if camel in by_stem:
            return by_stem[camel]
        raw = stem.lower()
        if raw in by_stem:
            return by_stem[raw]
        # normalized stems often append Format+id; prefer unique prefix hit
        pref_hits = [p for s, p in by_stem.items() if s.startswith(raw) or s.startswith(camel)]
        if len(pref_hits) == 1:
            return pref_hits[0]
        if len(pref_hits) > 1:
            # prefer longest stem (more specific) among prefix hits
            return max(pref_hits, key=lambda p: len(p.stem))
        # alnum-only: source stem contained at start of normalized stem
        key = _alnum_lower(stem)
        if len(key) >= 16:
            alnum_hits = [p for s, p in by_stem.items() if _alnum_lower(s).startswith(key[:24])]
            if len(alnum_hits) == 1:
                return alnum_hits[0]
            if len(alnum_hits) > 1:
                return max(alnum_hits, key=lambda p: len(p.stem))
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


def resolve_local(rel: str) -> Path:
    return ROOT / _slash(rel)


def pipeline_status(
    entry: dict,
    norm_path: Path | None,
    review_grades: dict[str, str],
    approved: set[str],
    embedded: dict[str, set[str]],
) -> str:
    st = (entry.get("status") or "").lower()
    lp = entry.get("local_path") or ""
    obtained = st in {"latex", "xml", "markdown", "pdf"} and bool(lp)
    # Prefer on-disk check with slash-normalized paths (Windows manifests).
    if obtained and lp and not resolve_local(lp).exists():
        # Path missing after slash fix — still treat as obtained if status says so,
        # but matching relies on DOI/title rather than local_path stem.
        pass
    if not obtained:
        return unavailable_label(entry)

    if not norm_path or not norm_path.exists():
        return "scraped"

    stem = norm_path.stem
    if is_embedded(norm_path, embedded):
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


def _is_citation_entry(entry: dict) -> bool:
    depth = entry.get("citation_depth")
    return (
        (isinstance(depth, int) and depth > 0)
        or (entry.get("content_type") in {"cited_paper", "cited_unresolved"})
        or (entry.get("discovery_source") in {"openalex", "openalex_citation"})
        or str(entry.get("id") or "").startswith("openalex:")
    )


def build_table() -> str:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    entries = list(manifest.get("entries") or [])
    primary = [e for e in entries if not _is_citation_entry(e)]
    cited = [e for e in entries if _is_citation_entry(e)]
    by_stem = normalized_index()
    by_doi: dict[str, Path] = {}
    for p in by_stem.values():
        d = doi_from_md(p)
        if d:
            by_doi[d] = p
    review_grades = load_review_grades()
    approved = load_approved_stems()
    embedded = load_embedded_keys()

    counts: dict[str, int] = {}
    rows: list[tuple[str, str, str, str, str]] = []
    for e in primary:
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

    depth_counts: dict[int, int] = {}
    cited_status: dict[str, int] = {}
    for e in cited:
        d = e.get("citation_depth") if isinstance(e.get("citation_depth"), int) else 0
        depth_counts[d] = depth_counts.get(d, 0) + 1
        st = (e.get("status") or "pending").lower()
        cited_status[st] = cited_status.get(st, 0) + 1

    lines = [
        "## Corpus status",
        "",
        f"Auto-generated by `update_corpus_status.py` from `levin_archive/manifest.json`, "
        f"`normalized/`, review/approval state, and RAG chunks. "
        f"Primary entries: **{len(rows)}**. Citation-graph entries: **{len(cited)}**. "
        f"Manifest total: **{len(entries)}**.",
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
        "### Citation graph",
        "",
        "Manifest stores cited works discovered via OpenAlex up to depth 5. "
        "Fetch/normalize is limited to depth ≤ 3.",
        "",
        "| Citation depth | Count |",
        "|---|---:|",
    ]
    if depth_counts:
        for d in sorted(depth_counts):
            lines.append(f"| {d} | {depth_counts[d]} |")
    else:
        lines.append("| (none) | 0 |")
    lines += [
        "",
        "| Cited entry status | Count |",
        "|---|---:|",
    ]
    if cited_status:
        for k, v in sorted(cited_status.items()):
            lines.append(f"| {k} | {v} |")
    else:
        lines.append("| (none) | 0 |")

    lines += [
        "",
        "### Full catalog (primary sources)",
        "",
        "| Title | Author | Publish date | Resource type | Status |",
        "|---|---|---|---|---|",
    ]
    for title, author, year, rtype, status in rows:
        lines.append(f"| {title} | {author} | {year} | {rtype} | {status} |")
    lines.append("")
    return "\n".join(lines)


def upsert_readme(section: str) -> None:
    import time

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
    last_err: Exception | None = None
    for attempt in range(8):
        tmp = README.with_suffix(f".md.tmp{attempt}")
        try:
            with tmp.open("w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            tmp.replace(README)
            return
        except OSError as ex:
            last_err = ex
            time.sleep(0.3 * (attempt + 1))
            try:
                if tmp.exists():
                    tmp.unlink()
            except OSError:
                pass
    try:
        with README.open("w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    except OSError:
        if last_err:
            raise last_err
        raise


def main() -> None:
    section = build_table()
    upsert_readme(section)
    print(f"Updated {README} corpus status table")


if __name__ == "__main__":
    main()
