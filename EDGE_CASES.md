# Search + Citation Expansion Edge Cases

Implemented across `build_search_index.py`, `services/api-mcp` and `apps/web-react`.

## Index build (`build_search_index.py`)
- Normalised papers marked `quality: fail` are skipped.
- Duplicate copies of a work (same DOI, or same distinctive title — e.g. preprint vs journal version,
  DOI-less page scrape vs PDF) are merged; the cleanest/most complete copy is kept and inherits the
  others' DOI (as an alias), year, authors and source link so citations to any copy resolve to it.
- Journal tails in titles (`Title , Journal , 12(6): 763-769`) are stripped.
- Reference/bibliography, footnote, citation-manager and subject-area sections are not searchable.
- One-line list items (press lists, publication lists, page menus) and publisher boilerplate
  (bioRxiv share text, ORCID links, copyright lines) are not searchable but stay readable in context.
- Passages are sentence groups of ≤ 800 characters, so a cited claim is never a whole long paragraph.
- Sentence splitting guards abbreviations (`et al.`, `Fig.`, `e.g.`) and keeps citation markers with
  the sentence they follow.
- Embeddings are cached by text hash (`levin_archive/search_cache/`), so an interrupted build resumes
  and rebuilds only embed new text.

## Retrieval
- Empty query → 400; queries are capped at 500 characters.
- Hybrid ranking (semantic + keyword, reciprocal-rank fusion); if the Python embedder can't start,
  search degrades to keyword-only and the UI says so.
- At most 3 hits per paper and 1 per paragraph, so one paper can't flood results.
- No matches → empty list with a "no passages matched" message, not an error.

## Passage expansion (chevrons)
- First click on a partial paragraph finishes that paragraph; further clicks add one paragraph.
- Expanding down onto a heading also shows the paragraph after it (never stops on a bare heading).
- At the start/end of a paper the chevron is replaced by "Start of paper" / "End of paper".
- "Collapse" resets a passage to the original match.
- An anchor beyond the paper's length (stale link) shows "no longer in the corpus index".
- Missing paragraphs show "Loading…" and, on failure, a retry link.

## Citations
- In-corpus citations open the best-matching claim in the cited paper (citing sentence ↔ passage
  similarity, precomputed). Weak matches (< 0.3) are labelled "Approximate match"; if no passage
  could be matched the opening of the paper is shown and labelled.
- Claims expand with their own chevrons and nested citations, recursively.
- Cycles (A cites B cites A at the same paragraph) are detected via the ancestry chain and shown as
  "Circular citation" instead of re-opening.
- Nesting is capped at 8 levels; beyond that the user is offered "Open the paper".
- Out-of-corpus citations show the reference text and the best online location: DOI (publisher,
  may be paywalled) → PubMed → source page → Google Scholar search; otherwise "No online location known".
- Citation panels only render while their marker is visible, so collapsing a passage hides them.

## Latency
- Search responses bundle ±3 paragraphs around every hit plus the claim windows for citations in
  the hit paragraph ±1, so the first chevron/citation clicks render from memory.
- The client caches every payload, prefetches 6 paragraphs past each visible edge, prefetches a
  citation's claim on hover/focus, deduplicates in-flight requests and batches requests made in
  the same tick into one `/api/windows` call (chunked to the server's 40 ranges × 80 paragraphs).
- MCP tools return the same greedy bundles (passage + surrounding paragraphs + resolved claims)
  so an agent rarely needs a follow-up call.

## Paper view
- Metadata is a collapsed details list; "Jump to matched passage" scrolls to and flashes the match.
- Unknown paper id → 404 with an error and retry; out-of-range anchors are ignored with a note.
- Back returns to the results with the scroll position restored (or to search if opened directly).
