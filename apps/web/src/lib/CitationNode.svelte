<script lang="ts">
  import { resolveCitation, type CitationExpansion } from "./api";

  export let node: CitationExpansion;
  export let depth = 0;
const MAX_DEPTH = 8;
  let expanded = false;
  let loading = false;
  let child: CitationExpansion | null = null;
  let error = "";

  async function expandNode() {
    if (expanded) {
      expanded = false;
      return;
    }
    expanded = true;
    if (depth >= MAX_DEPTH) return;
    if (!node.inCorpus && !child && !loading && (node.doi || node.text || node.key)) {
      loading = true;
      error = "";
      try {
        child = await resolveCitation({ doi: node.doi, key: node.key, text: node.text });
      } catch (e) {
        error = e instanceof Error ? e.message : "failed";
      } finally {
        loading = false;
      }
    }
  }
</script>

<div class="cite-node" style={`margin-left:${depth * 12}px`}>
  <button class="chev" on:click={expandNode}>{expanded ? "▴" : "▾"}</button>
  <span class="label">{node.text || node.key || node.doi || "citation"}</span>
  {#if node.inCorpus}
    <span class="badge in">in corpus</span>
  {:else}
    <span class="badge out">external</span>
  {/if}

  {#if expanded}
    <div class="child">
      {#if node.inCorpus}
        <div>Linked: {node.paperTitle || node.paperId}</div>
      {:else if node.bestLink}
        <a href={node.bestLink} target="_blank" rel="noreferrer">Open best link</a>
      {:else}
        <div>No link found.</div>
      {/if}

      {#if loading}<div>Loading…</div>{/if}
      {#if error}<div class="err">{error}</div>{/if}
      {#if child}
        <svelte:self node={child} depth={depth + 1} />
      {/if}
    </div>
  {/if}
</div>

<style>
  .cite-node {
    margin: 0.2rem 0;
  }
  .chev {
    margin-right: 0.3rem;
  }
  .label {
    font-size: 0.9rem;
  }
  .badge {
    margin-left: 0.4rem;
    font-size: 0.75rem;
    opacity: 0.8;
  }
  .child {
    margin-top: 0.25rem;
    margin-left: 1.3rem;
    border-left: 1px solid #9994;
    padding-left: 0.5rem;
  }
  .err {
    color: #d33;
  }
</style>
