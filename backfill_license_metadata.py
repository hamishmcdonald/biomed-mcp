#!/usr/bin/env python3
"""Backfill licence / redistribution front-matter on levin_archive/normalized/*.md.

Uses Unpaywall, OpenAlex, Crossref, and EuropePMC only (no shadow libraries).
Caches API results in levin_archive/license_cache.json and writes a coverage
summary to levin_archive/license_coverage.json.
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from license_metadata import (
    CACHE_PATH,
    enrich_markdown,
    has_license_fields,
    load_cache,
    norm_doi,
    save_cache,
    yaml_field,
)

ROOT = Path(__file__).resolve().parent
NORM = ROOT / "levin_archive" / "normalized"
OUT_COVERAGE = ROOT / "levin_archive" / "license_coverage.json"


def write_text_lf(path: Path, text: str) -> None:
    path.write_text(text.replace("\r\n", "\n").replace("\r", "\n"), encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=0, help="Max files to process (0 = all)")
    parser.add_argument("--force", action="store_true", help="Re-resolve even if redistribution set")
    parser.add_argument("--cache-only", action="store_true", help="Do not call network APIs")
    parser.add_argument("--dry-run", action="store_true", help="Resolve but do not write Markdown")
    args = parser.parse_args()

    cache = load_cache()
    files = sorted(p for p in NORM.glob("*.md") if p.name != "README.md")
    if args.limit:
        files = files[: args.limit]

    by_redist: Counter[str] = Counter()
    by_source: Counter[str] = Counter()
    by_oa: Counter[str] = Counter()
    with_doi = 0
    without_doi = 0
    updated = 0
    skipped = 0
    errors = 0
    samples: dict[str, list[dict]] = {
        "public_ok": [],
        "oa_nc": [],
        "private_only": [],
        "unknown": [],
    }

    for i, path in enumerate(files, 1):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except Exception as ex:
            errors += 1
            print(f"[{i}/{len(files)}] READ_FAIL {path.name}: {ex}", flush=True)
            continue

        doi = norm_doi(yaml_field(text, "doi"))
        if doi:
            with_doi += 1
        else:
            without_doi += 1

        if has_license_fields(text) and not args.force:
            redist = yaml_field(text, "redistribution") or "unknown"
            by_redist[redist] += 1
            by_source[yaml_field(text, "license_source") or "none"] += 1
            by_oa[yaml_field(text, "oa_status") or ""] += 1
            skipped += 1
            continue

        try:
            new_md, fields = enrich_markdown(
                text,
                doi=doi,
                cache=cache,
                use_network=not args.cache_only,
                persist_cache=False,
            )
        except Exception as ex:
            errors += 1
            print(f"[{i}/{len(files)}] ERR {path.name}: {ex}", flush=True)
            fields = {
                "license": "",
                "license_url": "",
                "license_source": "none",
                "redistribution": "unknown",
                "oa_status": "",
            }
            new_md = text

        redist = fields.get("redistribution") or "unknown"
        by_redist[redist] += 1
        by_source[fields.get("license_source") or "none"] += 1
        by_oa[fields.get("oa_status") or ""] += 1
        if len(samples.get(redist, [])) < 5:
            samples.setdefault(redist, []).append(
                {
                    "file": path.name,
                    "doi": doi,
                    "license": fields.get("license") or "",
                    "license_source": fields.get("license_source") or "",
                    "oa_status": fields.get("oa_status") or "",
                }
            )

        if not args.dry_run and new_md != text:
            write_text_lf(path, new_md if new_md.endswith("\n") else new_md + "\n")
            updated += 1

        if i % 25 == 0 or i == len(files):
            save_cache(cache)
            print(
                f"[{i}/{len(files)}] updated={updated} skipped={skipped} "
                f"redist={dict(by_redist)}",
                flush=True,
            )

    save_cache(cache)
    report = {
        "files": len(files),
        "with_doi": with_doi,
        "without_doi": without_doi,
        "updated": updated,
        "skipped_existing": skipped,
        "errors": errors,
        "by_redistribution": dict(by_redist),
        "by_license_source": dict(by_source),
        "by_oa_status": dict(by_oa),
        "cache_path": str(CACHE_PATH.relative_to(ROOT)),
        "cache_entries": len(cache),
        "samples": samples,
        "schema": {
            "license": "Short licence id (cc-by-4.0, …) or empty",
            "license_url": "Canonical licence URL when known",
            "license_source": "unpaywall|openalex|crossref|europepmc|none",
            "redistribution": "public_ok|oa_nc|private_only|unknown",
            "oa_status": "gold|green|hybrid|bronze|closed|''",
        },
    }
    OUT_COVERAGE.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: report[k] for k in ("files", "with_doi", "updated", "by_redistribution", "by_license_source")}, indent=2))
    print(f"wrote {OUT_COVERAGE}")


if __name__ == "__main__":
    main()
