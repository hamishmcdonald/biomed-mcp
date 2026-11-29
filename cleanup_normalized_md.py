#!/usr/bin/env python3
"""
Deep cleanup of existing levin_archive/normalized/*.md files.

Fixes remaining artifacts after normalize/polish:
  - lone page-number lines
  - publisher download footers / chrome
  - missing blank lines around headings
  - promote common PDF section headings
  - glued section numbers (e.g. "2.1.To characterize")
  - empty headings, nulls, CRLF
  - leading-comma / journal-noise titles synced to H1
  - duplicate title line right under H1
  - ensure a full ## Bibliography listing every citation
    (from inline {{cite}} tags) — never capped

Does not invent missing full text for stub sources; marks them quality:fail.
Does NOT drop or truncate bibliography / citation lists.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NORM = ROOT / "levin_archive" / "normalized"
OUT_REPORT = ROOT / "levin_archive" / "cleanup_normalized_report.json"

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from normalize_to_md import (  # noqa: E402
    PDF_SECTION_HEADINGS,
    STUB_BODY_MIN,
    assess_quality,
    body_char_count,
    clean_title,
    inject_frontmatter_fields,
    strip_empty_headings,
    write_text_lf,
    yaml_escape,
)

DOWNLOAD_FOOTER = re.compile(
    r"Downloaded from\s+\S.*?by guest on \d{1,2}\s+\w+\s+\d{4}",
    re.I | re.S,
)
DOWNLOAD_FOOTER_INLINE = re.compile(
    r"Downloaded from\s+[^\n]{10,200}",
    re.I,
)
# MIT Press / publisher soft-hyphen / special-dot URLs
WEIRD_DOWNLOAD = re.compile(
    r"Downloaded from\s+direct\.[^\n]*",
    re.I,
)

CHROME_LINE = re.compile(
    r"^(?:- )?(?:"
    r"Find this author on.*|Search for this author on.*|"
    r"Share|BlueSky|LinkedIn|Facebook|Email Download|"
    r"Cookie policy|Accept cookies|Sign in|Create account|"
    r"Access options|Purchase PDF|Buy this article|"
    r"Home|Journals|Article contents|Metrics"
    r")\s*$",
    re.I,
)

GLUED_SECTION = re.compile(r"(?m)^(\d+(?:\.\d+)*)\.(?=[A-Za-z*])")
LONE_PAGE = re.compile(r"(?m)^\s*\d{1,4}\s*$")
LONE_PAGE_DASH = re.compile(r"(?m)^\s*[-–—]?\s*\d{1,4}\s*[-–—]?\s*$")

SECTION_WORDS = (
    "Abstract",
    "Summary",
    "Introduction",
    "Background",
    "Methods",
    "Method",
    "Materials and Methods",
    "Results",
    "Discussion",
    "Conclusion",
    "Conclusions",
    "Acknowledgments",
    "Acknowledgements",
    "References",
    "Bibliography",
    "Supplementary Materials",
    "Supplementary Material",
)


def yaml_field(text: str, key: str) -> str:
    m = re.search(rf"(?m)^{re.escape(key)}:\s*(.*)$", text)
    if not m:
        return ""
    v = m.group(1).strip()
    if v.startswith('"') and v.endswith('"'):
        v = v[1:-1]
    return v


def split_fm(text: str) -> tuple[str, str]:
    if not text.startswith("---"):
        return "", text
    parts = text.split("---", 2)
    if len(parts) < 3:
        return "", text
    return parts[1], parts[2]


def normalize_heading_case(name: str) -> str:
    low = name.strip().lower()
    mapping = {s.lower(): s for s in SECTION_WORDS}
    if low == "abstract":
        return "Abstract"
    return mapping.get(low, name.strip().title())


def promote_bare_sections(body: str) -> str:
    """Turn bare section words into ## headings; also 'Summary' after authors."""
    lines = body.splitlines()
    out: list[str] = []
    for ln in lines:
        s = ln.strip()
        if PDF_SECTION_HEADINGS.match(s) and not s.startswith("#"):
            out.append(f"## {normalize_heading_case(s)}")
        elif re.fullmatch(r"Summary", s, re.I):
            out.append("## Summary")
        else:
            out.append(ln)
    return "\n".join(out)


def ensure_heading_spacing(body: str) -> str:
    # Blank line before ##/### (except start) and after heading line
    body = re.sub(r"(?m)([^\n])\n(#{1,3} )", r"\1\n\n\2", body)
    body = re.sub(r"(?m)^(#{1,3} .+)\n(?!\n|#)", r"\1\n\n", body)
    body = re.sub(r"\n{3,}", "\n\n", body)
    return body


def drop_duplicate_title_paragraph(body: str, title: str) -> str:
    if not title:
        return body
    lines = body.splitlines()
    # find H1
    h1_i = next((i for i, ln in enumerate(lines) if re.match(r"^#\s+\S", ln)), None)
    if h1_i is None:
        return body
    # next non-empty non-heading line
    for j in range(h1_i + 1, min(h1_i + 8, len(lines))):
        ln = lines[j].strip()
        if not ln or ln.startswith("#"):
            continue
        # if paragraph starts with the title (possibly followed by authors)
        tnorm = re.sub(r"\W+", " ", title).strip().lower()
        pnorm = re.sub(r"\W+", " ", ln[: len(title) + 40]).strip().lower()
        if tnorm and (pnorm.startswith(tnorm) or tnorm in pnorm[: max(40, len(tnorm) + 10)]):
            # Drop this author/title blob line
            lines[j] = ""
        break
    return "\n".join(lines)


def strip_chrome_and_footers(body: str) -> str:
    body = DOWNLOAD_FOOTER.sub("", body)
    body = WEIRD_DOWNLOAD.sub("", body)
    body = DOWNLOAD_FOOTER_INLINE.sub("", body)
    # unicode dot variants in leftover download crumbs
    body = re.sub(r"direct\.[\u200b\u00ad.]*mit\.[\u200b\u00ad.]*edu[^\n]*", "", body, flags=re.I)
    kept = []
    for ln in body.splitlines():
        if CHROME_LINE.match(ln.strip()):
            continue
        kept.append(ln)
    return "\n".join(kept)


def drop_page_number_lines(body: str) -> str:
    kept = []
    for ln in body.splitlines():
        s = ln.strip()
        if LONE_PAGE.fullmatch(s) or LONE_PAGE_DASH.fullmatch(s):
            continue
        # "Page 12" alone
        if re.fullmatch(r"(?i)page\s+\d{1,4}", s):
            continue
        kept.append(ln)
    return "\n".join(kept)


def fix_glued_sections(body: str) -> str:
    body = GLUED_SECTION.sub("", body)
    body = re.sub(r"(?m)^\d+(?:\.\d+)*\.\s*$", "", body)
    return body


def parse_inline_cite_tags(body: str) -> list[str]:
    """Return unique {{cite ...}} tags in document order (first wins)."""
    seen = set()
    out = []
    for m in re.finditer(r"\{\{cite\s+[^}]+\}\}", body):
        tag = m.group(0)
        if tag in seen:
            continue
        seen.add(tag)
        out.append(tag)
    return out


def ensure_full_bibliography(body: str, md_path: Path) -> tuple[str, bool]:
    """
    Ensure ## Bibliography lists every citation from inline tags.
    Never caps. Merges with any existing Bibliography / Extracted citation anchors.
    """
    inline_tags = parse_inline_cite_tags(
        # exclude existing bib dumps when collecting "in-text" cites
        re.sub(
            r"(?is)\n##\s+(?:Bibliography|Extracted citation anchors)\s*\n.*$",
            "\n",
            body,
        )
    )

    desired: list[str] = []
    seen = set()
    for tag in inline_tags:
        if tag not in seen:
            seen.add(tag)
            desired.append(tag)

    if not desired:
        return body, False

    # Gather any existing bibliography-like section bullets to preserve extras
    existing_bullets: list[str] = []
    for heading in ("Bibliography", "Extracted citation anchors"):
        m = re.search(rf"(?im)^##\s+{re.escape(heading)}\s*$", body)
        if not m:
            continue
        rest = body[m.end() :]
        next_sec = re.search(r"(?m)^##\s+", rest)
        section = rest if not next_sec else rest[: next_sec.start()]
        for ln in section.splitlines():
            s = ln.strip()
            if s.startswith("- "):
                existing_bullets.append(s)

    for b in existing_bullets:
        # keep non-cite bibliography lines and any cite tags not already listed
        if "{{cite " in b:
            tags = re.findall(r"\{\{cite\s+[^}]+\}\}", b)
            for tag in tags:
                if tag not in seen:
                    seen.add(tag)
                    desired.append(tag)
        else:
            # plain bibliography text line — keep as-is at end
            pass

    plain_extra = [b for b in existing_bullets if "{{cite " not in b]

    # Strip old Extracted citation anchors / Bibliography sections (we'll rewrite one)
    body_core = re.sub(
        r"(?is)\n##\s+(?:Bibliography|Extracted citation anchors)\s*\n.*?(?=\n##\s+|\Z)",
        "\n",
        body,
    ).rstrip()

    bib_lines = ["## Bibliography", ""]
    for tag in desired:
        bib_lines.append(f"- {tag}")
    for b in plain_extra:
        if b not in bib_lines:
            bib_lines.append(b)
    bib_lines.append("")

    new_body = body_core + "\n\n" + "\n".join(bib_lines)
    return new_body, True


def format_runon_references(body: str) -> str:
    """
    If ## References is one giant paragraph of 'Author (year). Title. Journal.'
    entries jammed together, split into bullets when pattern is clear.
    """
    m = re.search(r"(?im)^##\s+References\s*$", body)
    if not m:
        return body
    head = body[: m.end()]
    rest = body[m.end() :]
    next_sec = re.search(r"(?m)^##\s+", rest)
    section = rest if not next_sec else rest[: next_sec.start()]
    after = "" if not next_sec else rest[next_sec.start() :]
    text = section.strip()
    if not text or text.count("\n- ") >= 5:
        return body
    # Already multi-line with short lines? leave
    lines = [ln for ln in text.splitlines() if ln.strip()]
    if len(lines) >= 8 and max(len(ln) for ln in lines) < 200:
        return body
    blob = " ".join(lines)
    # Split on year) pattern ends: "2021)." or "2021)." followed by Capital
    parts = re.split(r"(?<=\.)\s+(?=[A-Z][A-Za-z\-']+,)", blob)
    if len(parts) < 5:
        parts = re.split(r"(?<=\d{4}\.)\s+(?=[A-Z])", blob)
    if len(parts) < 5:
        return body
    bullets = "\n".join(f"- {p.strip()}" for p in parts if len(p.strip()) > 20)
    return head + "\n\n" + bullets + "\n\n" + after


def rebuild_frontmatter(fm: str, title: str, quality: str, reasons: list[str]) -> str:
    lines_out = []
    seen = set()
    for ln in fm.strip("\n").splitlines():
        m = re.match(r"^([A-Za-z0-9_]+):\s*(.*)$", ln)
        if not m:
            continue
        key = m.group(1)
        if key in {"quality", "quality_reasons", "title"}:
            continue
        lines_out.append(ln)
        seen.add(key)
    lines_out.insert(0, f'title: "{yaml_escape(title)}"')
    lines_out.append(f'quality: "{quality}"')
    lines_out.append(f'quality_reasons: "{yaml_escape(",".join(reasons))}"')
    return "\n".join(lines_out) + "\n"


def cleanup_one(path: Path) -> dict:
    raw = path.read_bytes()
    text = raw.decode("utf-8", errors="replace")
    if path.name == "README.md":
        return {"file": path.name, "skipped": True}

    fixes: list[str] = []
    before = text
    fm, body = split_fm(text)
    fmt = yaml_field(text, "source_format")
    title = clean_title(yaml_field(text, "title"))
    suspect = (
        yaml_field(text, "content_suspect").lower() == "true"
        or "**WARNING:**" in body[:2000]
    )

    orig_body = body
    body = body.replace("\x00", "").replace("\r\n", "\n").replace("\r", "\n").replace("\x0c", "\n")
    body = body.replace("\u00ad", "")  # soft hyphen
    body = strip_chrome_and_footers(body)
    body = drop_page_number_lines(body)
    body = fix_glued_sections(body)
    body = strip_empty_headings(body)
    body = promote_bare_sections(body)
    body = drop_duplicate_title_paragraph(body, title)
    body = format_runon_references(body)
    body, bib_ensured = ensure_full_bibliography(body, path)
    body = ensure_heading_spacing(body)
    body = re.sub(r"[ \t]+", " ", body)
    # don't smash newlines — only collapse spaces within lines
    body = "\n".join(re.sub(r"[ \t]+", " ", ln).rstrip() for ln in body.splitlines())
    body = re.sub(r"\n{3,}", "\n\n", body).strip() + "\n"

    if title:
        if re.search(r"(?m)^#\s+", body):
            body = re.sub(r"(?m)^#\s+.+$", f"# {title}", body, count=1)
        else:
            body = f"# {title}\n\n{body}"

    if body != orig_body:
        # coarse fix tags
        if LONE_PAGE.search(orig_body) and not LONE_PAGE.search(body):
            fixes.append("page_numbers")
        if "Downloaded from" in orig_body and "Downloaded from" not in body:
            fixes.append("download_footers")
        if bib_ensured:
            fixes.append("bibliography_restored")
        if GLUED_SECTION.search(orig_body) and not GLUED_SECTION.search(body):
            fixes.append("glued_sections")
        if not fixes:
            fixes.append("general_cleanup")

    md = f"---\n{rebuild_frontmatter(fm, title, 'ok', [])}---\n\n{body.lstrip()}"
    grade, reasons = assess_quality(md, fmt or "markdown", suspect=suspect)
    md = inject_frontmatter_fields(
        md,
        {
            "quality": grade,
            "quality_reasons": ",".join(reasons) if reasons else "",
        },
    )
    changed = md.replace("\r\n", "\n") != before.replace("\r\n", "\n").replace("\x00", "")
    write_text_lf(path, md if md.endswith("\n") else md + "\n")

    return {
        "file": path.name,
        "title": title[:120],
        "format": fmt,
        "quality": grade,
        "reasons": reasons,
        "fixes": fixes,
        "changed": changed or bool(fixes),
        "bytes": path.stat().st_size,
        "body_chars": body_char_count(md),
        "headings": len(re.findall(r"(?m)^#{1,3} ", body)),
        "cites": len(re.findall(r"\{\{cite ", body)),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Cleanup normalized Levin Markdown files")
    parser.add_argument("--path", type=str, default="", help="Single file to clean")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    if args.path:
        files = [Path(args.path)]
        if not files[0].is_absolute():
            files[0] = ROOT / files[0]
    else:
        files = sorted(p for p in NORM.glob("*.md") if p.name != "README.md")

    rows = []
    if args.dry_run:
        print(f"dry-run: would process {len(files)} files")
        return

    for p in files:
        try:
            rows.append(cleanup_one(p))
        except Exception as ex:
            rows.append(
                {
                    "file": p.name,
                    "quality": "fail",
                    "reasons": [f"cleanup_error:{ex}"],
                    "fixes": [],
                    "changed": False,
                    "title": p.stem,
                }
            )

    by_q = Counter(r.get("quality", "?") for r in rows)
    fix_counts = Counter(f for r in rows for f in r.get("fixes") or [])
    changed = sum(1 for r in rows if r.get("changed"))
    report = {
        "count": len(rows),
        "changed": changed,
        "by_quality": dict(by_q),
        "fix_counts": dict(fix_counts),
        "fail": [
            {
                "title": r.get("title"),
                "reason": ", ".join(r.get("reasons") or []) or "fail",
                "file": r.get("file"),
                "format": r.get("format"),
            }
            for r in rows
            if r.get("quality") == "fail"
        ],
        "rows": rows,
    }
    OUT_REPORT.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"cleaned={len(rows)} changed={changed} grades={dict(by_q)}")
    print(f"fixes={dict(fix_counts)}")
    print(f"wrote {OUT_REPORT}")
    fails = report["fail"]
    print(f"fails={len(fails)}")
    for f in fails[:30]:
        print(f"  FAIL [{f.get('format')}] {f.get('reason')} | {(f.get('title') or '')[:70]}")


if __name__ == "__main__":
    main()
