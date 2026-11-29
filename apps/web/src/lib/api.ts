export type CitationExpansion = {
  key?: string;
  doi?: string;
  text?: string;
  inCorpus: boolean;
  paperId?: string;
  paperTitle?: string;
  bestLink?: string;
};

export type SearchResultRow = {
  chunkId: string;
  paperId: string;
  paperTitle: string;
  section: string;
  snippet: string;
  score: number;
  paperPath?: string;
  prefetch: {
    up: string[];
    down: string[];
    citations: CitationExpansion[];
  };
};

const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:8787";

export async function searchCorpus(q: string, limit = 20): Promise<SearchResultRow[]> {
  const u = new URL("/api/search", API_BASE);
  u.searchParams.set("q", q);
  u.searchParams.set("limit", String(limit));
  const r = await fetch(u);
  if (!r.ok) throw new Error(`search failed: ${r.status}`);
  const j = await r.json();
  return j.rows || [];
}

export async function getPaper(paperId: string): Promise<{
  metadata: Record<string, string>;
  text?: string;
}> {
  const r = await fetch(`${API_BASE}/api/paper/${encodeURIComponent(paperId)}`);
  if (!r.ok) throw new Error(`paper failed: ${r.status}`);
  return r.json();
}

export async function resolveCitation(cite: {
  doi?: string;
  key?: string;
  text?: string;
}): Promise<CitationExpansion> {
  const r = await fetch(`${API_BASE}/api/citation/resolve`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(cite),
  });
  if (!r.ok) throw new Error(`citation resolve failed: ${r.status}`);
  return r.json();
}
