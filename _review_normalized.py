#!/usr/bin/env python3
"""Quality-check all files in levin_archive/normalized/."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NORM = ROOT / "levin_archive" / "normalized"
OUT = ROOT / "levin_archive" / "normalize_review.json"

sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def yaml_field(text: str, key: str) -> str:
    m = re.search(rf"(?m)^{re.escape(key)}:\s*(.*)$", text)
    if not m:
        return ""
    v = m.group(1).strip()
    if v.startswith('"') and v.endswith('"'):
        v = v[1:-1]
    return v


def review_one(path: Path) -> dict:
    text = path.read_text(encoding="utf-8", errors="replace")
    size = path.stat().st_size
    fmt = yaml_field(text, "source_format")
    title = yaml_field(text, "title")
    doi = yaml_field(text, "doi")
    year = yaml_field(text, "year")
    suspect = yaml_field(text, "content_suspect").lower() == "true"

    body = text.split("---", 2)[-1] if text.startswith("---") else text
    cites = len(re.findall(r"\{\{cite ", body))
    headings = len(re.findall(r"(?m)^#{1,3} ", body))
    broken = len(re.findall(r"(?<!\{)cite key=", body))
    glued = len(re.findall(r"(?m)^\d+\.\d+\.?[A-Za-z]", body))
    warning = "**WARNING:**" in body[:1500]

    issues = []
    if suspect or warning:
        issues.append("content_suspect")
    if size < 3500:
        issues.append("very_short_output")
    elif size < 8000 and fmt in {"latex", "xml"}:
        issues.append("short_for_format")
    if broken:
        issues.append(f"broken_cite_tokens:{broken}")
    if glued >= 5:
        issues.append(f"glued_section_nums:{glued}")
    if headings < 2 and size > 10_000:
        issues.append("few_headings")
    if cites == 0 and size > 15_000 and fmt in {"latex", "xml"}:
        issues.append("no_cites_unexpected")
    # leftover latex / jats noise
    if body.count("\\begin") + body.count("\\cite") >= 3:
        issues.append("latex_residue")
    if body.lower().count("<xref") + body.lower().count("<sec") >= 2:
        issues.append("xml_residue")
    chrome = sum(
        1
        for m in (
            "cookie policy",
            "accept cookies",
            "sign in",
            "create account",
            "access options",
            "purchase pdf",
        )
        if m in body.lower()
    )
    if chrome >= 2:
        issues.append("publisher_chrome")

    grade = "ok"
    if "content_suspect" in issues or "broken_cite_tokens" in issues or "xml_residue" in issues:
        grade = "fail"
    elif issues:
        grade = "warn"

    return {
        "file": path.name,
        "format": fmt,
        "year": year,
        "doi": doi,
        "title": title[:120],
        "bytes": size,
        "cites": cites,
        "headings": headings,
        "grade": grade,
        "issues": issues,
    }


def main() -> None:
    files = sorted(p for p in NORM.glob("*.md") if p.name != "README.md")
    rows = [review_one(p) for p in files]
    by_grade = Counter(r["grade"] for r in rows)
    by_fmt = Counter(r["format"] for r in rows)
    issue_counts = Counter(i for r in rows for i in r["issues"])

    report = {
        "count": len(rows),
        "by_grade": dict(by_grade),
        "by_format": dict(by_fmt),
        "issue_counts": dict(issue_counts),
        "fail": [r for r in rows if r["grade"] == "fail"],
        "warn": [r for r in rows if r["grade"] == "warn"],
        "ok": [r for r in rows if r["grade"] == "ok"],
    }
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"reviewed={len(rows)} grades={dict(by_grade)} formats={dict(by_fmt)}")
    print(f"issues={dict(issue_counts)}")
    print("\nFAIL:")
    for r in report["fail"][:30]:
        print(f"  [{r['format']}] {r['issues']} | {r['title'][:70]}")
    print("\nWARN:")
    for r in report["warn"][:40]:
        print(f"  [{r['format']}] {r['issues']} | {r['title'][:70]}")
    print(f"\nwrote {OUT}")


if __name__ == "__main__":
    main()
