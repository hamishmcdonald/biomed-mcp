#!/usr/bin/env python3
"""Legal OA recovery for remaining paywalled primary entries that have DOIs.

Sources: Unpaywall, OpenAlex, EuropePMC fullTextXML / PDF. Skips Preprints.org CDN.
No Sci-Hub.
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
    UNPAYWALL_EMAIL,
    base_name,
    get,
    is_pdf_bytes,
    log,
    save_bytes,
    sleep_polite,
    target_dir,
    try_pdf,
    unpaywall_oa,
    openalex_oa,
    write_report,
    _succeed,
)

OUT = ARCHIVE / "doi_oa_sweep.json"


def epmc_candidates(doi: str) -> list[dict]:
    out: list[dict] = []
    if not doi:
        return out
    url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:{doi}&format=json&resultType=core"
    r = get(url, timeout=45)
    if not r or r.status_code != 200:
        return out
    try:
        hits = (((r.json() or {}).get("resultList") or {}).get("result")) or []
    except Exception:
        return out
    for h in hits[:3]:
        pmcid = h.get("pmcid") or ""
        if h.get("isOpenAccess") == "Y" and pmcid:
            if not pmcid.startswith("PMC"):
                pmcid = "PMC" + pmcid
            out.append(
                {
                    "kind": "epmc_xml",
                    "url": f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML",
                    "pmcid": pmcid,
                }
            )
            out.append(
                {
                    "kind": "epmc_pdf",
                    "url": f"https://europepmc.org/articles/{pmcid}?pdf=render",
                    "pmcid": pmcid,
                }
            )
        pdf = h.get("fullTextPdfUrl") or ""
        if pdf:
            out.append({"kind": "epmc_pdf", "url": pdf})
    return out


def try_epmc_xml(entry: dict, url: str) -> str | None:
    r = get(url, timeout=90)
    if not r or r.status_code != 200:
        return None
    data = r.content
    if b"<body" not in data.lower() or len(data) < 12_000:
        return None
    path = target_dir(entry) / f"{base_name(entry)}.xml"
    save_bytes(path, data)
    entry["local_path"] = str(path.relative_to(ROOT)).replace("\\", "/")
    entry["resolved_url"] = url
    return "xml"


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
        # Skip Preprints.org CDN (blocked here); OSF DOIs are handled elsewhere.
        if re.search(r"10\.20944/preprints", doi, re.I):
            continue
        targets.append(e)

    log(f"DOI OA sweep targets: {len(targets)} (Unpaywall email={UNPAYWALL_EMAIL})")
    recovered = 0
    failed = 0
    results = []

    for i, e in enumerate(targets, 1):
        doi = e.get("doi") or ""
        title = (e.get("title") or "")[:70]
        log(f"\n[{i}/{len(targets)}] {e.get('year')} {title}")
        log(f"  doi={doi}")
        cands: list[dict] = []
        for loc in unpaywall_oa(doi) + openalex_oa(doi):
            url = loc.get("url") or ""
            if not url:
                continue
            if "preprints.org" in url.lower():
                continue  # CDN blocked
            kind = "oa_pdf" if ("pdf" in url.lower() or loc.get("kind") == "oa_pdf") else "oa_landing"
            cands.append({"kind": kind, "url": url})
        cands.extend(epmc_candidates(doi))
        # dedupe URLs
        seen = set()
        uniq = []
        for c in cands:
            u = c.get("url") or ""
            if u in seen:
                continue
            seen.add(u)
            uniq.append(c)
        cands = uniq
        log(f"  candidates: {len(cands)}")

        got = False
        used = ""
        fmt_out = ""
        for cand in cands:
            sleep_polite(0.4)
            url = cand["url"]
            kind = cand.get("kind") or ""
            try:
                if kind == "epmc_xml":
                    fmt = try_epmc_xml(e, url)
                else:
                    fmt = try_pdf(e, url)
            except Exception as ex:
                log(f"  try error {kind}: {ex}")
                continue
            if fmt:
                _succeed(e, fmt, url, f"recovered/doi_oa_sweep:{kind}")
                # normalize local_path slashes
                if e.get("local_path"):
                    e["local_path"] = str(e["local_path"]).replace("\\", "/")
                recovered += 1
                got = True
                used = url
                fmt_out = fmt
                break
        if not got:
            failed += 1
            log("  STILL paywalled")
        results.append(
            {
                "year": e.get("year"),
                "title": e.get("title"),
                "doi": doi,
                "recovered": got,
                "format": fmt_out,
                "url": used,
                "path": e.get("local_path"),
                "status": e.get("status"),
            }
        )
        if i % 3 == 0 or got:
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    summary = {"attempted": len(targets), "recovered": recovered, "failed": failed, "results": results}
    OUT.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    log(f"\nDONE attempted={len(targets)} recovered={recovered} failed={failed}")
    log(f"wrote {OUT}")


if __name__ == "__main__":
    main()
