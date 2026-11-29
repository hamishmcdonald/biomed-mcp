# Normalized content

Clean Markdown produced by `normalize_to_md.py` from archived LaTeX / JATS XML / Markdown / PDF sources.

Filenames are **UpperCamelCase** stems: year + author + title words + format + short id  
(e.g. `2023WitkowskiTowardsAnEthicsOfAutopoieticTechnologyStressCarePdf2023104964.md`).

## Files

- `*.md` — normalized text (front matter + body + `## Bibliography` when cites exist)

Prefer **latex > xml > markdown > pdf** when multiple formats exist for the same DOI.

## Front matter

Each `.md` starts with YAML:

```yaml
---
title: "..."
year: "2026"
doi: "10.xxxx/..."
source_format: "latex"   # or xml | markdown | pdf
source_path: "levin_archive/papers/..."
---
```

## Citation tags

Inline citations use this searchable tag:

```text
{{cite key="BibKey" doi="10.xxxx/yyy" pmid="12345678" label="12" text="Author et al., 2020"}}
```

Fields (all optional except that at least one identifier should exist):

| Field | Meaning |
|---|---|
| `key` | BibTeX key, XML ref id, or synthesized author_year key |
| `doi` | DOI when known |
| `pmid` | PubMed ID when known |
| `label` | Publisher numeric label (e.g. `12`) |
| `text` | Human-readable short cite |

Regex to extract tags:

```regex
\{\{cite\s+([^}]+)\}\}
```

Then parse `key="..."`, `doi="..."`, etc. The same records are listed under `## Bibliography` at the end of each file.

## Regenerate samples

```bash
python normalize_to_md.py --samples 2
```

## Normalize all obtained papers

```bash
python normalize_to_md.py --all-obtained
```
