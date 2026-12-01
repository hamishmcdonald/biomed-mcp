#!/usr/bin/env python3
"""Assign Crossref DOIs to primary paywalled entries missing them, then try legal OA.

Skips Preprints.org CDN. No Sci-Hub.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
import sys

sys.path.insert(0, str(ROOT))

from recover_paywalled import clean_title, crossref_doi  # noqa: E402
from build_levin_archive import (  # noqa: E402
    ARCHIVE,
    MANIFEST_PATH,
    _succeed,
    log,
    openalex_oa,
    sleep_polite,
    try_pdf,
    unpaywall_oa,
    write_report,
)

OUT = ARCHIVE / "crossref_doi_enrichment.json"


def main() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    targets = []
    for e in manifest["entries"]:
        if e.get("status") != "paywalled":
            continue
        depth = e.get("citation_depth")
        if isinstance(depth, int) and depth > 0:
            continue
        if (e.get("doi") or "").strip():
            continue
        title = clean_title(e.get("title") or "")
        if len(title) < 20:
            continue
        targets.append(e)

    log(f"paywalled primary no-doi: {len(targets)}")
    found = 0
    recovered = 0
    results = []

    for i, e in enumerate(targets, 1):
        title = e.get("title") or ""
        year = str(e.get("year") or "")
        doi = crossref_doi(title, year)
        row = {"i": i, "title": title[:100], "year": year, "doi": doi, "recovered": False, "cands": 0}
        if not doi:
            log(f"[{i}/{len(targets)}] no doi :: {title[:70]}")
            results.append(row)
            sleep_polite(0.3)
            continue

        e["doi"] = doi
        found += 1
        log(f"[{i}/{len(targets)}] DOI {doi} :: {title[:70]}")

        cands: list[str] = []
        for loc in unpaywall_oa(doi) + openalex_oa(doi):
            url = (loc.get("url") or "").strip()
            if not url:
                continue
            if "preprints.org" in url.lower():
                continue
            if url not in cands:
                cands.append(url)
        row["cands"] = len(cands)

        for url in cands[:5]:
            sleep_polite(0.35)
            fmt = try_pdf(e, url)
            if fmt:
                _succeed(e, fmt, url, f"recovered/crossref_enrich:{fmt}")
                if e.get("local_path"):
                    e["local_path"] = str(e["local_path"]).replace("\\", "/")
                recovered += 1
                row["recovered"] = True
                row["url"] = url
                row["format"] = fmt
                log(f"  RECOVERED {fmt} {url[:90]}")
                break

        results.append(row)
        if i % 5 == 0 or row["recovered"]:
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
            write_report(manifest)
            OUT.write_text(
                json.dumps(
                    {"doi_found": found, "recovered": recovered, "results": results},
                    indent=2,
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )
        sleep_polite(0.25)

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    OUT.write_text(
        json.dumps(
            {"doi_found": found, "recovered": recovered, "attempted": len(targets), "results": results},
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    log(f"DONE doi_found={found} recovered={recovered} attempted={len(targets)}")


if __name__ == "__main__":
    main()
