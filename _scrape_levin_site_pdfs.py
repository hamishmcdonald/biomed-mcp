#!/usr/bin/env python3
"""Match remaining paywalled papers against drmichaellevin.org publication PDF links."""

from __future__ import annotations

import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin

import requests
from PyPDF2 import PdfReader

from build_levin_archive import (
    MANIFEST_PATH,
    ROOT,
    base_name,
    save_bytes,
    target_dir,
    write_report,
)

S = requests.Session()
S.headers.update({"User-Agent": "Mozilla/5.0 LevinArchive/1.0"})

PAGES = [
    "https://www.drmichaellevin.org/publications/",
    "https://www.drmichaellevin.org/publications/bioelectricity.html",
    "https://www.drmichaellevin.org/publications/regeneration.html",
    "https://www.drmichaellevin.org/publications/cancer.html",
    "https://www.drmichaellevin.org/publications/cognition.html",
    "https://www.drmichaellevin.org/publications/synthetic.html",
    "https://www.drmichaellevin.org/publications/computational.html",
    "https://www.drmichaellevin.org/publications/reviews.html",
    "https://www.drmichaellevin.org/publications/misc.html",
    "https://www.drmichaellevin.org/students/papers-undergraduate.html",
    "https://www.drmichaellevin.org/students/papers-graduate.html",
]

STOP = set(
    "the a an and or of in on for to with by from as at is are via into its their between "
    "using during over under about than then also not".split()
)


def toks(t: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", (t or "").lower()) if len(w) > 2 and w not in STOP}


def clean_title(t: str) -> str:
    t = (t or "").strip(" ,")
    if " , " in t:
        t = t.split(" , ")[0]
    return re.sub(r"\s+", " ", t).strip()


def overlap_ok(expected: str, hay: str) -> bool:
    et = toks(expected)
    if not et:
        return False
    return len(et & toks(hay)) >= max(2, int(0.55 * len(et)))


def extract_links(html: str, base: str) -> list[tuple[str, str]]:
    """Return (anchor_context, absolute_url) for pdf-ish links."""
    out = []
    for m in re.finditer(
        r'href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', html, re.I | re.S
    ):
        href, inner = m.group(1), re.sub(r"<[^>]+>", " ", m.group(2))
        u = urljoin(base, href)
        # grab surrounding text window
        start = max(0, m.start() - 400)
        ctx = re.sub(r"<[^>]+>", " ", html[start : m.end() + 50])
        ctx = re.sub(r"\s+", " ", ctx)
        if ".pdf" in u.lower() or inner.strip().lower() == "pdf" or "pdf" in inner.lower():
            out.append((ctx, u))
    return out


def main() -> None:
    remaining = json.loads(Path("levin_archive/_tier_c_remaining.json").read_text(encoding="utf-8"))
    # refresh from live manifest
    m = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    by_id = {e.get("id"): e for e in m["entries"]}
    pw = [
        e
        for e in m["entries"]
        if e.get("category") == "papers" and e.get("status") == "paywalled"
    ]

    # scrape site
    all_links: list[tuple[str, str]] = []
    for page in PAGES:
        try:
            r = S.get(page, timeout=40)
            print(page, r.status_code, len(r.content))
            if r.status_code == 200:
                all_links.extend(extract_links(r.text, page))
        except Exception as ex:
            print("fail", page, ex)
        time.sleep(0.2)

    # dedupe by url
    seen = set()
    links = []
    for ctx, u in all_links:
        if u not in seen:
            seen.add(u)
            links.append((ctx, u))
    print("unique pdf links", len(links))

    recovered = []
    for e in pw:
        title = clean_title(e.get("title") or "")
        et = toks(title)
        if len(et) < 3:
            continue
        candidates = []
        for ctx, u in links:
            if overlap_ok(title, ctx) or overlap_ok(title, u):
                candidates.append((ctx, u))
        if not candidates:
            continue
        print("MATCH CANDS", title[:60], len(candidates), candidates[0][1][:80])
        for ctx, u in candidates[:3]:
            try:
                r = S.get(u, timeout=60)
            except Exception as ex:
                print("  dl err", ex)
                continue
            print(" ", r.status_code, len(r.content), u[:90])
            if r.status_code != 200 or r.content[:4] != b"%PDF" or len(r.content) < 20000:
                continue
            # verify title on first pages
            path = target_dir(e) / f"{base_name(e)}.pdf"
            save_bytes(path, r.content)
            try:
                rd = PdfReader(str(path))
                head = ""
                for i in range(min(3, len(rd.pages))):
                    head += rd.pages[i].extract_text() or ""
            except Exception as ex:
                print("  pdf read err", ex)
                continue
            if not overlap_ok(title, head):
                print("  title fail", re.sub(r"\s+", " ", head)[:120])
                continue
            e["status"] = "pdf"
            e["format"] = "pdf"
            e["local_path"] = str(path.relative_to(ROOT)).replace("\\", "/")
            e["resolved_url"] = u
            e["content_suspect"] = False
            e["notes"] = ((e.get("notes") or "") + " levin_site_pdf").strip()
            recovered.append(
                {
                    "id": e.get("id"),
                    "title": title,
                    "url": u,
                    "pages": len(rd.pages),
                    "size": len(r.content),
                }
            )
            print("  RECOVERED", title[:55], "pages", len(rd.pages))
            break
        time.sleep(0.15)

    MANIFEST_PATH.write_text(json.dumps(m, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(m)
    Path("levin_archive/_levin_site_recovery.json").write_text(
        json.dumps(recovered, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    papers = [e for e in m["entries"] if e.get("category") == "papers"]
    obt = sum(1 for e in papers if e.get("status") in {"latex", "xml", "markdown", "pdf"})
    pw_n = sum(1 for e in papers if e.get("status") == "paywalled")
    print(f"recovered={len(recovered)} obtained={obt} paywalled={pw_n}")
    for r in recovered:
        print(" -", r["title"][:70], r["url"][:70])


if __name__ == "__main__":
    main()
