#!/usr/bin/env python3
"""
Find manifest entries whose arXiv download is a different work from the entry
(caused by title searches on link text like "pursuing" or "Lab Members"), and:

  - resolve real metadata from PubMed when the site link is a PubMed record
  - reset the entry so build_levin_archive.py --ids ... can fetch the right source
  - mark the wrongly normalised Markdown `quality: "fail"` (reason wrong_document)
    so it is excluded from the search index

Usage:
  python repair_arxiv_mismatches.py            # dry run
  python repair_arxiv_mismatches.py --apply    # write changes, print ids to re-fetch
  python repair_arxiv_mismatches.py --apply --ids hash:...   # repair specific entries
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path

import build_levin_archive as bla

NORMALIZED = bla.ARCHIVE / "normalized"
FM_SOURCE_RE = re.compile(r'^source_path:\s*"?([^"\n]*)"?\s*$', re.M)


def normalized_for(local_path: str) -> list[Path]:
    want = local_path.replace("\\", "/").lower().rstrip("/")
    out = []
    for p in NORMALIZED.glob("*.md"):
        head = p.read_text(encoding="utf-8", errors="replace")[:2000]
        m = FM_SOURCE_RE.search(head)
        if m and m.group(1).replace("\\", "/").lower().rstrip("/") == want:
            out.append(p)
    return out


def mark_failed(md: Path, reason: str) -> None:
    text = md.read_text(encoding="utf-8")
    text = re.sub(r'^quality:\s*"?[^"\n]*"?\s*$', 'quality: "fail"', text, count=1, flags=re.M)
    text = re.sub(r'^quality_reasons:\s*"?[^"\n]*"?\s*$', f'quality_reasons: "{reason}"', text, count=1, flags=re.M)
    with md.open("w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--ids", default="", help="comma-separated manifest ids known to be mismatched (skips the arXiv title check)")
    args = ap.parse_args()
    known_bad = {s.strip() for s in args.ids.split(",") if s.strip()}

    manifest = bla.load_manifest()
    suspects = [
        e
        for e in manifest["entries"]
        if re.search(r"arxiv_id=|stage=oa/arxiv_source", e.get("notes") or "")
        and e.get("local_path")
        and (e.get("citation_depth") or 0) == 0
    ]
    bla.log(f"checking {len(suspects)} arXiv-sourced entries")
    fixed: list[str] = []
    for e in suspects:
        m_aid = re.search(r"arxiv_id=(\S+)", e["notes"])
        aid = m_aid.group(1) if m_aid else "unknown id"
        title = e.get("title") or ""
        if known_bad and e["id"] not in known_bad:
            continue
        got = "" if e["id"] in known_bad or not m_aid else bla.arxiv_title(aid)
        if e["id"] not in known_bad and bla.searchable_title(title) and (not got or bla.titles_match(title, got)):
            continue
        got = got or "unverified title search on link text"
        bla.log(f"MISMATCH {e['id']}: entry={e.get('title')!r} arXiv {aid}={got[:70]!r}")
        mds = normalized_for(e["local_path"])
        if not args.apply:
            continue
        bla.enrich_from_pubmed(e)
        reason = f"wrong_document: arXiv {aid} ({got[:80]}) is not this entry"
        for md in mds:
            mark_failed(md, reason)
            bla.log(f"  marked {md.name} quality=fail")
        e["mismatched_download"] = {"arxiv_id": aid, "arxiv_title": got, "local_path": e["local_path"]}
        e["status"] = "pending"
        e["local_path"] = ""
        e["format"] = ""
        e["resolved_url"] = ""
        e["notes"] = f"repaired: previous download was {reason}"
        fixed.append(e["id"])
    if args.apply and fixed:
        bla.save_manifest(manifest)
        bla.log(f"repaired {len(fixed)} entries; re-fetch with:")
        print("python build_levin_archive.py --skip-refresh --ids " + ",".join(fixed))
    elif not args.apply:
        bla.log("dry run; pass --apply to write changes")


if __name__ == "__main__":
    main()
