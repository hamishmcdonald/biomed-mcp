# Levin archive / biomed corpus

Pipeline to collect Michael Levin publications (legal OA sources), normalize them to Markdown, and build a local RAG index.

## Layout

- `levin_archive/papers/` — source files (latex / xml / markdown / pdf; all text types)
- `levin_archive/normalized/` — cleaned Markdown (UpperCamelCase filenames)
- `levin_archive/manifest.json` — catalog of all entries
- `levin_archive/rag/` — embeddings / BM25 index (from `build_rag.py`)

## Add more papers later

1. **Refresh catalog / downloads**
   - `python build_levin_archive.py`
   - Optional site scrape: `python _scrape_levin_site_pdfs.py` then `python recover_site_pdfs.py`
   - Author/page PDFs: `python recover_author_pdfs.py`
   - Paywalled OA hunt: `python recover_paywalled.py`
   - Unpaywall / EPMC helpers: `python _tier_b_unpaywall_sweep.py`, `python _fetch_epmc_oa_matches.py`

2. **Prefer better formats when a PDF is all you have**
   - `python levin_archive/_upgrade_pdf_formats.py`

3. **Select + normalize**
   - `python _select_ready.py`
   - `python normalize_to_md.py --from-ready levin_archive/ready_for_normalize.json`
   - `python polish_normalized_md.py`
   - `python cleanup_normalized_md.py`
   - `python _review_normalized.py`

4. **Rebuild RAG (optional)**
   - Approve papers → `levin_archive/rag_approved.json`
   - `python build_rag.py`

## Notes

- Prefer formats: **latex > xml > markdown > pdf**
- Only use legal open-access / author-hosted sources (no Sci-Hub)
- Scraped dump folders (`scraped_content/`, `external_content*`) are ignored and not part of the curated archive
