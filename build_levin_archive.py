#!/usr/bin/env python3
"""
Build a local archive of Michael Levin lab text sources.

Catalogues peer-reviewed papers, editorials, popular/science-for-public pieces,
preprints, student papers, research-page literature links, print interviews,
audio/video items (for transcripts/text), lab protocols, and scientist
writings/books listed on drmichaellevin.org.

Format preference when fetching: LaTeX -> JATS XML -> Markdown (OA HTML) -> PDF.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import html as html_lib
import io
import json
import re
import tarfile
import time
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote, urljoin, urlparse

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "levin_archive"
PAPERS_DIR = ARCHIVE / "papers"
MANIFEST_PATH = ARCHIVE / "manifest.json"
REPORT_PATH = ARCHIVE / "coverage_report.md"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
}

# Unpaywall requires a contact email; used only for polite API access.
UNPAYWALL_EMAIL = "archive@local.dev"

# (content_type, page_url, parse_mode)
# parse_mode:
#   pdf_citation       — PDF/URL anchors in citation blocks (publications, students)
#   inline_literature  — pubmed/doi/article links embedded in research prose
#   external_article   — titled external article links (print interviews)
#   media              — audio/video links; collect transcript/text when possible
#   named_pdf          — titled PDF links (protocols/tools)
#   scientist_resource — books/writings (skip person Wikipedia bios)
SOURCE_PAGES = [
    ("peer_reviewed", "https://drmichaellevin.org/publications/", "pdf_citation"),
    ("editorial", "https://drmichaellevin.org/publications/editorials.html", "pdf_citation"),
    ("science_for_public", "https://drmichaellevin.org/publications/sciforpublic.html", "pdf_citation"),
    ("preprint", "https://drmichaellevin.org/publications/preprints.html", "pdf_citation"),
    ("popular_press", "https://drmichaellevin.org/publications/popular.html", "pdf_citation"),
    ("student_undergrad", "https://drmichaellevin.org/students/papers-undergraduate.html", "pdf_citation"),
    ("student_graduate", "https://drmichaellevin.org/students/papers-graduate.html", "pdf_citation"),
    ("research", "https://drmichaellevin.org/research/spatial.html", "inline_literature"),
    ("research", "https://drmichaellevin.org/research/temporal.html", "inline_literature"),
    ("print_interview", "https://drmichaellevin.org/presentations/print.html", "external_article"),
    ("audio_video", "https://drmichaellevin.org/presentations/audiovideo.html", "media"),
    ("protocol", "https://drmichaellevin.org/resources/tools.html", "named_pdf"),
    ("scientist_writing", "https://drmichaellevin.org/resources/scientists.html", "scientist_resource"),
]

NAV_SKIP_HOST_PATHS = {
    "drmichaellevin.org/",
    "drmichaellevin.org/research",
    "drmichaellevin.org/publications",
    "drmichaellevin.org/presentations",
    "drmichaellevin.org/students",
    "drmichaellevin.org/resources",
    "drmichaellevin.org/people",
    "drmichaellevin.org/media",
    "drmichaellevin.org/contact",
}

SESSION = requests.Session()
SESSION.headers.update(HEADERS)

DOI_RE = re.compile(r"10\.\d{4,9}/[^\s\"<>]+", re.I)
ARXIV_RE = re.compile(r"(?:arxiv\.org/(?:abs|pdf)/|arxiv:)\s*([0-9]{4}\.[0-9]{4,5})(?:v\d+)?", re.I)
YEAR_RE = re.compile(r"\b(19|20)\d{2}\b")
SAFE_RE = re.compile(r"[^A-Za-z0-9._-]+")
TOKEN_RE = re.compile(r"[A-Za-z0-9]+")


def log(msg: str) -> None:
    msg = str(msg).replace("\ufeff", "").encode("utf-8", "replace").decode("utf-8")
    try:
        print(msg, flush=True)
    except UnicodeEncodeError:
        print(msg.encode("ascii", "replace").decode("ascii"), flush=True)


def sleep_polite(seconds: float = 0.8) -> None:
    time.sleep(seconds)


def guess_publisher_pdf_urls(url: str) -> list[str]:
    """Common open-publisher PDF URL patterns."""
    if not url:
        return []
    u = url.split("?")[0].rstrip("/")
    out: list[str] = []
    host = urlparse(u).netloc.lower()
    if "mdpi.com" in host:
        out.append(u + "/pdf")
    if "frontiersin.org" in host:
        out.append(u.rstrip("/") + "/pdf")
        if not u.endswith("/full"):
            out.append(u + "/full")
    if "plos.org" in host or "plosone.org" in host or "plosbiology.org" in host:
        out.append(u + "/file?type=printable")
        out.append(re.sub(r"/article\?id=", "/article/file?id=", u) + "&type=printable")
    if "biomedcentral.com" in host or "springeropen.com" in host:
        out.append(u + ".pdf")
        if "/articles/" in u:
            out.append(u.replace("/articles/", "/content/pdf/") + ".pdf")
    if "nature.com" in host and "/articles/" in u:
        # many OA nature articles expose a PDF link via meta; also try .pdf
        out.append(u + ".pdf")
    if "hindawi.com" in host or "wiley.com" in host:
        # often doi landing; Unpaywall handles better, but try pdf endpoint
        if "/doi/" in u:
            out.append(u + "/pdf")
    if "direct.mit.edu" in host:
        out.append(u + ".pdf")
    if u.lower().endswith(".pdf"):
        out.append(u)
    # de-dupe
    seen = set()
    uniq = []
    for x in out:
        if x not in seen:
            seen.add(x)
            uniq.append(x)
    return uniq


def get(url: str, timeout: int = 90, **kwargs) -> Optional[requests.Response]:
    try:
        headers = kwargs.pop("headers", None)
        # Prefer binary for PDF endpoints; default session Accept prefers HTML and
        # some publishers (MDPI) then fail or stall instead of returning the file.
        if headers is None and (url.lower().endswith(".pdf") or url.lower().endswith("/pdf") or "type=printable" in url.lower()):
            headers = {**SESSION.headers, "Accept": "application/pdf,*/*;q=0.9"}
        r = SESSION.get(url, timeout=timeout, allow_redirects=True, headers=headers, **kwargs)
        return r
    except requests.RequestException as e:
        print(f"  request error: {url} -> {e}")
        return None


OVERRIDES_PATH = ARCHIVE / "manual_overrides.json"


def load_manifest() -> dict[str, Any]:
    if MANIFEST_PATH.exists():
        return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    return {"entries": [], "updated": None}


def apply_manual_overrides(manifest: dict[str, Any]) -> int:
    """Re-apply user-supplied files so long-running fetches don't wipe them."""
    if not OVERRIDES_PATH.exists():
        return 0
    try:
        overrides = json.loads(OVERRIDES_PATH.read_text(encoding="utf-8"))
    except Exception:
        return 0
    applied = 0
    for e in manifest.get("entries", []):
        doi = (e.get("doi") or "").lower()
        if not doi or doi not in overrides:
            continue
        ov = overrides[doi]
        for k, v in ov.items():
            e[k] = v
        applied += 1
    return applied


def save_manifest(manifest: dict[str, Any]) -> None:
    apply_manual_overrides(manifest)
    manifest["updated"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    payload = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
    tmp = MANIFEST_PATH.with_suffix(".json.tmp")
    last_err: Optional[Exception] = None
    for attempt in range(6):
        try:
            with tmp.open("w", encoding="utf-8", newline="\n") as f:
                f.write(payload)
            tmp.replace(MANIFEST_PATH)
            return
        except OSError as ex:
            last_err = ex
            time.sleep(0.4 * (attempt + 1))
    # Final fallback: direct write
    try:
        with MANIFEST_PATH.open("w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    except OSError:
        if last_err:
            raise last_err
        raise


def _upper_camel_token(tok: str) -> str:
    if tok.isdigit():
        return tok
    if len(tok) == 1:
        return tok.upper()
    return tok[:1].upper() + tok[1:].lower()


def to_upper_camel(text: str, max_len: int = 80) -> str:
    parts = TOKEN_RE.findall(text or "")
    out = "".join(_upper_camel_token(p) for p in parts)
    return (out[:max_len] or "Paper")


def sanitize_filename(text: str, max_len: int = 80) -> str:
    """Legacy underscore slug; prefer to_upper_camel for new paths."""
    text = SAFE_RE.sub("_", text).strip("._-")
    return (text[:max_len] or "paper").rstrip("._-")


def first_author(authors: str) -> str:
    if not authors:
        return "Unknown"
    part = authors.split(",")[0].strip()
    # "Levin, M." or "Levin M"
    surname = part.split()[0] if part else "Unknown"
    return to_upper_camel(surname, 40)


def short_title(title: str) -> str:
    words = TOKEN_RE.findall(title or "")[:8]
    return to_upper_camel(" ".join(words), 60)


def entry_id(year: str, authors: str, title: str, doi: str, link: str) -> str:
    if doi:
        return "doi:" + doi.lower().rstrip(".,;)")
    key = f"{year}|{authors[:60]}|{title[:80]}|{link}".encode("utf-8", "replace")
    return "hash:" + hashlib.md5(key).hexdigest()[:16]


def _blank_entry(
    *,
    content_type: str,
    source_page: str,
    title: str,
    site_url: str,
    year: str = "",
    authors: str = "",
    doi: str = "",
    notes: str = "",
) -> dict[str, Any]:
    eid = entry_id(year, authors, title, doi, site_url)
    return {
        "id": eid,
        "category": content_type,  # legacy field; same as content_type
        "content_type": content_type,
        "year": year,
        "authors": authors,
        "title": title,
        "doi": doi,
        "site_url": site_url,
        "source_page": source_page,
        "status": "pending",
        "format": None,
        "local_path": None,
        "resolved_url": None,
        "notes": notes,
        "citation_depth": 0,
        "discovery_parent": None,
        "discovery_source": "seed",
        "access_state": "unknown",
    }


def _is_nav_link(url: str) -> bool:
    try:
        p = urlparse(url)
    except Exception:
        return True
    host = (p.netloc or "").lower().replace("www.", "")
    path = (p.path or "/").rstrip("/") or "/"
    key = f"{host}{path}".lower()
    if key in NAV_SKIP_HOST_PATHS:
        return True
    # section index pages without document payload
    if host.endswith("drmichaellevin.org") and path.count("/") <= 1 and not path.endswith(
        (".pdf", ".html", ".htm")
    ):
        return True
    return False


def _anchor_candidates(soup: BeautifulSoup, page_url: str) -> list[tuple[str, str, Any]]:
    out = []
    for a in soup.find_all("a", href=True):
        href = (a.get("href") or "").strip()
        if not href or href.startswith("#") or href.startswith("mailto:"):
            continue
        text = re.sub(r"\s+", " ", (a.get_text() or "").strip())
        full = urljoin(page_url, href)
        out.append((text, full, a))
    return out


def extract_doi(text: str) -> str:
    m = DOI_RE.search(text or "")
    if not m:
        return ""
    doi = m.group(0).rstrip(".,;)")
    # strip trailing PDF etc.
    doi = re.sub(r"(PDF|HTML|doi:)$", "", doi, flags=re.I).rstrip(".,;)")
    return doi


def parse_citation_block(text: str) -> dict[str, str]:
    text = re.sub(r"\s+", " ", text).strip()
    year = ""
    authors = ""
    title = ""
    ym = re.search(r"\((\d{4})\)", text)
    if ym:
        year = ym.group(1)
        authors = text[: ym.start()].strip(" ,.")
        rest = text[ym.end() :].strip()
    else:
        ym2 = YEAR_RE.search(text)
        year = ym2.group(0) if ym2 else ""
        rest = text

    # Title often italicized already flattened; take until journal-ish period pattern
    # Heuristic: title ends before " . Journal" or before doi
    rest_no_pdf = re.sub(r"\bPDF\b", "", rest).strip()
    doi = extract_doi(rest_no_pdf)
    if doi:
        rest_no_pdf = rest_no_pdf.split(doi)[0]
        rest_no_pdf = re.sub(r"doi:\s*$", "", rest_no_pdf, flags=re.I).strip(" ,.")

    # Prefer text before first " . " that looks like end of title
    m = re.match(r"(.+?)\.\s+([A-Z].+)$", rest_no_pdf)
    if m:
        title = m.group(1).strip(" .")
    else:
        title = rest_no_pdf.strip(" .")

    return {"year": year, "authors": authors, "title": title, "doi": doi}


def parse_pdf_citation_page(content_type: str, url: str, soup: BeautifulSoup) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    seen_local: set[str] = set()
    for text, link, a in _anchor_candidates(soup, url):
        label = text.lower()
        href_l = link.lower()
        if label not in {"pdf", "url"} and not href_l.endswith(".pdf") and "/pdf" not in href_l:
            continue
        parent = a.find_parent(["p", "li", "div", "td", "tr"])
        if not parent:
            continue
        block = parent.get_text(" ", strip=True)
        meta = parse_citation_block(block)
        doi = meta["doi"] or extract_doi(link) or extract_doi(block)
        e = _blank_entry(
            content_type=content_type,
            source_page=url,
            title=meta["title"] or text,
            site_url=link,
            year=meta["year"],
            authors=meta["authors"],
            doi=doi,
        )
        if e["id"] in seen_local:
            continue
        seen_local.add(e["id"])
        entries.append(e)
    return entries


def parse_inline_literature_page(content_type: str, url: str, soup: BeautifulSoup) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    seen_local: set[str] = set()
    for text, link, _a in _anchor_candidates(soup, url):
        if _is_nav_link(link):
            continue
        host = urlparse(link).netloc.lower()
        path = urlparse(link).path.lower()
        if not any(
            x in host or x in path
            for x in (
                "ncbi.nlm.nih.gov",
                "pubmed",
                "doi.org",
                "science.org",
                "nature.com",
                "cell.com",
                "plos",
                "frontiersin",
                "wiley",
                "springer",
                "biomedcentral",
                "arxiv.org",
                "biorxiv",
            )
        ):
            continue
        title = text or link
        doi = extract_doi(link) or extract_doi(text)
        pmid = ""
        m = re.search(r"/pubmed/(\d+)", link, re.I)
        if m:
            pmid = m.group(1)
        notes = f"pmid={pmid}" if pmid else "research_page_inline_link"
        e = _blank_entry(
            content_type=content_type,
            source_page=url,
            title=title[:300],
            site_url=link,
            doi=doi,
            notes=notes,
        )
        if e["id"] in seen_local:
            continue
        seen_local.add(e["id"])
        entries.append(e)
    return entries


def parse_external_article_page(content_type: str, url: str, soup: BeautifulSoup) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    seen_local: set[str] = set()
    for text, link, _a in _anchor_candidates(soup, url):
        if _is_nav_link(link) or not text:
            continue
        host = urlparse(link).netloc.lower()
        if not host or "drmichaellevin.org" in host:
            continue
        e = _blank_entry(
            content_type=content_type,
            source_page=url,
            title=text[:300],
            site_url=link,
            notes="print_interview_or_article",
        )
        if e["id"] in seen_local:
            continue
        seen_local.add(e["id"])
        entries.append(e)
    return entries


def parse_media_page(content_type: str, url: str, soup: BeautifulSoup) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    seen_local: set[str] = set()
    for text, link, _a in _anchor_candidates(soup, url):
        if _is_nav_link(link) or not text:
            continue
        host = urlparse(link).netloc.lower()
        if not host or "drmichaellevin.org" in host:
            continue
        e = _blank_entry(
            content_type=content_type,
            source_page=url,
            title=text[:300],
            site_url=link,
            notes="prefer_transcript_or_text_capture",
        )
        if e["id"] in seen_local:
            continue
        seen_local.add(e["id"])
        entries.append(e)
    return entries


def parse_named_pdf_page(content_type: str, url: str, soup: BeautifulSoup) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    seen_local: set[str] = set()
    for text, link, _a in _anchor_candidates(soup, url):
        if not link.lower().endswith(".pdf"):
            continue
        title = text or Path(urlparse(link).path).name
        e = _blank_entry(
            content_type=content_type,
            source_page=url,
            title=title[:300],
            site_url=link,
            notes="protocol_or_tool_pdf",
        )
        if e["id"] in seen_local:
            continue
        seen_local.add(e["id"])
        entries.append(e)
    return entries


def parse_scientist_resource_page(content_type: str, url: str, soup: BeautifulSoup) -> list[dict[str, Any]]:
    entries: list[dict[str, Any]] = []
    seen_local: set[str] = set()
    for text, link, _a in _anchor_candidates(soup, url):
        if _is_nav_link(link) or not text:
            continue
        host = urlparse(link).netloc.lower()
        path = urlparse(link).path.lower()
        # Skip person biography pages; keep writings/books/papers.
        if "wikipedia.org" in host and "/wiki/" in path:
            # Keep theorem/topic pages that are clearly writings, skip person bios heuristically
            # by requiring the anchor text look like a work title (has spaces / longer).
            if len(text.split()) < 3 and not link.lower().endswith(".pdf"):
                continue
        e = _blank_entry(
            content_type=content_type,
            source_page=url,
            title=text[:300],
            site_url=link,
            doi=extract_doi(link),
            notes="scientist_writing_or_book",
        )
        if e["id"] in seen_local:
            continue
        seen_local.add(e["id"])
        entries.append(e)
    return entries


def parse_source_page(content_type: str, url: str, parse_mode: str) -> list[dict[str, Any]]:
    log(f"Parsing [{content_type}/{parse_mode}] {url}")
    r = get(url)
    if not r or r.status_code != 200:
        log(f"  failed to fetch page: {url}")
        return []
    soup = BeautifulSoup(r.content, "html.parser")
    if parse_mode == "pdf_citation":
        entries = parse_pdf_citation_page(content_type, url, soup)
    elif parse_mode == "inline_literature":
        entries = parse_inline_literature_page(content_type, url, soup)
    elif parse_mode == "external_article":
        entries = parse_external_article_page(content_type, url, soup)
    elif parse_mode == "media":
        entries = parse_media_page(content_type, url, soup)
    elif parse_mode == "named_pdf":
        entries = parse_named_pdf_page(content_type, url, soup)
    elif parse_mode == "scientist_resource":
        entries = parse_scientist_resource_page(content_type, url, soup)
    else:
        log(f"  unknown parse_mode {parse_mode}")
        entries = []
    log(f"  found {len(entries)} entries")
    return entries


def _merge_progress(new: dict[str, Any], old: dict[str, Any]) -> dict[str, Any]:
    # Always preserve fetch progress from an existing record.
    for key in (
        "status",
        "format",
        "local_path",
        "resolved_url",
        "citation_depth",
        "discovery_parent",
        "discovery_source",
        "access_state",
    ):
        if old.get(key) is not None and old.get(key) != "":
            new[key] = old[key]
    # Metadata resolved from PubMed beats the link text the site page was parsed from.
    if old.get("pmid"):
        for key in ("pmid", "title", "doi", "year", "authors", "link_text"):
            if old.get(key):
                new[key] = old[key]
    old_notes = (old.get("notes") or "").strip()
    new_notes = (new.get("notes") or "").strip()
    if old_notes:
        if not new_notes:
            new["notes"] = old_notes
        elif old_notes != new_notes and new_notes not in old_notes:
            new["notes"] = f"{old_notes} | {new_notes}"
    return new


def build_checklist(manifest: dict[str, Any]) -> dict[str, Any]:
    existing_by_id = {e["id"]: e for e in manifest.get("entries", [])}
    existing_by_url = {
        (e.get("site_url") or "").rstrip("/").lower(): e
        for e in manifest.get("entries", [])
        if e.get("site_url")
    }
    existing_by_doi = {
        (e.get("doi") or "").lower().rstrip("/"): e
        for e in manifest.get("entries", [])
        if e.get("doi")
    }

    all_entries: list[dict[str, Any]] = []
    seen_ids: set[str] = set()
    for content_type, url, parse_mode in SOURCE_PAGES:
        sleep_polite(1.0)
        for e in parse_source_page(content_type, url, parse_mode):
            old = existing_by_id.get(e["id"])
            if not old and e.get("doi"):
                old = existing_by_doi.get(e["doi"].lower().rstrip("/"))
            if not old and e.get("site_url"):
                old = existing_by_url.get(e["site_url"].rstrip("/").lower())
            if old:
                e = _merge_progress(e, old)
            if e["id"] in seen_ids:
                continue
            seen_ids.add(e["id"])
            all_entries.append(e)

    # Keep prior entries not rediscovered only when they are not duplicates of a
    # freshly scraped row (match by doi / site_url / local_path).
    seen_dois = {(e.get("doi") or "").lower().rstrip("/") for e in all_entries if e.get("doi")}
    seen_urls = {(e.get("site_url") or "").rstrip("/").lower() for e in all_entries if e.get("site_url")}
    seen_paths = {(e.get("local_path") or "").replace("\\", "/").lower() for e in all_entries if e.get("local_path")}
    kept = 0
    for old in manifest.get("entries", []):
        if old.get("id") in seen_ids:
            continue
        doi = (old.get("doi") or "").lower().rstrip("/")
        url = (old.get("site_url") or "").rstrip("/").lower()
        path = (old.get("local_path") or "").replace("\\", "/").lower()
        if doi and doi in seen_dois:
            continue
        if url and url in seen_urls:
            continue
        if path and path in seen_paths:
            continue
        is_citation_node = (
            (old.get("content_type") in {"cited_paper", "cited_unresolved"})
            or (old.get("discovery_source") in {"openalex", "openalex_citation"})
            or (isinstance(old.get("citation_depth"), int) and old.get("citation_depth", 0) > 0)
            or str(old.get("id") or "").startswith("openalex:")
        )
        if (
            is_citation_node
            or old.get("local_path")
            or old.get("status") not in {None, "", "pending"}
        ):
            if "content_type" not in old:
                old["content_type"] = old.get("category") or "papers"
            all_entries.append(old)
            seen_ids.add(old["id"])
            if doi:
                seen_dois.add(doi)
            if url:
                seen_urls.add(url)
            if path:
                seen_paths.add(path)
            kept += 1

    manifest["entries"] = all_entries
    save_manifest(manifest)
    log(f"Checklist size: {len(all_entries)} (kept {kept} prior orphans)")
    return manifest


def is_pdf_bytes(data: bytes) -> bool:
    # Some servers omit the subtype digit briefly; accept any %PDF header.
    return data[:4] == b"%PDF"


def is_html_bytes(data: bytes) -> bool:
    sample = data[:200].lstrip().lower()
    return sample.startswith(b"<!doctype") or sample.startswith(b"<html") or b"<html" in sample


def looks_paywalled_html(text: str) -> bool:
    t = text.lower()
    signals = [
        "purchase this article",
        "buy this article",
        "access denied",
        "please enable javascript",
        "sign in to access",
        "log in to continue",
        "get access",
        "subscribe to read",
        "institutional login",
    ]
    return any(s in t for s in signals)


def base_name(entry: dict[str, Any]) -> str:
    year = entry.get("year") or "0000"
    return f"{year}{first_author(entry.get('authors', ''))}{short_title(entry.get('title', ''))}"[:120]


def target_dir(entry: dict[str, Any]) -> Path:
    return PAPERS_DIR


# -------------------- discovery helpers --------------------


def unpaywall_oa(doi: str) -> list[dict[str, str]]:
    if not doi:
        return []
    url = f"https://api.unpaywall.org/v2/{quote(doi)}?email={UNPAYWALL_EMAIL}"
    sleep_polite(0.4)
    r = get(url)
    if not r or r.status_code != 200:
        return []
    try:
        data = r.json()
    except Exception:
        return []
    locs = []
    best = data.get("best_oa_location") or {}
    for loc in [best] + (data.get("oa_locations") or []):
        if not loc:
            continue
        pdf = loc.get("url_for_pdf") or ""
        landing = loc.get("url") or ""
        if pdf or landing:
            locs.append(
                {
                    "pdf": pdf,
                    "url": landing,
                    "host": loc.get("host_type") or "",
                    "version": loc.get("version") or "",
                }
            )
    return locs


def openalex_oa(doi: str) -> list[dict[str, str]]:
    if not doi:
        return []
    url = f"https://api.openalex.org/works/doi:{quote(doi)}"
    sleep_polite(0.3)
    r = get(url)
    if not r or r.status_code != 200:
        return []
    try:
        data = r.json()
    except Exception:
        return []
    locs = []
    primary = data.get("primary_location") or {}
    for loc in [primary] + (data.get("locations") or []):
        if not loc:
            continue
        pdf = (loc.get("pdf_url") or "") if isinstance(loc, dict) else ""
        landing = (loc.get("landing_page_url") or "") if isinstance(loc, dict) else ""
        if pdf or landing:
            locs.append({"pdf": pdf, "url": landing, "host": "openalex", "version": ""})
    # also open_access.oa_url
    oa = data.get("open_access") or {}
    if oa.get("oa_url"):
        locs.append({"pdf": "", "url": oa["oa_url"], "host": "openalex", "version": ""})
    return locs


MIN_SEARCH_TITLE_WORDS = 4


def _title_words(title: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", html_lib.unescape(title or "").lower())


def searchable_title(title: str) -> bool:
    """Link text like "pursuing" or "Lab Members" is not a title worth searching indexes for."""
    return len(_title_words(title)) >= MIN_SEARCH_TITLE_WORDS


def titles_match(a: str, b: str, threshold: float = 0.85) -> bool:
    wa, wb = _title_words(a), _title_words(b)
    if not wa or not wb:
        return False
    sa, sb = " ".join(wa), " ".join(wb)
    if sa.startswith(sb) or sb.startswith(sa):
        return min(len(sa), len(sb)) >= 25
    return difflib.SequenceMatcher(None, sa, sb).ratio() >= threshold


PUBMED_ID_RE = re.compile(r"(?:pubmed(?:\.ncbi\.nlm\.nih\.gov)?/|[?&](?:term|list_uids)=)(\d{5,9})", re.I)


def pubmed_metadata(pmid: str) -> dict[str, str]:
    url = f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={pmid}&retmode=json"
    sleep_polite(0.4)
    r = get(url)
    if not r or r.status_code != 200:
        return {}
    try:
        rec = r.json()["result"][pmid]
    except Exception:
        return {}
    doi = next((a.get("value", "") for a in rec.get("articleids", []) if a.get("idtype") == "doi"), "")
    year = (re.search(r"\d{4}", rec.get("pubdate") or "") or [""])[0]
    authors = ", ".join(a.get("name", "") for a in rec.get("authors", []) if a.get("name"))
    return {
        "pmid": pmid,
        "title": (rec.get("title") or "").rstrip("."),
        "doi": doi.lower(),
        "year": year,
        "authors": authors,
        "journal": rec.get("fulljournalname") or rec.get("source") or "",
    }


def enrich_from_pubmed(entry: dict[str, Any]) -> bool:
    """Replace link-text titles with real PubMed metadata when the site link is a PubMed record."""
    m = PUBMED_ID_RE.search(entry.get("site_url") or "")
    if not m or entry.get("doi"):
        return False
    meta = pubmed_metadata(m.group(1))
    if not meta.get("title"):
        return False
    old = entry.get("title") or ""
    entry["title"] = meta["title"]
    for f in ("doi", "year", "authors"):
        if meta.get(f) and not entry.get(f):
            entry[f] = meta[f]
    entry["pmid"] = meta["pmid"]
    if old and old != meta["title"]:
        entry["link_text"] = old
    log(f"  pubmed {meta['pmid']}: {meta['title'][:80]}")
    return True


def europepmc_record(doi: str = "", title: str = "") -> dict[str, Any]:
    if doi:
        q = f'DOI:"{doi}"'
    elif searchable_title(title):
        q = f'TITLE:"{title[:120]}" AND AUTHOR:Levin'
    else:
        return {}
    url = (
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
        f"?query={quote(q)}&format=json&pageSize=5"
    )
    sleep_polite(0.4)
    r = get(url)
    if not r or r.status_code != 200:
        return {}
    try:
        results = r.json().get("resultList", {}).get("result", [])
    except Exception:
        return {}
    if not results:
        return {}
    if doi:
        for res in results:
            if (res.get("doi") or "").lower() == doi.lower():
                return res
        return {}
    for res in results:
        if titles_match(title, res.get("title") or ""):
            return res
    return {}


def arxiv_search(doi: str = "", title: str = "") -> dict[str, str]:
    clauses = []
    if doi:
        clauses.append(f'doi:"{doi}"')
    if searchable_title(title):
        words = " ".join(re.findall(r"[A-Za-z0-9]+", title)[:10])
        clauses.append(f'ti:"{words}"')
    if not clauses:
        return {}
    for clause in clauses:
        url = (
            "https://export.arxiv.org/api/query?"
            f"search_query={quote(clause)}&start=0&max_results=3"
        )
        sleep_polite(0.5)
        r = get(url)
        if not r or r.status_code != 200:
            continue
        for aid, paper_title in arxiv_feed_entries(r.text):
            # arXiv search is fuzzy; accept a hit only if it is the same work.
            if title and not titles_match(title, paper_title):
                continue
            if not title and not clause.startswith("doi:"):
                continue
            return {
                "arxiv_id": aid,
                "abs": f"https://arxiv.org/abs/{aid}",
                "pdf": f"https://arxiv.org/pdf/{aid}.pdf",
                "source": f"https://arxiv.org/e-print/{aid}",
                "title": paper_title,
            }
    return {}


def arxiv_feed_entries(xml: str) -> list[tuple[str, str]]:
    out = []
    for block in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
        m_id = re.search(r"<id>https?://arxiv\.org/abs/([^<]+)</id>", block)
        m_title = re.search(r"<title>(.*?)</title>", block, re.S)
        if m_id:
            out.append((m_id.group(1).strip(), re.sub(r"\s+", " ", html_lib.unescape(m_title.group(1) if m_title else "")).strip()))
    return out


def arxiv_title(arxiv_id: str) -> str:
    base = re.sub(r"v\d+$", "", arxiv_id)
    sleep_polite(0.5)
    r = get(f"https://export.arxiv.org/api/query?id_list={quote(base)}")
    if not r or r.status_code != 200:
        return ""
    entries = arxiv_feed_entries(r.text)
    return entries[0][1] if entries else ""


def biorxiv_from_doi(doi: str) -> dict[str, str]:
    if not doi:
        return {}
    # bioRxiv / medRxiv content API
    for server in ("biorxiv", "medrxiv"):
        url = f"https://api.biorxiv.org/details/{server}/{quote(doi)}"
        sleep_polite(0.4)
        r = get(url)
        if not r or r.status_code != 200:
            continue
        try:
            collection = r.json().get("collection") or []
        except Exception:
            continue
        if not collection:
            continue
        item = collection[-1]
        pdf = item.get("pdf") or ""
        if not pdf and item.get("doi"):
            pdf = f"https://www.{server}.org/content/{item['doi']}v{item.get('version', '1')}.full.pdf"
        return {
            "pdf": pdf,
            "url": f"https://www.{server}.org/content/{item.get('doi', doi)}",
            "server": server,
        }
    return {}


def collect_candidate_urls(entry: dict[str, Any]) -> list[dict[str, str]]:
    """Return prioritized candidate locations with hints."""
    doi = entry.get("doi") or ""
    title = entry.get("title") or ""
    site = entry.get("site_url") or ""
    cands: list[dict[str, str]] = []

    def add(kind: str, url: str, extra: Optional[dict] = None):
        if not url:
            return
        item = {"kind": kind, "url": url}
        if extra:
            item.update(extra)
        # dedupe by url
        if any(c["url"] == url for c in cands):
            return
        cands.append(item)

    # Direct site link first (may be publisher landing or PDF)
    add("site", site)
    for pdf_guess in guess_publisher_pdf_urls(site):
        add("oa_pdf", pdf_guess, {"host": "publisher_guess"})

    # arXiv from site URL or search
    m = ARXIV_RE.search(site)
    if m:
        aid = m.group(1)
        add("arxiv_source", f"https://arxiv.org/e-print/{aid}", {"arxiv_id": aid})
        add("arxiv_pdf", f"https://arxiv.org/pdf/{aid}.pdf", {"arxiv_id": aid})
    ax = arxiv_search(doi=doi, title=title)
    if ax:
        add("arxiv_source", ax["source"], {"arxiv_id": ax["arxiv_id"]})
        add("arxiv_pdf", ax["pdf"], {"arxiv_id": ax["arxiv_id"]})

    # Europe PMC
    epmc = europepmc_record(doi=doi, title=title)
    if epmc:
        pmcid = epmc.get("pmcid") or ""
        if pmcid:
            add("pmc_xml", f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML", {"pmcid": pmcid})
            add("pmc_pdf", f"https://www.ncbi.nlm.nih.gov/pmc/articles/{pmcid}/pdf/", {"pmcid": pmcid})
        if epmc.get("fullTextUrlList"):
            urls = epmc["fullTextUrlList"].get("fullTextUrl") or []
            if isinstance(urls, dict):
                urls = [urls]
            for u in urls:
                add("epmc", u.get("url", ""), {"availability": u.get("availability", "")})

    # Unpaywall + OpenAlex
    for loc in unpaywall_oa(doi) + openalex_oa(doi):
        add("oa_pdf", loc.get("pdf") or "", {"host": loc.get("host", "")})
        add("oa_landing", loc.get("url") or "", {"host": loc.get("host", "")})

    # bioRxiv / medRxiv
    bx = biorxiv_from_doi(doi)
    if bx:
        add("preprint_pdf", bx.get("pdf") or "", {"server": bx.get("server", "")})
        add("preprint_landing", bx.get("url") or "", {"server": bx.get("server", "")})

    return cands


# -------------------- fetchers by format --------------------


def save_bytes(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def try_arxiv_latex(entry: dict[str, Any], url: str, arxiv_id: str = "") -> Optional[str]:
    r = get(url)
    if not r or r.status_code != 200:
        return None
    data = r.content
    if is_html_bytes(data) or is_pdf_bytes(data):
        return None
    # arXiv source is often tar.gz or bare .tex / .gz
    dest_dir = target_dir(entry) / f"{base_name(entry)}Latex"
    if dest_dir.exists():
        # already have something
        entry["local_path"] = str(dest_dir.relative_to(ROOT))
        return "latex"
    dest_dir.mkdir(parents=True, exist_ok=True)
    # try tar
    try:
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:*") as tar:
            tar.extractall(dest_dir)
        entry["local_path"] = str(dest_dir.relative_to(ROOT))
        entry["resolved_url"] = url
        entry["notes"] = f"arxiv_id={arxiv_id}" if arxiv_id else entry.get("notes", "")
        return "latex"
    except tarfile.ReadError:
        pass
    # gzip single file or plain tex
    out = dest_dir / ("source.gz" if data[:2] == b"\x1f\x8b" else "source.tex")
    save_bytes(out, data)
    # if gz, try decompress name
    if out.suffix == ".gz":
        import gzip

        try:
            raw = gzip.decompress(data)
            tex = dest_dir / "main.tex"
            save_bytes(tex, raw)
        except OSError:
            pass
    entry["local_path"] = str(dest_dir.relative_to(ROOT))
    entry["resolved_url"] = url
    return "latex"


def try_pmc_xml(entry: dict[str, Any], url: str) -> Optional[str]:
    r = get(url)
    if not r or r.status_code != 200:
        return None
    text = r.text
    if "<article" not in text.lower() and "<pmc-articleset" not in text.lower():
        return None
    if looks_paywalled_html(text) and "<body" not in text.lower():
        return None
    path = target_dir(entry) / f"{base_name(entry)}.xml"
    path.write_text(text, encoding="utf-8")
    entry["local_path"] = str(path.relative_to(ROOT))
    entry["resolved_url"] = url
    return "xml"


def html_to_markdown(soup: BeautifulSoup) -> str:
    # Remove chrome
    for tag in soup(["script", "style", "nav", "footer", "header", "aside", "noscript"]):
        tag.decompose()
    article = (
        soup.find("article")
        or soup.find(attrs={"class": re.compile(r"(article|fulltext|content|main)", re.I)})
        or soup.find("main")
        or soup.body
        or soup
    )
    parts: list[str] = []
    for el in article.find_all(["h1", "h2", "h3", "h4", "h5", "h6", "p", "li"]):
        t = el.get_text(" ", strip=True)
        if not t or len(t) < 2:
            continue
        if el.name.startswith("h"):
            level = int(el.name[1])
            parts.append("#" * level + " " + t)
        elif el.name == "li":
            parts.append(f"- {t}")
        else:
            parts.append(t)
    md = "\n\n".join(parts)
    md = re.sub(r"\n{3,}", "\n\n", md).strip()
    return md


def try_markdown_from_html(entry: dict[str, Any], url: str) -> Optional[str]:
    r = get(url)
    if not r or r.status_code != 200:
        return None
    ctype = (r.headers.get("Content-Type") or "").lower()
    if "pdf" in ctype or is_pdf_bytes(r.content):
        return None
    text = r.text
    if looks_paywalled_html(text) and len(text) < 5000:
        return None
    soup = BeautifulSoup(r.content, "html.parser")
    md = html_to_markdown(soup)
    # Require substantial body text (abstract-only pages are too short).
    # Interviews / essays may be a bit shorter than full papers.
    min_len = 800 if (entry.get("content_type") in {"print_interview", "scientist_writing", "popular_press"}) else 1200
    if len(md) < min_len:
        return None
    # Avoid saving pure chrome/paywall shells
    if looks_paywalled_html(md) and "abstract" not in md.lower():
        return None
    path = target_dir(entry) / f"{base_name(entry)}.md"
    path.write_text(md, encoding="utf-8")
    entry["local_path"] = str(path.relative_to(ROOT))
    entry["resolved_url"] = url
    return "markdown"


def try_pdf(entry: dict[str, Any], url: str) -> Optional[str]:
    r = get(url)
    if not r or r.status_code != 200:
        return None
    data = r.content
    # Sometimes landing pages; follow meta refresh / pdf link lightly
    if not is_pdf_bytes(data):
        ctype = (r.headers.get("Content-Type") or "").lower()
        if "html" in ctype or is_html_bytes(data):
            soup = BeautifulSoup(data, "html.parser")
            # common PDF anchors
            pdf_link = None
            for a in soup.find_all("a", href=True):
                href = a["href"]
                label = (a.get_text() or "").lower()
                if href.lower().endswith(".pdf") or "pdf" in label:
                    pdf_link = urljoin(url, href)
                    break
            if not pdf_link:
                # meta citation_pdf_url
                meta = soup.find("meta", attrs={"name": "citation_pdf_url"})
                if meta and meta.get("content"):
                    pdf_link = meta["content"]
            if pdf_link:
                sleep_polite(0.5)
                r2 = get(pdf_link)
                if r2 and r2.status_code == 200 and is_pdf_bytes(r2.content):
                    data = r2.content
                    url = pdf_link
                else:
                    return None
            else:
                return None
        else:
            return None
    if not is_pdf_bytes(data):
        return None
    if len(data) < 2000:
        return None
    path = target_dir(entry) / f"{base_name(entry)}.pdf"
    save_bytes(path, data)
    entry["local_path"] = str(path.relative_to(ROOT))
    entry["resolved_url"] = url
    return "pdf"


def attempt_candidate(entry: dict[str, Any], cand: dict[str, str]) -> Optional[str]:
    kind = cand.get("kind", "")
    url = cand.get("url", "")
    if not url:
        return None

    # Format preference applied within candidate type
    if kind == "arxiv_source":
        fmt = try_arxiv_latex(entry, url, cand.get("arxiv_id", ""))
        if fmt:
            return fmt
        return None

    if kind == "pmc_xml":
        return try_pmc_xml(entry, url)

    # Prefer markdown from OA landings before PDF when HTML
    if kind in {"oa_landing", "preprint_landing", "epmc", "site"}:
        # Try XML if URL looks like xml
        if "fullTextXML" in url or url.lower().endswith(".xml"):
            fmt = try_pmc_xml(entry, url)
            if fmt:
                return fmt
        fmt = try_markdown_from_html(entry, url)
        if fmt:
            return fmt
        fmt = try_pdf(entry, url)
        if fmt:
            return fmt
        return None

    if kind in {"oa_pdf", "preprint_pdf", "arxiv_pdf", "pmc_pdf", "site"}:
        # site already handled above if duplicated; pdf-ish kinds:
        if kind == "site":
            return None
        # If arxiv pdf, still prefer latex attempted separately
        fmt = try_pdf(entry, url)
        if fmt:
            return fmt
        return None

    # Generic fallback
    fmt = try_markdown_from_html(entry, url)
    if fmt:
        return fmt
    return try_pdf(entry, url)


def _succeed(entry: dict[str, Any], fmt: str, url: str, note: str = "") -> dict[str, Any]:
    entry["status"] = fmt
    entry["format"] = fmt
    if note:
        entry["notes"] = ((entry.get("notes") or "") + " " + note).strip()
    log(f"  OK {fmt} <- {url[:100]}")
    return entry


COMMERCIAL_HOSTS = (
    "amazon.",
    "amzn.",
    "goodreads.com",
    "play.google.com",
    "books.google.",
)


MEDIA_HOSTS = (
    "youtube.com",
    "youtu.be",
    "vimeo.com",
    "spotify.com",
    "soundcloud.com",
    "podcasts.apple.com",
    "mixcloud.com",
    "libsyn.com",
    "captivate.fm",
    "pod.link",
)


FETCH_PRIORITY = [
    "protocol",
    "print_interview",
    "editorial",
    "science_for_public",
    "popular_press",
    "student_undergrad",
    "student_graduate",
    "preprint",
    "peer_reviewed",
    "research",
    "scientist_writing",
    "audio_video",
]


def _host(url: str) -> str:
    try:
        return (urlparse(url).netloc or "").lower()
    except Exception:
        return ""


def fetch_entry(entry: dict[str, Any]) -> dict[str, Any]:
    if entry.get("status") in {"latex", "xml", "markdown", "pdf"} and entry.get("local_path"):
        path = ROOT / entry["local_path"]
        if path.exists():
            return entry  # already done

    content_type = entry.get("content_type") or entry.get("category") or ""
    log(f"\n[{content_type}|{entry.get('year') or '?'}] {entry.get('title', '')[:90]}")
    doi = entry.get("doi") or ""
    title = entry.get("title") or ""
    site = entry.get("site_url") or ""
    host = _host(site)

    # Audio/video: do not hammer OA APIs; mark for transcript capture later.
    if content_type == "audio_video" or any(h in host for h in MEDIA_HOSTS):
        entry["status"] = "needs_transcript"
        entry["notes"] = (
            ((entry.get("notes") or "") + " | media_link; capture transcript/text when available")
            .strip(" |")
        )
        log("  SKIP needs_transcript (media)")
        return entry

    # Commercial book storefronts cannot be scraped as full text.
    if any(h in host for h in COMMERCIAL_HOSTS):
        entry["status"] = "unavailable_commercial"
        entry["notes"] = (
            ((entry.get("notes") or "") + " | commercial_storefront; no free full text")
            .strip(" |")
        )
        log("  SKIP unavailable_commercial")
        return entry

    if enrich_from_pubmed(entry):
        doi = entry.get("doi") or ""
        title = entry.get("title") or ""

    # Stage A: cheap local guesses from the site link (no API)
    stage_a: list[dict[str, str]] = []
    if site:
        # Direct PDFs first (protocols / hosted PDFs)
        if site.lower().endswith(".pdf"):
            stage_a.append({"kind": "oa_pdf", "url": site, "host": "direct_pdf"})
        stage_a.append({"kind": "site", "url": site})
        m = ARXIV_RE.search(site)
        if m:
            aid = m.group(1)
            stage_a.append({"kind": "arxiv_source", "url": f"https://arxiv.org/e-print/{aid}", "arxiv_id": aid})
            stage_a.append({"kind": "arxiv_pdf", "url": f"https://arxiv.org/pdf/{aid}.pdf", "arxiv_id": aid})
        for pdf_guess in guess_publisher_pdf_urls(site):
            stage_a.append({"kind": "oa_pdf", "url": pdf_guess, "host": "publisher_guess"})

    for cand in stage_a:
        sleep_polite(0.4)
        if cand["kind"] == "arxiv_source":
            fmt = try_arxiv_latex(entry, cand["url"], cand.get("arxiv_id", ""))
        elif cand["kind"] in {"oa_pdf", "arxiv_pdf"}:
            fmt = try_pdf(entry, cand["url"])
        else:
            fmt = attempt_candidate(entry, cand)
        if fmt:
            return _succeed(entry, fmt, cand["url"], "stage=site")

    # Interviews / scientist pages: HTML capture is enough; skip OA APIs if site failed.
    if content_type in {"print_interview", "protocol"} and site:
        entry["status"] = "failed"
        entry["notes"] = (
            ((entry.get("notes") or "") + " | direct_site_fetch_failed").strip(" |")
        )
        log(f"  FAIL {entry['status']}")
        return entry

    # Stage B: OA indexes + preprint search (when site link insufficient)
    log("  searching OA/preprint indexes...")
    cands = collect_candidate_urls(entry)
    log(f"  candidates: {len(cands)}")

    for kind_group, kinds in [
        ("latex", {"arxiv_source"}),
        ("xml", {"pmc_xml"}),
        ("html", {"oa_landing", "preprint_landing", "epmc", "site"}),
        ("pdf", {"oa_pdf", "preprint_pdf", "arxiv_pdf", "pmc_pdf", "site"}),
    ]:
        for cand in cands:
            kind = cand.get("kind", "")
            url = cand.get("url") or ""
            if kind not in kinds and not (kind_group == "xml" and "fullTextXML" in url):
                continue
            # skip URLs already tried in stage A
            if url == site or url in {c["url"] for c in stage_a}:
                continue
            sleep_polite(0.5)
            if kind_group == "pdf" or kind in {"oa_pdf", "preprint_pdf", "arxiv_pdf", "pmc_pdf"}:
                fmt = try_pdf(entry, url) if kind != "site" else attempt_candidate(entry, cand)
            else:
                fmt = attempt_candidate(entry, cand)
            if fmt:
                return _succeed(entry, fmt, url, f"stage=oa/{kind}")

    if doi or site:
        entry["status"] = "paywalled"
        entry["notes"] = (
            "no open LaTeX/XML/HTML/PDF found via site, Unpaywall, OpenAlex, "
            "EuropePMC, arXiv, bioRxiv/medRxiv"
        )
    else:
        entry["status"] = "failed"
        entry["notes"] = "insufficient identifiers"
    log(f"  FAIL {entry['status']}")
    return entry


def write_report(manifest: dict[str, Any]) -> None:
    entries = manifest.get("entries", [])
    counts: dict[str, int] = {}
    by_year: dict[str, dict[str, int]] = {}
    for e in entries:
        st = e.get("status") or "pending"
        counts[st] = counts.get(st, 0) + 1
        y = e.get("year") or "unknown"
        by_year.setdefault(y, {})
        by_year[y][st] = by_year[y].get(st, 0) + 1

    obtained = sum(counts.get(k, 0) for k in ("latex", "xml", "markdown", "pdf"))
    lines = [
        "# Levin archive coverage report",
        "",
        f"Total entries: {len(entries)}",
        f"Obtained: {obtained}",
        "",
        "## By status",
    ]
    for k in sorted(counts):
        lines.append(f"- {k}: {counts[k]}")
    lines.append("")
    lines.append("## Gaps (paywalled / failed)")
    for e in entries:
        if e.get("status") in {"paywalled", "failed"}:
            lines.append(
                f"- ({e.get('year')}) {e.get('title', '')[:100]} | doi={e.get('doi','')} | {e.get('status')}"
            )
    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")
    log(f"Wrote {REPORT_PATH}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--build-only", action="store_true", help="Only build/refresh checklist")
    parser.add_argument("--skip-refresh", action="store_true", help="Do not re-parse Levin site pages")
    parser.add_argument("--limit", type=int, default=0, help="Max entries to fetch this run (0=all)")
    parser.add_argument("--offset", type=int, default=0, help="Skip first N pending entries")
    parser.add_argument(
        "--category",
        default="all",
        help="Filter pending fetch by content_type/category (default: all)",
    )
    parser.add_argument(
        "--retry-failed",
        action="store_true",
        help="Also retry paywalled/failed entries (default: only status=pending)",
    )
    parser.add_argument("--ids", default="", help="Comma-separated manifest entry ids to (re)fetch only")
    parser.add_argument(
        "--max-citation-fetch-depth",
        type=int,
        default=3,
        help="Skip pending citation-graph entries deeper than this level (default: 3).",
    )
    args = parser.parse_args()

    ARCHIVE.mkdir(exist_ok=True)
    PAPERS_DIR.mkdir(exist_ok=True)

    manifest = load_manifest()
    if not manifest.get("entries"):
        manifest = build_checklist(manifest)
    elif not args.skip_refresh:
        log("Refreshing checklist while preserving progress...")
        manifest = build_checklist(manifest)
    else:
        log(f"Using existing checklist ({len(manifest.get('entries', []))} entries)")

    if args.build_only:
        write_report(manifest)
        return

    retry_statuses = {"pending"}
    if args.retry_failed:
        retry_statuses |= {"failed", "paywalled"}
    pending = [
        e
        for e in manifest["entries"]
        if e.get("status") in retry_statuses
        or (
            e.get("status") in {"latex", "xml", "markdown", "pdf"}
            and e.get("local_path")
            and not (ROOT / e["local_path"]).exists()
        )
    ]
    pending = [
        e
        for e in pending
        if not (
            isinstance(e.get("citation_depth"), int)
            and e.get("citation_depth", 0) > args.max_citation_fetch_depth
            and e.get("content_type") in {"cited_paper", "cited_unresolved"}
            and e.get("status") in retry_statuses
        )
    ]
    if args.ids:
        wanted = {i.strip() for i in args.ids.split(",") if i.strip()}
        pending = [e for e in manifest["entries"] if e.get("id") in wanted]
    if args.category != "all":
        pending = [
            e
            for e in pending
            if e.get("content_type") == args.category or e.get("category") == args.category
        ]

    # Prefer high-yield / direct sources before OA-API-heavy paper recovery.
    rank = {ct: i for i, ct in enumerate(FETCH_PRIORITY)}
    pending.sort(
        key=lambda e: (
            rank.get(e.get("content_type") or e.get("category") or "", 99),
            e.get("year") or "0000",
            e.get("title") or "",
        )
    )

    pending = pending[args.offset :]
    if args.limit:
        pending = pending[: args.limit]

    log(f"Fetching {len(pending)} entries...")
    by_ct = {}
    for e in pending:
        ct = e.get("content_type") or e.get("category") or "?"
        by_ct[ct] = by_ct.get(ct, 0) + 1
    log("Queue: " + ", ".join(f"{k}={v}" for k, v in by_ct.items()))

    done = 0
    for e in pending:
        fetch_entry(e)
        done += 1
        # persist after each item
        save_manifest(manifest)
        if done % 10 == 0:
            write_report(manifest)

    write_report(manifest)
    log("Done.")


if __name__ == "__main__":
    main()
