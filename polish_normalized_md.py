#!/usr/bin/env python3
"""Idempotent polish pass over levin_archive/normalized/*.md."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NORM = ROOT / "levin_archive" / "normalized"
OUT_QUALITY = ROOT / "levin_archive" / "normalize_quality.json"

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Reuse helpers from normalize_to_md
from normalize_to_md import (  # noqa: E402
    PDF_SECTION_HEADINGS,
    STUB_BODY_MIN,
    assess_quality,
    body_char_count,
    clean_title,
    inject_frontmatter_fields,
    promote_pdf_headings,
    reflow_pdf_text,
    strip_empty_headings,
    write_text_lf,
    yaml_escape,
)
from license_metadata import (  # noqa: E402
    enrich_markdown,
    has_license_fields,
    load_cache,
    norm_doi,
)


def yaml_field(text: str, key: str) -> str:
    m = re.search(rf"(?m)^{re.escape(key)}:\s*(.*)$", text)
    if not m:
        return ""
    v = m.group(1).strip()
    if v.startswith('"') and v.endswith('"'):
        v = v[1:-1]
    return v


def split_fm(text: str) -> tuple[str, str, str]:
    if not text.startswith("---"):
        return "", "", text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return "", "", text
    return parts[0], parts[1], parts[2]


def polish_body(body: str, fmt: str) -> str:
    body = (
        body.replace("\r\n", "\n")
        .replace("\r", "\n")
        .replace("\x0c", "\n")
        .replace("\x00", "")
    )
    body = strip_empty_headings(body)
    body = re.sub(r"(?m)^(?:- )?Find this author on.*$", "", body)
    body = re.sub(r"(?m)^(?:Share|BlueSky|LinkedIn|Facebook)\s*$", "", body, flags=re.I)
    if fmt == "pdf":
        # If still hard-wrapped, reflow again
        single_nl = len(re.findall(r"[a-z,;:]\n[a-zA-Z]", body))
        if single_nl >= 40:
            # strip existing ## briefly for reflow then re-promote
            tmp = re.sub(r"(?m)^##\s+", "", body)
            body = promote_pdf_headings(reflow_pdf_text(tmp))
        # drop lone page numbers again
        body = "\n".join(
            ln
            for ln in body.splitlines()
            if not re.fullmatch(r"\d{1,4}", ln.strip())
        )
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body.strip() + "\n"


def polish_one(path: Path) -> dict:
    raw = path.read_bytes()
    text = raw.decode("utf-8", errors="replace")
    if path.name == "README.md":
        return {"file": path.name, "skipped": True}

    pre, fm, body = split_fm(text)
    fmt = yaml_field(text, "source_format") or ""
    title = clean_title(yaml_field(text, "title"))
    suspect = yaml_field(text, "content_suspect").lower() == "true" or "**WARNING:**" in body[:2000]

    body = polish_body(body, fmt)
    # Sync H1 with cleaned title
    if title:
        if re.search(r"(?m)^#\s+", body):
            body = re.sub(r"(?m)^#\s+.+$", f"# {title}", body, count=1)
        else:
            body = f"# {title}\n\n{body}"

    # Rebuild frontmatter with cleaned title
    fm_lines = []
    seen_keys = set()
    for ln in fm.strip("\n").splitlines():
        m = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", ln)
        if not m:
            continue
        key = m.group(1)
        if key == "title":
            fm_lines.append(f'title: "{yaml_escape(title)}"')
            seen_keys.add(key)
        elif key in {"quality", "quality_reasons"}:
            continue  # refresh below
        else:
            fm_lines.append(ln)
            seen_keys.add(key)
    if "title" not in seen_keys:
        fm_lines.insert(0, f'title: "{yaml_escape(title)}"')

    md = "---\n" + "\n".join(fm_lines) + "\n---\n\n" + body.lstrip("\n")
    grade, reasons = assess_quality(md, fmt or "markdown", suspect=suspect)
    # few_headings alone stays warn for non-pdf via assess; keep
    md = inject_frontmatter_fields(
        md,
        {
            "quality": grade,
            "quality_reasons": ",".join(reasons) if reasons else "",
        },
    )
    # Fill missing licence fields from cache; network only with --fetch-licenses
    lic_fields: dict = {}
    if not has_license_fields(md):
        doi_k = norm_doi(yaml_field(md, "doi"))
        cached = bool(doi_k and isinstance(_LICENSE_CACHE.get(doi_k), dict) and _LICENSE_CACHE[doi_k].get("fields"))
        if cached or _FETCH_LICENSES:
            md, lic_fields = enrich_markdown(
                md,
                doi=doi_k,
                cache=_LICENSE_CACHE,
                use_network=_FETCH_LICENSES,
            )
    write_text_lf(path, md if md.endswith("\n") else md + "\n")

    return {
        "file": path.name,
        "title": title[:120],
        "format": fmt,
        "year": yaml_field(md, "year"),
        "doi": yaml_field(md, "doi"),
        "bytes": path.stat().st_size,
        "body_chars": body_char_count(md),
        "quality": grade,
        "reasons": reasons,
        "crlf_fixed": b"\r\n" in raw[:500],
        "redistribution": yaml_field(md, "redistribution") or lic_fields.get("redistribution") or "",
    }


_LICENSE_CACHE: dict = {}
_FETCH_LICENSES = False


def main() -> None:
    global _LICENSE_CACHE, _FETCH_LICENSES
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-quality", action="store_true", default=True)
    parser.add_argument(
        "--fetch-licenses",
        action="store_true",
        help="Call OA APIs for norms missing redistribution (otherwise cache-only)",
    )
    args = parser.parse_args()
    _FETCH_LICENSES = bool(args.fetch_licenses)
    _LICENSE_CACHE = load_cache()

    files = sorted(p for p in NORM.glob("*.md") if p.name != "README.md")
    rows = []
    for p in files:
        try:
            rows.append(polish_one(p))
        except Exception as ex:
            rows.append({"file": p.name, "quality": "fail", "reasons": [f"polish_error:{ex}"], "title": p.stem})

    by_q = Counter(r.get("quality", "?") for r in rows)
    print(f"polished={len(rows)} grades={dict(by_q)}")

    reason_label = {
        "stub_or_too_short": "Normalized body too short (stub/abstract-only source)",
        "content_suspect": "Extracted text does not match expected title (wrong/bad file)",
        "few_headings": "Few section headings for file size",
    }

    def label_reasons(reasons: list | None) -> str:
        parts = [reason_label.get(r, r) for r in (reasons or [])]
        return "; ".join(parts) if parts else "fail"

    fails = [r for r in rows if r.get("quality") == "fail"]
    # Dedupe by DOI or cleaned title (keep largest file)
    deduped: dict[str, dict] = {}
    for r in fails:
        doi = (r.get("doi") or "").strip().lower()
        key = f"doi:{doi}" if doi else f"title:{(r.get('title') or r.get('file') or '').lower()[:80]}"
        prev = deduped.get(key)
        if prev is None or (r.get("bytes") or 0) >= (prev.get("bytes") or 0):
            deduped[key] = r
    fail_unique = sorted(deduped.values(), key=lambda r: (r.get("title") or r.get("file") or ""))

    if args.write_quality:
        report = {
            "count": len(rows),
            "by_quality": dict(by_q),
            "fail_count": len(fail_unique),
            "fail": [
                {
                    "title": r.get("title") or r.get("file"),
                    "reason": label_reasons(r.get("reasons")),
                    "format": r.get("format"),
                    "year": r.get("year"),
                    "doi": r.get("doi"),
                    "file": r.get("file"),
                    "bytes": r.get("bytes"),
                }
                for r in fail_unique
            ],
            "warn": [
                {
                    "title": r.get("title") or r.get("file"),
                    "reason": label_reasons(r.get("reasons")),
                    "format": r.get("format"),
                    "file": r.get("file"),
                }
                for r in rows
                if r.get("quality") == "warn"
            ],
        }
        OUT_QUALITY.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {OUT_QUALITY} fails={len(fail_unique)} (raw fail rows={len(fails)})")
        for f in report["fail"]:
            print(f"  FAIL [{f.get('format')}] {f.get('reason')} | {(f.get('title') or '')[:70]}")


if __name__ == "__main__":
    main()
