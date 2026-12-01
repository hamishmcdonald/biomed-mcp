#!/usr/bin/env python3
"""Recover author-hosted OSF / Preprints.org PDFs for paywalled preprint DOIs.

Legal OA only (OSF / PsyArXiv / Preprints.org downloads). No Sci-Hub.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import io
import zipfile

from build_levin_archive import (  # noqa: E402
    ARCHIVE,
    MANIFEST_PATH,
    ROOT,
    SESSION,
    base_name,
    is_pdf_bytes,
    log,
    save_bytes,
    sleep_polite,
    target_dir,
    try_pdf,
    write_report,
    _succeed,
)

OUT = ARCHIVE / "osf_preprint_recovery.json"


def osf_guid(doi: str) -> str | None:
    m = re.search(r"osf\.io/([a-z0-9]+)", (doi or "").lower())
    return m.group(1) if m else None


def preprints_id(doi: str) -> str | None:
    m = re.search(r"preprints(\d{6}\.\d+)", (doi or "").lower())
    return m.group(1) if m else None


def candidate_urls(doi: str) -> list[str]:
    urls: list[str] = []
    guid = osf_guid(doi)
    if guid:
        urls.extend(
            [
                f"https://osf.io/{guid}/download",
                f"https://osf.io/{guid}/download?format=pdf",
            ]
        )
    pid = preprints_id(doi)
    if pid:
        # Prefer latest-ish versions; try_pdf follows HTML PDF links when needed.
        for ver in ("", "/v3", "/v2", "/v1"):
            urls.append(f"https://www.preprints.org/manuscript/{pid}{ver}/download")
    return urls


def _docx_zip_to_markdown(data: bytes) -> str | None:
    """Extract plain Markdown-ish text from a DOCX (OOXML zip)."""
    try:
        from docx import Document  # type: ignore
    except Exception:
        Document = None  # type: ignore
    if Document is not None:
        try:
            doc = Document(io.BytesIO(data))
            paras = [p.text.strip() for p in doc.paragraphs if p.text and p.text.strip()]
            md = "\n\n".join(paras).strip()
            return md if len(md) >= 800 else None
        except Exception:
            pass
    # Fallback: raw document.xml text nodes
    try:
        from xml.etree import ElementTree as ET

        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            xml = zf.read("word/document.xml")
        root = ET.fromstring(xml)
        ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
        paras = []
        for p in root.findall(".//w:p", ns):
            texts = [t.text for t in p.findall(".//w:t", ns) if t.text]
            if texts:
                paras.append("".join(texts))
        md = "\n\n".join(paras).strip()
        return md if len(md) >= 800 else None
    except Exception as ex:
        log(f"  docx parse error: {ex}")
        return None


def try_osf_zip_pdf(entry: dict, url: str) -> str | None:
    """Some OSF downloads are ZIPs: PDF inside, or a DOCX (convert to markdown)."""
    try:
        r = SESSION.get(url, timeout=120, allow_redirects=True)
    except Exception as ex:
        log(f"  zip GET error: {ex}")
        return None
    if r.status_code != 200 or not r.content:
        return None
    data = r.content
    if is_pdf_bytes(data):
        path = target_dir(entry) / f"{base_name(entry)}.pdf"
        save_bytes(path, data)
        entry["local_path"] = str(path.relative_to(ROOT))
        entry["resolved_url"] = url
        return "pdf"
    if data[:2] != b"PK":
        return None
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            names = zf.namelist()
            pdf_names = [n for n in names if n.lower().endswith(".pdf")]
            is_docx = "word/document.xml" in names
    except Exception as ex:
        log(f"  zip parse error: {ex}")
        return None

    if pdf_names:
        with zipfile.ZipFile(io.BytesIO(data)) as zf:
            pdf_names.sort(key=lambda n: zf.getinfo(n).file_size, reverse=True)
            pdf_bytes = zf.read(pdf_names[0])
        if not is_pdf_bytes(pdf_bytes):
            return None
        path = target_dir(entry) / f"{base_name(entry)}.pdf"
        save_bytes(path, pdf_bytes)
        entry["local_path"] = str(path.relative_to(ROOT))
        entry["resolved_url"] = url
        log(f"  extracted {pdf_names[0]} ({len(pdf_bytes)} bytes) from OSF zip")
        return "pdf"

    if is_docx:
        md = _docx_zip_to_markdown(data)
        if not md:
            return None
        path = target_dir(entry) / f"{base_name(entry)}.md"
        path.write_text(md, encoding="utf-8")
        entry["local_path"] = str(path.relative_to(ROOT))
        entry["resolved_url"] = url
        log(f"  extracted DOCX -> markdown ({len(md)} chars)")
        return "markdown"
    return None


def main() -> None:
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    targets = []
    for e in manifest["entries"]:
        if e.get("status") != "paywalled":
            continue
        depth = e.get("citation_depth")
        if isinstance(depth, int) and depth > 0:
            continue
        cat = (e.get("category") or e.get("content_type") or "").lower()
        if cat != "preprint":
            continue
        doi = (e.get("doi") or "").strip()
        if not doi or not (osf_guid(doi) or preprints_id(doi)):
            continue
        targets.append(e)

    log(f"OSF/Preprints recovery targets: {len(targets)}")
    recovered = 0
    failed = 0
    results = []

    for i, e in enumerate(targets, 1):
        doi = e.get("doi") or ""
        title = (e.get("title") or "")[:70]
        log(f"\n[{i}/{len(targets)}] {e.get('year')} {title}")
        log(f"  doi={doi}")
        got = False
        used = ""
        for url in candidate_urls(doi):
            sleep_polite(0.45)
            fmt = None
            try:
                fmt = try_pdf(e, url)
            except Exception as ex:
                log(f"  try error: {ex}")
            if not fmt:
                try:
                    fmt = try_osf_zip_pdf(e, url)
                except Exception as ex:
                    log(f"  zip try error: {ex}")
            if fmt:
                _succeed(e, fmt, url, "recovered/osf_preprint")
                recovered += 1
                got = True
                used = url
                break
        if not got:
            failed += 1
            log("  FAILED")
        results.append(
            {
                "year": e.get("year"),
                "title": e.get("title"),
                "doi": doi,
                "recovered": got,
                "url": used,
                "path": e.get("local_path"),
                "status": e.get("status"),
            }
        )
        if i % 3 == 0 or got:
            MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    write_report(manifest)
    summary = {"attempted": len(targets), "recovered": recovered, "failed": failed, "results": results}
    OUT.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    log(f"\nDONE attempted={len(targets)} recovered={recovered} failed={failed}")
    log(f"wrote {OUT}")


if __name__ == "__main__":
    main()
