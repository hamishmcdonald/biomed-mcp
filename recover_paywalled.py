#!/usr/bin/env python3
"""
Recover free full-text for paywalled Levin archive entries.

Stronger than the first scraper pass:
  - Crossref title -> DOI
  - OpenAlex title/DOI OA locations
  - Semantic Scholar openAccessPdf
  - Unpaywall / EuropePMC / arXiv / bioRxiv (via build_levin_archive helpers)
  - Direct PDF attempt + download into papers/
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote

import requests

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from build_levin_archive import (  # noqa: E402
    ARCHIVE,
    MANIFEST_PATH,
    SESSION,
    attempt_candidate,
    collect_candidate_urls,
    log,
    sleep_polite,
    try_pdf,
    write_report,
    _succeed,
)

OUT_LOG = ARCHIVE / "paywall_recovery.jsonl"
OUT_SUMMARY = ARCHIVE / "paywall_recovery_summary.json"

STOP = {
    "the", "a", "an", "and", "or", "of", "in", "on", "for", "to", "with", "by",
    "from", "as", "at", "is", "are", "via", "into", "its", "their", "between",
}


def clean_title(title: str) -> str:
    t = title or ""
    t = re.sub(r"\s+", " ", t).strip(" ,.")
    # strip trailing journal crumbs often glued in Levin checklist titles
    t = re.sub(r"\s*,\s*(in |Proceedings|Journal|Nature|Science|Cell|iScience|BioEssays).*$", "", t, flags=re.I)
    return t.strip(" ,.")


def title_tokens(title: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", (title or "").lower())
    return {w for w in words if len(w) > 2 and w not in STOP}


def titles_similar(a: str, b: str, min_ratio: float = 0.55) -> bool:
    ta, tb = title_tokens(a), title_tokens(b)
    if not ta or not tb:
        return False
    overlap = len(ta & tb)
    return overlap >= max(3, int(min_ratio * min(len(ta), len(tb))))


def crossref_doi(title: str, year: str = "") -> Optional[str]:
    q = clean_title(title)
    if len(q) < 12:
        return None
    url = f"https://api.crossref.org/works?query.bibliographic={quote(q)}&rows=5"
    try:
        r = SESSION.get(url, timeout=45)
        if r.status_code != 200:
            return None
        items = r.json().get("message", {}).get("items", [])
    except Exception:
        return None
    for it in items:
        cand_title = " ".join(it.get("title") or [])
        if not titles_similar(q, cand_title):
            continue
        if year:
            y = str((it.get("published-print") or it.get("published-online") or {}).get("date-parts", [[None]])[0][0] or "")
            if y and abs(int(y) - int(year)) > 2:
                continue
        doi = it.get("DOI")
        if doi:
            return doi
    return None


def openalex_search(title: str, year: str = "") -> list[dict[str, str]]:
    q = clean_title(title)
    if len(q) < 12:
        return []
    url = f"https://api.openalex.org/works?search={quote(q)}&per_page=5"
    out: list[dict[str, str]] = []
    try:
        r = SESSION.get(url, timeout=45)
        if r.status_code != 200:
            return []
        results = r.json().get("results", [])
    except Exception:
        return []
    for w in results:
        wt = w.get("display_name") or w.get("title") or ""
        if not titles_similar(q, wt):
            continue
        if year:
            wy = str(w.get("publication_year") or "")
            if wy and abs(int(wy) - int(year)) > 2:
                continue
        doi = (w.get("doi") or "").replace("https://doi.org/", "")
        oa = w.get("open_access") or {}
        pdf = ""
        landing = oa.get("oa_url") or ""
        for loc in w.get("locations") or []:
            pdf = pdf or (loc.get("pdf_url") or "")
            landing = landing or (loc.get("landing_page_url") or "")
        if pdf:
            out.append({"kind": "oa_pdf", "url": pdf, "host": "openalex_search", "doi": doi})
        if landing:
            out.append({"kind": "oa_landing", "url": landing, "host": "openalex_search", "doi": doi})
        if doi:
            out.append({"kind": "doi_meta", "url": f"https://doi.org/{doi}", "host": "openalex_search", "doi": doi})
    return out


def osf_psyarxiv_search(title: str) -> list[dict[str, str]]:
    """Search OSF preprint servers (incl. PsyArXiv) by title."""
    q = clean_title(title)
    if len(q) < 12:
        return []
    url = f"https://api.osf.io/v2/preprints/?filter[title]={quote(q)}&page[size]=5"
    out: list[dict[str, str]] = []
    try:
        r = SESSION.get(url, timeout=45)
        if r.status_code != 200:
            return []
        data = r.json().get("data") or []
    except Exception:
        return []
    for item in data:
        attrs = item.get("attributes") or {}
        pt = attrs.get("title") or ""
        if not titles_similar(q, pt):
            continue
        pid = item.get("id") or ""
        if not pid:
            continue
        # primary file download often works via /download/
        out.append({"kind": "oa_pdf", "url": f"https://osf.io/{pid}/download", "host": "osf", "doi": ""})
        out.append({"kind": "oa_landing", "url": f"https://osf.io/preprints/{pid}", "host": "osf", "doi": ""})
    return out


def semanticscholar_search(title: str, year: str = "") -> list[dict[str, str]]:
    q = clean_title(title)
    if len(q) < 12:
        return []
    url = (
        "https://api.semanticscholar.org/graph/v1/paper/search"
        f"?query={quote(q)}&limit=5&fields=title,year,externalIds,isOpenAccess,openAccessPdf,url"
    )
    out: list[dict[str, str]] = []
    try:
        r = SESSION.get(url, timeout=45)
        if r.status_code == 429:
            time.sleep(5)
            r = SESSION.get(url, timeout=45)
        if r.status_code != 200:
            return []
        data = r.json().get("data") or []
    except Exception:
        return []
    for p in data:
        pt = p.get("title") or ""
        if not titles_similar(q, pt):
            continue
        if year and p.get("year"):
            if abs(int(p["year"]) - int(year)) > 2:
                continue
        ext = p.get("externalIds") or {}
        doi = ext.get("DOI") or ""
        oapdf = (p.get("openAccessPdf") or {}).get("url") or ""
        if oapdf:
            out.append({"kind": "oa_pdf", "url": oapdf, "host": "semanticscholar", "doi": doi})
        if p.get("url"):
            out.append({"kind": "oa_landing", "url": p["url"], "host": "semanticscholar", "doi": doi})
        arxiv = ext.get("ArXiv")
        if arxiv:
            out.append({"kind": "arxiv_pdf", "url": f"https://arxiv.org/pdf/{arxiv}.pdf", "host": "s2_arxiv", "doi": doi, "arxiv_id": arxiv})
            out.append({"kind": "arxiv_source", "url": f"https://arxiv.org/e-print/{arxiv}", "host": "s2_arxiv", "doi": doi, "arxiv_id": arxiv})
        if doi:
            out.append({"kind": "doi_meta", "url": f"https://doi.org/{doi}", "host": "semanticscholar", "doi": doi})
    return out


def core_disabled_note() -> None:
    pass


def dedupe_cands(cands: list[dict[str, str]]) -> list[dict[str, str]]:
    seen = set()
    out = []
    for c in cands:
        u = (c.get("url") or "").strip()
        if not u or u in seen:
            continue
        seen.add(u)
        out.append(c)
    return out


def publisher_guess_from_doi(doi: str) -> list[dict[str, str]]:
    """Extra OA-ish PDF URL patterns the first scraper often missed."""
    doi = (doi or "").strip()
    if not doi:
        return []
    out: list[dict[str, str]] = []
    low = doi.lower()
    if low.startswith("10.3390/"):
        # MDPI: almost always free PDF at /pdf
        slug = doi.split("/", 1)[1]  # e.g. philosophies11050161
        # journal code is letters before digits
        m = re.match(r"([a-z]+)", slug)
        if m:
            journal = m.group(1)
            out.append({"kind": "oa_pdf", "url": f"https://www.mdpi.com/{doi}/pdf", "host": "mdpi_guess", "doi": doi})
            out.append({"kind": "oa_pdf", "url": f"https://www.mdpi.com/pdf/{doi}", "host": "mdpi_guess", "doi": doi})
            # common numeric path pattern needs issn; keep generic /doi/pdf style
            out.append({"kind": "oa_landing", "url": f"https://doi.org/{doi}", "host": "mdpi_doi", "doi": doi})
    if low.startswith("10.3389/"):
        out.append({"kind": "oa_pdf", "url": f"https://www.frontiersin.org/articles/{doi}/pdf", "host": "frontiers_guess", "doi": doi})
        out.append({"kind": "oa_landing", "url": f"https://www.frontiersin.org/articles/{doi}/full", "host": "frontiers_guess", "doi": doi})
    if low.startswith("10.1371/"):
        out.append({"kind": "oa_pdf", "url": f"https://journals.plos.org/plosone/article/file?id={doi}&type=printable", "host": "plos_guess", "doi": doi})
    if "biorxiv" in low or low.startswith("10.1101/"):
        out.append({"kind": "oa_pdf", "url": f"https://www.biorxiv.org/content/{doi}v1.full.pdf", "host": "biorxiv_guess", "doi": doi})
        out.append({"kind": "oa_pdf", "url": f"https://www.biorxiv.org/content/{doi}.full.pdf", "host": "biorxiv_guess", "doi": doi})
    if low.startswith("10.1038/") or low.startswith("10.1007/"):
        out.append({"kind": "oa_landing", "url": f"https://doi.org/{doi}", "host": "springer_nature_doi", "doi": doi})
    return out


def enrich_doi(entry: dict[str, Any]) -> str:
    doi = (entry.get("doi") or "").strip()
    if doi:
        return doi
    found = crossref_doi(entry.get("title") or "", str(entry.get("year") or ""))
    if found:
        entry["doi"] = found
        entry["notes"] = ((entry.get("notes") or "") + f" doi_from_crossref={found}").strip()
        log(f"  DOI via Crossref: {found}")
        return found
    return ""


def recover_one(entry: dict[str, Any]) -> dict[str, Any]:
    title = entry.get("title") or ""
    year = str(entry.get("year") or "")
    log(f"\n[{year}] {title[:90]}")

    doi = enrich_doi(entry)
    cands: list[dict[str, str]] = []

    site = (entry.get("site_url") or "").split("?")[0].rstrip("/")
    if site:
        cands.append({"kind": "oa_landing", "url": site, "host": "site"})
        if "mdpi.com" in site.lower():
            cands.insert(0, {"kind": "oa_pdf", "url": site + "/pdf", "host": "mdpi_site_pdf"})
        if "frontiersin.org" in site.lower():
            cands.insert(0, {"kind": "oa_pdf", "url": site.rstrip("/") + "/pdf", "host": "frontiers_site_pdf"})

    # Publisher guesses (esp. MDPI/Frontiers) before slower APIs
    cands.extend(publisher_guess_from_doi(doi or (entry.get("doi") or "")))

    # New sources
    cands.extend(osf_psyarxiv_search(title))
    sleep_polite(0.25)
    cands.extend(semanticscholar_search(title, year))
    sleep_polite(0.35)
    cands.extend(openalex_search(title, year))
    sleep_polite(0.35)

    # Existing collector (Unpaywall/OpenAlex DOI/EuropePMC/arXiv/bioRxiv)
    try:
        cands.extend(collect_candidate_urls(entry))
    except Exception as ex:
        log(f"  collect_candidate_urls error: {ex}")

    cands = dedupe_cands(cands)
    # Prefer PDF/XML/arXiv before landings
    order = {
        "arxiv_source": 0,
        "pmc_xml": 1,
        "oa_pdf": 2,
        "arxiv_pdf": 3,
        "preprint_pdf": 4,
        "pmc_pdf": 5,
        "oa_landing": 6,
        "preprint_landing": 7,
        "epmc": 8,
        "site": 9,
        "doi_meta": 10,
    }
    cands.sort(key=lambda c: order.get(c.get("kind", ""), 50))
    log(f"  candidates: {len(cands)}")

    for cand in cands:
        kind = cand.get("kind", "")
        url = cand.get("url") or ""
        if kind == "doi_meta":
            continue
        if cand.get("doi") and not entry.get("doi"):
            entry["doi"] = cand["doi"]
        sleep_polite(0.45)
        try:
            if kind in {"oa_pdf", "preprint_pdf", "arxiv_pdf", "pmc_pdf"}:
                fmt = try_pdf(entry, url)
            else:
                fmt = attempt_candidate(entry, cand)
        except Exception as ex:
            log(f"  try error {kind}: {ex}")
            continue
        if fmt:
            return _succeed(entry, fmt, url, f"recovered/{cand.get('host', kind)}")

    entry["status"] = "paywalled"
    entry["notes"] = ((entry.get("notes") or "") + " recovery_pass_failed").strip()
    log("  STILL paywalled")
    return entry


def save_manifest(manifest: dict[str, Any]) -> None:
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--offset", type=int, default=0)
    parser.add_argument("--year", type=str, default="")
    parser.add_argument(
        "--categories",
        default="peer_reviewed,preprint,research,editorial",
        help="Comma-separated content categories to attempt (default: peer_reviewed,preprint,research,editorial)",
    )
    args = parser.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    # Manifest uses content categories (peer_reviewed, preprint, …), not "papers".
    # Also skip citation-graph nodes (citation_depth > 0).
    wanted = {c.strip().lower() for c in (args.categories or "").split(",") if c.strip()}
    targets = []
    for e in manifest["entries"]:
        if e.get("status") != "paywalled":
            continue
        depth = e.get("citation_depth")
        if isinstance(depth, int) and depth > 0:
            continue
        cat = (e.get("category") or e.get("content_type") or "").strip().lower()
        if wanted and cat not in wanted:
            continue
        targets.append(e)
    if args.year:
        targets = [e for e in targets if str(e.get("year")) == args.year]
    # Prefer DOI-bearing entries (Unpaywall/OpenAlex/EPMC work best with DOI).
    targets.sort(key=lambda e: (0 if e.get("doi") else 1, str(e.get("year") or ""), e.get("title") or ""))
    targets = targets[args.offset :]
    if args.limit:
        targets = targets[: args.limit]

    log(f"Recovering {len(targets)} paywalled papers...")
    recovered = 0
    failed = 0
    results = []

    with OUT_LOG.open("a", encoding="utf-8") as flog:
        for i, e in enumerate(targets, 1):
            before = e.get("status")
            recover_one(e)
            ok = e.get("status") in {"latex", "xml", "markdown", "pdf"}
            if ok:
                recovered += 1
            else:
                failed += 1
            row = {
                "i": i,
                "year": e.get("year"),
                "title": e.get("title"),
                "doi": e.get("doi"),
                "before": before,
                "after": e.get("status"),
                "path": e.get("local_path"),
                "resolved_url": e.get("resolved_url"),
                "notes": e.get("notes"),
            }
            results.append(row)
            flog.write(json.dumps(row, ensure_ascii=False) + "\n")
            flog.flush()
            # persist periodically
            if i % 5 == 0 or ok:
                save_manifest(manifest)
            log(f"  progress {i}/{len(targets)} recovered={recovered} failed={failed}")

    save_manifest(manifest)
    summary = {
        "attempted": len(targets),
        "recovered": recovered,
        "still_paywalled": failed,
        "results": results,
    }
    OUT_SUMMARY.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    log(f"\nDONE attempted={len(targets)} recovered={recovered} still_paywalled={failed}")
    log(f"wrote {OUT_SUMMARY}")


if __name__ == "__main__":
    main()
