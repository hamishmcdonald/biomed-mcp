#!/usr/bin/env python3
"""
Normalize archived Levin papers (latex / xml / markdown / pdf) into clean Markdown
with machine-readable citation tags.

Inline citation tag format (searchable later):
  {{cite key="BibKey" doi="10.x" pmid="123" label="1" text="Author et al., 2020"}}

Output filenames use UpperCamelCase stems (year + author + title words + format + id).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Optional
from xml.etree import ElementTree as ET

from bs4 import BeautifulSoup

try:
    import fitz  # PyMuPDF
except ImportError:  # pragma: no cover
    fitz = None  # type: ignore

try:
    import PyPDF2
except ImportError:  # pragma: no cover
    PyPDF2 = None  # type: ignore

ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT / "levin_archive"
PAPERS = ARCHIVE / "papers"
NORMALIZED = ARCHIVE / "normalized"
MANIFEST = ARCHIVE / "manifest.json"

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

CITE_TAG_CAP = 150
STUB_BODY_MIN = 2500
FORMAT_RANK = {"latex": 0, "xml": 1, "markdown": 2, "pdf": 3}

PDF_SECTION_HEADINGS = re.compile(
    r"^(Abstract|Summary|Introduction|Background|Methods?|Materials and Methods|"
    r"Results|Discussion|Conclusions?|Acknowledgments?|Acknowledgements?|"
    r"References|Bibliography|Supplementary Materials?)\s*$",
    re.I,
)


def log(msg: str) -> None:
    print(msg, flush=True)


# -------------------- citation helpers --------------------

def cite_tag(meta: dict[str, str]) -> str:
    parts = []
    for k in ("key", "doi", "pmid", "label", "text"):
        v = (meta.get(k) or "").strip()
        if v:
            v = v.replace('"', "'")
            parts.append(f'{k}="{v}"')
    return "{{cite " + " ".join(parts) + "}}"


def clean_ws(text: str) -> str:
    text = text.replace("\ufeff", "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def yaml_escape(s: str) -> str:
    return (s or "").replace('"', '\\"')


def write_text_lf(path: Path, text: str) -> None:
    data = text.replace("\r\n", "\n").replace("\r", "\n").replace("\x00", "")
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(data)


def clean_title(title: str) -> str:
    """Strip leading commas and trailing journal/volume noise from manifest titles."""
    t = (title or "").strip()
    t = re.sub(r"^[\s,]+", "", t)
    # Drop trailing " , Journal , vol..." / " , M.D" / " [cover]"
    t = re.sub(
        r"\s*,\s*(?:"
        r"International Journal|Journal|Nature|Cell|Science|BioEssays|Bioelectromagnetics|"
        r"Developmental|Physics Today|Organisms|The Scientist|Aeon|Distill|Seminars|"
        r"Annual Review|Macromolecular|Subtle Energies|Computers and Graphics|"
        r"The Dec Professional|Laterality|Medical Hypotheses|Proceedings of|"
        r"IEEE |Robotics:|in [A-Z].*"
        r").*$",
        "",
        t,
        flags=re.I,
    )
    t = re.sub(r"\s*,\s*M\.?D\.?\s*$", "", t, flags=re.I)
    t = re.sub(r"\s*\[cover\]\s*$", "", t, flags=re.I)
    t = re.sub(r"\s{2,}", " ", t).strip(" ,")
    return t


def title_tokens(title: str) -> set[str]:
    stop = {
        "the", "a", "an", "and", "or", "of", "in", "on", "for", "to", "with",
        "by", "from", "as", "at", "is", "are", "via", "into", "its", "their",
    }
    words = re.findall(r"[a-z0-9]+", (title or "").lower())
    return {w for w in words if len(w) > 2 and w not in stop}


def titles_compatible(expected: str, candidate: str) -> bool:
    exp = title_tokens(expected)
    got = title_tokens(candidate)
    if not exp or not got:
        return True
    need = max(2, int(0.45 * len(exp)))
    return len(exp & got) >= need


def choose_title(meta_title: str, candidate: str = "") -> str:
    cleaned = clean_title(meta_title)
    cand = clean_title(candidate) if candidate else ""
    if cleaned and cand and titles_compatible(cleaned, cand):
        # Prefer the longer readable candidate when compatible
        return cand if len(cand) >= len(cleaned) * 0.6 else cleaned
    if cleaned:
        return cleaned
    return cand or meta_title or "Untitled"


def strip_empty_headings(text: str) -> str:
    text = re.sub(r"(?m)^#{1,6}\s*$", "", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def body_char_count(md: str) -> int:
    body = md.split("---", 2)[-1] if md.startswith("---") else md
    # exclude headings-only
    body = re.sub(r"(?m)^#+\s*.*$", "", body)
    return len(re.sub(r"\s+", "", body))


def assess_quality(md: str, fmt: str, suspect: bool = False) -> tuple[str, list[str]]:
    reasons: list[str] = []
    body = md.split("---", 2)[-1] if md.startswith("---") else md
    chars = body_char_count(md)
    headings = len(re.findall(r"(?m)^#{1,3} ", body))
    if suspect or "**WARNING:**" in body[:2000]:
        reasons.append("content_suspect")
    if chars < STUB_BODY_MIN:
        reasons.append("stub_or_too_short")
    if headings < 2 and len(md) > 10_000 and fmt == "pdf":
        reasons.append("few_headings")
    if "content_suspect" in reasons or "stub_or_too_short" in reasons:
        grade = "fail"
    elif reasons:
        grade = "warn"
    else:
        grade = "ok"
    return grade, reasons


def inject_frontmatter_fields(md: str, fields: dict[str, str]) -> str:
    if not md.startswith("---"):
        return md
    parts = md.split("---", 2)
    if len(parts) < 3:
        return md
    fm = parts[1]
    body = parts[2]
    for key, val in fields.items():
        pat = re.compile(rf"(?m)^{re.escape(key)}:\s*.*$")
        line = f'{key}: "{yaml_escape(val)}"' if not val.startswith(("true", "false")) and not val.isdigit() else f"{key}: {val}"
        if key in {"content_suspect", "pages"} or val in {"true", "false"} or re.fullmatch(r"\d+", val or ""):
            line = f"{key}: {val}"
        if pat.search(fm):
            fm = pat.sub(line, fm)
        else:
            fm = fm.rstrip() + "\n" + line + "\n"
    return f"---{fm}---{body}"


# -------------------- LaTeX --------------------

LATEX_COMMANDS_DROP = re.compile(
    r"\\(vspace|hspace|label|includegraphics|orcidlink|cref|Cref|ref|pageref)\*?\{[^}]*\}"
)


def strip_latex_commands(text: str) -> str:
    text = re.sub(r"%.*?$", "", text, flags=re.M)
    text = re.sub(r"\\begin\{abstract\}", "\n\n## Abstract\n\n", text, flags=re.I)
    text = re.sub(r"\\end\{abstract\}", "\n\n", text, flags=re.I)
    text = re.sub(r"\\section\*?\{([^}]*)\}", r"\n\n## \1\n\n", text)
    text = re.sub(r"\\subsection\*?\{([^}]*)\}", r"\n\n### \1\n\n", text)
    text = re.sub(r"\\subsubsection\*?\{([^}]*)\}", r"\n\n#### \1\n\n", text)
    text = re.sub(r"\\textbf\{([^}]*)\}", r"**\1**", text)
    text = re.sub(r"\\textit\{([^}]*)\}", r"*\1*", text)
    text = re.sub(r"\\emph\{([^}]*)\}", r"*\1*", text)
    text = re.sub(r"\\texttt\{([^}]*)\}", r"`\1`", text)
    text = re.sub(r"\\href\{[^}]*\}\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\url\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\(figure|fig|table|tab)~?", "", text, flags=re.I)
    text = LATEX_COMMANDS_DROP.sub("", text)
    text = text.replace("\\%", "%")
    text = text.replace("\\&", "&")
    text = text.replace("\\_", "_")
    text = text.replace("~", " ")
    # Remove remaining latex macros but keep placeholder tokens like <<CITE0>>
    text = re.sub(r"\\[a-zA-Z]+\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})?", "", text)
    text = re.sub(r"[{}]", "", text)
    return text


def parse_bibtex(bib_text: str) -> dict[str, dict[str, str]]:
    entries: dict[str, dict[str, str]] = {}
    for m in re.finditer(
        r"@(\w+)\s*\{\s*([^,\s]+)\s*,(.*?)\n\s*\}",
        bib_text,
        flags=re.S | re.I,
    ):
        entry_type, key, body = m.group(1), m.group(2), m.group(3)
        fields = {"type": entry_type, "key": key}
        for fm in re.finditer(r"(\w+)\s*=\s*\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", body, flags=re.S):
            fields[fm.group(1).lower()] = clean_ws(fm.group(2))
        # also unquoted = "..."
        for fm in re.finditer(r'(\w+)\s*=\s*"([^"]*)"', body, flags=re.S):
            fields.setdefault(fm.group(1).lower(), clean_ws(fm.group(2)))
        doi = fields.get("doi", "")
        doi = doi.replace("https://doi.org/", "").replace("http://doi.org/", "")
        fields["doi"] = doi
        entries[key] = fields
    return entries


def latex_to_md(path: Path, meta: dict[str, Any]) -> tuple[str, list[dict[str, str]]]:
    # path may be a directory
    if path.is_dir():
        tex_files = list(path.glob("*.tex")) + list(path.rglob("*.tex"))
        bib_files = list(path.glob("*.bib")) + list(path.rglob("*.bib"))
        tex_path = next((p for p in tex_files if p.name.lower() in {"manuscript.tex", "main.tex", "paper.tex"}), None)
        if not tex_path and tex_files:
            tex_path = max(tex_files, key=lambda p: p.stat().st_size)
        if not tex_path:
            raise FileNotFoundError(f"No .tex in {path}")
        bib_map: dict[str, dict[str, str]] = {}
        for b in bib_files:
            bib_map.update(parse_bibtex(b.read_text(encoding="utf-8", errors="replace")))
        tex = tex_path.read_text(encoding="utf-8", errors="replace")
    else:
        tex = path.read_text(encoding="utf-8", errors="replace")
        bib_map = {}
        bib_sibling = path.with_suffix(".bib")
        if bib_sibling.exists():
            bib_map = parse_bibtex(bib_sibling.read_text(encoding="utf-8", errors="replace"))

    title_m = re.search(r"\\title\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", tex, flags=re.S)
    tex_title = clean_ws(strip_latex_commands(title_m.group(1))) if title_m else ""
    title = choose_title(meta.get("title") or "", tex_title) or path.stem

    # Drop preamble
    body_m = re.search(r"\\begin\{document\}(.*)\\end\{document\}", tex, flags=re.S | re.I)
    body = body_m.group(1) if body_m else tex
    body = re.sub(r"\\maketitle", "", body)
    body = re.sub(r"\\tableofcontents", "", body)
    body = re.sub(r"\\begin\{figure\*?\}.*?\\end\{figure\*?\}", "", body, flags=re.S | re.I)
    body = re.sub(r"\\begin\{table\*?\}.*?\\end\{table\*?\}", "", body, flags=re.S | re.I)
    body = re.sub(r"\\bibliography\{[^}]*\}", "", body)
    body = re.sub(r"\\bibliographystyle\{[^}]*\}", "", body)
    # Drop author/affiliation blocks often left before abstract
    body = re.sub(
        r"(?:\\author|\\affil|\\thanks)[^\n]*\n?",
        "",
        body,
        flags=re.I,
    )

    citations: list[dict[str, str]] = []
    seen_keys = set()
    placeholders: dict[str, str] = {}

    def repl_cite(m: re.Match) -> str:
        keys = [k.strip() for k in m.group(1).split(",") if k.strip()]
        tags = []
        for key in keys:
            info = bib_map.get(key, {"key": key})
            authors = info.get("author", "")
            year = info.get("year", "")
            first_author = authors.split(" and ")[0].strip() if authors else key
            if "," in first_author:
                short = first_author.split(",")[0].strip()
            else:
                parts = first_author.split()
                short = parts[-1] if parts else first_author
            if authors and (" and " in authors or authors.count(",") >= 1):
                text = f"{short} et al., {year}".strip(" ,") if year else f"{short} et al."
            else:
                text = f"{short}, {year}".strip(" ,") if year else short
            doi = (info.get("doi") or "").replace("https://doi.org/", "").replace("http://dx.doi.org/", "")
            rec = {
                "key": key,
                "doi": doi,
                "pmid": info.get("pmid", ""),
                "label": "",
                "text": text,
                "title": info.get("title", ""),
                "author": authors,
                "year": year,
                "journal": info.get("journal") or info.get("booktitle") or "",
            }
            if key not in seen_keys:
                citations.append(rec)
                seen_keys.add(key)
            tags.append(cite_tag(rec))
        token = f"<<CITE{len(placeholders)}>>"
        placeholders[token] = " ".join(tags)
        return token

    body = re.sub(r"\\cite[a-zA-Z]*\{([^}]+)\}", repl_cite, body)
    body = strip_latex_commands(body)
    for token, tag in placeholders.items():
        body = body.replace(token, tag)
    # Clean leftover TeX artifacts common in author blocks
    body = re.sub(r"\$\^[^$]*\$", "", body)
    body = re.sub(r"\\\s*", " ", body)
    body = re.sub(r"\\`", "'", body)
    body = re.sub(r"(?i)\bAbstract\s+", "\n\n## Abstract\n\n", body, count=1)
    body = re.sub(r"(?i)\bKeywords?\s+", "\n\n**Keywords:** ", body, count=1)
    # Drop long affiliation-looking lines (address / email dumps) before abstract
    lines_out = []
    hit_abstract = False
    for ln in body.splitlines():
        if re.match(r"^##\s+Abstract\b", ln):
            hit_abstract = True
        if not hit_abstract:
            if re.search(r"(E-mail|Corresponding author|USA\\|FRANCE|University,|Dept\.|Department of)", ln, re.I):
                continue
            if re.match(r"^[\d\s,;$^\\a-z]{0,8}$", ln.strip()):
                continue
        lines_out.append(ln)
    body = strip_empty_headings(clean_ws("\n".join(lines_out)))

    md = [
        "---",
        f'title: "{yaml_escape(title)}"',
        f'year: "{meta.get("year") or ""}"',
        f'doi: "{meta.get("doi") or ""}"',
        f'source_format: "latex"',
        f'source_path: "{yaml_escape(str(path.relative_to(ROOT) if path.is_relative_to(ROOT) else path))}"',
        'quality: "ok"',
        "---",
        "",
        f"# {title}",
        "",
        body,
        "",
    ]
    if citations:
        md.append("## Bibliography")
        md.append("")
        for c in citations:
            line = f'- {cite_tag(c)} {c.get("author","")} ({c.get("year","")}). {c.get("title","")} {c.get("journal","")}'.strip()
            md.append(line)
        md.append("")
    out = "\n".join(md)
    grade, reasons = assess_quality(out, "latex")
    out = inject_frontmatter_fields(
        out,
        {
            "quality": grade,
            "quality_reasons": ",".join(reasons) if reasons else "",
        },
    )
    return out, citations


# -------------------- JATS XML --------------------

def local(tag: str) -> str:
    return tag.split("}")[-1].lower() if tag else ""


def xml_text(el: Optional[ET.Element]) -> str:
    if el is None:
        return ""
    return clean_ws("".join(el.itertext()))


def jats_to_md(path: Path, meta: dict[str, Any]) -> tuple[str, list[dict[str, str]]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    # Some PMC dumps wrap in pmc-articleset
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        # fallback via BeautifulSoup xml
        soup = BeautifulSoup(raw, "html.parser")
        title = soup.find("article-title")
        body = soup.get_text("\n", strip=True)
        md = f"# {title.get_text() if title else meta.get('title')}\n\n{body}"
        return md, []

    article = root
    if local(root.tag) != "article":
        for child in root.iter():
            if local(child.tag) == "article":
                article = child
                break

    # Build ref map id -> meta
    ref_map: dict[str, dict[str, str]] = {}
    citations: list[dict[str, str]] = []
    for ref in article.iter():
        if local(ref.tag) != "ref":
            continue
        rid = ref.attrib.get("id", "")
        label_el = next((c for c in ref if local(c.tag) == "label"), None)
        label = xml_text(label_el)
        doi = ""
        pmid = ""
        article_title = ""
        source = ""
        year = ""
        authors = []
        for node in ref.iter():
            ln = local(node.tag)
            if ln == "pub-id":
                pub_type = (node.attrib.get("pub-id-type") or "").lower()
                if pub_type == "doi":
                    doi = xml_text(node)
                elif pub_type == "pmid":
                    pmid = xml_text(node)
            if ln == "ext-link":
                lt = (node.attrib.get("ext-link-type") or "").lower()
                href = node.attrib.get("{http://www.w3.org/1999/xlink}href") or node.attrib.get("href") or xml_text(node)
                if lt == "doi" and not doi:
                    doi = href.replace("https://doi.org/", "")
                if lt == "pmid" and not pmid:
                    pmid = href
            if ln == "article-title":
                article_title = xml_text(node)
            if ln == "source":
                source = xml_text(node)
            if ln == "year":
                year = xml_text(node)
            if ln == "surname":
                authors.append(xml_text(node))
            if ln == "named-content" and (node.attrib.get("content-type") or "") == "citation-string":
                cite_str = xml_text(node)
                if not article_title:
                    article_title = cite_str[:240]
                if not authors:
                    # "Navarro X., Vivó M., and Valero‐Cabré A., “Title,” Journal"
                    am = re.match(r"^([^“\"]+?)(?:,\s*[“\"]|\.\s*[“\"])", cite_str)
                    if am:
                        name_blob = am.group(1)
                        # take first surname-ish token before first comma
                        authors = [name_blob.split(",")[0].strip()]
                if not year:
                    ym = re.search(r"\b((?:19|20)\d{2})\b", cite_str)
                    if ym:
                        year = ym.group(1)
        # DOI from citation string
        if not doi:
            m = re.search(r"10\.\d{4,9}/\S+", article_title)
            if m:
                doi = m.group(0).rstrip(".,;")
        author = ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else "")
        if authors and year:
            first = authors[0].split()[0]
            text = f"{first} et al., {year}"
        else:
            text = label or rid
        rec = {
            "key": rid or label,
            "doi": doi,
            "pmid": pmid,
            "label": label,
            "text": text,
            "title": article_title,
            "author": author,
            "year": year,
            "journal": source,
        }
        if rid:
            ref_map[rid] = rec
        if label:
            ref_map[label] = rec
        citations.append(rec)

    title_el = next((n for n in article.iter() if local(n.tag) == "article-title"), None)
    title = choose_title(meta.get("title") or "", xml_text(title_el)) or path.stem

    abstract_parts = []
    for n in article.iter():
        if local(n.tag) == "abstract":
            # Prefer paragraph text inside abstract; skip nested titles/keywords
            paras = [xml_text(p) for p in n.iter() if local(p.tag) == "p"]
            abs_txt = "\n\n".join(p for p in paras if p) or xml_text(n)
            abs_txt = re.sub(r"^abstract\s*", "", abs_txt, flags=re.I)
            abs_txt = re.sub(r"\s*keywords?:.*$", "", abs_txt, flags=re.I | re.S)
            abstract_parts.append(clean_ws(abs_txt))
            break

    def clean_section_title(sec_title: str) -> str:
        sec_title = re.sub(r"^\d+(\.\d+)*\.?\s*", "", sec_title).strip()
        return "" if re.fullmatch(r"\d+(\.\d+)*\.?", sec_title) else sec_title

    def strip_leading_number(text: str) -> str:
        return re.sub(r"^\d+(\.\d+)*\.?\s*", "", text).strip()

    def render_body(el: ET.Element) -> str:
        chunks: list[str] = []
        for child in list(el):
            ln = local(child.tag)
            if ln in {"sec", "section"}:
                sec_title = ""
                for c in child:
                    if local(c.tag) == "title":
                        sec_title = clean_section_title(xml_text(c))
                        break
                if sec_title:
                    chunks.append(f"\n\n## {sec_title}\n\n")
                chunks.append(render_body(child))
            elif ln == "title":
                continue
            elif ln == "p":
                para = strip_leading_number(render_inline(child))
                if para and not re.fullmatch(r"\d+(\.\d+)*\.?", para):
                    chunks.append(para + "\n\n")
            elif ln in {"fig", "table-wrap", "boxed-text"}:
                continue
            else:
                chunks.append(render_body(child))
        if not list(el) and xml_text(el):
            chunks.append(xml_text(el))
        return "".join(chunks)

    def render_inline(el: ET.Element) -> str:
        parts: list[str] = []
        if el.text:
            parts.append(el.text)
        for child in list(el):
            ln = local(child.tag)
            if ln == "xref" and (child.attrib.get("ref-type") or "") in {"bibr", "ref"}:
                rid = child.attrib.get("rid", "")
                tags = []
                for one in re.split(r"\s+", rid.strip()):
                    rec = dict(ref_map.get(one, {"key": one, "label": xml_text(child) or one, "text": xml_text(child) or one}))
                    # Prefer human-readable text over bare numeric labels when possible
                    if rec.get("author") and rec.get("year"):
                        first = rec["author"].split(",")[0].strip()
                        rec["text"] = f"{first} et al., {rec['year']}" if " et al" in rec["author"] or "," in rec["author"] else f"{first}, {rec['year']}"
                    tags.append(cite_tag(rec))
                parts.append(" ".join(tags) if tags else cite_tag({"label": xml_text(child)}))
            elif ln in {"italic", "i", "em"}:
                parts.append(f"*{xml_text(child)}*")
            elif ln in {"bold", "b", "strong"}:
                parts.append(f"**{xml_text(child)}**")
            else:
                parts.append(render_inline(child) if list(child) else xml_text(child))
            if child.tail:
                parts.append(child.tail)
        return clean_ws("".join(parts))

    body_el = next((n for n in article.iter() if local(n.tag) == "body"), None)
    body_md = render_body(body_el) if body_el else ""
    # Post-clean glued section numbers: "2.1.To characterize" / lone "2."
    body_md = re.sub(r"(?m)^(?:\d+(?:\.\d+)*)\.(?=[A-Za-z*])", "", body_md)
    body_md = re.sub(r"(?m)^\d+(?:\.\d+)*\.\s*$", "", body_md)
    # MathML/TeX fragments sometimes embedded in JATS text
    body_md = re.sub(r"\\begin\{document\}\$\$([^$]+)\$\$\\end\{document\}", r"\1", body_md)
    body_md = re.sub(r"\n{3,}", "\n\n", body_md)

    md = [
        "---",
        f'title: "{yaml_escape(title)}"',
        f'year: "{meta.get("year") or ""}"',
        f'doi: "{meta.get("doi") or ""}"',
        f'source_format: "xml"',
        f'source_path: "{yaml_escape(str(path.relative_to(ROOT)))}"',
        'quality: "ok"',
        "---",
        "",
        f"# {title}",
        "",
    ]
    if abstract_parts:
        md += ["## Abstract", "", abstract_parts[0], ""]
    md += [strip_empty_headings(clean_ws(body_md)), ""]
    if citations:
        md += ["## Bibliography", ""]
        for c in citations:
            md.append(
                f'- {cite_tag(c)} {c.get("author","")} ({c.get("year","")}). {c.get("title","")} {c.get("journal","")}'.strip()
            )
        md.append("")
    out = "\n".join(md)
    grade, reasons = assess_quality(out, "xml")
    out = inject_frontmatter_fields(
        out,
        {"quality": grade, "quality_reasons": ",".join(reasons) if reasons else ""},
    )
    return out, citations


# -------------------- existing Markdown --------------------

NAV_LINE = re.compile(
    r"^(?:- )?(Home|Journals|English|Français|Article contents|Access options|Article purchase|"
    r"Temporarily unavailable|Metrics|Related commentaries.*|Published online.*|Commentary|"
    r"Author information|Copyright and License information|Keywords:.*|"
    r"Article notes|Corresponding author\.?|Accepted .*Issue date.*|"
    r"Published by the Royal Society.*|One contribution of .*|"
    r"Find this author on.*|Search for this author on.*|"
    r"Share\s*$|BlueSky|LinkedIn|Facebook|Email Download|"
    r"> .*|Volume \d+|Find out more|Sign up|Cookie|Subscribe).*$",
    re.I,
)


def markdown_to_md(path: Path, meta: dict[str, Any]) -> tuple[str, list[dict[str, str]]]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    lines = raw.splitlines()
    kept: list[str] = []
    started = False
    stop_markers = re.compile(
        r"^(##\s+References|##\s+Target article|##\s+Related commentaries|"
        r"###\s+Article purchase|##\s+Access options|##\s+Information)\b",
        re.I,
    )
    has_md_heading = any(re.match(r"^#{1,3}\s+\S", ln) for ln in lines)
    for idx, line in enumerate(lines):
        if re.match(r"^#\s+\S", line):
            started = True
        if not started:
            if re.match(r"^##\s+Abstract", line, re.I):
                started = True
            elif not has_md_heading:
                # Plain-text / DOCX exports often lack Markdown headings — keep full body.
                started = True
            else:
                continue
        if stop_markers.match(line.strip()):
            if re.match(r"^##\s+References\b", line.strip(), re.I):
                rest = "\n".join(lines[idx + 1 : idx + 20])
                if "Target article" in rest or "Related commentaries" in rest or len(rest.strip()) < 80:
                    break
                kept.append(line)
                continue
            break
        if NAV_LINE.match(line.strip()):
            continue
        if line.strip() in {"- Abstract", "- References", "## Information", "## Access options"}:
            continue
        if re.match(r"^- Find this author", line, re.I):
            continue
        kept.append(line)
    text = "\n".join(kept)
    citations: list[dict[str, str]] = []
    seen: set[str] = set()
    cite_count = 0

    def repl_doi_link(m: re.Match) -> str:
        nonlocal cite_count
        doi = m.group(1).rstrip(").,")
        rec = {"doi": doi, "key": doi, "text": doi}
        if doi not in seen:
            citations.append(rec)
            seen.add(doi)
        cite_count += 1
        return cite_tag(rec)

    text = re.sub(
        r"https?://(?:dx\.)?doi\.org/(10\.\d{4,9}/[^\s\)\]]+)",
        repl_doi_link,
        text,
    )

    ay_one = re.compile(
        r"([A-Z][A-Za-z\-']+(?:\s+(?:and|&)\s+[A-Z][A-Za-z\-']+)?(?:\s+et\s+al\.)?)"
        r"(?:\s*\[[^\]]+\])?"
        r",?\s*((?:19|20)\d{2}[a-z]?)"
    )

    def tag_ay_chunk(chunk: str) -> str:
        nonlocal cite_count

        def one(m: re.Match) -> str:
            nonlocal cite_count
            if cite_count >= CITE_TAG_CAP:
                return m.group(0)
            if "{{cite " in chunk[max(0, m.start() - 20) : m.start()]:
                return m.group(0)
            author, year = m.group(1), m.group(2)
            key = re.sub(r"\W+", "_", f"{author}_{year}")
            rec = {
                "key": key,
                "text": f"{author}, {year}",
                "doi": "",
                "pmid": "",
                "label": "",
                "year": year,
                "author": author,
            }
            if key not in seen:
                citations.append(rec)
                seen.add(key)
            cite_count += 1
            return cite_tag(rec)

        return ay_one.sub(one, chunk)

    def repl_ay_parens(m: re.Match) -> str:
        nonlocal cite_count
        if cite_count >= CITE_TAG_CAP:
            return m.group(0)
        inner = m.group(1)
        parts = re.split(r"\s*;\s*", inner)
        tagged = [tag_ay_chunk(p.strip()) for p in parts if p.strip()]
        return " ".join(tagged)

    # Skip regions already containing cite tags
    text = re.sub(
        r"\(\s*([^)]*?((?:19|20)\d{2}[a-z]?)[^)]*)\)",
        lambda m: m.group(0) if "{{cite " in m.group(0) else repl_ay_parens(m),
        text,
    )

    def repl_name_year(m: re.Match) -> str:
        nonlocal cite_count
        if cite_count >= CITE_TAG_CAP or "{{cite " in m.group(0):
            return m.group(0)
        key = f"{m.group(1)}_{m.group(2)}"
        cite_count += 1
        if key not in seen:
            citations.append(
                {
                    "key": key,
                    "text": f"{m.group(1)}, {m.group(2)}",
                    "year": m.group(2),
                    "author": m.group(1),
                }
            )
            seen.add(key)
        return f'{m.group(1)} {cite_tag({"key": key, "text": f"{m.group(1)}, {m.group(2)}", "year": m.group(2), "author": m.group(1)})}'

    text = re.sub(
        r"\b([A-Z][A-Za-z\-']+)\s+\(((?:19|20)\d{2}[a-z]?)\)",
        repl_name_year,
        text,
    )
    text = re.sub(r"^###\s+[A-Z][^\n]{0,60}\n+", "", text, flags=re.M)
    text = re.sub(r"(?im)^(?:- )?Author information\s*$", "", text)
    text = re.sub(r"(?im)^Michael Levin[^\n]*$", "", text)
    text = strip_empty_headings(re.sub(r"\n{3,}", "\n\n", text))

    h1 = re.search(r"^#\s+(.+)$", text, re.M)
    h1_title = h1.group(1).strip() if h1 else ""
    title = choose_title(meta.get("title") or path.stem, h1_title)
    if h1:
        text = re.sub(r"^#\s+.+$", f"# {title}", text, count=1, flags=re.M)
    else:
        text = f"# {title}\n\n{text}"

    md = [
        "---",
        f'title: "{yaml_escape(title)}"',
        f'year: "{meta.get("year") or ""}"',
        f'doi: "{meta.get("doi") or ""}"',
        f'source_format: "markdown"',
        f'source_path: "{yaml_escape(str(path.relative_to(ROOT)))}"',
        'quality: "ok"',
        "---",
        "",
        text,
        "",
    ]
    out = clean_ws("\n".join(md)) + "\n"
    grade, reasons = assess_quality(out, "markdown")
    out = inject_frontmatter_fields(
        out,
        {"quality": grade, "quality_reasons": ",".join(reasons) if reasons else ""},
    )
    return out, citations


# -------------------- PDF --------------------

def title_overlap_ok(expected: str, extracted_head: str) -> bool:
    return titles_compatible(expected, extracted_head)


def extract_pdf_text(path: Path) -> tuple[str, int]:
    """Return (text, page_count). Prefer PyMuPDF."""
    if fitz is not None:
        doc = fitz.open(str(path))
        parts = []
        for page in doc:
            parts.append((page.get_text("text") or "").replace("\x00", ""))
        n = doc.page_count
        doc.close()
        return "\n\n".join(parts), n
    if PyPDF2 is None:
        raise RuntimeError("Neither pymupdf nor PyPDF2 available for PDF extraction")
    reader = PyPDF2.PdfReader(str(path))
    pages = [(page.extract_text() or "").replace("\x00", "") for page in reader.pages]
    return "\n\n".join(pages), len(reader.pages)


def reflow_pdf_text(raw: str) -> str:
    """Clean PDF extract: drop page nums/formfeeds, join hyphens, reflow hard wraps."""
    text = raw.replace("\ufeff", "").replace("\x0c", "\n").replace("\x00", "")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    # Drop lone page numbers / running headers that are only digits
    lines = []
    for ln in text.splitlines():
        s = ln.strip()
        if re.fullmatch(r"\d{1,4}", s):
            continue
        if re.fullmatch(r"[-–—]?\s*\d{1,4}\s*[-–—]?", s):
            continue
        lines.append(ln.rstrip())
    text = "\n".join(lines)
    # Join hyphenated line breaks
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)
    # Reflow: merge single newlines inside paragraphs; keep blank lines
    paragraphs: list[str] = []
    buf: list[str] = []
    for ln in text.splitlines():
        if not ln.strip():
            if buf:
                paragraphs.append(" ".join(buf))
                buf = []
            paragraphs.append("")
            continue
        # Keep likely headings as their own paragraph
        if PDF_SECTION_HEADINGS.match(ln.strip()) and not buf:
            paragraphs.append(ln.strip())
            continue
        if PDF_SECTION_HEADINGS.match(ln.strip()) and buf:
            paragraphs.append(" ".join(buf))
            buf = []
            paragraphs.append(ln.strip())
            continue
        buf.append(ln.strip())
    if buf:
        paragraphs.append(" ".join(buf))
    # Collapse multiple blanks
    out_lines: list[str] = []
    blank = False
    for p in paragraphs:
        if p == "":
            if not blank:
                out_lines.append("")
            blank = True
        else:
            out_lines.append(p)
            blank = False
    return "\n".join(out_lines)


def promote_pdf_headings(text: str) -> str:
    lines = []
    for ln in text.splitlines():
        if PDF_SECTION_HEADINGS.match(ln.strip()):
            lines.append(f"## {ln.strip().title() if ln.strip().lower() != 'abstract' else 'Abstract'}")
        else:
            lines.append(ln)
    return "\n".join(lines)


def pdf_to_md(path: Path, meta: dict[str, Any]) -> tuple[str, list[dict[str, str]]]:
    raw, page_count = extract_pdf_text(path)
    body = promote_pdf_headings(reflow_pdf_text(raw))
    body = re.sub(r"[ \t]+", " ", body)
    body = re.sub(r"\n{3,}", "\n\n", body)

    title = choose_title(meta.get("title") or path.stem, "")
    suspect = not title_overlap_ok(title, body[:2000])
    citations: list[dict[str, str]] = []
    seen: set[str] = set()

    def add_doi(doi: str, context: str = "") -> str:
        doi = doi.rstrip(").,;")
        rec = {"doi": doi, "key": doi, "text": context or doi}
        if doi not in seen:
            citations.append(rec)
            seen.add(doi)
        return cite_tag(rec)

    body = re.sub(r"10\.\d{4,9}/[^\s\]\)]+", lambda m: add_doi(m.group(0)), body)

    def repl_ay(m: re.Match) -> str:
        text = m.group(0)
        key = re.sub(r"\W+", "_", text.strip("()"))
        rec = {"key": key, "text": text.strip("()"), "doi": "", "pmid": "", "label": ""}
        if key not in seen:
            citations.append(rec)
            seen.add(key)
        return cite_tag(rec)

    ay_pat = re.compile(r"\(([A-Z][A-Za-z\-]+)(?:\s+et\s+al\.)?,\s*((?:19|20)\d{2}[a-z]?)\)")
    count = 0
    out_parts: list[str] = []
    last = 0
    for m in ay_pat.finditer(body):
        if count >= CITE_TAG_CAP:
            break
        out_parts.append(body[last : m.start()])
        out_parts.append(repl_ay(m))
        last = m.end()
        count += 1
    out_parts.append(body[last:])
    body = "".join(out_parts)
    body = strip_empty_headings(clean_ws(body))

    md = [
        "---",
        f'title: "{yaml_escape(title)}"',
        f'year: "{meta.get("year") or ""}"',
        f'doi: "{meta.get("doi") or ""}"',
        f'source_format: "pdf"',
        f'source_path: "{yaml_escape(str(path.relative_to(ROOT)))}"',
        f"pages: {page_count}",
        f"content_suspect: {'true' if suspect else 'false'}",
        'quality: "ok"',
        "---",
        "",
        f"# {title}",
        "",
    ]
    if suspect:
        md += [
            "> **WARNING:** Extracted PDF text does not match the expected paper title. "
            "The archived PDF may be the wrong file or a bad download.",
            "",
        ]
    md += [body, ""]
    if citations:
        md += ["## Extracted citation anchors", ""]
        for c in citations[:CITE_TAG_CAP]:
            md.append(f"- {cite_tag(c)}")
        md.append("")
    out = "\n".join(md)
    grade, reasons = assess_quality(out, "pdf", suspect=suspect)
    out = inject_frontmatter_fields(
        out,
        {"quality": grade, "quality_reasons": ",".join(reasons) if reasons else ""},
    )
    return out, citations


# -------------------- orchestration --------------------

def detect_format(path: Path, status_hint: str = "") -> str:
    if status_hint in {"latex", "xml", "markdown", "pdf"}:
        return status_hint
    if path.is_dir():
        return "latex"
    suf = path.suffix.lower()
    if suf == ".xml":
        return "xml"
    if suf == ".md":
        return "markdown"
    if suf == ".pdf":
        return "pdf"
    if suf in {".tex", ".bib"}:
        return "latex"
    return "unknown"


def _upper_camel_token(tok: str) -> str:
    if tok.isdigit():
        return tok
    if len(tok) == 1:
        return tok.upper()
    return tok[:1].upper() + tok[1:].lower()


def out_stem_for(entry: dict[str, Any], path: Path, fmt: str) -> str:
    year = entry.get("year") or "0000"
    title = clean_title(entry.get("title") or "") or path.stem
    words = re.findall(r"[A-Za-z0-9]+", title)[:8]
    author = (entry.get("authors") or "Unknown").split(",")[0].split()[0]
    author = re.sub(r"[^A-Za-z0-9]", "", author) or "Unknown"
    doi = (entry.get("doi") or "").lower()
    doi_bit = re.sub(r"[^a-z0-9]+", "", doi)[-10:] if doi else re.sub(r"[^a-z0-9]+", "", path.stem.lower())[-8:]
    parts = [year, author, *words, fmt, doi_bit]
    return "".join(_upper_camel_token(p) for p in parts if p)[:140]


def resolve_local(rel: str) -> Path:
    """Manifest paths are often Windows-style (levin_archive\\papers\\...)."""
    rel = (rel or "").replace("\\", "/").lstrip("./")
    return ROOT / rel


def convert_entry(entry: dict[str, Any]) -> tuple[str, list[dict[str, str]], str, Path]:
    """Convert one entry. Returns (md, cites, fmt, path)."""
    rel = entry.get("local_path") or ""
    path = resolve_local(rel)
    if not rel or not path.exists():
        raise FileNotFoundError(rel or "<no path>")
    fmt = detect_format(path, entry.get("status") or entry.get("format") or "")
    meta = {
        "title": clean_title(entry.get("title") or "") or (entry.get("title") or ""),
        "year": entry.get("year") or "",
        "doi": entry.get("doi") or "",
        "authors": entry.get("authors") or "",
    }
    if fmt == "latex":
        md, cites = latex_to_md(path, meta)
    elif fmt == "xml":
        md, cites = jats_to_md(path, meta)
    elif fmt == "markdown":
        md, cites = markdown_to_md(path, meta)
    elif fmt == "pdf":
        md, cites = pdf_to_md(path, meta)
    else:
        raise ValueError(f"unknown format {fmt} for {path}")
    return md, cites, fmt, path


def siblings_by_doi(manifest: dict[str, Any], doi: str, title: str, year: str) -> list[dict[str, Any]]:
    """Other obtained formats for same paper (DOI preferred; else year+title)."""
    doi_k = (doi or "").strip().lower().rstrip("/")
    out: list[dict[str, Any]] = []
    title_k = re.sub(r"\W+", " ", clean_title(title).lower()).strip()[:80]
    for e in manifest.get("entries", []):
        st = e.get("status")
        if st not in FORMAT_RANK:
            continue
        if not e.get("local_path") or not resolve_local(e["local_path"]).exists():
            continue
        ed = (e.get("doi") or "").strip().lower().rstrip("/")
        if doi_k and ed == doi_k:
            out.append(e)
            continue
        if not doi_k:
            et = re.sub(r"\W+", " ", clean_title(e.get("title") or "").lower()).strip()[:80]
            if et and et == title_k and str(e.get("year") or "") == str(year or ""):
                out.append(e)
    out.sort(key=lambda e: FORMAT_RANK.get(e.get("status") or "", 9))
    return out


def normalize_one(
    entry: dict[str, Any],
    manifest: Optional[dict[str, Any]] = None,
    fallback: bool = True,
) -> Optional[Path]:
    rel = entry.get("local_path")
    if not rel:
        return None
    path = resolve_local(rel)
    if not path.exists():
        log(f"missing {rel}")
        return None

    candidates = [entry]
    if fallback and manifest is not None:
        sibs = siblings_by_doi(
            manifest,
            entry.get("doi") or "",
            entry.get("title") or "",
            str(entry.get("year") or ""),
        )
        # Prefer original first, then better/worse formats not already chosen
        seen_paths = {entry.get("local_path")}
        for s in sibs:
            if s.get("local_path") in seen_paths:
                continue
            seen_paths.add(s.get("local_path"))
            candidates.append(s)
        # Rank: try preferred formats first among siblings, but keep entry first attempt
        rest = sorted(candidates[1:], key=lambda e: FORMAT_RANK.get(e.get("status") or "", 9))
        candidates = [entry] + rest

    last_err: Optional[Exception] = None
    best_fail: Optional[tuple[str, list, str, Path, dict]] = None

    for cand in candidates:
        try:
            md, cites, fmt, cpath = convert_entry(cand)
        except Exception as ex:
            last_err = ex
            continue
        grade_m = re.search(r'(?m)^quality:\s*"?(ok|warn|fail)"?', md)
        grade = grade_m.group(1) if grade_m else "ok"
        if grade == "fail" and "stub_or_too_short" in md:
            # keep as backup; try next format
            best_fail = (md, cites, fmt, cpath, cand)
            log(f"stub from {cand.get('local_path')} ({fmt}); trying fallback…")
            continue
        # success (ok or warn, or fail for other reasons like suspect — still write)
        NORMALIZED.mkdir(parents=True, exist_ok=True)
        stem = out_stem_for(cand, cpath, fmt)
        out_md = NORMALIZED / f"{stem}.md"
        write_text_lf(out_md, md)
        log(
            f"wrote {out_md.relative_to(ROOT)} ({fmt}, {len(cites)} cites, "
            f"{out_md.stat().st_size} bytes, quality={grade})"
        )
        return out_md

    if best_fail is not None:
        md, cites, fmt, cpath, cand = best_fail
        NORMALIZED.mkdir(parents=True, exist_ok=True)
        stem = out_stem_for(cand, cpath, fmt)
        out_md = NORMALIZED / f"{stem}.md"
        write_text_lf(out_md, md)
        log(f"wrote FAIL stub {out_md.relative_to(ROOT)} ({fmt})")
        return out_md

    if last_err:
        log(f"ERROR {rel}: {last_err}")
    return None


def pick_samples(manifest: dict[str, Any], per_format: int = 2) -> list[dict[str, Any]]:
    buckets = {"latex": [], "xml": [], "markdown": [], "pdf": []}
    for e in manifest.get("entries", []):
        st = e.get("status")
        if st in buckets and e.get("local_path") and resolve_local(e["local_path"]).exists():
            # skip huge book for early tests unless needed
            if st == "pdf" and "Embodied_Intelligence_Multidisciplinary" in (e.get("local_path") or ""):
                continue
            buckets[st].append(e)
    picked = []
    for fmt, items in buckets.items():
        picked.extend(items[:per_format])
        log(f"sample {fmt}: {min(per_format, len(items))} of {len(items)}")
    return picked


def targets_from_ready(ready_path: Path, manifest: dict[str, Any]) -> list[dict[str, Any]]:
    ready = json.loads(ready_path.read_text(encoding="utf-8"))
    entries = manifest.get("entries", [])
    targets: list[dict[str, Any]] = []
    for item in ready.get("selected", []):
        idx = item.get("manifest_index")
        if isinstance(idx, int) and 0 <= idx < len(entries):
            targets.append(entries[idx])
            continue
        # fallback match by local_path
        path = item.get("path") or ""
        match = next((e for e in entries if (e.get("local_path") or "") == path), None)
        if match:
            targets.append(match)
        else:
            targets.append(
                {
                    "title": item.get("title") or "",
                    "year": item.get("year") or "",
                    "doi": item.get("doi") or "",
                    "authors": "",
                    "local_path": path,
                    "status": item.get("format") or "",
                }
            )
    return targets


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=2, help="Per-format sample count")
    parser.add_argument("--all-obtained", action="store_true")
    parser.add_argument(
        "--from-ready",
        type=str,
        default="",
        help="Normalize only papers listed in ready_for_normalize.json (or path)",
    )
    parser.add_argument("--path", type=str, default="", help="Normalize a single local_path")
    args = parser.parse_args()

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else {"entries": []}

    if args.path:
        entry = {
            "title": Path(args.path).stem,
            "year": "",
            "doi": "",
            "authors": "",
            "local_path": args.path,
            "status": detect_format(ROOT / args.path),
        }
        normalize_one(entry, manifest=manifest if MANIFEST.exists() else None, fallback=False)
        return

    if args.from_ready:
        ready_path = Path(args.from_ready)
        if not ready_path.is_absolute():
            ready_path = ROOT / ready_path
        if not ready_path.exists():
            ready_path = ARCHIVE / "ready_for_normalize.json"
        targets = targets_from_ready(ready_path, manifest)
    elif args.all_obtained:
        targets = [
            e
            for e in manifest["entries"]
            if e.get("status") in {"latex", "xml", "markdown", "pdf"}
            and e.get("local_path")
            and resolve_local(e["local_path"]).exists()
        ]
    else:
        targets = pick_samples(manifest, per_format=args.samples)

    log(f"Normalizing {len(targets)} items -> {NORMALIZED}")
    for e in targets:
        try:
            normalize_one(e, manifest=manifest, fallback=True)
        except Exception as ex:
            log(f"ERROR {e.get('local_path')}: {ex}")


if __name__ == "__main__":
    main()
