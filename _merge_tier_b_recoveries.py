#!/usr/bin/env python3
"""Merge Tier B PMC markdown recoveries into manifest (prefer better formats)."""

from __future__ import annotations

import json
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

from build_levin_archive import MANIFEST_PATH, ROOT, write_report

PMC_MD = Path("levin_archive/_tier_b_pmc_md_ok.json")
RANK = {"latex": 0, "xml": 1, "markdown": 2, "pdf": 3}


def main() -> None:
    batch = json.loads(PMC_MD.read_text(encoding="utf-8"))
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    by_id = {e.get("id"): e for e in manifest["entries"] if e.get("id")}

    applied = kept = missing = 0
    for rec in batch:
        e = by_id.get(rec.get("id"))
        if e is None:
            missing += 1
            print("NOMATCH", rec.get("id"), (rec.get("title") or "")[:60])
            continue
        path = rec.get("local_path") or ""
        if path and not (ROOT / path).exists() and not Path(path).exists():
            missing += 1
            print("MISSING FILE", path)
            continue

        cur = e.get("status")
        new = rec.get("format") or "markdown"
        if cur in RANK and new in RANK and RANK[cur] < RANK[new] and e.get("local_path"):
            if (ROOT / (e.get("local_path") or "")).exists() or Path(e.get("local_path") or "").exists():
                kept += 1
                print("KEEP BETTER", cur, ">", new, (e.get("title") or "")[:50])
                continue

        e["status"] = new
        e["format"] = new
        e["local_path"] = path
        e["resolved_url"] = rec.get("resolved_url") or e.get("resolved_url") or ""
        note = (e.get("notes") or "")
        method = rec.get("method") or "pmc_browser_cdp_html_md"
        if method not in note:
            e["notes"] = (note + f" {method}").strip()
        if rec.get("pmcid") and f"pmcid:{rec['pmcid']}" not in (e.get("notes") or ""):
            e["notes"] = ((e.get("notes") or "") + f" pmcid:{rec['pmcid']}").strip()
        applied += 1
        print("APPLIED", new, e.get("year"), (e.get("title") or "")[:55])

    manifest["updated"] = datetime.now(timezone.utc).isoformat()
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    papers = [e for e in manifest["entries"] if e.get("category") == "papers"]
    obt = sum(1 for e in papers if e.get("status") in {"latex", "xml", "markdown", "pdf"})
    pw = sum(1 for e in papers if e.get("status") == "paywalled")
    print("applied", applied, "kept_better", kept, "missing", missing)
    print("status", dict(Counter(e.get("status") for e in papers)))
    print(f"obtained={obt} paywalled={pw}")


if __name__ == "__main__":
    main()
