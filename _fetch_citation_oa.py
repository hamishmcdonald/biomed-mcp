#!/usr/bin/env python3
"""Fetch legal OA for citation-graph pending entries (depth 1–3) with DOIs.

Sources: Unpaywall, OpenAlex, EuropePMC XML/PDF. Skips Preprints.org CDN and
known 403 publisher hosts. No Sci-Hub.

Candidate preference: epmc_xml → oa_pdf/epmc_pdf → pmc_html → oa_landing.
Skips DOIs already present in citation_oa_fetch.json / citation_oa_fetch_history.jsonl
unless --retry-misses.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from build_levin_archive import (  # noqa: E402
    ARCHIVE,
    MANIFEST_PATH,
    ROOT as BROOT,
    _succeed,
    base_name,
    get,
    log,
    openalex_oa,
    save_bytes,
    sleep_polite,
    target_dir,
    try_markdown_from_html,
    try_pdf,
    unpaywall_oa,
    write_report,
)

OUT = ARCHIVE / "citation_oa_fetch.json"
HISTORY = ARCHIVE / "citation_oa_fetch_history.jsonl"

BLOCKED = (
    "sciencedirect.com",
    "wiley.com",
    "liebertpub.com",
    "cell.com",
    "science.org",
    "springer.com",
    "nature.com",
    "preprints.org",
)

KIND_RANK = {
    "epmc_xml": 0,
    "oa_pdf": 1,
    "epmc_pdf": 1,
    "pmc_html": 2,
    "oa_landing": 3,
}


def blocked(url: str) -> bool:
    u = (url or "").lower()
    return any(b in u for b in BLOCKED)


def load_tried_dois() -> set[str]:
    tried: set[str] = set()
    if OUT.exists():
        try:
            data = json.loads(OUT.read_text(encoding="utf-8"))
            for r in data.get("results") or []:
                d = (r.get("doi") or "").strip().lower()
                if d:
                    tried.add(d)
        except Exception:
            pass
    if HISTORY.exists():
        for line in HISTORY.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
            except Exception:
                continue
            d = (r.get("doi") or "").strip().lower()
            if d:
                tried.add(d)
    return tried


def append_history(rows: list[dict]) -> None:
    with HISTORY.open("a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def epmc_cands(doi: str) -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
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
        if pmcid and not pmcid.startswith("PMC"):
            pmcid = "PMC" + pmcid
        # Prefer any PMCID for XML attempt when OA; also try OA flag
        if pmcid and (h.get("isOpenAccess") == "Y" or h.get("hasPDF") == "Y"):
            out.append(
                (
                    "epmc_xml",
                    f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML",
                )
            )
            out.append(("epmc_pdf", f"https://europepmc.org/articles/{pmcid}?pdf=render"))
            out.append(("pmc_html", f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"))
        elif pmcid and h.get("isOpenAccess") == "Y":
            out.append(
                (
                    "epmc_xml",
                    f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML",
                )
            )
        if h.get("fullTextPdfUrl"):
            out.append(("epmc_pdf", h["fullTextPdfUrl"]))
    return out


def try_epmc_xml(entry: dict, url: str) -> bool:
    r = get(url, timeout=90)
    if not r or r.status_code != 200:
        return False
    data = r.content
    if b"<body" not in data.lower() or len(data) < 12_000:
        return False
    path = target_dir(entry) / f"{base_name(entry)}.xml"
    save_bytes(path, data)
    entry["local_path"] = str(path.relative_to(BROOT)).replace("\\", "/")
    return True


def collect_candidates(doi: str) -> list[tuple[str, str]]:
    cands: list[tuple[str, str]] = []
    # EPMC first (XML preference)
    cands.extend(epmc_cands(doi))
    for loc in unpaywall_oa(doi) + openalex_oa(doi):
        url = (loc.get("url") or "").strip()
        if not url or blocked(url):
            continue
        kind = "oa_pdf" if ("pdf" in url.lower() or loc.get("kind") == "oa_pdf") else "oa_landing"
        cands.append((kind, url))
    seen = set()
    uniq: list[tuple[str, str]] = []
    for kind, url in sorted(cands, key=lambda x: KIND_RANK.get(x[0], 9)):
        if url in seen or blocked(url):
            continue
        seen.add(url)
        uniq.append((kind, url))
    return uniq


def attempt_entry(e: dict) -> tuple[bool, str, str]:
    doi = e.get("doi") or ""
    uniq = collect_candidates(doi)
    log(f"  candidates: {len(uniq)} (order={[k for k,_ in uniq[:6]]})")
    for kind, url in uniq:
        sleep_polite(0.35)
        try:
            if kind == "epmc_xml":
                ok = try_epmc_xml(e, url)
                fmt = "xml" if ok else None
            elif kind in {"pmc_html", "oa_landing"}:
                # Prefer PDF if landing yields one; else markdown (may be stub)
                fmt = try_pdf(e, url) or try_markdown_from_html(e, url)
                ok = bool(fmt)
                # Reject tiny markdown landings when other candidates remain — caller loops
                if ok and fmt == "markdown":
                    lp = Path(str(e.get("local_path") or "").replace("\\", "/"))
                    if lp.exists() and lp.stat().st_size < 8_000 and kind == "oa_landing":
                        log(f"  skip short landing md {lp.stat().st_size}B; try next")
                        ok = False
                        fmt = None
            else:
                fmt = try_pdf(e, url)
                ok = bool(fmt)
        except Exception as ex:
            log(f"  err {kind}: {ex}")
            continue
        if ok and fmt:
            _succeed(e, fmt, url, f"recovered/citation_oa:{kind}")
            if e.get("local_path"):
                e["local_path"] = str(e["local_path"]).replace("\\", "/")
            return True, fmt, url
    return False, "", ""


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=200)
    ap.add_argument("--max-depth", type=int, default=3)
    ap.add_argument("--min-depth", type=int, default=1)
    ap.add_argument(
        "--retry-misses",
        action="store_true",
        help="Retry DOIs previously attempted but not recovered",
    )
    ap.add_argument(
        "--skip-history",
        action="store_true",
        help="Do not skip DOIs from prior fetch history",
    )
    args = ap.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    tried = set() if args.skip_history else load_tried_dois()
    if args.retry_misses and OUT.exists():
        data = json.loads(OUT.read_text(encoding="utf-8"))
        # allow retry of unrecovered only
        recovered_dois = {
            (r.get("doi") or "").strip().lower()
            for r in data.get("results") or []
            if r.get("recovered")
        }
        tried = recovered_dois  # skip only successes

    targets = []
    for e in manifest["entries"]:
        if e.get("status") != "pending":
            continue
        depth = e.get("citation_depth")
        if not isinstance(depth, int) or depth < args.min_depth or depth > args.max_depth:
            continue
        doi = (e.get("doi") or "").strip()
        if not doi:
            continue
        if re.search(r"10\.20944/preprints", doi, re.I):
            continue
        if doi.lower() in tried:
            continue
        targets.append(e)

    targets.sort(
        key=lambda e: (
            e.get("citation_depth") or 9,
            -(int(e.get("year") or 0) if str(e.get("year") or "").isdigit() else 0),
        )
    )
    targets = targets[: args.limit]
    log(
        f"Citation OA fetch targets: {len(targets)} "
        f"(depth {args.min_depth}-{args.max_depth}, skipped_tried={len(tried)})"
    )

    recovered = 0
    results = []
    for i, e in enumerate(targets, 1):
        doi = e["doi"]
        title = (e.get("title") or "")[:70]
        log(f"\n[{i}/{len(targets)}] d{e.get('citation_depth')} {e.get('year')} {title}")
        log(f"  doi={doi}")
        got, fmt_out, used = attempt_entry(e)
        if got:
            recovered += 1
            log(f"  RECOVERED {fmt_out} {used[:90]}")
        else:
            log("  miss")
        row = {
            "depth": e.get("citation_depth"),
            "year": e.get("year"),
            "title": e.get("title"),
            "doi": doi,
            "recovered": got,
            "format": fmt_out,
            "url": used,
            "path": e.get("local_path"),
            "status": e.get("status"),
        }
        results.append(row)
        if i % 5 == 0 or got:
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
            write_report(manifest)
            OUT.write_text(
                json.dumps(
                    {"attempted": i, "recovered": recovered, "results": results, "skipped_tried": len(tried)},
                    indent=2,
                    ensure_ascii=False,
                ),
                encoding="utf-8",
            )

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    append_history(results)
    summary = {
        "attempted": len(targets),
        "recovered": recovered,
        "skipped_tried": len(tried),
        "results": results,
    }
    OUT.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    log(f"\nDONE attempted={len(targets)} recovered={recovered} skipped_tried={len(tried)}")


if __name__ == "__main__":
    main()
