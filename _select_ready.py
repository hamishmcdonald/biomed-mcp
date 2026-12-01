#!/usr/bin/env python3
"""Select obtained archive papers that are ready for normalization / RAG."""

from __future__ import annotations

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "levin_archive"
MANIFEST = ARCHIVE / "manifest.json"
OUT = ARCHIVE / "ready_for_normalize.json"

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

FORMAT_RANK = {"latex": 0, "xml": 1, "markdown": 2, "pdf": 3}

# Minimum usable body size (bytes on disk for source; md/xml/latex dirs handled separately)
MIN_BYTES = {
    "latex": 8_000,      # tex package / main file
    "xml": 15_000,       # full JATS usually much larger
    "markdown": 4_000,   # below this is usually abstract-only / chrome
    "pdf": 40_000,       # tiny PDFs often wrong or abstract flyers
}

# Soft body-text minimum after a cheap peek (chars)
MIN_TEXT_CHARS = {
    "latex": 2_000,
    "xml": 2_000,
    "markdown": 2_500,
    "pdf": 1_500,
}

BOOK_MARKERS = ("Embodied_Intelligence_Multidisciplinary",)


def source_size(path: Path, fmt: str) -> int:
    if path.is_dir():
        total = 0
        for p in path.rglob("*"):
            if p.is_file() and p.suffix.lower() in {".tex", ".bib", ".bbl"}:
                total += p.stat().st_size
        return total
    return path.stat().st_size if path.exists() else 0


def peek_text(path: Path, fmt: str, limit: int = 80_000) -> str:
    try:
        if fmt == "latex":
            if path.is_dir():
                cands = list(path.glob("*.tex")) + list(path.rglob("*.tex"))
                prefer = next(
                    (p for p in cands if p.name.lower() in {"manuscript.tex", "main.tex", "paper.tex"}),
                    cands[0] if cands else None,
                )
                if not prefer:
                    return ""
                return prefer.read_text(encoding="utf-8", errors="replace")[:limit]
            return path.read_text(encoding="utf-8", errors="replace")[:limit]
        if fmt in {"xml", "markdown"}:
            return path.read_text(encoding="utf-8", errors="replace")[:limit]
        if fmt == "pdf":
            import PyPDF2

            reader = PyPDF2.PdfReader(str(path))
            parts = []
            for page in reader.pages[:8]:
                parts.append(page.extract_text() or "")
            return "\n".join(parts)[:limit]
    except Exception as ex:
        return f"__PEEK_ERROR__{ex}"
    return ""


def title_tokens(title: str) -> set[str]:
    stop = {
        "the", "a", "an", "and", "or", "of", "in", "on", "for", "to", "with",
        "by", "from", "as", "at", "is", "are", "via", "into", "its", "their",
    }
    words = re.findall(r"[a-z0-9]+", (title or "").lower())
    return {w for w in words if len(w) > 2 and w not in stop}


def pdf_title_match(expected: str, text: str) -> bool:
    toks = title_tokens(expected)
    if len(toks) < 3:
        return True
    head = (text or "").lower()[:4000]
    hit = sum(1 for t in toks if t in head)
    return hit >= max(3, int(0.45 * len(toks)))


def looks_like_stub(fmt: str, text: str) -> str | None:
    if text.startswith("__PEEK_ERROR__"):
        return f"peek_error:{text[14:80]}"
    low = text.lower()
    # publisher chrome / access walls common in bad markdown scrapes
    wall_markers = [
        "buy this article",
        "access options",
        "log in to view",
        "purchase pdf",
        "get access",
        "subscribe to unlock",
    ]
    if any(m in low for m in wall_markers) and len(text) < 12_000:
        return "paywall_chrome"
    # abstract-only markdown: little structure beyond abstract
    if fmt == "markdown":
        body = re.sub(r"(?is)^#.*?\n", "", text)
        if len(body) < MIN_TEXT_CHARS["markdown"]:
            return "too_short_markdown"
        # many stubs are almost only abstract + refs chrome
        if "abstract" in low and len(text) < 6_000 and text.count("\n") < 80:
            return "likely_abstract_stub"
    if len(text.strip()) < MIN_TEXT_CHARS.get(fmt, 2000):
        return f"too_short_text<{MIN_TEXT_CHARS.get(fmt)}"
    return None


def doi_key(doi: str) -> str:
    return (doi or "").strip().lower().rstrip("/")


def resolve_local(rel: str) -> Path:
    """Manifest paths are often Windows-style (levin_archive\\papers\\...)."""
    rel = (rel or "").replace("\\", "/").lstrip("./")
    return ROOT / rel


def main() -> None:
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    obtained = []
    for idx, e in enumerate(m.get("entries", [])):
        st = e.get("status")
        if st not in FORMAT_RANK:
            continue
        rel = e.get("local_path") or ""
        path = resolve_local(rel)
        if not rel or not path.exists():
            continue
        e = dict(e)
        e["_manifest_index"] = idx
        # Keep a slash-normalized path for downstream tools on Linux.
        e["local_path"] = str(path.relative_to(ROOT)).replace("\\", "/")
        obtained.append(e)

    # Group by DOI when present; else by year+normalized title
    groups: dict[str, list] = defaultdict(list)
    for e in obtained:
        dk = doi_key(e.get("doi") or "")
        if dk:
            key = f"doi:{dk}"
        else:
            t = re.sub(r"\W+", " ", (e.get("title") or "").lower()).strip()[:80]
            key = f"title:{(e.get('year') or '')}:{t}"
        groups[key].append(e)

    selected = []
    rejected = []
    deferred = []

    for key, items in groups.items():
        # best format first
        items_sorted = sorted(items, key=lambda e: FORMAT_RANK.get(e.get("status"), 9))
        winner = None
        alts = []
        for e in items_sorted:
            fmt = e["status"]
            rel = e["local_path"]
            path = resolve_local(rel)
            size = source_size(path, fmt)
            reason = None

            if any(b in rel for b in BOOK_MARKERS):
                deferred.append(
                    {
                        "title": e.get("title"),
                        "year": e.get("year"),
                        "doi": e.get("doi"),
                        "format": fmt,
                        "path": rel,
                        "reason": "book_deferred_separate_pass",
                        "bytes": size,
                    }
                )
                continue

            if size < MIN_BYTES.get(fmt, 0):
                reason = f"source_too_small:{size}<{MIN_BYTES[fmt]}"
            else:
                text = peek_text(path, fmt)
                stub = looks_like_stub(fmt, text)
                if stub:
                    reason = stub
                elif fmt == "pdf" and not pdf_title_match(e.get("title") or "", text):
                    reason = "pdf_title_mismatch_suspect"

            rec = {
                "title": e.get("title"),
                "year": e.get("year"),
                "doi": e.get("doi"),
                "format": fmt,
                "path": rel,
                "bytes": size,
                "manifest_index": e.get("_manifest_index", -1),
                "entry_id": e.get("id") or e.get("uid") or "",
            }
            if reason:
                rec["reason"] = reason
                alts.append(rec)
                continue

            # first good candidate in preference order wins
            if winner is None:
                winner = {**rec, "group_key": key, "duplicates_skipped": []}
            else:
                winner["duplicates_skipped"].append(f"{fmt}:{rel}")
                alts.append({**rec, "reason": f"duplicate_worse_than_{winner['format']}"})

        if winner:
            selected.append(winner)
            for a in alts:
                if a.get("reason", "").startswith("duplicate"):
                    rejected.append(a)
                else:
                    # worse formats that also failed quality — still reject
                    rejected.append(a)
        else:
            # no winner: keep all failures in rejected (group had only bad/deferred)
            for a in alts:
                rejected.append(a)

    # Deduplicate rejected list noise a bit: keep unique paths
    seen_rej = set()
    rej_unique = []
    for r in rejected:
        p = r["path"]
        if p in seen_rej:
            continue
        seen_rej.add(p)
        rej_unique.append(r)

    selected.sort(key=lambda x: (str(x.get("year") or ""), x.get("title") or ""), reverse=True)

    report = {
        "obtained_total": len(obtained),
        "groups": len(groups),
        "selected_count": len(selected),
        "rejected_count": len(rej_unique),
        "deferred_count": len(deferred),
        "selected_by_format": dict(Counter(s["format"] for s in selected)),
        "rejected_by_reason": dict(Counter(r.get("reason", "?") for r in rej_unique)),
        "selected": selected,
        "rejected": rej_unique,
        "deferred": deferred,
    }
    OUT.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    print(f"obtained={len(obtained)} groups={len(groups)}")
    print(f"selected={len(selected)} {dict(Counter(s['format'] for s in selected))}")
    print(f"rejected={len(rej_unique)} reasons={dict(Counter(r.get('reason','?') for r in rej_unique))}")
    print(f"deferred={len(deferred)}")
    print(f"wrote {OUT}")
    print("\n--- selected sample (first 15) ---")
    for s in selected[:15]:
        print(f"  [{s['format']}] {s['year']} {(s['title'] or '')[:70]}")
    print("\n--- rejected sample (first 20) ---")
    for r in rej_unique[:20]:
        print(f"  [{r['format']}] {r.get('reason')} | {(r['title'] or '')[:55]}")


if __name__ == "__main__":
    main()
