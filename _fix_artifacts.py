#!/usr/bin/env python3
"""Scan and fix systematic PDF/HTML extract artifacts in normalized MD."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
NORM = ROOT / "levin_archive" / "normalized"
OUT = ROOT / "levin_archive" / "artifact_scan.json"

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Soft hyphen, ZWSP, BOM, other format controls
WEIRD_CHARS = {
    "\u00ad": "soft_hyphen",
    "\u200b": "zwsp",
    "\u200c": "zwnj",
    "\u200d": "zwj",
    "\ufeff": "bom",
    "\u2060": "word_joiner",
    "\x00": "null",
    "\x0c": "formfeed",
}

# Only join when the second token is a clear morphological suffix
# and the first token looks truncated (not a standalone English word).
SUFFIXES = {
    "tion",
    "tions",
    "sion",
    "sions",
    "ment",
    "ments",
    "ness",
    "able",
    "ible",
    "ence",
    "ences",
    "ance",
    "ances",
    "ally",
    "ated",
    "ating",
    "ized",
    "ised",
    "izing",
    "ising",
    "ular",
    "ivity",
    "ities",
    "ously",
    "ively",
    "atory",
    "ative",
    "itional",
    "ional",
    "ingly",
    "ering",
    "itive",
    "atory",
}

# First tokens that are complete words even if second looks like a suffix
COMPLETE_FIRST = {
    "are",
    "were",
    "being",
    "is",
    "was",
    "be",
    "been",
    "very",
    "not",
    "also",
    "more",
    "most",
    "less",
    "so",
    "too",
    "as",
    "or",
    "and",
    "the",
    "a",
    "an",
    "to",
    "of",
    "in",
    "on",
    "for",
    "with",
    "from",
    "by",
    "at",
    "this",
    "that",
    "these",
    "those",
    "their",
    "our",
    "your",
    "his",
    "her",
    "its",
    "they",
    "we",
    "you",
    "he",
    "she",
    "it",
    "one",
    "two",
    "all",
    "any",
    "each",
    "some",
    "such",
    "other",
    "same",
    "own",
    "new",
    "old",
    "high",
    "low",
    "long",
    "short",
    "large",
    "small",
    "good",
    "bad",
    "well",
    "still",
    "even",
    "only",
    "just",
    "than",
    "then",
    "when",
    "where",
    "which",
    "while",
    "what",
    "who",
    "how",
    "why",
    "into",
    "onto",
    "over",
    "under",
    "after",
    "before",
    "about",
    "between",
    "through",
    "during",
    "without",
    "within",
    "among",
    "across",
    "against",
    "toward",
    "towards",
    "upon",
    "per",
    "via",
    "vs",
    "etc",
    "fig",
    "eq",
    "ref",
    "see",
    "note",
    "table",
    "figure",
    "section",
    "chapter",
    "page",
    "vol",
    "no",
    "yes",
    "true",
    "false",
    "null",
    "none",
    "data",
    "cell",
    "gene",
    "time",
    "rate",
    "size",
    "type",
    "form",
    "model",
    "state",
    "level",
    "range",
    "based",
    "using",
    "used",
    "shown",
    "found",
    "given",
    "known",
    "called",
    "like",
    "made",
    "make",
    "take",
    "taken",
    "come",
    "came",
    "went",
    "go",
    "get",
    "got",
    "has",
    "have",
    "had",
    "do",
    "does",
    "did",
    "can",
    "could",
    "may",
    "might",
    "must",
    "shall",
    "should",
    "will",
    "would",
    "need",
    "seem",
    "seems",
    "become",
    "became",
    "remain",
    "remains",
    "appear",
    "appears",
    "include",
    "includes",
    "provide",
    "provides",
    "require",
    "requires",
    "suggest",
    "suggests",
    "indicate",
    "indicates",
    "show",
    "shows",
    "allow",
    "allows",
    "enable",
    "enables",
    "cause",
    "causes",
    "lead",
    "leads",
    "result",
    "results",
    "work",
    "works",
    "working",
    "frame",  # "frame work" sometimes intentional; skip unless clear
    "eye",
    "egg",
    "end",
    "ear",
    "age",
    "ago",
    "one",
    "able",  # "are able" etc.
}

# Explicit high-confidence broken pairs seen in PDF extracts (first, second)
KNOWN_BREAKS = {
    ("transfor", "mative"),
    ("informa", "tion"),
    ("organiza", "tion"),
    ("organisa", "tion"),
    ("adapta", "tion"),
    ("regula", "tion"),
    ("computa", "tion"),
    ("simula", "tion"),
    ("genera", "tion"),
    ("opera", "tion"),
    ("func", "tion"),
    ("interac", "tion"),
    ("activ", "ity"),
    ("electric", "ity"),
    ("plastic", "ity"),
    ("complex", "ity"),
    ("develop", "ment"),
    ("environ", "ment"),
    ("experi", "ment"),
    ("treat", "ment"),
    ("move", "ment"),
    ("require", "ment"),
    ("agree", "ment"),
    ("assess", "ment"),
    ("establish", "ment"),
    ("measure", "ment"),
    ("differ", "ence"),
    ("experi", "ence"),
    ("refer", "ence"),
    ("pres", "ence"),
    ("abs", "ence"),
    ("import", "ance"),
    ("perform", "ance"),
    ("signifi", "cance"),
    ("signif", "icance"),
    ("depend", "ence"),
    ("independ", "ence"),
    ("correspond", "ence"),
    ("recogni", "tion"),
    ("defini", "tion"),
    ("descrip", "tion"),
    ("predic", "tion"),
    ("produc", "tion"),
    ("reduc", "tion"),
    ("induc", "tion"),
    ("conduc", "tion"),
    ("construc", "tion"),
    ("reconstruc", "tion"),
    ("distribu", "tion"),
    ("contribu", "tion"),
    ("evolu", "tion"),
    ("revolu", "tion"),
    ("solu", "tion"),
    ("resolu", "tion"),
    ("popula", "tion"),
    ("stimula", "tion"),
    ("accumula", "tion"),
    ("manipula", "tion"),
    ("interpreta", "tion"),
    ("represen", "tation"),
    ("represen", "tations"),
    ("implemen", "tation"),
    ("implemen", "tations"),
    ("orienta", "tion"),
    ("determina", "tion"),
    ("combina", "tion"),
    ("communica", "tion"),
    ("identifica", "tion"),
    ("classifica", "tion"),
    ("specializa", "tion"),
    ("specialisa", "tion"),
    ("characteriza", "tion"),
    ("characterisa", "tion"),
    ("morphogene", "sis"),
    ("homeosta", "sis"),
    ("metasta", "sis"),
    ("apopto", "sis"),
    ("synap", "ses"),
    ("proce", "sses"),
    ("proce", "ssing"),
    ("addre", "ssing"),
    ("discu", "ssion"),
    ("expres", "sion"),
    ("regres", "sion"),
    ("progres", "sion"),
    ("impres", "sion"),
    ("compas", "sion"),
    ("permis", "sion"),
    ("transmi", "ssion"),
    ("omi", "ssion"),
    ("divi", "sion"),
    ("deci", "sion"),
    ("preci", "sion"),
    ("colli", "sion"),
    ("provi", "sion"),
    ("revi", "sion"),
    ("super", "vision"),
    ("frame", "work"),
    ("net", "work"),
    ("soft", "ware"),
    ("hard", "ware"),
    ("over", "view"),
    ("regenera", "tion"),
    ("differentia", "tion"),
    ("differentia", "tions"),
    ("direc", "tion"),
    ("direc", "tions"),
    ("defec", "tion"),
    ("selec", "tion"),
    ("selec", "tions"),
    ("protec", "tion"),
    ("detec", "tion"),
    ("connec", "tion"),
    ("connec", "tions"),
    ("collec", "tion"),
    ("collec", "tions"),
    ("correla", "tion"),
    ("correla", "tions"),
    ("oscilla", "tion"),
    ("oscilla", "tions"),
    ("migra", "tion"),
    ("migra", "tions"),
    ("forma", "tion"),
    ("forma", "tions"),
    ("informa", "tions"),
    ("transforma", "tion"),
    ("transforma", "tions"),
    ("configura", "tion"),
    ("configura", "tions"),
    ("approxima", "tion"),
    ("approxima", "tions"),
    ("observa", "tion"),
    ("observa", "tions"),
    ("explana", "tion"),
    ("explana", "tions"),
    ("organiza", "tions"),
    ("organisa", "tions"),
    ("investiga", "tion"),
    ("lateraliza", "tion"),
    ("reconstitu", "tion"),
    ("transcrip", "tion"),
    ("inver", "sion"),
    ("inver", "sions"),
    ("inflamma", "tion"),
}

MIDWORD_SPACE = re.compile(r"\b([A-Za-z]{2,}) ([a-z]{2,8})\b")


def yaml_field(text: str, key: str) -> str:
    m = re.search(rf"(?m)^{re.escape(key)}:\s*(.*)$", text)
    if not m:
        return ""
    v = m.group(1).strip()
    if v.startswith('"') and v.endswith('"'):
        v = v[1:-1]
    return v


def body_of(text: str) -> str:
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            return parts[2]
    return text


def looks_like_midword_break(a: str, b: str) -> bool:
    al, bl = a.lower(), b.lower()
    # Skip ALL-CAPS tokens (headers / journal chrome), e.g. "PREPRINT tions"
    if a.isupper() and len(a) >= 3:
        return False
    if (al, bl) in KNOWN_BREAKS:
        return True
    if al in COMPLETE_FIRST:
        return False
    if bl not in SUFFIXES:
        return False
    # first must look truncated: reasonably long, not already ending in suffix
    if len(al) < 4:
        return False
    if al.endswith(tuple(SUFFIXES)):
        return False
    # first should end mid-stem: typically vowel or soft consonant before suffix
    # reject if first is a common adjective/noun that pairs with "able"/"ive" as separate words
    if bl in {"able", "ible"} and al in {
        "are",
        "were",
        "being",
        "is",
        "was",
        "seem",
        "seems",
        "become",
        "becomes",
        "still",
        "also",
        "often",
        "usually",
        "generally",
        "clearly",
        "highly",
        "readily",
        "easily",
        "likely",
        "possibly",
        "potentially",
    }:
        return False
    # Require that joining removes a space in a clearly hyphenated stem:
    # e.g. adapta+tion, informa+tion, develop+ment
    if bl in {"tion", "tions", "sion", "sions"} and al.endswith(
        ("a", "i", "u", "c", "p", "s", "x", "n", "t", "r")
    ):
        return len(al) >= 5
    if bl in {"ment", "ments"} and al.endswith(("p", "e", "t", "s", "n", "g", "l", "r")):
        return len(al) >= 5
    if bl in {"ence", "ences", "ance", "ances"} and al.endswith(("n", "r", "t", "d", "s", "l", "c")):
        return len(al) >= 5
    if bl in {"ity", "ities", "ivity"} and al.endswith(("c", "v", "l", "n", "t", "r", "s")):
        return len(al) >= 5
    if bl in {"sis"} and al.endswith(("a", "o", "e", "i")):
        return len(al) >= 5
    # default: do not join unknown patterns
    return False


def find_midword_candidates(body: str) -> list[tuple[str, str, str]]:
    found = []
    for m in MIDWORD_SPACE.finditer(body):
        a, b = m.group(1), m.group(2)
        if looks_like_midword_break(a, b):
            found.append((a, b, a + b))
    return found


def fix_midword(body: str) -> tuple[str, int]:
    nfix = 0

    def repl(m: re.Match) -> str:
        nonlocal nfix
        a, b = m.group(1), m.group(2)
        if looks_like_midword_break(a, b):
            nfix += 1
            # preserve capitalization of first token
            return a + b
        return m.group(0)

    for _ in range(3):
        body2 = MIDWORD_SPACE.sub(repl, body)
        if body2 == body:
            break
        body = body2
    return body, nfix


def detect_running_headers(body: str) -> int:
    lines = [ln.strip() for ln in body.splitlines() if ln.strip()]
    if len(lines) < 20:
        return 0
    counts = Counter(lines)
    n = 0
    for ln, c in counts.items():
        if c >= 4 and 12 <= len(ln) <= 80 and not ln.startswith("#") and not ln.startswith("{{"):
            if ln.lower() in {
                "abstract",
                "introduction",
                "references",
                "discussion",
                "results",
                "methods",
                "conclusion",
                "conclusions",
                "acknowledgments",
                "acknowledgements",
                "bibliography",
            }:
                continue
            n += c
    return n


def detect_page_wrap_spaces(body: str) -> int:
    return len(re.findall(r"(?m)^ {2,}[A-Za-z]", body))


def scan_file(path: Path, apply_fixes: bool) -> dict:
    raw = path.read_bytes()
    issues: list[str] = []
    counts: dict[str, int] = {}

    if b"\x00" in raw:
        issues.append("null_bytes")
        counts["null_bytes"] = raw.count(b"\x00")

    text = raw.decode("utf-8", errors="replace")
    title = yaml_field(text, "title")
    quality = yaml_field(text, "quality")
    body = body_of(text)

    for ch, name in WEIRD_CHARS.items():
        c = text.count(ch)
        if c:
            issues.append(name)
            counts[name] = c

    mid = find_midword_candidates(body)
    if mid:
        issues.append("midword_breaks")
        counts["midword_breaks"] = len(mid)

    rh = detect_running_headers(body)
    if rh:
        issues.append("repeated_headers")
        counts["repeated_headers"] = rh

    pws = detect_page_wrap_spaces(body)
    if pws >= 15:
        issues.append("page_wrap_spaces")
        counts["page_wrap_spaces"] = pws

    size = path.stat().st_size
    if size < 3500 and quality != "fail":
        issues.append("short_not_marked_fail")
        counts["bytes"] = size

    fixed = 0
    if apply_fixes and (
        "null_bytes" in issues
        or any(
            k in issues
            for k in (
                "soft_hyphen",
                "zwsp",
                "zwnj",
                "zwj",
                "bom",
                "word_joiner",
                "formfeed",
            )
        )
        or "midword_breaks" in issues
    ):
        new_text = text
        for ch in WEIRD_CHARS:
            if ch in new_text:
                new_text = new_text.replace(ch, "")
        if new_text.startswith("---"):
            parts = new_text.split("---", 2)
            if len(parts) >= 3:
                fm, body2 = parts[1], parts[2]
                body2, njoin = fix_midword(body2)
                fixed += njoin
                body2 = re.sub(r"[ \t]{2,}", " ", body2)
                body2 = re.sub(r"\n{3,}", "\n\n", body2)
                new_text = f"---{fm}---{body2}"
        else:
            new_text, njoin = fix_midword(new_text)
            fixed += njoin

        if new_text != text:
            data = new_text.replace("\r\n", "\n").replace("\r", "\n").replace("\x00", "")
            with path.open("w", encoding="utf-8", newline="\n") as fh:
                fh.write(data if data.endswith("\n") else data + "\n")
            counts["fixes_applied"] = fixed

    return {
        "file": path.name,
        "title": (title or "")[:120],
        "quality": quality,
        "bytes": size,
        "issues": issues,
        "counts": counts,
        "midword_examples": sorted({f"{a} {b}" for a, b, _ in mid})[:12],
        "fixed": fixed if apply_fixes else 0,
    }


def main() -> None:
    apply = "--fix" in sys.argv
    files = sorted(p for p in NORM.glob("*.md") if p.name.upper() != "README.MD")
    print(f"Scanning {len(files)} files (fix={apply})")
    rows = []
    issue_totals = Counter()
    files_with = 0
    fixed_files = 0
    for i, p in enumerate(files, 1):
        try:
            row = scan_file(p, apply_fixes=apply)
        except OSError as ex:
            row = {
                "file": p.name,
                "title": "",
                "quality": "",
                "bytes": 0,
                "issues": [f"read_error:{ex}"],
                "counts": {},
                "midword_examples": [],
                "fixed": 0,
            }
        rows.append(row)
        if row["issues"]:
            files_with += 1
            for iss in row["issues"]:
                issue_totals[iss] += 1
        if row.get("fixed"):
            fixed_files += 1
        if i % 100 == 0:
            print(f"  …{i}/{len(files)}")

    mid_ex = Counter()
    for r in rows:
        for ex in r.get("midword_examples") or []:
            mid_ex[ex] += 1

    report = {
        "scanned": len(files),
        "files_with_issues": files_with,
        "issue_totals": dict(issue_totals),
        "fixed_files": fixed_files,
        "top_midword_examples": mid_ex.most_common(40),
        "files": [r for r in rows if r["issues"]],
    }
    with OUT.open("w", encoding="utf-8", newline="\n") as fh:
        json.dump(report, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"files_with_issues={files_with}")
    print("issue_totals:", dict(issue_totals))
    print("top midword:", mid_ex.most_common(25))
    print(f"fixed_files={fixed_files}")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
