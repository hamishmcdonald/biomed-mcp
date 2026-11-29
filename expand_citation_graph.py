#!/usr/bin/env python3
"""
Expand manifest entries through citation edges.

- Adds cited papers to manifest up to depth N (default 5).
- Uses OpenAlex references from DOI records.
- Keeps paywalled / unresolved items as metadata nodes.
- Persists cache + manifest incrementally for resumable long runs.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
from collections import deque
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote

import requests

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "levin_archive"
MANIFEST_PATH = ARCHIVE / "manifest.json"
CACHE_PATH = ARCHIVE / "openalex_cache.json"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json",
}

SESSION = requests.Session()
SESSION.headers.update(HEADERS)


def log(msg: str) -> None:
    print(str(msg), flush=True)


def sleep_polite(seconds: float = 0.2) -> None:
    time.sleep(seconds)


def load_json(path: Path, default: Any) -> Any:
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: Any) -> None:
    payload = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    last_err: Optional[Exception] = None
    for attempt in range(8):
        tmp = path.with_suffix(path.suffix + f".tmp{attempt}")
        try:
            with tmp.open("w", encoding="utf-8", newline="\n") as f:
                f.write(payload)
            tmp.replace(path)
            return
        except OSError as ex:
            last_err = ex
            time.sleep(0.3 * (attempt + 1))
    # final fallback write-in-place
    try:
        with path.open("w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
    except OSError:
        if last_err:
            raise last_err
        raise


def _first_author(work: dict[str, Any]) -> str:
    auth = work.get("authorships") or []
    if not auth:
        return ""
    person = (auth[0] or {}).get("author") or {}
    return person.get("display_name") or ""


def _site_url(work: dict[str, Any]) -> str:
    doi = (work.get("doi") or "").strip()
    if doi:
        if doi.startswith("http://") or doi.startswith("https://"):
            return doi
        return f"https://doi.org/{doi}"
    ids = work.get("ids") or {}
    return ids.get("openalex") or work.get("id") or ""


def _normalize_openalex_work_url(raw: str) -> str:
    s = (raw or "").strip()
    if not s:
        return ""
    if s.lower().startswith("openalex:"):
        s = s.split(":", 1)[1].strip()
    # https://openalex.org/works/W123 or https://openalex.org/W123
    if "openalex.org/" in s:
        tail = s.rstrip("/").split("/")[-1]
        if tail and tail[0] in "Ww" and tail[1:].isdigit():
            return f"https://openalex.org/works/{tail}"
        return s if s.startswith("http") else f"https://{s.lstrip('/')}"
    if s.lower().startswith("works/"):
        s = s.split("/", 1)[1]
    if len(s) > 1 and s[0] in "Ww" and s[1:].isdigit():
        return f"https://openalex.org/works/{s}"
    return ""


def _openalex_id_from_site_url(site_url: str) -> str:
    return _normalize_openalex_work_url(site_url)


def _entry_id(doi: str, site_url: str, year: str, title: str, author: str) -> str:
    if doi:
        return f"doi:{doi.lower().rstrip('/')}"
    base = f"{year}|{author[:60]}|{title[:80]}|{site_url}".encode("utf-8", "replace")
    return "hash:" + hashlib.md5(base).hexdigest()[:16]


def _blank_cited_entry(
    *,
    depth: int,
    parent_id: str,
    work: dict[str, Any],
    source: str,
) -> dict[str, Any]:
    doi = (work.get("doi") or "").lower().replace("https://doi.org/", "").rstrip("/")
    title = work.get("display_name") or "Untitled reference"
    year = str(work.get("publication_year") or "")
    author = _first_author(work)
    site_url = _site_url(work)
    oid = _entry_id(doi, site_url, year, title, author)
    return {
        "id": oid,
        "category": "cited_paper",
        "content_type": "cited_paper",
        "year": year,
        "authors": author,
        "title": title,
        "doi": doi,
        "site_url": site_url,
        "source_page": "citation_graph",
        "status": "pending",
        "format": None,
        "local_path": None,
        "resolved_url": None,
        "notes": f"discovered_via={source}",
        "citation_depth": depth,
        "discovery_parent": parent_id,
        "discovery_source": source,
        "access_state": "unknown",
    }


def _blank_openalex_placeholder(depth: int, parent_id: str, openalex_id: str) -> dict[str, Any]:
    site = _normalize_openalex_work_url(openalex_id) or openalex_id
    short = site.rstrip("/").split("/")[-1]
    return {
        "id": f"openalex:{short}",
        "category": "cited_paper",
        "content_type": "cited_paper",
        "year": "",
        "authors": "",
        "title": f"OpenAlex Work {short}",
        "doi": "",
        "site_url": site,
        "source_page": "citation_graph",
        "status": "pending",
        "format": None,
        "local_path": None,
        "resolved_url": None,
        "notes": "discovered_via=openalex_ref",
        "citation_depth": depth,
        "discovery_parent": parent_id,
        "discovery_source": "openalex_ref",
        "access_state": "unknown",
    }


def _cache_key_for_doi(doi: str) -> str:
    return "doi:" + doi.lower().rstrip("/")


def _cache_key_for_id(openalex_id: str) -> str:
    return "id:" + openalex_id.strip()


def fetch_openalex_work_by_doi(doi: str, cache: dict[str, Any]) -> Optional[dict[str, Any]]:
    if not doi:
        return None
    key = _cache_key_for_doi(doi)
    if key in cache:
        return cache[key]
    url = f"https://api.openalex.org/works/doi:{quote(doi)}"
    sleep_polite()
    try:
        r = SESSION.get(url, timeout=12)
    except requests.RequestException:
        cache[key] = None
        return None
    if r.status_code != 200:
        cache[key] = None
        return None
    try:
        work = r.json()
    except Exception:
        cache[key] = None
        return None
    cache[key] = work
    # Also store by id when available.
    wid = (work.get("id") or "").strip()
    if wid:
        cache[_cache_key_for_id(wid)] = work
    return work


def fetch_openalex_work_by_id(openalex_id: str, cache: dict[str, Any]) -> Optional[dict[str, Any]]:
    if not openalex_id:
        return None
    # Always query the API with the bare W-id. Passing full openalex.org URLs
    # (especially the older /works/ form) causes 404s / non-JSON responses.
    short = openalex_id.rstrip("/").split("/")[-1]
    if short.lower().startswith("openalex:"):
        short = short.split(":", 1)[1]
    key = _cache_key_for_id(short)
    alt_keys = [
        key,
        _cache_key_for_id(openalex_id),
        _cache_key_for_id(f"https://openalex.org/{short}"),
        _cache_key_for_id(f"https://openalex.org/works/{short}"),
    ]
    for k in alt_keys:
        if k in cache and cache[k] is not None:
            return cache[k]
    url = f"https://api.openalex.org/works/{quote(short)}"
    sleep_polite()
    try:
        r = SESSION.get(url, timeout=12)
    except requests.RequestException:
        cache[key] = None
        return None
    if r.status_code != 200:
        cache[key] = None
        return None
    try:
        work = r.json()
    except Exception:
        cache[key] = None
        return None
    cache[key] = work
    for k in alt_keys:
        cache[k] = work
    doi = (work.get("doi") or "").replace("https://doi.org/", "").strip().lower().rstrip("/")
    if doi:
        cache[_cache_key_for_doi(doi)] = work
    return work


def merge_depth_fields(entry: dict[str, Any], new_depth: int, parent_id: str, source: str) -> None:
    old_depth = entry.get("citation_depth")
    if old_depth is None or not isinstance(old_depth, int) or new_depth < old_depth:
        entry["citation_depth"] = new_depth
        entry["discovery_parent"] = parent_id
        entry["discovery_source"] = source
    if "access_state" not in entry:
        entry["access_state"] = "unknown"
    if "content_type" not in entry:
        entry["content_type"] = entry.get("category") or "cited_paper"


def enrich_entry_from_work(entry: dict[str, Any], work: dict[str, Any]) -> None:
    doi = (work.get("doi") or "").replace("https://doi.org/", "").lower().rstrip("/")
    if doi and not entry.get("doi"):
        entry["doi"] = doi
    if work.get("display_name"):
        entry["title"] = work["display_name"]
    if work.get("publication_year") and not entry.get("year"):
        entry["year"] = str(work["publication_year"])
    author = _first_author(work)
    if author and not entry.get("authors"):
        entry["authors"] = author
    sid = _site_url(work)
    if sid:
        entry["site_url"] = sid


def expand_manifest(max_depth: int, write_every: int, max_process: int = 0) -> None:
    manifest = load_json(MANIFEST_PATH, {"entries": [], "updated": None})
    cache = load_json(CACHE_PATH, {})
    entries: list[dict[str, Any]] = manifest.get("entries") or []

    by_id: dict[str, dict[str, Any]] = {e["id"]: e for e in entries if e.get("id")}
    by_doi: dict[str, dict[str, Any]] = {}
    for e in entries:
        doi = (e.get("doi") or "").lower().rstrip("/")
        if doi:
            by_doi[doi] = e
        if "citation_depth" not in e:
            e["citation_depth"] = 0
            e["discovery_source"] = e.get("discovery_source") or "seed"
            e["access_state"] = e.get("access_state") or "unknown"
    # Persist initial depth fields immediately so follow-up fetch filtering can use them.
    manifest["entries"] = entries
    write_json(MANIFEST_PATH, manifest)

    q: deque[tuple[str, int]] = deque()
    enqueued: set[tuple[str, int]] = set()
    for e in entries:
        eid = e.get("id")
        depth = e.get("citation_depth")
        if not eid:
            continue
        if isinstance(depth, int) and depth < max_depth and not e.get("citation_expanded"):
            item = (eid, depth)
            if item not in enqueued:
                q.append(item)
                enqueued.add(item)
    log(f"seed_queue={len(q)} entries={len(entries)} max_depth={max_depth}")

    processed = 0
    popped = 0
    added = 0
    while q:
        eid, depth = q.popleft()
        popped += 1
        if popped % 200 == 0:
            log(f"heartbeat popped={popped} processed={processed} added={added} queue={len(q)}")
        parent = by_id.get(eid)
        if not parent:
            continue
        if depth >= max_depth:
            continue
        if parent.get("citation_expanded"):
            continue
        doi = (parent.get("doi") or "").lower().rstrip("/")
        openalex_id = _openalex_id_from_site_url(parent.get("site_url") or "")
        if not openalex_id:
            openalex_id = _normalize_openalex_work_url(str(parent.get("id") or ""))
        if openalex_id and parent.get("site_url") != openalex_id:
            parent["site_url"] = openalex_id
        if not doi and not openalex_id:
            continue
        if max_process > 0 and processed >= max_process:
            log(f"stopping early at max_process={max_process} queue_remaining={len(q)+1}")
            q.appendleft((eid, depth))
            break
        work = fetch_openalex_work_by_doi(doi, cache) if doi else fetch_openalex_work_by_id(openalex_id, cache)
        processed += 1
        if not work:
            # Mark expanded to avoid endless retries on dead ids during resume.
            parent["citation_expanded"] = True
            continue
        enrich_entry_from_work(parent, work)
        # if DOI became available, index it
        nd = (parent.get("doi") or "").lower().rstrip("/")
        if nd:
            by_doi[nd] = parent
        refs = work.get("referenced_works") or []
        next_depth = depth + 1
        for rid in refs:
            short = rid.rstrip("/").split("/")[-1]
            existing = by_id.get(f"openalex:{short}")
            if not existing:
                candidate = _blank_openalex_placeholder(next_depth, eid, rid)
                entries.append(candidate)
                by_id[candidate["id"]] = candidate
                existing = candidate
                added += 1
            merge_depth_fields(existing, next_depth, eid, "openalex")
            if next_depth < max_depth and not existing.get("citation_expanded"):
                nxt = (existing["id"], next_depth)
                if nxt not in enqueued:
                    q.append(nxt)
                    enqueued.add(nxt)
        parent["citation_expanded"] = True

        if write_every > 0 and processed % write_every == 0:
            manifest["entries"] = entries
            write_json(MANIFEST_PATH, manifest)
            write_json(CACHE_PATH, cache)
            log(f"checkpoint processed={processed} added={added} total={len(entries)}")

    manifest["entries"] = entries
    manifest["updated"] = time.strftime("%Y-%m-%dT%H:%M:%S")
    write_json(MANIFEST_PATH, manifest)
    write_json(CACHE_PATH, cache)
    log(f"done processed={processed} added={added} total={len(entries)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-depth", type=int, default=5)
    parser.add_argument("--write-every", type=int, default=100)
    parser.add_argument(
        "--max-process",
        type=int,
        default=0,
        help="Stop after N OpenAlex fetches (0 = no limit). Useful for resumable batches.",
    )
    args = parser.parse_args()
    expand_manifest(
        max_depth=args.max_depth,
        write_every=args.write_every,
        max_process=args.max_process,
    )


if __name__ == "__main__":
    main()
