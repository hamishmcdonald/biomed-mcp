#!/usr/bin/env python3
"""Download only author-hosted PDFs from drmichaellevin.org/publications/documents/."""

from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from build_levin_archive import (  # noqa: E402
    ARCHIVE,
    MANIFEST_PATH,
    base_name,
    get,
    is_pdf_bytes,
    log,
    save_bytes,
    target_dir,
    write_report,
)

STOP = set(
    "the a an and or of in on for to with by from as at is are via into its their between".split()
)


def toks(t: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]+", (t or "").lower()) if len(w) > 2 and w not in STOP}


def main() -> None:
    pages = ["https://drmichaellevin.org/publications/"]
    r = get(pages[0])
    soup = BeautifulSoup(r.content, "html.parser")
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if "/publications/" in href and ".html" in href:
            full = urljoin(pages[0], href)
            if full not in pages:
                pages.append(full)

    links = []
    seen = set()
    for page in pages:
        rr = get(page)
        if not rr or rr.status_code != 200:
            continue
        s = BeautifulSoup(rr.content, "html.parser")
        for a in s.find_all("a", href=True):
            full = urljoin(page, a["href"])
            if "drmichaellevin.org/publications/documents/" not in full:
                continue
            if not full.lower().endswith(".pdf"):
                continue
            if full in seen:
                continue
            seen.add(full)
            parent = a.find_parent(["p", "li", "div", "td", "tr"])
            ctx = parent.get_text(" ", strip=True) if parent else ""
            links.append({"pdf": full, "context": ctx[:600]})
        time.sleep(0.2)

    log(f"author document PDFs: {len(links)}")
    (ARCHIVE / "author_document_pdfs.json").write_text(json.dumps(links, indent=2, ensure_ascii=False), encoding="utf-8")

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    # Manifest uses content categories (peer_reviewed, preprint, …), not "papers".
    wanted = {"peer_reviewed", "preprint", "research", "editorial", "science_for_public"}
    paywalled = []
    for e in manifest["entries"]:
        if e.get("status") != "paywalled":
            continue
        depth = e.get("citation_depth")
        if isinstance(depth, int) and depth > 0:
            continue
        cat = (e.get("category") or e.get("content_type") or "").strip().lower()
        if cat in wanted:
            paywalled.append(e)

    recovered = 0
    for e in paywalled:
        et = toks(e.get("title") or "")
        if len(et) < 4:
            continue
        best = None
        best_score = 0
        for item in links:
            ct = toks(item["context"])
            score = len(et & ct)
            # strict: need majority of shorter token set
            need = max(5, int(0.75 * min(len(et), max(len(ct), 1))))
            # filename year hint must not contradict entry year by >2 when both present
            ym = re.search(r"/documents/(19|20)\d{2}", item["pdf"])
            if ym and e.get("year"):
                try:
                    if abs(int(ym.group(0)[-4:]) - int(str(e["year"]))) > 2:
                        continue
                except Exception:
                    pass
            if score >= need and score > best_score:
                best_score = score
                best = item
        if not best:
            continue
        url = best["pdf"]
        log(f"[{e.get('year')}] score={best_score} {(e.get('title') or '')[:70]}")
        log(f"  {url}")
        rr = get(url)
        if not rr or rr.status_code != 200 or not is_pdf_bytes(rr.content) or len(rr.content) < 5000:
            log("  FAIL")
            continue
        path = target_dir(e) / f"{base_name(e)}.pdf"
        save_bytes(path, rr.content)
        e["local_path"] = str(path.relative_to(ROOT))
        e["resolved_url"] = url
        e["status"] = "pdf"
        e["format"] = "pdf"
        e["notes"] = ((e.get("notes") or "") + " author_hosted_pdf").strip()
        recovered += 1
        log(f"  OK {e['local_path']}")
        time.sleep(0.3)

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    log(f"DONE author-hosted recovered={recovered}")


if __name__ == "__main__":
    main()
