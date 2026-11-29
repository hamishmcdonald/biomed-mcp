#!/usr/bin/env python3
"""
Build a local archive of Michael Levin publications.

Format preference: LaTeX (arXiv source) -> JATS XML (PMC) -> Markdown (OA HTML) -> PDF.
If the site/publisher link is paywalled, search Unpaywall, OpenAlex, Europe PMC,
arXiv, and bioRxiv for a free copy / preprint before marking unmet.
"""

from __future__ import annotations

import argparse
import html as html_lib
import json
import re
import time
import tarfile
import io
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

# All text sources land in papers/ (journal articles, editorials, popular, preprints).
PUBLICATION_PAGES = [
    ("papers", "https://drmichaellevin.org/publications/"),
    ("papers", "https://drmichaellevin.org/publications/editorials.html"),
    ("papers", "https://drmichaellevin.org/publications/sciforpublic.html"),
    ("papers", "https://drmichaellevin.org/publications/preprints.html"),
    ("papers", "https://drmichaellevin.org/publications/popular.html"),
]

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
    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")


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
    key = f"{year}|{authors[:60]}|{title[:80]}|{link}"
    return "hash:" + str(abs(hash(key)))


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


def parse_publication_page(category: str, url: str) -> list[dict[str, Any]]:
    log(f"Parsing {url}")
    r = get(url)
    if not r or r.status_code != 200:
        log(f"  failed to fetch page: {url}")
        return []
    soup = BeautifulSoup(r.content, "html.parser")
    entries: list[dict[str, Any]] = []
    seen_local = set()

    for a in soup.find_all("a", href=True):
        label = (a.get_text() or "").strip().lower()
        href = a["href"].strip()
        if label != "pdf" and not href.lower().endswith(".pdf") and "/pdf" not in href.lower():
            # Still accept common publisher article links labeled PDF on this site
            if label != "pdf":
                continue
        parent = a.find_parent(["p", "li", "div", "td", "tr"])
        if not parent:
            continue
        block = parent.get_text(" ", strip=True)
        meta = parse_citation_block(block)
        link = urljoin(url, href)
        doi = meta["doi"] or extract_doi(link) or extract_doi(block)
        eid = entry_id(meta["year"], meta["authors"], meta["title"], doi, link)
        if eid in seen_local:
            continue
        seen_local.add(eid)
        entries.append(
            {
                "id": eid,
                "category": category,
                "year": meta["year"],
                "authors": meta["authors"],
                "title": meta["title"],
                "doi": doi,
                "site_url": link,
                "source_page": url,
                "status": "pending",
                "format": None,
                "local_path": None,
                "resolved_url": None,
                "notes": "",
            }
        )
    log(f"  found {len(entries)} entries")
    return entries


def build_checklist(manifest: dict[str, Any]) -> dict[str, Any]:
    existing = {e["id"]: e for e in manifest.get("entries", [])}
    all_entries: list[dict[str, Any]] = []
    for category, url in PUBLICATION_PAGES:
        sleep_polite(1.0)
        for e in parse_publication_page(category, url):
            if e["id"] in existing:
                # keep progress fields, refresh bibliographic fields
                old = existing[e["id"]]
                e["status"] = old.get("status", "pending")
                e["format"] = old.get("format")
                e["local_path"] = old.get("local_path")
                e["resolved_url"] = old.get("resolved_url")
                e["notes"] = old.get("notes", "")
            all_entries.append(e)
    # Dedupe by id preserving order
    deduped = []
    seen = set()
    for e in all_entries:
        if e["id"] in seen:
            continue
        seen.add(e["id"])
        deduped.append(e)
    manifest["entries"] = deduped
    save_manifest(manifest)
    log(f"Checklist size: {len(deduped)}")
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


def europepmc_record(doi: str = "", title: str = "") -> dict[str, Any]:
    if doi:
        q = f'DOI:"{doi}"'
    elif title:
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
    # Prefer exact DOI match
    if doi:
        for res in results:
            if (res.get("doi") or "").lower() == doi.lower():
                return res
    return results[0]


def arxiv_search(doi: str = "", title: str = "") -> dict[str, str]:
    clauses = []
    if doi:
        clauses.append(f'doi:"{doi}"')
    if title:
        # short query
        words = " ".join(re.findall(r"[A-Za-z0-9]+", title)[:10])
        if words:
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
        # crude XML parse
        ids = re.findall(r"<id>https?://arxiv\.org/abs/([^<]+)</id>", r.text)
        titles = re.findall(r"<title>([^<]+)</title>", r.text)
        if not ids:
            continue
        # skip feed title
        paper_titles = titles[1:] if len(titles) > 1 else titles
        aid = ids[0].strip()
        return {
            "arxiv_id": aid,
            "abs": f"https://arxiv.org/abs/{aid}",
            "pdf": f"https://arxiv.org/pdf/{aid}.pdf",
            "source": f"https://arxiv.org/e-print/{aid}",
            "title": paper_titles[0].strip() if paper_titles else "",
        }
    return {}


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
    # Require substantial body text (abstract-only pages are too short)
    if len(md) < 1200:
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


def fetch_entry(entry: dict[str, Any]) -> dict[str, Any]:
    if entry.get("status") in {"latex", "xml", "markdown", "pdf"} and entry.get("local_path"):
        path = ROOT / entry["local_path"]
        if path.exists():
            return entry  # already done

    log(f"\n[{entry.get('year')}] {entry.get('title', '')[:90]}")
    doi = entry.get("doi") or ""
    title = entry.get("title") or ""
    site = entry.get("site_url") or ""

    # Stage A: cheap local guesses from the site link (no API)
    stage_a: list[dict[str, str]] = []
    if site:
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
    parser.add_argument("--category", choices=["papers", "all"], default="all")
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

    pending = [
        e
        for e in manifest["entries"]
        if e.get("status") in {"pending", "failed", "paywalled"}
        or (
            e.get("status") in {"latex", "xml", "markdown", "pdf"}
            and e.get("local_path")
            and not (ROOT / e["local_path"]).exists()
        )
    ]
    if args.category != "all":
        pending = [e for e in pending if e.get("category") == args.category]

    pending = pending[args.offset :]
    if args.limit:
        pending = pending[: args.limit]

    log(f"Fetching {len(pending)} entries...")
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
