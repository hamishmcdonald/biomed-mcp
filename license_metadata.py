#!/usr/bin/env python3
"""Resolve licence / redistribution metadata for normalised papers.

Uses legal OA metadata APIs only (Unpaywall, OpenAlex, Crossref, EuropePMC).
Never scrapes shadow libraries.

Front-matter fields written onto normalised Markdown:

  license          Short licence id (e.g. cc-by-4.0) or empty when unknown
  license_url      Canonical licence URL when known
  license_source   unpaywall | openalex | crossref | europepmc | none
  redistribution   public_ok | oa_nc | private_only | unknown
  oa_status        gold | green | hybrid | bronze | closed | "" (when N/A)

Website / API access-control guidance (see docs/licence-metadata.md):

  public_ok      Safe to expose full normalised text publicly (with attribution)
  oa_nc          Public only on clearly non-commercial deployments; else private
  private_only   Keep behind auth / private corpus
  unknown        Default-deny public; treat as private until reviewed
"""

from __future__ import annotations

import json
import re
import time
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote

import requests

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "levin_archive"
CACHE_PATH = ARCHIVE / "license_cache.json"

UNPAYWALL_EMAIL = "archive@local.dev"
USER_AGENT = f"biomed-mcp-licence/0.1 (mailto:{UNPAYWALL_EMAIL})"

REDIS_PUBLIC = "public_ok"
REDIS_OA_NC = "oa_nc"
REDIS_PRIVATE = "private_only"
REDIS_UNKNOWN = "unknown"

LICENSE_SOURCES = ("unpaywall", "openalex", "crossref", "europepmc", "none")

# Normalised short ids → (spdx-ish id, url, redistribution)
CC_MAP: dict[str, tuple[str, str, str]] = {
    "cc0": ("cc0-1.0", "https://creativecommons.org/publicdomain/zero/1.0/", REDIS_PUBLIC),
    "cc-zero": ("cc0-1.0", "https://creativecommons.org/publicdomain/zero/1.0/", REDIS_PUBLIC),
    "public-domain": ("public-domain", "https://creativecommons.org/publicdomain/mark/1.0/", REDIS_PUBLIC),
    "pd": ("public-domain", "https://creativecommons.org/publicdomain/mark/1.0/", REDIS_PUBLIC),
    "cc-by": ("cc-by-4.0", "https://creativecommons.org/licenses/by/4.0/", REDIS_PUBLIC),
    "cc-by-4.0": ("cc-by-4.0", "https://creativecommons.org/licenses/by/4.0/", REDIS_PUBLIC),
    "cc-by-3.0": ("cc-by-3.0", "https://creativecommons.org/licenses/by/3.0/", REDIS_PUBLIC),
    "cc-by-2.0": ("cc-by-2.0", "https://creativecommons.org/licenses/by/2.0/", REDIS_PUBLIC),
    "cc-by-sa": ("cc-by-sa-4.0", "https://creativecommons.org/licenses/by-sa/4.0/", REDIS_PUBLIC),
    "cc-by-sa-4.0": ("cc-by-sa-4.0", "https://creativecommons.org/licenses/by-sa/4.0/", REDIS_PUBLIC),
    "cc-by-sa-3.0": ("cc-by-sa-3.0", "https://creativecommons.org/licenses/by-sa/3.0/", REDIS_PUBLIC),
    "cc-by-nd": ("cc-by-nd-4.0", "https://creativecommons.org/licenses/by-nd/4.0/", REDIS_PUBLIC),
    "cc-by-nd-4.0": ("cc-by-nd-4.0", "https://creativecommons.org/licenses/by-nd/4.0/", REDIS_PUBLIC),
    "cc-by-nc": ("cc-by-nc-4.0", "https://creativecommons.org/licenses/by-nc/4.0/", REDIS_OA_NC),
    "cc-by-nc-4.0": ("cc-by-nc-4.0", "https://creativecommons.org/licenses/by-nc/4.0/", REDIS_OA_NC),
    "cc-by-nc-3.0": ("cc-by-nc-3.0", "https://creativecommons.org/licenses/by-nc/3.0/", REDIS_OA_NC),
    "cc-by-nc-sa": ("cc-by-nc-sa-4.0", "https://creativecommons.org/licenses/by-nc-sa/4.0/", REDIS_OA_NC),
    "cc-by-nc-sa-4.0": ("cc-by-nc-sa-4.0", "https://creativecommons.org/licenses/by-nc-sa/4.0/", REDIS_OA_NC),
    "cc-by-nc-nd": ("cc-by-nc-nd-4.0", "https://creativecommons.org/licenses/by-nc-nd/4.0/", REDIS_OA_NC),
    "cc-by-nc-nd-4.0": ("cc-by-nc-nd-4.0", "https://creativecommons.org/licenses/by-nc-nd/4.0/", REDIS_OA_NC),
    "cc-by-nc-nd-3.0": ("cc-by-nc-nd-3.0", "https://creativecommons.org/licenses/by-nc-nd/3.0/", REDIS_OA_NC),
}

SESSION = requests.Session()
SESSION.headers.update({"User-Agent": USER_AGENT, "Accept": "application/json"})

_last_call = 0.0


def sleep_polite(min_interval: float = 0.35) -> None:
    global _last_call
    now = time.monotonic()
    wait = min_interval - (now - _last_call)
    if wait > 0:
        time.sleep(wait)
    _last_call = time.monotonic()


def norm_doi(doi: str) -> str:
    s = (doi or "").strip().lower()
    s = re.sub(r"^(https?://(dx\.)?doi\.org/|doi:)", "", s)
    return s.rstrip("/.;, ")


def empty_fields() -> dict[str, str]:
    return {
        "license": "",
        "license_url": "",
        "license_source": "none",
        "redistribution": REDIS_UNKNOWN,
        "oa_status": "",
    }


def load_cache() -> dict[str, Any]:
    if not CACHE_PATH.exists():
        return {}
    try:
        return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_cache(cache: dict[str, Any]) -> None:
    ARCHIVE.mkdir(parents=True, exist_ok=True)
    CACHE_PATH.write_text(json.dumps(cache, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _get_json(url: str, timeout: float = 30.0) -> Optional[dict[str, Any]]:
    sleep_polite()
    try:
        r = SESSION.get(url, timeout=timeout)
    except requests.RequestException:
        return None
    if r.status_code != 200:
        return None
    try:
        data = r.json()
    except Exception:
        return None
    return data if isinstance(data, dict) else None


def _slug_license(raw: str) -> str:
    s = (raw or "").strip().lower()
    if not s:
        return ""
    s = s.replace("_", "-").replace(" ", "-")
    s = re.sub(r"-+", "-", s)
    # europepmc: "cc by", "cc by-nc"
    s = s.replace("cc-by", "cc-by").replace("ccby", "cc-by")
    if s.startswith("cc-by") or s.startswith("cc0") or s in CC_MAP:
        return s
    # "creative commons attribution" variants
    if "publicdomain" in s.replace("-", "") or "public-domain" in s or s in {"pdm", "cc0"}:
        return "cc0" if "zero" in s or "cc0" in s else "public-domain"
    return s


def classify_license_token(raw: str) -> Optional[tuple[str, str, str]]:
    """Return (license_id, license_url, redistribution) or None."""
    if not raw:
        return None
    low = raw.strip().lower()

    # Direct Creative Commons URL
    m = re.search(
        r"creativecommons\.org/(?:licenses|publicdomain)/(?:([^/]+)/([^/]+)|zero/1\.0|mark/1\.0)",
        low,
    )
    if m:
        if "publicdomain/zero" in low or "/zero/1.0" in low:
            return CC_MAP["cc0"]
        if "publicdomain/mark" in low:
            return CC_MAP["public-domain"]
        family = (m.group(1) or "").replace("_", "-")
        ver = (m.group(2) or "4.0").rstrip("/")
        key = f"cc-{family}-{ver}" if family and not family.startswith("cc-") else f"{family}-{ver}"
        # family is e.g. by, by-nc, by-nc-nd
        short = f"cc-{family}" if not family.startswith("cc-") else family
        short_ver = f"{short}-{ver}"
        if short_ver in CC_MAP:
            return CC_MAP[short_ver]
        if short in CC_MAP:
            lid, url, redist = CC_MAP[short]
            # prefer versioned URL from the match
            url = f"https://creativecommons.org/licenses/{family}/{ver}/"
            return (short_ver, url, redist)
        # Unknown CC variant: NC → oa_nc else public_ok
        redist = REDIS_OA_NC if "-nc" in short else REDIS_PUBLIC
        return (short_ver or short, f"https://creativecommons.org/licenses/{family}/{ver}/", redist)

    slug = _slug_license(raw)
    # strip trailing version then retry
    if slug in CC_MAP:
        return CC_MAP[slug]
    base = re.sub(r"-\d+(\.\d+)*$", "", slug)
    if base in CC_MAP:
        return CC_MAP[base]
    # "cc by nc nd" already slugged to cc-by-nc-nd via replace spaces
    if "cc-by-nc" in slug or slug.startswith("ccby-nc"):
        return CC_MAP.get("cc-by-nc-nd" if "nd" in slug else ("cc-by-nc-sa" if "sa" in slug else "cc-by-nc"))
    if slug.startswith("cc-by") or slug.startswith("ccby"):
        if "nc" in slug:
            return CC_MAP["cc-by-nc"]
        if "sa" in slug:
            return CC_MAP["cc-by-sa"]
        if "nd" in slug:
            return CC_MAP["cc-by-nd"]
        return CC_MAP["cc-by"]
    if "mit" == slug or slug.endswith("-mit"):
        return ("mit", "https://opensource.org/licenses/MIT", REDIS_PUBLIC)
    if "apache" in slug:
        return ("apache-2.0", "https://www.apache.org/licenses/LICENSE-2.0", REDIS_PUBLIC)
    return None


def _pick_best_license(
    candidates: list[tuple[str, str, str, str]],
) -> Optional[tuple[str, str, str, str]]:
    """candidates: (license_id, url, redistribution, source). Prefer public_ok then oa_nc."""
    if not candidates:
        return None
    rank = {REDIS_PUBLIC: 0, REDIS_OA_NC: 1, REDIS_UNKNOWN: 2, REDIS_PRIVATE: 3}
    src_rank = {"unpaywall": 0, "openalex": 1, "crossref": 2, "europepmc": 3, "none": 9}
    return sorted(
        candidates,
        key=lambda c: (rank.get(c[2], 9), src_rank.get(c[3], 5), c[0]),
    )[0]


def fetch_unpaywall(doi: str) -> dict[str, Any]:
    url = f"https://api.unpaywall.org/v2/{quote(doi)}?email={UNPAYWALL_EMAIL}"
    data = _get_json(url) or {}
    return data


def fetch_openalex(doi: str) -> dict[str, Any]:
    url = f"https://api.openalex.org/works/doi:{quote(doi)}"
    return _get_json(url) or {}


def fetch_crossref(doi: str) -> dict[str, Any]:
    url = f"https://api.crossref.org/works/{quote(doi)}"
    data = _get_json(url) or {}
    return data.get("message") or data


def fetch_europepmc(doi: str) -> dict[str, Any]:
    url = (
        "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
        f"?query=DOI:{quote(doi)}&format=json&resultType=core"
    )
    data = _get_json(url) or {}
    results = ((data.get("resultList") or {}).get("result")) or []
    return results[0] if results else {}


def resolve_from_apis(doi: str, raw: Optional[dict[str, Any]] = None) -> dict[str, str]:
    """Resolve licence fields for a DOI. Optionally reuse prefetched raw payloads."""
    doi = norm_doi(doi)
    fields = empty_fields()
    if not doi:
        return fields

    raw = raw or {}
    upw = raw.get("unpaywall")
    oax = raw.get("openalex")
    xref = raw.get("crossref")
    epmc = raw.get("europepmc")

    if upw is None:
        upw = fetch_unpaywall(doi)
    if oax is None:
        oax = fetch_openalex(doi)
    if xref is None:
        xref = fetch_crossref(doi)
    if epmc is None:
        epmc = fetch_europepmc(doi)

    candidates: list[tuple[str, str, str, str]] = []

    # Unpaywall locations
    oa_status = ""
    is_oa = None
    if upw:
        oa_status = (upw.get("oa_status") or "").lower()
        is_oa = upw.get("is_oa")
        locs = []
        best = upw.get("best_oa_location")
        if best:
            locs.append(best)
        locs.extend(upw.get("oa_locations") or [])
        for loc in locs:
            if not isinstance(loc, dict):
                continue
            classified = classify_license_token(loc.get("license") or "")
            if classified:
                lid, lurl, redist = classified
                candidates.append((lid, lurl, redist, "unpaywall"))

    # OpenAlex
    if oax:
        if not oa_status:
            oa_status = ((oax.get("open_access") or {}).get("oa_status") or "").lower()
        if is_oa is None:
            is_oa = (oax.get("open_access") or {}).get("is_oa")
        locs = []
        pl = oax.get("primary_location")
        if pl:
            locs.append(pl)
        locs.extend(oax.get("locations") or [])
        for loc in locs:
            if not isinstance(loc, dict):
                continue
            classified = classify_license_token(loc.get("license") or "")
            if classified:
                lid, lurl, redist = classified
                candidates.append((lid, lurl, redist, "openalex"))

    # Crossref licence URLs (prefer CC)
    if xref:
        for lic in xref.get("license") or []:
            if not isinstance(lic, dict):
                continue
            url = lic.get("URL") or lic.get("url") or ""
            classified = classify_license_token(url)
            if classified:
                lid, lurl, redist = classified
                candidates.append((lid, lurl or url, redist, "crossref"))

    # EuropePMC
    if epmc:
        classified = classify_license_token(epmc.get("license") or "")
        if classified:
            lid, lurl, redist = classified
            candidates.append((lid, lurl, redist, "europepmc"))
        if is_oa is None and str(epmc.get("isOpenAccess") or "").upper() == "Y":
            is_oa = True

    fields["oa_status"] = (
        oa_status
        if oa_status in {"gold", "green", "hybrid", "bronze", "closed", "diamond"}
        else (oa_status or "")
    )

    best = _pick_best_license(candidates)
    if best:
        lid, lurl, redist, src = best
        fields["license"] = lid
        fields["license_url"] = lurl
        fields["license_source"] = src
        fields["redistribution"] = redist
        return fields

    # No explicit licence string. Infer redistribution cautiously.
    if is_oa is False or oa_status == "closed":
        fields["redistribution"] = REDIS_PRIVATE
        fields["license_source"] = "unpaywall" if upw else ("openalex" if oax else "none")
        return fields

    if oa_status == "bronze":
        # Free to read at publisher, no open licence → unclear for redistribution
        fields["redistribution"] = REDIS_UNKNOWN
        fields["license_source"] = "unpaywall" if upw else "openalex"
        return fields

    if oa_status in {"gold", "hybrid", "green"} or is_oa is True:
        # OA without a machine-readable licence → unknown (do not assume public_ok)
        fields["redistribution"] = REDIS_UNKNOWN
        fields["license_source"] = "unpaywall" if upw else ("openalex" if oax else "europepmc")
        return fields

    fields["redistribution"] = REDIS_UNKNOWN
    fields["license_source"] = "none"
    return fields


def resolve_doi(
    doi: str,
    cache: Optional[dict[str, Any]] = None,
    use_network: bool = True,
    persist_cache: bool = True,
) -> dict[str, str]:
    doi_k = norm_doi(doi)
    fields = empty_fields()
    if not doi_k:
        return fields

    cache = cache if cache is not None else load_cache()
    hit = cache.get(doi_k)
    if isinstance(hit, dict) and hit.get("fields"):
        return dict(hit["fields"])

    if not use_network:
        return fields

    # Fetch sources lazily; stop early once we have an explicit CC/public licence.
    raw: dict[str, Any] = {"unpaywall": None, "openalex": None, "crossref": None, "europepmc": None}
    for name, fetcher in (
        ("unpaywall", fetch_unpaywall),
        ("openalex", fetch_openalex),
        ("crossref", fetch_crossref),
        ("europepmc", fetch_europepmc),
    ):
        raw[name] = fetcher(doi_k)
        trial = resolve_from_apis(doi_k, raw)
        if trial.get("license") and trial.get("redistribution") in {REDIS_PUBLIC, REDIS_OA_NC}:
            fields = trial
            break
        fields = trial

    cache[doi_k] = {"fields": fields, "fetched_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    if persist_cache:
        save_cache(cache)
    return fields


def _yaml_escape(s: str) -> str:
    return (s or "").replace("\\", "\\\\").replace('"', '\\"')


def inject_frontmatter_fields(md: str, fields: dict[str, str]) -> str:
    """Minimal YAML front-matter injector (avoids importing normalize_to_md)."""
    if not md.startswith("---"):
        return md
    parts = md.split("---", 2)
    if len(parts) < 3:
        return md
    fm = parts[1]
    body = parts[2]
    for key, val in fields.items():
        pat = re.compile(rf"(?m)^{re.escape(key)}:\s*.*$")
        line = f'{key}: "{_yaml_escape(val)}"'
        if pat.search(fm):
            fm = pat.sub(line, fm)
        else:
            fm = fm.rstrip() + "\n" + line + "\n"
    return f"---{fm}---{body}"


def apply_license_fields(md: str, fields: dict[str, str]) -> str:
    payload = {k: str(fields.get(k) or "") for k in empty_fields()}
    return inject_frontmatter_fields(md, payload)


def enrich_markdown(
    md: str,
    doi: str = "",
    cache: Optional[dict[str, Any]] = None,
    use_network: bool = True,
    persist_cache: bool = True,
) -> tuple[str, dict[str, str]]:
    if not doi:
        m = re.search(r'(?m)^doi:\s*"?([^"\n]*)"?\s*$', md)
        doi = (m.group(1) if m else "").strip()
    fields = resolve_doi(
        doi, cache=cache, use_network=use_network, persist_cache=persist_cache
    )
    return apply_license_fields(md, fields), fields


def yaml_field(text: str, key: str) -> str:
    m = re.search(rf"(?m)^{re.escape(key)}:\s*(.*)$", text)
    if not m:
        return ""
    v = m.group(1).strip()
    if v.startswith('"') and v.endswith('"'):
        v = v[1:-1]
    return v


def has_license_fields(md: str) -> bool:
    return bool(yaml_field(md, "redistribution"))


__all__ = [
    "REDIS_PUBLIC",
    "REDIS_OA_NC",
    "REDIS_PRIVATE",
    "REDIS_UNKNOWN",
    "empty_fields",
    "norm_doi",
    "resolve_doi",
    "resolve_from_apis",
    "apply_license_fields",
    "enrich_markdown",
    "classify_license_token",
    "load_cache",
    "save_cache",
    "has_license_fields",
    "CACHE_PATH",
]
