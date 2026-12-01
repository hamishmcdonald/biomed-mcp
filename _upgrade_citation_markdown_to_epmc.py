#!/usr/bin/env python3
"""Upgrade citation_oa markdown recoveries to EuropePMC fullTextXML when available.

Prefers XML over short/landing-page markdown. Leaves PDF/XML entries alone.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from build_levin_archive import (  # noqa: E402
    MANIFEST_PATH,
    ROOT as BROOT,
    _succeed,
    base_name,
    get,
    log,
    save_bytes,
    sleep_polite,
    target_dir,
    write_report,
)

OUT = Path("levin_archive/citation_md_to_epmc_upgrade.json")


def epmc_xml_candidates(doi: str) -> list[str]:
    """Return EPMC fullTextXML and NCBI efetch URLs for OA PMCIDs."""
    out: list[str] = []
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:{doi}&format=json&resultType=core"
    r = get(url, timeout=50)
    if not r or r.status_code != 200:
        return out
    try:
        hits = (((r.json() or {}).get("resultList") or {}).get("result")) or []
    except Exception:
        return out
    for h in hits[:3]:
        pmcid = h.get("pmcid") or ""
        if not pmcid:
            continue
        if not pmcid.startswith("PMC"):
            pmcid = "PMC" + pmcid
        if h.get("isOpenAccess") == "Y" or h.get("hasPDF") == "Y":
            out.append(f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML")
            num = pmcid.replace("PMC", "")
            out.append(
                f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml"
            )
    return out


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--max-md-bytes", type=int, default=80_000, help="Only upgrade markdown smaller than this")
    args = ap.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    targets = []
    for e in manifest["entries"]:
        notes = e.get("notes") or ""
        if "citation_oa" not in notes and not (
            isinstance(e.get("citation_depth"), int) and e.get("citation_depth", 0) > 0
        ):
            continue
        if e.get("status") != "markdown":
            continue
        doi = (e.get("doi") or "").strip()
        if not doi:
            continue
        lp = Path(str(e.get("local_path") or "").replace("\\", "/"))
        if not lp.exists():
            continue
        if lp.stat().st_size >= args.max_md_bytes:
            continue
        targets.append(e)

    log(f"Markdown→EPMC XML upgrade targets: {len(targets)}")
    upgraded = 0
    results = []
    for i, e in enumerate(targets, 1):
        doi = e["doi"]
        lp = Path(str(e["local_path"]).replace("\\", "/"))
        old_size = lp.stat().st_size
        log(f"[{i}/{len(targets)}] {old_size}B {(e.get('title') or '')[:60]}")
        cands = epmc_xml_candidates(doi)
        sleep_polite(0.4)
        row = {"doi": doi, "old_size": old_size, "upgraded": False, "url": ""}
        if not cands:
            log("  no EPMC XML")
            results.append(row)
            continue
        data = None
        xml_url = ""
        for xml_url in cands:
            r = get(xml_url, timeout=90)
            if not r or r.status_code != 200:
                log(f"  fetch fail {xml_url[:70]}")
                continue
            data = r.content
            if b"<body" not in data.lower() or len(data) < 12_000:
                log(f"  weak xml {len(data)} {xml_url[:70]}")
                data = None
                continue
            break
        if data is None:
            results.append(row)
            continue
        path = target_dir(e) / f"{base_name(e)}.xml"
        save_bytes(path, data)
        e["local_path"] = str(path.relative_to(BROOT)).replace("\\", "/")
        _succeed(e, "xml", xml_url, "upgraded/citation_md_to_epmc_xml")
        upgraded += 1
        row.update({"upgraded": True, "new_size": len(data), "path": e["local_path"], "url": xml_url})
        log(f"  OK xml {len(data)}")
        results.append(row)
        if upgraded % 3 == 0:
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    OUT.write_text(
        json.dumps({"attempted": len(targets), "upgraded": upgraded, "results": results}, indent=2),
        encoding="utf-8",
    )
    log(f"DONE upgraded={upgraded}/{len(targets)}")


if __name__ == "__main__":
    main()
