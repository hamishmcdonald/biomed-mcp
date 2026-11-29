<script lang="ts">
  import { getPaper, searchCorpus, type SearchResultRow } from "./lib/api";
  import CitationNode from "./lib/CitationNode.svelte";

  let query = "";
  let searching = false;
  let error = "";
  let results: SearchResultRow[] = [];
  let expanded = new Set<string>();

  let selectedPaperId = "";
  let selectedPaperText = "";
  let selectedMeta: Record<string, string> = {};
  let selectedSection = "";
  let cursorLine = 0;

  function toggleChunk(id: string) {
    const n = new Set(expanded);
    if (n.has(id)) n.delete(id);
    else n.add(id);
    expanded = n;
  }

  async function doSearch() {
    if (!query.trim()) return;
    searching = true;
    error = "";
    selectedPaperId = "";
    try {
      results = await searchCorpus(query, 20);
      expanded = new Set();
    } catch (e) {
      error = e instanceof Error ? e.message : "search failed";
    } finally {
      searching = false;
    }
  }

  async function openPaper(r: SearchResultRow) {
    selectedPaperId = r.paperId;
    selectedSection = r.section;
    const paper = await getPaper(r.paperId);
    selectedPaperText = paper.text || "";
    selectedMeta = paper.metadata || {};
    const lines = selectedPaperText.split("\n");
    const i = lines.findIndex((l) => l.toLowerCase().includes(r.section.toLowerCase()));
    cursorLine = i >= 0 ? i : 0;
  }

  function expandUp() {
    if (!selectedPaperText) return;
    cursorLine = Math.max(0, cursorLine - 2);
  }

  function expandDown() {
    if (!selectedPaperText) return;
    const lines = selectedPaperText.split("\n");
    cursorLine = Math.min(lines.length - 1, cursorLine + 2);
  }

  $: paperLines = selectedPaperText.split("\n");
  $: atTop = cursorLine <= 0;
  $: atBottom = cursorLine >= Math.max(0, paperLines.length - 1);
  $: visibleWindow = paperLines.slice(Math.max(0, cursorLine - 6), Math.min(paperLines.length, cursorLine + 10));
</script>

<main class="page">
  <header class="topbar">
    <input
      bind:value={query}
      placeholder="Search corpus..."
      on:keydown={(e) => e.key === "Enter" && doSearch()}
    />
    <button on:click={doSearch} disabled={searching}>{searching ? "Searching..." : "Search"}</button>
  </header>

  {#if error}
    <div class="error">{error}</div>
  {/if}

  <section class="results">
    <h2>Results ({results.length})</h2>
    {#each results as r}
      <article class="result">
        <div class="row">
          <button class="chev" on:click={() => toggleChunk(r.chunkId)}>{expanded.has(r.chunkId) ? "▴" : "▾"}</button>
          <button class="title" on:click={() => openPaper(r)}>{r.paperTitle}</button>
          <span class="section">{r.section}</span>
          <span class="score">{r.score.toFixed(3)}</span>
        </div>
        {#if expanded.has(r.chunkId)}
          <div class="snippet">{r.snippet}</div>
          <button class="jump" on:click={() => openPaper(r)}>Jump to section</button>
          <div class="citations">
            {#each r.prefetch.citations as c}
              <CitationNode node={c} />
            {/each}
          </div>
        {/if}
      </article>
    {/each}
  </section>

  {#if selectedPaperId}
    <section class="paper">
      <details open>
        <summary>Paper metadata</summary>
        <ul>
          {#each Object.entries(selectedMeta) as [k, v]}
            <li><strong>{k}:</strong> {v}</li>
          {/each}
        </ul>
      </details>

      <h3>Section: {selectedSection}</h3>
      <div class="controls">
        <button on:click={expandUp} disabled={atTop}>▴ Expand up</button>
        <button on:click={expandDown} disabled={atBottom}>▾ Expand down</button>
      </div>
      <pre>{visibleWindow.join("\n")}</pre>
    </section>
  {/if}
</main>

<style>
  .page {
    max-width: 1100px;
    margin: 0 auto;
    padding: 1rem;
    font-family: system-ui, sans-serif;
  }
  .topbar {
    display: flex;
    gap: 0.5rem;
    margin-bottom: 1rem;
  }
  .topbar input {
    flex: 1;
    padding: 0.55rem;
  }
  .results .result {
    border: 1px solid #9993;
    border-radius: 0.5rem;
    padding: 0.6rem;
    margin-bottom: 0.6rem;
  }
  .row {
    display: flex;
    align-items: center;
    gap: 0.45rem;
  }
  .title {
    font-weight: 650;
    background: transparent;
    border: none;
    text-align: left;
    cursor: pointer;
    color: #167;
  }
  .section {
    margin-left: auto;
    font-size: 0.85rem;
    opacity: 0.8;
  }
  .score {
    font-family: monospace;
    font-size: 0.8rem;
  }
  .snippet {
    margin-top: 0.5rem;
    white-space: pre-wrap;
  }
  .paper {
    margin-top: 1rem;
    padding: 0.8rem;
    border: 1px solid #9993;
    border-radius: 0.5rem;
  }
  pre {
    white-space: pre-wrap;
    max-height: 50vh;
    overflow: auto;
    border: 1px solid #7773;
    padding: 0.6rem;
  }
  .controls {
    display: flex;
    gap: 0.5rem;
    margin-bottom: 0.5rem;
  }
  .error {
    color: #d33;
    margin-bottom: 0.6rem;
  }
</style>
