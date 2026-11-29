#!/usr/bin/env python3
"""Fetch the 5 OA URLs flagged by _tier_b_probe.py."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from build_levin_archive import (
    MANIFEST_PATH,
    ROOT,
    base_name,
    save_bytes,
    target_dir,
    write_report,
)

S = requests.Session()
S.headers.update(
    {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"
        )
    }
)

TARGETS = [
    (
        "10.1177/25763113261454327",
        [
            "https://pmc.ncbi.nlm.nih.gov/articles/PMC13332261/pdf/",
            "https://journals.sagepub.com/doi/pdf/10.1177/25763113261454327",
        ],
    ),
    (
        "10.1016/j.biosystems.2023.105107",
        [
            "https://www.sciencedirect.com/science/article/am/pii/S0303264723002824/pdfft",
            "https://www.sciencedirect.com/science/article/am/pii/S0303264723002824",
        ],
    ),
    (
        "10.1016/j.plrev.2022.09.003",
        [
            "https://iris.polito.it/bitstream/11583/2978784/1/1-s2.0-S1571064522000745-main.pdf",
            "https://hdl.handle.net/11583/2978784",
        ],
    ),
    (
        "10.1016/j.jtbi.2022.111356",
        [
            "https://www.sciencedirect.com/science/article/pii/S0022519322003405/pdfft?isDTMRedir=true&download=true",
            "https://doi.org/10.1016/j.jtbi.2022.111356",
        ],
    ),
    (
        "10.1007/978-3-030-03991-2_16",
        [
            "https://figshare.com/articles/conference_contribution/A_computational_framework_for_autonomous_self-/23098985",
        ],
    ),
]


def normalize_doi(d: str) -> str:
    d = (d or "").lower().strip()
    for p in ("https://doi.org/", "http://doi.org/", "doi:"):
        if d.startswith(p):
            d = d[len(p) :]
    return d.split("?")[0].rstrip("/")


def html_to_md(html: bytes) -> str:
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup.select("script, style, nav, header, footer"):
        tag.decompose()
    lines = []
    for el in soup.find_all(["h1", "h2", "h3", "h4", "p", "li"]):
        txt = re.sub(r"\s+", " ", el.get_text(" ", strip=True)).strip()
        if not txt:
            continue
        if el.name == "h1":
            lines.append(f"# {txt}")
        elif el.name == "h2":
            lines.append(f"## {txt}")
        elif el.name == "h3":
            lines.append(f"### {txt}")
        elif el.name == "li":
            lines.append(f"- {txt}")
        else:
            lines.append(txt)
    return "\n\n".join(lines).strip() + "\n"


def apply_pdf(e: dict, data: bytes, url: str) -> None:
    path = target_dir(e) / f"{base_name(e)}.pdf"
    save_bytes(path, data)
    e["status"] = "pdf"
    e["format"] = "pdf"
    e["local_path"] = str(path.relative_to(ROOT)).replace("\\", "/")
    e["resolved_url"] = url
    e["notes"] = ((e.get("notes") or "") + " probe_oa_fetch").strip()


def apply_md(e: dict, md: str, url: str) -> None:
    path = target_dir(e) / f"{base_name(e)}.md"
    path.write_text(md, encoding="utf-8")
    e["status"] = "markdown"
    e["format"] = "markdown"
    e["local_path"] = str(path.relative_to(ROOT)).replace("\\", "/")
    e["resolved_url"] = url
    e["notes"] = ((e.get("notes") or "") + " probe_oa_html_md").strip()


def main() -> None:
    m = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    by_doi = {}
    for e in m["entries"]:
        d = normalize_doi(e.get("doi") or "")
        if d:
            by_doi[d] = e

    recovered = 0
    for doi, urls in TARGETS:
        e = by_doi.get(doi)
        if not e:
            print("NO ENTRY", doi)
            continue
        lp = e.get("local_path") or ""
        if e.get("status") in {"latex", "xml", "markdown", "pdf"} and lp and Path(lp).exists():
            print("ALREADY", doi, e.get("status"))
            continue
        print("TRY", doi, (e.get("title") or "")[:55])
        got = False
        for url in urls:
            try:
                r = S.get(url, timeout=45, allow_redirects=True)
                ct = (r.headers.get("content-type") or "")[:50]
                print(f"  {r.status_code} {r.url[:100]} len={len(r.content)} ct={ct}")
                if r.status_code != 200:
                    continue
                if r.content[:4] == b"%PDF":
                    apply_pdf(e, r.content, r.url)
                    recovered += 1
                    got = True
                    print("  SAVED PDF", e["local_path"])
                    break

                text = r.content.decode("utf-8", "replace")
                pdfs = re.findall(r'href=["\']([^"\']+\.pdf[^"\']*)["\']', text, re.I)
                pdfs += re.findall(
                    r'href=["\']([^"\']*(?:download|pdfft)[^"\']*)["\']', text, re.I
                )
                for pl in pdfs[:10]:
                    u = urljoin(r.url, pl)
                    if any(x in u.lower() for x in ("login", "cookie", "signin")):
                        continue
                    rp = S.get(u, timeout=45)
                    is_pdf = rp.content[:4] == b"%PDF"
                    print(f"   cand {rp.status_code} pdf={is_pdf} {u[:100]}")
                    if rp.status_code == 200 and is_pdf:
                        apply_pdf(e, rp.content, rp.url)
                        recovered += 1
                        got = True
                        print("  SAVED PDF", e["local_path"])
                        break
                if got:
                    break

                if len(r.content) > 40000 and (
                    "sciencedirect.com/science/article/am/" in r.url
                    or "Accept" in text
                    or "Abstract" in text
                ):
                    md = html_to_md(r.content)
                    if len(md) > 3000:
                        apply_md(e, md, r.url)
                        recovered += 1
                        got = True
                        print("  SAVED MD", e["local_path"], len(md))
                        break
            except Exception as ex:
                print("  ERR", url[:70], ex)
        if not got:
            print("  FAIL", doi)

    MANIFEST_PATH.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(m)
    papers = [e for e in m["entries"] if e.get("category") == "papers"]
    obt = sum(1 for e in papers if e.get("status") in {"latex", "xml", "markdown", "pdf"})
    pw = sum(1 for e in papers if e.get("status") == "paywalled")
    print(f"recovered={recovered} obtained={obt} paywalled={pw}")


if __name__ == "__main__":
    main()
