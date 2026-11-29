#!/usr/bin/env python3
"""Download free PDFs linked from drmichaellevin.org for currently paywalled entries."""

from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from build_levin_archive import (  # noqa: E402
    ARCHIVE,
    MANIFEST_PATH,
    get,
    is_pdf_bytes,
    log,
    save_bytes,
    target_dir,
    base_name,
    write_report,
)

STOP = set(
    "the a an and or of in on for to with by from as at is are via into its their between".split()
)

# Hosts that are often truly free when linked as PDF from the Levin site
PREFERRED_HOST_PARTS = (
    "drmichaellevin.org",
    "thoughtforms.life",
    "ncbi.nlm.nih.gov",
    "nih.gov",
    "mdpi.com",
    "frontiersin.org",
    "plos.org",
    "plosone.org",
    "biomedcentral.com",
    "springeropen.com",
    "royalsocietypublishing.org",
    "elifesciences.org",
    "biorxiv.org",
    "arxiv.org",
    "osf.io",
    "openreview.net",
    "zenodo.org",
)


def toks(t: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", (t or "").lower()) if len(w) > 2 and w not in STOP}


def discover_pages() -> list[str]:
    base = "https://drmichaellevin.org/publications/"
    pages = [base]
    r = get(base)
    if not r or r.status_code != 200:
        return pages
    soup = BeautifulSoup(r.content, "html.parser")
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if "/publications/" in href and ".html" in href:
            full = urljoin(base, href)
            if full not in pages:
                pages.append(full)
    return pages


def collect_pdf_links(pages: list[str]) -> list[dict]:
    out = []
    seen = set()
    for page in pages:
        r = get(page)
        if not r or r.status_code != 200:
            log(f"skip page {page}")
            continue
        soup = BeautifulSoup(r.content, "html.parser")
        for a in soup.find_all("a", href=True):
            href = a["href"].strip()
            text = (a.get_text() or "").strip().lower()
            full = urljoin(page, href)
            if not (text == "pdf" or full.lower().endswith(".pdf") or full.lower().endswith("/pdf")):
                continue
            if full in seen:
                continue
            seen.add(full)
            parent = a.find_parent(["p", "li", "div", "td", "tr"])
            ctx = parent.get_text(" ", strip=True) if parent else ""
            out.append({"pdf": full, "context": ctx[:500], "page": page})
        time.sleep(0.25)
    return out


def is_preferred(url: str) -> bool:
    host = urlparse(url).netloc.lower()
    return any(p in host for p in PREFERRED_HOST_PARTS)


def match_paywalled(paywalled: list[dict], links: list[dict]) -> list[tuple[dict, dict, int]]:
    matches = []
    for e in paywalled:
        et = toks(e.get("title") or "")
        if len(et) < 3:
            continue
        best = None
        best_score = 0
        for item in links:
            if not is_preferred(item["pdf"]):
                continue
            ct = toks(item["context"])
            score = len(et & ct)
            need = max(3, int(0.5 * min(len(et), max(len(ct), 1))))
            if score >= need and score > best_score:
                # prefer author-hosted
                bonus = 2 if "drmichaellevin.org" in item["pdf"] else 0
                best_score = score + bonus
                best = item
        if best:
            matches.append((e, best, best_score))
    return matches


def download_pdf(entry: dict, url: str) -> bool:
    # MDPI needs /pdf accept
    r = get(url)
    if not r or r.status_code != 200:
        return False
    data = r.content
    if not is_pdf_bytes(data):
        # try /pdf suffix for mdpi/frontiers landings
        if "mdpi.com" in url and not url.endswith("/pdf"):
            return download_pdf(entry, url.rstrip("/") + "/pdf")
        if "frontiersin.org" in url and not url.endswith("/pdf"):
            return download_pdf(entry, url.rstrip("/") + "/pdf")
        return False
    if len(data) < 5000:
        return False
    path = target_dir(entry) / f"{base_name(entry)}.pdf"
    save_bytes(path, data)
    entry["local_path"] = str(path.relative_to(ROOT))
    entry["resolved_url"] = url
    entry["status"] = "pdf"
    entry["format"] = "pdf"
    entry["notes"] = ((entry.get("notes") or "") + " site_pdf_recovery").strip()
    return True


def main() -> None:
    pages = discover_pages()
    log(f"pages={len(pages)}")
    links = collect_pdf_links(pages)
    (ARCHIVE / "site_pdf_links.json").write_text(json.dumps(links, indent=2, ensure_ascii=False), encoding="utf-8")
    log(f"pdf links={len(links)} preferred={sum(1 for l in links if is_preferred(l['pdf']))}")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    paywalled = [e for e in manifest["entries"] if e.get("status") == "paywalled" and e.get("category") == "papers"]
    matches = match_paywalled(paywalled, links)
    log(f"paywalled={len(paywalled)} matched_preferred={len(matches)}")

    recovered = 0
    failed = 0
    results = []
    for e, item, score in matches:
        url = item["pdf"]
        # fix weird hhttps
        url = url.replace("hhttps://", "https://")
        log(f"[{e.get('year')}] score={score} {(e.get('title') or '')[:70]}")
        log(f"  -> {url[:120]}")
        ok = False
        try:
            ok = download_pdf(e, url)
        except Exception as ex:
            log(f"  error {ex}")
        if ok:
            recovered += 1
            log(f"  OK {e.get('local_path')}")
        else:
            failed += 1
            log("  FAIL download")
        results.append(
            {
                "title": e.get("title"),
                "year": e.get("year"),
                "url": url,
                "ok": ok,
                "path": e.get("local_path"),
                "score": score,
            }
        )
        time.sleep(0.4)
        if recovered and recovered % 5 == 0:
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    summary = {"matched": len(matches), "recovered": recovered, "failed": failed, "results": results}
    (ARCHIVE / "site_pdf_recovery_summary.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    log(f"DONE recovered={recovered} failed={failed}")


if __name__ == "__main__":
    main()
