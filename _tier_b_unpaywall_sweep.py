#!/usr/bin/env python3
"""Tier B: Unpaywall + OpenAlex + S2 OA URL sweep for remaining paywalled with DOIs."""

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

REMAINING = Path("levin_archive/_tier_b_remaining.json")
EMAIL = "archive-recovery@example.com"
OUT = Path("levin_archive/_tier_b_unpaywall_ok.json")


def normalize_doi(d: str) -> str:
    d = (d or "").lower().strip()
    for p in ("https://doi.org/", "http://doi.org/", "doi:"):
        if d.startswith(p):
            d = d[len(p) :]
    return d.split("?")[0].rstrip("/")


def sniff_format(data: bytes, url: str) -> str | None:
    u = (url or "").lower()
    if data[:4] == b"%PDF" or u.endswith(".pdf"):
        return "pdf"
    low = data[:2000].lower()
    if b"<article" in low or b"<!doctype html" in low or b"<html" in low:
        if b"<body" in low and len(data) > 20000:
            return "html"
    if b"\\documentclass" in low or b"\\begin{document}" in low:
        return "latex"
    if data.lstrip().startswith(b"{") or data.lstrip().startswith(b"["):
        return None
    if len(data) > 15000 and (b"<body" in low or b"<?xml" in low):
        return "xml"
    return None


def try_download(url: str) -> tuple[bytes | None, str | None]:
    if not url:
        return None, None
    r = get(url, timeout=60)
    if not r or r.status_code != 200:
        return None, None
    fmt = sniff_format(r.content, url)
    if not fmt:
        return None, None
    return r.content, fmt


def collect_urls(doi: str) -> list[str]:
    urls: list[str] = []
    # Unpaywall
    r = get(f"https://api.unpaywall.org/v2/{doi}?email={EMAIL}", timeout=30)
    if r and r.status_code == 200:
        try:
            j = r.json()
            loc = j.get("best_oa_location") or {}
            for k in ("url_for_pdf", "url"):
                if loc.get(k):
                    urls.append(loc[k])
            for loc in j.get("oa_locations") or []:
                for k in ("url_for_pdf", "url"):
                    if loc.get(k):
                        urls.append(loc[k])
        except Exception:
            pass
    # OpenAlex
    r = get(f"https://api.openalex.org/works/https://doi.org/{doi}", timeout=30)
    if r and r.status_code == 200:
        try:
            j = r.json()
            for loc in j.get("locations") or []:
                if loc.get("pdf_url"):
                    urls.append(loc["pdf_url"])
                if loc.get("landing_page_url") and loc.get("is_oa"):
                    urls.append(loc["landing_page_url"])
            primary = j.get("primary_location") or {}
            if primary.get("pdf_url"):
                urls.append(primary["pdf_url"])
        except Exception:
            pass
    # Semantic Scholar
    r = get(
        f"https://api.semanticscholar.org/graph/v1/paper/DOI:{doi}?fields=openAccessPdf,title",
        timeout=30,
    )
    if r and r.status_code == 200:
        try:
            j = r.json()
            pdf = (j.get("openAccessPdf") or {}).get("url")
            if pdf:
                urls.append(pdf)
        except Exception:
            pass
    # dedupe preserve order
    seen = set()
    out = []
    for u in urls:
        if u and u not in seen:
            seen.add(u)
            out.append(u)
    return out


def main() -> None:
    remaining = json.loads(REMAINING.read_text(encoding="utf-8"))
    with_doi = [x for x in remaining if normalize_doi(x.get("doi") or "")]
    print(f"remaining with DOI: {len(with_doi)}")

    m = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    by_id = {e.get("id"): e for e in m["entries"]}
    recovered = []

    for item in with_doi:
        e = by_id.get(item.get("id"))
        if not e:
            print("NOID", item.get("id"))
            continue
        if e.get("status") in {"latex", "xml", "markdown", "pdf"} and e.get("local_path"):
            p = Path(e["local_path"])
            if p.exists() or (ROOT / e["local_path"]).exists():
                print("SKIP already", e.get("status"), (e.get("title") or "")[:50])
                continue
        doi = normalize_doi(item.get("doi") or "")
        print("TRY", doi, (item.get("title") or "")[:55])
        urls = collect_urls(doi)
        time.sleep(0.25)
        got = False
        for url in urls:
            data, fmt = try_download(url)
            if not data or not fmt:
                continue
            if fmt == "html":
                # save as markdown-ish raw html file but mark markdown only if substantial
                ext = "html"
                status = "markdown"
                # keep raw html content; normalize later
                path = target_dir(e) / f"{base_name(e)}.html"
                save_bytes(path, data)
                # convert lightly? keep html path but status markdown for pipeline
                # Better: store as .md with note that it's html-derived later
                path_md = target_dir(e) / f"{base_name(e)}.md"
                text = data.decode("utf-8", errors="replace")
                path_md.write_text(text, encoding="utf-8")
                path = path_md
                status = "markdown"
            elif fmt == "xml":
                path = target_dir(e) / f"{base_name(e)}.xml"
                save_bytes(path, data)
                status = "xml"
            elif fmt == "latex":
                path = target_dir(e) / f"{base_name(e)}.tex"
                save_bytes(path, data)
                status = "latex"
            else:
                path = target_dir(e) / f"{base_name(e)}.pdf"
                save_bytes(path, data)
                status = "pdf"

            e["status"] = status
            e["format"] = status
            e["local_path"] = str(path.relative_to(ROOT))
            e["resolved_url"] = url
            e["notes"] = ((e.get("notes") or "") + " tier_b_unpaywall_sweep").strip()
            rec = {
                "id": e.get("id"),
                "year": e.get("year"),
                "authors": e.get("authors"),
                "title": e.get("title"),
                "doi": doi,
                "format": status,
                "local_path": e["local_path"],
                "resolved_url": url,
                "size_bytes": len(data),
                "method": "unpaywall_openalex_s2",
            }
            recovered.append(rec)
            print("OK", status, len(data), path.name[:55])
            got = True
            break
        if not got:
            print("MISS", doi)
        time.sleep(0.2)

    MANIFEST_PATH.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(m)
    OUT.write_text(json.dumps(recovered, indent=2, ensure_ascii=False), encoding="utf-8")
    papers = [e for e in m["entries"] if e.get("category") == "papers"]
    obt = sum(1 for e in papers if e.get("status") in {"latex", "xml", "markdown", "pdf"})
    pw = sum(1 for e in papers if e.get("status") == "paywalled")
    print(f"recovered={len(recovered)} obtained={obt} paywalled={pw}")


if __name__ == "__main__":
    main()
