#!/usr/bin/env python3
"""Inventory obtained sources missing normalized MD, plus fail/review issues."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "levin_archive"
MANIFEST = ARCHIVE / "manifest.json"
NORM = ARCHIVE / "normalized"
REVIEW = ARCHIVE / "normalize_review.json"
OUT = ARCHIVE / "normalize_gap_inventory.json"

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

OBTAINED = {"latex", "xml", "markdown", "pdf", "scraped"}


def yaml_field(text: str, key: str) -> str:
    m = re.search(rf"(?m)^{re.escape(key)}:\s*(.*)$", text)
    if not m:
        return ""
    v = m.group(1).strip()
    if v.startswith('"') and v.endswith('"'):
        v = v[1:-1]
    return v


def camel_stem_bits(name: str) -> str:
    # strip trailing format+id suffixes loosely
    return re.sub(r"(Latex|Xml|Markdown|Pdf|Html).*$", "", name, flags=re.I)


def load_manifest(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for key in ("entries", "papers", "items", "manifest"):
            if isinstance(data.get(key), list):
                return data[key]
        # maybe dict keyed by id
        vals = list(data.values())
        if vals and isinstance(vals[0], dict):
            return vals
    raise SystemExit(f"Unrecognized manifest shape: {type(data)}")


def local_path_of(entry: dict) -> Path | None:
    for key in ("local_path", "path", "file", "source_path"):
        v = entry.get(key)
        if v:
            p = Path(v)
            if not p.is_absolute():
                p = ROOT / p
            return p
    return None


def status_of(entry: dict) -> str:
    for key in ("status", "format", "source_format", "obtained_format"):
        v = (entry.get(key) or "").strip().lower()
        if v:
            return v
    return ""


def main() -> None:
    entries = load_manifest(MANIFEST)
    print(f"manifest entries: {len(entries)}")
    print(f"sample keys: {sorted(entries[0].keys()) if entries else []}")
    status_counts = Counter(status_of(e) for e in entries)
    print("status counts:", dict(status_counts))

    # Index normalized files
    norm_files = [p for p in NORM.glob("*.md") if p.name.upper() != "README.MD"]
    doi_to_norm: dict[str, list[str]] = defaultdict(list)
    stem_to_norm: dict[str, str] = {}
    quality_fail = []
    short_stubs = []

    for p in norm_files:
        text = p.read_text(encoding="utf-8", errors="replace")
        doi = yaml_field(text, "doi").lower().strip()
        quality = yaml_field(text, "quality").lower().strip()
        title = yaml_field(text, "title")
        if doi:
            doi_to_norm[doi].append(p.name)
        stem_to_norm[p.stem.lower()] = p.name
        stem_to_norm[camel_stem_bits(p.stem).lower()] = p.name
        if quality == "fail":
            quality_fail.append({"file": p.name, "title": title[:120], "bytes": p.stat().st_size})
        if p.stat().st_size < 3500:
            short_stubs.append({"file": p.name, "title": title[:120], "bytes": p.stat().st_size, "quality": quality})

    # Obtained with source on disk
    obtained = []
    missing = []
    for e in entries:
        st = status_of(e)
        if st not in OBTAINED and st not in {"latex", "xml", "markdown", "pdf"}:
            # also accept format field separately
            fmt = (e.get("format") or e.get("source_format") or "").lower()
            if fmt not in {"latex", "xml", "markdown", "pdf"}:
                continue
            st = fmt
        lp = local_path_of(e)
        if not lp or not lp.exists():
            continue
        obtained.append(e)

        doi = (e.get("doi") or "").lower().strip()
        title = e.get("title") or ""
        year = str(e.get("year") or "")
        matched = False
        if doi and doi in doi_to_norm:
            matched = True
        else:
            # try local path stem
            stem = lp.stem.lower() if lp.is_file() else lp.name.lower()
            if stem in stem_to_norm or camel_stem_bits(lp.stem if lp.is_file() else lp.name).lower() in stem_to_norm:
                matched = True
            else:
                # fuzzy: year + first author last name in any norm name
                authors = e.get("authors") or e.get("author") or ""
                if isinstance(authors, list):
                    first = str(authors[0]) if authors else ""
                else:
                    first = str(authors)
                last = re.split(r"[,;\s]+", first.strip())[0] if first.strip() else ""
                if year and last and len(last) > 2:
                    needle = (year + last).lower()
                    for nstem in stem_to_norm:
                        if nstem.startswith(needle[: min(12, len(needle))]):
                            # also require a title word
                            words = re.findall(r"[A-Za-z]{5,}", title)
                            if any(w.lower() in nstem for w in words[:3]):
                                matched = True
                                break
        if not matched:
            missing.append(
                {
                    "doi": doi,
                    "title": (title or "")[:160],
                    "year": year,
                    "status": st,
                    "format": e.get("format") or e.get("source_format") or st,
                    "local_path": str(lp.relative_to(ROOT)) if str(lp).startswith(str(ROOT)) else str(lp),
                    "id": e.get("id") or e.get("uid") or e.get("key") or "",
                }
            )

    review_fail = []
    review_warn = []
    review_summary = {}
    if REVIEW.exists():
        rev = json.loads(REVIEW.read_text(encoding="utf-8"))
        review_summary = {k: rev[k] for k in rev if k != "files"} if isinstance(rev, dict) else {}
        files = rev.get("files") if isinstance(rev, dict) else rev
        if isinstance(files, list):
            for row in files:
                g = row.get("grade")
                if g == "fail":
                    review_fail.append(row)
                elif g == "warn":
                    review_warn.append(row)

    out = {
        "manifest_entries": len(entries),
        "status_counts": dict(status_counts),
        "normalized_count": len(norm_files),
        "obtained_on_disk": len(obtained),
        "missing_normalized": len(missing),
        "missing": missing,
        "quality_fail_frontmatter": quality_fail,
        "short_stubs": short_stubs,
        "review_summary": review_summary,
        "review_fail_count": len(review_fail),
        "review_warn_count": len(review_warn),
        "review_fail": review_fail[:50],
        "review_warn_sample": review_warn[:20],
    }
    with OUT.open("w", encoding="utf-8", newline="\n") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)
        fh.write("\n")

    print(f"normalized: {len(norm_files)}")
    print(f"obtained_on_disk: {len(obtained)}")
    print(f"missing_normalized: {len(missing)}")
    print(f"quality_fail_frontmatter: {len(quality_fail)}")
    print(f"short_stubs: {len(short_stubs)}")
    print(f"review_fail: {len(review_fail)} review_warn: {len(review_warn)}")
    print(f"wrote {OUT}")
    for m in missing[:15]:
        print(f"  MISSING: {m['year']} | {m['format']} | {m['local_path']} | {m['title'][:80]}")


if __name__ == "__main__":
    main()
