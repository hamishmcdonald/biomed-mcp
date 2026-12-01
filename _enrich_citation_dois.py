#!/usr/bin/env python3
"""Resolve OpenAlex placeholder citation entries → real title/DOI/year.

Most depth-1/2 pending rows are ``OpenAlex Work W…`` placeholders with
``id=openalex:W…``. Look up each work on OpenAlex, fill title/DOI/year/authors,
then they become fetchable by ``_fetch_citation_oa.py``.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from build_levin_archive import MANIFEST_PATH, SESSION, log, sleep_polite, write_report  # noqa: E402
from recover_paywalled import clean_title, crossref_doi  # noqa: E402

OUT = Path("levin_archive/citation_doi_enrichment.json")


def openalex_work_id(entry: dict) -> str | None:
    oid = entry.get("openalex_id") or ""
    if oid:
        return str(oid).replace("https://openalex.org/", "")
    eid = entry.get("id") or ""
    m = re.search(r"(W\d+)", eid)
    if m:
        return m.group(1)
    title = entry.get("title") or ""
    m = re.search(r"(W\d+)", title)
    if m:
        return m.group(1)
    return None


def fetch_work(wid: str) -> dict | None:
    url = f"https://api.openalex.org/works/{wid}"
    try:
        r = SESSION.get(url, timeout=40)
        if r.status_code != 200:
            return None
        return r.json()
    except Exception:
        return None


def apply_work(entry: dict, work: dict) -> str | None:
    title = work.get("title") or work.get("display_name") or ""
    if title:
        entry["title"] = title
    year = work.get("publication_year")
    if year:
        entry["year"] = str(year)
    authorships = work.get("authorships") or []
    authors = []
    for a in authorships[:12]:
        name = ((a.get("author") or {}).get("display_name")) or ""
        if name:
            authors.append(name)
    if authors:
        entry["authors"] = ", ".join(authors)
    ids = work.get("ids") or {}
    doi = (ids.get("doi") or "").replace("https://doi.org/", "").replace("http://doi.org/", "")
    if doi:
        entry["doi"] = doi
    entry["openalex_id"] = ids.get("openalex") or f"https://openalex.org/{openalex_work_id(entry) or ''}"
    oa = work.get("open_access") or {}
    if oa.get("is_oa"):
        entry["notes"] = ((entry.get("notes") or "") + " openalex_is_oa").strip()
    return doi or None


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=300)
    ap.add_argument("--max-depth", type=int, default=3)
    ap.add_argument("--oa-only", action="store_true", help="Only keep/count works OpenAlex marks is_oa")
    args = ap.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    targets = []
    for e in manifest["entries"]:
        if e.get("status") != "pending":
            continue
        depth = e.get("citation_depth")
        if not isinstance(depth, int) or depth < 1 or depth > args.max_depth:
            continue
        # Prefer unresolved placeholders / missing DOI
        wid = openalex_work_id(e)
        has_doi = bool((e.get("doi") or "").strip())
        placeholder = (e.get("title") or "").startswith("OpenAlex Work")
        if has_doi and not placeholder:
            continue
        if not wid and not (e.get("title") or "").strip():
            continue
        targets.append(e)

    targets.sort(
        key=lambda e: (
            0 if (e.get("title") or "").startswith("OpenAlex Work") else 1,
            e.get("citation_depth") or 9,
            0 if openalex_work_id(e) else 1,
        )
    )
    targets = targets[: args.limit]
    log(f"Citation OpenAlex resolve targets: {len(targets)}")

    found = 0
    oa_found = 0
    results = []
    for i, e in enumerate(targets, 1):
        wid = openalex_work_id(e)
        doi = None
        title_before = (e.get("title") or "")[:60]
        if wid:
            work = fetch_work(wid)
            sleep_polite(0.12)
            if work:
                doi = apply_work(e, work)
                if (work.get("open_access") or {}).get("is_oa"):
                    oa_found += 1
        if not doi:
            # title-based fallback only when we have a real title
            title = clean_title(e.get("title") or "")
            if title and not title.startswith("OpenAlex Work") and len(title) >= 16:
                doi = crossref_doi(title, str(e.get("year") or ""))
                sleep_polite(0.25)
                if doi:
                    e["doi"] = doi
        row = {
            "i": i,
            "wid": wid,
            "title_before": title_before,
            "title": (e.get("title") or "")[:100],
            "year": e.get("year"),
            "doi": doi,
            "depth": e.get("citation_depth"),
        }
        if doi:
            found += 1
            log(f"[{i}/{len(targets)}] DOI {doi} :: {(e.get('title') or '')[:55]}")
        else:
            log(f"[{i}/{len(targets)}] no doi :: {title_before}")
        results.append(row)
        if i % 25 == 0:
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
            OUT.write_text(
                json.dumps(
                    {"doi_found": found, "oa_marked": oa_found, "attempted": i, "results": results},
                    indent=2,
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    OUT.write_text(
        json.dumps(
            {"doi_found": found, "oa_marked": oa_found, "attempted": len(targets), "results": results},
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    log(f"DONE doi_found={found} oa_marked={oa_found} attempted={len(targets)}")


if __name__ == "__main__":
    main()
