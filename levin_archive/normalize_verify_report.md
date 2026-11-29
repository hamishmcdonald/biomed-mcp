# Levin archive normalize verification report

Date: 2026-11-29

## Summary counts

| Metric | Count |
|---|---:|
| Manifest entries | 1039 |
| Obtained (latex/xml/markdown/pdf) | 705 |
| Obtained with source on disk | 704 |
| Normalized `.md` (excl. README) | 886 |
| Newly written this pass | 7 path writes (several were Windows case-insensitive overwrites of existing stems; ~1–3 net-new unique files, e.g. Li 2016 macrophage + Emmons 2015 variant) |
| Review ok | 771 |
| Review warn | 102 |
| Review fail | 13 |
| Frontmatter quality ok / warn / fail | 779 / 1 / 106 |
| README refreshed | yes (`update_corpus_status.py`) |

### README corpus status (after matcher fix)

| Status | Count |
|---|---:|
| verified normalised | 694 |
| normalised | 11 |
| unavailable | 334 |
| scraped | 0 |

Previously ~334 “scraped” was mostly a **matching false negative** (empty DOI + strict stem compare), not missing normalize. `update_corpus_status.match_normalized` now also matches local_path prefixes / alnum prefixes.

## Gap inventory

Unique obtained sources on disk with no DOI/stem match before this pass: **7 paths**.

After normalize + improved matching, gap is closed. Duplicate/near-duplicate normalized stems remain for a few papers (EmmonsBell, PioLopez, GarciaQuismondo, MinhThai, Chernet 2014) under slightly different Format+id suffixes or case variants.

## Artifact verification

Scanned all normalized MD except `README.md`.

### Found / fixed

| Artifact type | Found | Fixed |
|---|---:|---:|
| Mid-word PDF breaks (`genera tion`, `frame work`, `adapta`-style) | 5 files (strict heuristic) | 5 files joined |
| ZWSP / word joiner / soft hyphen / null | ZWSP in Burr PDF + a few others; 1 word-joiner | stripped via rewrite (incl. OneDrive-locked temp rename) |
| Repeated running headers | 114 files | 112 stripped (author running heads, COI spam, binary junk lines) |
| Page-wrap leading spaces | not above threshold after polish/cleanup | — |
| Null bytes | 0 remaining | — |
| Short stubs unmarked fail | 1 | marked `quality: fail` |

### Remaining artifact issues

- **2 files** still flag `repeated_headers` (Sullivan 2016 XML; Blackiston 2017 markdown) — repeats look content-like; left untouched.
- **106** frontmatter `quality: fail` mostly lab-page stubs / protocols / wrong-PDF extracts (expected; not inventable).
- Review **fail = 13** (stricter: `content_suspect` etc.), listed below.

## Pipeline steps run

1. `_inventory_normalize_gap.py` → `normalize_gap_inventory.json`
2. `_normalize_missing.py` (7 unique paths)
3. `polish_normalized_md.py`
4. `cleanup_normalized_md.py`
5. `_fix_artifacts.py` (+ `--fix`)
6. `_fix_running_headers.py`
7. `_review_normalized.py` → `normalize_review.json`
8. `update_corpus_status.py` → README corpus table

## Remaining review failures (title + reason) — all 13

1. **contrast** — content_suspect
2. **Making ER-retention-based dominant negative** — content_suspect, very_short_output
3. **Paralytic agents other than ion channel blockers** — content_suspect, very_short_output
4. **Paralyzing embryos with curare** — content_suspect, very_short_output
5. **Standard neural stain** — content_suspect
6. **Xenopus Immunohistochemistry** — content_suspect
7. **Xenopus microinjection** — content_suspect
8. **Asymmetry of Body and Brain: Embryological and Twin Studies** — content_suspect
9. **Asymmetry of Body and Brain: Embryological and Twin Studies** (dup stem) — content_suspect
10. **Eye regeneration assay reveals an invariant functional left-right asymmetry…** — content_suspect, few_headings
11. **Dynamic structure discovery and repair for 3D cell assemblages** — content_suspect
12. **Self-organising Textures: Neural Cellular Automata Model of Pattern Formation** — content_suspect
13. **Studying Protista WBR and Repair Using Physarum polycephalum** — content_suspect

## Notes

- Do not treat frontmatter `fail` (106) as equal to review `fail` (13): polish/cleanup marks many short abstract-only / chrome pages as fail; review only fails on suspect/broken structure.
- Helper scripts kept for reuse: `_fix_artifacts.py`, `_inventory_normalize_gap.py`. Ephemeral runners can be removed if undesired.
