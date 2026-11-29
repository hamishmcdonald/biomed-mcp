# Search + Citation Expansion Edge Cases

This checklist is implemented across `services/api-mcp` and `apps/web`.

## Retrieval and Ranking
- Empty query or too-short query (`<2 chars`) rejected with 400.
- No matches returns empty result list (not error).
- Duplicate chunk ids deduped client-side by `chunkId`.
- Very long query handled by tokenized overlap fallback.

## Paper Navigation
- Missing paper id returns 404.
- Missing local file path returns metadata-only payload.
- Jump target section not found falls back to line `0`.
- Expand-up at top is disabled (`atTop=true`).
- Expand-down at bottom is disabled (`atBottom=true`).

## Citation Graph UI
- Citation node recursion capped (`MAX_DEPTH=8`) to prevent loops.
- Missing DOI/key/text resolves to no-link state.
- Out-of-corpus citations show best external/paywalled link.
- In-corpus citations show linked paper id/title and link.

## API and MCP Robustness
- MCP and REST both call the same `RetrievalEngine`.
- Prefetch payload includes up/down windows and citation previews to reduce round trips.
- Citation resolver normalizes DOI variants (`https://doi.org/...` vs bare DOI).

## Data Integrity
- Manifest entries without `citation_depth` default to 0.
- Fetch pipeline skips citation nodes deeper than configured fetch depth (default 3).
- Paywalled/commercial/media nodes remain represented in manifest with explicit status.
