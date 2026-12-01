#!/usr/bin/env python3
"""Recover legal OA full text for paywalled entries via NCBI PMC.

Uses Unpaywall to find is_oa + PMC IDs, then:
  - NCBI oa.fcgi for OA PDF (https rewrite of ftp links)
  - NCBI efetch (db=pmc) for JATS XML

Skips Preprints.org CDN. No Sci-Hub.
"""

from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from build_levin_archive import (  # noqa: E402
    ARCHIVE,
    MANIFEST_PATH,
    ROOT as BROOT,
    SESSION,
    UNPAYWALL_EMAIL,
    _succeed,
    base_name,
    get,
    is_pdf_bytes,
    log,
    save_bytes,
    sleep_polite,
    target_dir,
    write_report,
)

OUT = ARCHIVE / "ncbi_pmc_oa_recovery.json"


def unpaywall(doi: str) -> dict | None:
    url = f"https://api.unpaywall.org/v2/{doi}?email={UNPAYWALL_EMAIL}"
    try:
        r = SESSION.get(url, timeout=40)
    except Exception:
        return None
    if r.status_code != 200:
        return None
    try:
        return r.json()
    except Exception:
        return None


def pmc_ids_from_unpaywall(data: dict) -> list[str]:
    ids: list[str] = []
    for loc in [data.get("best_oa_location") or {}] + (data.get("oa_locations") or []):
        for key in ("url_for_pdf", "url"):
            u = loc.get(key) or ""
            m = re.search(r"PMC(\d+)", u, re.I)
            if m:
                pid = "PMC" + m.group(1)
                if pid not in ids:
                    ids.append(pid)
    return ids


def oa_fcgi_pdf_urls(pmcid: str) -> list[str]:
    urls: list[str] = []
    api = f"https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id={pmcid}"
    r = get(api, timeout=45)
    if not r or r.status_code != 200:
        return urls
    text = r.text
    for m in re.finditer(r'href="(ftp://[^"]+\.pdf)"', text):
        ftp = m.group(1)
        urls.append("https://" + ftp[len("ftp://") :])
    for m in re.finditer(r'href="(https://[^"]+\.pdf)"', text):
        u = m.group(1)
        if u not in urls:
            urls.append(u)
    # common direct patterns as fallback
    for u in (
        f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/pdf/main.pdf",
        f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/pdf/",
    ):
        if u not in urls:
            urls.append(u)
    return urls


def try_save_pdf(entry: dict, url: str) -> bool:
    try:
        r = SESSION.get(url, timeout=90, allow_redirects=True)
    except Exception as ex:
        log(f"  pdf err {url[:80]}: {ex}")
        return False
    if r.status_code != 200 or not is_pdf_bytes(r.content) or len(r.content) < 5000:
        return False
    path = target_dir(entry) / f"{base_name(entry)}.pdf"
    save_bytes(path, r.content)
    entry["local_path"] = str(path.relative_to(BROOT)).replace("\\", "/")
    return True


def try_efetch_xml(entry: dict, pmcid: str) -> bool:
    # efetch wants numeric id without PMC prefix
    num = pmcid.replace("PMC", "").replace("pmc", "")
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={num}&retmode=xml"
    r = get(url, timeout=120)
    if not r or r.status_code != 200:
        return False
    data = r.content
    # Accept either full JATS article or PMC article set wrapper with body
    low = data.lower()
    if b"<body" not in low or len(data) < 8000:
        return False
    path = target_dir(entry) / f"{base_name(entry)}.xml"
    save_bytes(path, data)
    entry["local_path"] = str(path.relative_to(BROOT)).replace("\\", "/")
    return True


def main() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    targets = []
    for e in manifest["entries"]:
        if e.get("status") != "paywalled":
            continue
        depth = e.get("citation_depth")
        if isinstance(depth, int) and depth > 0:
            continue
        doi = (e.get("doi") or "").strip()
        if not doi:
            continue
        if re.search(r"10\.20944/preprints", doi, re.I):
            continue
        targets.append(e)

    log(f"NCBI PMC OA targets (primary paywalled with DOI): {len(targets)}")
    results = []
    recovered = 0
    oa_seen = 0
    pmc_seen = 0

    for i, e in enumerate(targets, 1):
        doi = e["doi"]
        title = (e.get("title") or "")[:70]
        log(f"\n[{i}/{len(targets)}] {e.get('year')} {title}")
        log(f"  doi={doi}")
        data = unpaywall(doi)
        sleep_polite(0.25)
        row = {
            "i": i,
            "year": e.get("year"),
            "title": e.get("title"),
            "doi": doi,
            "is_oa": bool(data and data.get("is_oa")),
            "pmcids": [],
            "recovered": False,
            "format": "",
            "url": "",
            "path": "",
        }
        if not data or not data.get("is_oa"):
            log("  not OA on Unpaywall")
            results.append(row)
            continue
        oa_seen += 1
        pmcids = pmc_ids_from_unpaywall(data)
        row["pmcids"] = pmcids
        if not pmcids:
            log("  OA but no PMC id in Unpaywall locations")
            results.append(row)
            continue
        pmc_seen += 1
        log(f"  OA PMC ids: {pmcids}")

        got = False
        for pmcid in pmcids:
            # Prefer PDF via oa.fcgi
            for url in oa_fcgi_pdf_urls(pmcid):
                sleep_polite(0.35)
                if try_save_pdf(e, url):
                    _succeed(e, "pdf", url, f"recovered/ncbi_oa_fcgi:{pmcid}")
                    recovered += 1
                    got = True
                    row.update(
                        {
                            "recovered": True,
                            "format": "pdf",
                            "url": url,
                            "path": e.get("local_path"),
                        }
                    )
                    log(f"  OK pdf {url[:90]}")
                    break
            if got:
                break
            # Fallback: efetch XML
            sleep_polite(0.5)
            if try_efetch_xml(e, pmcid):
                url = f"efetch:pmc:{pmcid}"
                _succeed(e, "xml", url, f"recovered/ncbi_efetch:{pmcid}")
                recovered += 1
                got = True
                row.update(
                    {
                        "recovered": True,
                        "format": "xml",
                        "url": url,
                        "path": e.get("local_path"),
                    }
                )
                log(f"  OK xml {pmcid}")
                break
            else:
                log(f"  miss {pmcid}")

        if not got:
            log("  STILL paywalled")
        results.append(row)

        if i % 5 == 0 or got:
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
            write_report(manifest)
            OUT.write_text(
                json.dumps(
                    {
                        "attempted": len(targets),
                        "oa_seen": oa_seen,
                        "pmc_seen": pmc_seen,
                        "recovered": recovered,
                        "results": results,
                    },
                    indent=2,
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    summary = {
        "attempted": len(targets),
        "oa_seen": oa_seen,
        "pmc_seen": pmc_seen,
        "recovered": recovered,
        "still_paywalled": sum(1 for r in results if not r.get("recovered")),
        "results": results,
    }
    OUT.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    log(f"\nDONE attempted={len(targets)} oa={oa_seen} pmc={pmc_seen} recovered={recovered}")
    log(f"wrote {OUT}")


if __name__ == "__main__":
    main()
