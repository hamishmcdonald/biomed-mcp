"""Upgrade obtained PDFs to preferred formats: latex > xml > markdown.

Never re-downloads PDF. Leaves original PDF on disk. Legal OA sources only.
"""
from __future__ import annotations

import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from build_levin_archive import (  # noqa: E402
    ROOT,
    MANIFEST_PATH,
    attempt_candidate,
    collect_candidate_urls,
    sleep_polite,
    try_arxiv_latex,
    try_markdown_from_html,
    try_pmc_xml,
    write_report,
)

STOP = {
    "a", "an", "the", "of", "and", "or", "in", "on", "for", "to", "with", "by",
    "from", "into", "via", "as", "at", "is", "are", "be", "its", "their", "this",
    "that", "using", "based", "study", "analysis", "role", "new", "novel",
}


def title_tokens(title: str) -> set[str]:
    toks = re.findall(r"[a-z0-9]+", (title or "").lower())
    return {t for t in toks if len(t) > 2 and t not in STOP}


def overlap(title: str, text: str) -> float:
    toks = title_tokens(title)
    if not toks:
        return 0.0
    hay = (text or "").lower()
    hit = sum(1 for t in toks if t in hay)
    return hit / len(toks)


def content_snip(path: Path, fmt: str, limit: int = 8000) -> str:
    try:
        if fmt == "latex":
            texts = []
            if path.is_dir():
                for p in sorted(path.rglob("*")):
                    if p.suffix.lower() in {".tex", ".txt", ".md"} and p.is_file():
                        texts.append(p.read_text(encoding="utf-8", errors="replace")[:4000])
                        if sum(len(t) for t in texts) > limit:
                            break
            elif path.is_file():
                texts.append(path.read_text(encoding="utf-8", errors="replace")[:limit])
            return "\n".join(texts)
        return path.read_text(encoding="utf-8", errors="replace")[:limit]
    except Exception:
        return ""


def verify(entry: dict, fmt: str, min_overlap: float = 0.45) -> tuple[bool, float]:
    lp = entry.get("local_path") or ""
    path = ROOT / lp
    if not path.exists():
        return False, 0.0
    snip = content_snip(path, fmt)
    if fmt == "xml" and "<article" not in snip.lower() and "<body" not in snip.lower():
        return False, 0.0
    if fmt == "markdown" and len(snip) < 1200:
        return False, 0.0
    sc = overlap(entry.get("title") or "", snip)
    # DOI match can rescue borderline titles
    doi = (entry.get("doi") or "").lower()
    if doi and doi in snip.lower() and sc >= 0.3:
        return True, sc
    return sc >= min_overlap, sc


def try_upgrade(entry: dict) -> dict | None:
    """Attempt latex/xml/markdown only. Mutates a working copy of entry fields."""
    old = {
        "status": entry.get("status"),
        "format": entry.get("format"),
        "local_path": entry.get("local_path"),
        "resolved_url": entry.get("resolved_url"),
        "notes": entry.get("notes"),
    }
    cands = collect_candidate_urls(entry)
    # Prefer latex, then xml, then html landings (markdown)
    ordered = []
    for kind in ("arxiv_source", "pmc_xml"):
        ordered.extend([c for c in cands if c.get("kind") == kind])
    ordered.extend(
        [c for c in cands if c.get("kind") in {"oa_landing", "preprint_landing", "epmc", "site"}]
    )
    # Also any fullTextXML urls mis-tagged
    for c in cands:
        if c not in ordered and ("fullTextXML" in (c.get("url") or "") or (c.get("url") or "").lower().endswith(".xml")):
            ordered.insert(0, c)

    seen = set()
    for cand in ordered:
        url = cand.get("url") or ""
        if not url or url in seen:
            continue
        seen.add(url)
        kind = cand.get("kind", "")
        sleep_polite(0.45)
        fmt = None
        # Snapshot before attempt (fetchers mutate local_path)
        before_path = entry.get("local_path")
        try:
            if kind == "arxiv_source" or "arxiv.org/e-print" in url:
                fmt = try_arxiv_latex(entry, url, cand.get("arxiv_id", ""))
            elif kind == "pmc_xml" or "fullTextXML" in url or url.lower().endswith(".xml"):
                fmt = try_pmc_xml(entry, url)
            else:
                # HTML -> markdown only (never PDF)
                fmt = try_markdown_from_html(entry, url)
        except Exception as exc:
            print(f"  err {kind} {url[:80]}: {exc}")
            fmt = None

        if not fmt or fmt == "pdf":
            # restore path if fetcher partially set
            if entry.get("local_path") != before_path and before_path:
                entry["local_path"] = before_path
            continue

        ok, sc = verify(entry, fmt)
        if not ok:
            print(f"  reject {fmt} overlap={sc:.2f} {url[:90]}")
            # leave new file on disk but restore entry to old PDF pointer
            entry.update(old)
            continue

        note = f"pdf_upgrade:{fmt}:{kind or 'url'}"
        entry["status"] = fmt
        entry["format"] = fmt
        entry["notes"] = ((old.get("notes") or "") + " " + note).strip()
        # keep prior pdf path in notes for audit
        if old.get("local_path"):
            entry["notes"] = (entry["notes"] + f" prev_pdf={old['local_path']}").strip()
        return {
            "id": entry["id"],
            "year": entry.get("year"),
            "title": entry.get("title"),
            "doi": entry.get("doi"),
            "from": "pdf",
            "to": fmt,
            "overlap": round(sc, 3),
            "local_path": entry.get("local_path"),
            "resolved_url": entry.get("resolved_url"),
            "prev_pdf": old.get("local_path"),
            "method": kind or "url",
        }
    # restore
    entry.update(old)
    return None


def main() -> None:
    limit = None
    args = sys.argv[1:]
    if args and args[0].isdigit():
        limit = int(args[0])

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    papers = [e for e in manifest["entries"] if e.get("category") == "papers" and e.get("status") == "pdf"]
    if limit:
        papers = papers[:limit]
    print(f"PDF candidates to upgrade: {len(papers)}")

    inv_path = ROOT / "levin_archive" / "_pdf_upgrade_inventory.json"
    inv_path.write_text(
        json.dumps(
            [
                {
                    "id": e["id"],
                    "year": e.get("year"),
                    "title": e.get("title"),
                    "doi": e.get("doi") or "",
                    "authors": e.get("authors") or "",
                    "local_path": e.get("local_path"),
                    "resolved_url": e.get("resolved_url"),
                    "site_url": e.get("site_url"),
                }
                for e in papers
            ],
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    upgraded = []
    failed = []
    t0 = time.time()
    for i, e in enumerate(papers, 1):
        title = (e.get("title") or "")[:80]
        print(f"\n[{i}/{len(papers)}] {e.get('year')} {title}")
        try:
            hit = try_upgrade(e)
        except Exception as exc:
            print(f"  FATAL {exc}")
            hit = None
        if hit:
            print(f"  UPGRADED -> {hit['to']} overlap={hit['overlap']}")
            upgraded.append(hit)
        else:
            failed.append(
                {
                    "id": e["id"],
                    "year": e.get("year"),
                    "title": e.get("title"),
                    "doi": e.get("doi") or "",
                    "note": "no_better_legal_format_found",
                }
            )
        if i % 10 == 0:
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
            print(f"  checkpoint saved ({len(upgraded)} upgraded so far)")

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)

    all_papers = [e for e in manifest["entries"] if e.get("category") == "papers"]
    counts = Counter(e.get("status") for e in all_papers)
    out = {
        "summary": {
            "pdfs_considered": len(papers),
            "upgraded_count": len(upgraded),
            "unchanged_count": len(failed),
            "by_new_format": dict(Counter(u["to"] for u in upgraded)),
            "elapsed_sec": round(time.time() - t0, 1),
            "papers_status_counts_after": dict(counts),
            "note": "Prefer latex>xml>markdown over pdf. Original PDFs left on disk. No Sci-Hub.",
        },
        "upgraded": upgraded,
        "unchanged": failed,
    }
    out_path = ROOT / "levin_archive" / "pdf_format_upgrade_pass1.json"
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\nDONE", json.dumps(out["summary"], indent=2))
    print("wrote", out_path)


if __name__ == "__main__":
    main()
