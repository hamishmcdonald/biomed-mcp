# Levin archive → RAG plan

## 1. Bulk scrape (in progress)

- Checklist from drmichaellevin.org (~506 peer-reviewed papers + extras → ~540 entries).
- `build_levin_archive.py` resolves each entry via site PDF / Unpaywall / OpenAlex / EuropePMC / arXiv / bioRxiv.
- Preference order when multiple sources exist: **latex → xml → markdown → pdf**.
- Outputs: `papers/`, `manifest.json`, `progress.json`, `coverage_report.md`.

## 2. Normalize obtained sources

- `normalize_to_md.py --all-obtained` → `normalized/*.md` (UpperCamelCase names).
- Inline `{{cite ...}}` tags + `## Bibliography`; skip / flag `content_suspect` PDFs (wrong-file title mismatch).
- Prefer latex/xml over markdown/pdf when duplicates share a DOI.

## 3. Agent validation & recovery pass

Python heuristics are enough for bulk hits. Residual failures need an agent that can search and judge “same paper?”:

**Targets (not a full re-read of good latex/xml):**
1. `content_suspect: true` / wrong archived PDFs
2. `status: paywalled`
3. Obtained files that are abstract-only / suspiciously short
4. Spot-check sample of “ok” files per format

**Agent loop per target:**
- Read title, authors, year, DOI from manifest
- Search OA/preprint venues (publisher page, Unpaywall, Semantic Scholar, Google Scholar, arXiv, bioRxiv, author pages)
- Download best free full text when found; replace bad local file
- Update `manifest.json` status/path; re-normalize that entry
- Leave truly unavailable items marked paywalled with notes

## 4. RAG database generation

### 4a. Chunking
- Source of truth: `normalized/*.md` (keep originals in `papers/`).
- Keep section headings as hard boundaries.
- Inside each section: sentence-split → **Kamradt-style semantic chunking** (embed consecutive sentences; cut on similarity drop).
- Enforce min/max size; merge weak anaphoric openers into the next chunk.
- Store parent section text for expansion at read time.

### 4b. Chunk metadata
Every chunk gets: `paper_id`, title, year, DOI, `section`, `source_format`, chunk index, cite keys present, path to normalized md.

### 4c. Index
- Hybrid retrieval: **vector** (semantic) + **BM25/keyword** (genes, drug names, exact phrases).
- Optional paper-level summary embeddings for first-pass paper selection.
- Persist index under something like `levin_archive/rag/` (chunks JSONL + vector store + BM25).

### 4d. Agent retrieval pattern
- **Retrieve fine** (semantic chunks)
- **Read coarse** (expand to parent section / neighbors)
- **Iterate** (agent judges sufficiency → new query → retrieve again)
- Metadata filters (year, DOI, topic) before body search when useful

## 5. Later (after RAG works)

- Citation viewer / fetch cited papers from `{{cite}}` tags
- Coverage dashboard for remaining paywalled / suspect items
- Extend corpus beyond Levin (any text-based science content)

## Status snapshot

| Stage | State |
|---|---|
| Bulk scrape | Done — 506/506 resolved |
| Select + normalize ready subset | Done (135 → normalized; 129 RAG-approved) |
| RAG chunk + index | Done — 129 papers → **7416 chunks** |
| Paywall recovery | **315 obtained / 191 paywalled** — see remaining-191 plan below |
| Normalize new recoveries into RAG | After next recovery wave |
| Agent retrieve tools | After RAG refresh |

## Remaining 191 paywalled — plan

Most of the easy legal OA is already in. What’s left splits into three buckets:

### Tier A — still legally free, just hard to fetch (~15–25)
Known OA/green/gold that batch 2 didn’t finish (Elsevier hybrid, AIP gold, De Gruyter, IOP, UV/figshare repos, a few PMC HTML-only, OSF non-PDF).
- Browser fetch with signed/publisher PDF URLs (same method as ALIFE/MDPI)
- Prefer PMC/XML or institutional repo over publisher HTML
- Fix bad DOIs when site_url disagrees with OpenAlex

### Tier B — author/preprint hunt (~100+, many without DOI)
Title/author search on thoughtforms.life, drmichaellevin.org/documents, OSF/PsyArXiv, bioRxiv, ResearchGate author uploads, coauthor pages (Fields, etc.).
- Agent web search + verify title before saving
- Expect uneven success; older years often have author PDFs

### Tier C — truly closed (~30–50?)
Springer chapters, ACS, Wiley paywall, Elsevier closed, books/handbooks.
- Leave marked `paywalled` with notes
- Optional: abstract-only stubs for RAG metadata (not full text)
- Do **not** use pirate sources

### Process rules
1. One writer at a time to `manifest.json` (no concurrent `recover_paywalled.py` + agent)
2. Verify `%PDF` / JATS body + title match before marking obtained
3. After each wave: normalize new files → add to RAG index
4. Stop when Tier A+B plateau; treat Tier C as coverage gaps
