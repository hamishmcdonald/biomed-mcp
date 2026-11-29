#!/usr/bin/env python3
"""Fetch EuropePMC fullTextXML for OA matches among paywalled papers."""

from __future__ import annotations

import json
import time
from pathlib import Path

from build_levin_archive import (
    MANIFEST_PATH,
    ROOT,
    base_name,
    get,
    save_bytes,
    target_dir,
    write_report,
)

MATCHES = Path("levin_archive/_tier_b_epmc_matches.json")


def main() -> None:
    matches = json.loads(MATCHES.read_text(encoding="utf-8"))
    oa = [x for x in matches if x.get("isOpenAccess") == "Y" and x.get("pmcid")]
    print(f"OA matches with PMCID: {len(oa)}")

    m = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    by_id = {e.get("id"): e for e in m["entries"]}

    recovered = 0
    for item in oa:
        e = by_id.get(item.get("id"))
        if not e:
            print("NOID", item.get("id"))
            continue
        if e.get("status") in {"latex", "xml", "markdown", "pdf"} and e.get("local_path") and Path(e["local_path"]).exists():
            print("SKIP", e.get("status"), (e.get("title") or "")[:50])
            continue
        pmc = item["pmcid"]
        if not pmc.startswith("PMC"):
            pmc = "PMC" + pmc
        url = f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML"
        r = get(url, timeout=90)
        if not r or r.status_code != 200:
            # fallback efetch
            url2 = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id={pmc}"
            r = get(url2, timeout=90)
            url = url2
        if not r or r.status_code != 200:
            print("FAIL", pmc, (e.get("title") or "")[:50])
            time.sleep(0.4)
            continue
        data = r.content
        if b"<body" not in data.lower() or len(data) < 15000:
            print("WEAK", pmc, len(data))
            time.sleep(0.3)
            continue
        path = target_dir(e) / f"{base_name(e)}.xml"
        save_bytes(path, data)
        e["status"] = "xml"
        e["format"] = "xml"
        e["local_path"] = str(path.relative_to(ROOT))
        e["resolved_url"] = url
        if item.get("doi") and not e.get("doi"):
            e["doi"] = item["doi"]
        e["notes"] = ((e.get("notes") or "") + f" epmc_oa_xml:{pmc}").strip()
        recovered += 1
        print("OK", pmc, len(data), path.name[:60])
        if recovered % 5 == 0:
            MANIFEST_PATH.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")
        time.sleep(0.35)

    MANIFEST_PATH.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(m)
    papers = [e for e in m["entries"] if e.get("category") == "papers"]
    obt = sum(1 for e in papers if e.get("status") in {"latex", "xml", "markdown", "pdf"})
    pw = sum(1 for e in papers if e.get("status") == "paywalled")
    print(f"recovered={recovered} obtained={obt} paywalled={pw}")


if __name__ == "__main__":
    main()
