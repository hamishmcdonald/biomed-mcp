import fs from "node:fs";
import type { CitationExpansion, ManifestEntry, SearchResultRow } from "../types/domain.js";
import type { CorpusStore } from "./store.js";

const STOPWORDS = new Set(
  "the a an and or to in on of for with from by as at is are was were be being been this that these those".split(
    " ",
  ),
);

function tokenize(text: string): string[] {
  return text
    .toLowerCase()
    .split(/[^a-z0-9]+/g)
    .filter((t) => t && !STOPWORDS.has(t));
}

function overlapScore(q: string[], txt: string): number {
  const t = new Set(tokenize(txt));
  if (!q.length || !t.size) return 0;
  let hit = 0;
  for (const tok of q) if (t.has(tok)) hit += 1;
  return hit / q.length;
}

function parseCiteTags(text: string): CitationExpansion[] {
  const out: CitationExpansion[] = [];
  const re = /\{\{cite\s+([^}]+)\}\}/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(text))) {
    const attrs = m[1];
    const kv: Record<string, string> = {};
    for (const a of attrs.matchAll(/([a-zA-Z0-9_]+)="([^"]*)"/g)) {
      kv[a[1]] = a[2];
    }
    out.push({
      key: kv.key,
      doi: kv.doi,
      text: kv.text || kv.label || kv.key,
      inCorpus: false,
    });
  }
  return out;
}

function prefetchWindow(lines: string[], idx: number, direction: "up" | "down"): string[] {
  const out: string[] = [];
  if (direction === "up") {
    for (let i = idx - 1; i >= 0 && out.length < 3; i--) {
      const s = lines[i].trim();
      if (!s) break;
      out.push(s);
    }
    return out.reverse();
  }
  for (let i = idx + 1; i < lines.length && out.length < 3; i++) {
    const s = lines[i].trim();
    if (!s) break;
    out.push(s);
  }
  return out;
}

function bestLink(entry?: ManifestEntry): string | undefined {
  if (!entry) return undefined;
  return entry.site_url || entry.resolved_url || (entry.doi ? `https://doi.org/${entry.doi}` : undefined);
}

export class RetrievalEngine {
  constructor(private readonly store: CorpusStore) {}

  search(query: string, limit = 20): SearchResultRow[] {
    const q = tokenize(query);
    const rows = this.store.chunks
      .map((c) => ({ c, score: overlapScore(q, c.text) }))
      .filter((x) => x.score > 0)
      .sort((a, b) => b.score - a.score)
      .slice(0, limit);

    return rows.map(({ c, score }) => {
      const lines = c.text.split("\n");
      const cite = parseCiteTags(c.text)
        .slice(0, 5)
        .map((x) => this.resolveCitation(x));
      return {
        chunkId: c.chunk_id,
        paperId: c.paper_id,
        paperTitle: c.title,
        section: c.section,
        snippet: c.text.slice(0, 500),
        score,
        paperPath: c.source_path,
        prefetch: {
          up: prefetchWindow(lines, 0, "up"),
          down: prefetchWindow(lines, 0, "down"),
          citations: cite,
        },
      };
    });
  }

  getPaperById(paperId: string): { entry?: ManifestEntry; text?: string; metadata: Record<string, string> } {
    const entry = this.store.manifestById.get(paperId);
    if (!entry) return { metadata: {} };
    let text = "";
    if (entry.local_path) {
      const p = `${this.store.root}/${entry.local_path}`.replace(/\\/g, "/");
      if (fs.existsSync(p)) text = fs.readFileSync(p, "utf-8");
    }
    return {
      entry,
      text,
      metadata: {
        title: entry.title || "",
        year: entry.year || "",
        authors: entry.authors || "",
        doi: entry.doi || "",
        content_type: entry.content_type || entry.category || "",
        status: entry.status || "",
      },
    };
  }

  expandContext(text: string, cursorLine: number): { up: string[]; down: string[]; atTop: boolean; atBottom: boolean } {
    const lines = text.split("\n");
    const idx = Math.max(0, Math.min(lines.length - 1, cursorLine));
    return {
      up: prefetchWindow(lines, idx, "up"),
      down: prefetchWindow(lines, idx, "down"),
      atTop: idx <= 0,
      atBottom: idx >= lines.length - 1,
    };
  }

  resolveCitation(input: CitationExpansion): CitationExpansion {
    const doi = (input.doi || "").toLowerCase().replace(/^https?:\/\/doi\.org\//, "");
    const byDoi = doi ? this.store.manifestByDoi.get(doi) : undefined;
    if (byDoi) {
      return {
        ...input,
        inCorpus: byDoi.status === "latex" || byDoi.status === "xml" || byDoi.status === "markdown" || byDoi.status === "pdf",
        paperId: byDoi.id,
        paperTitle: byDoi.title,
        bestLink: bestLink(byDoi),
      };
    }
    return {
      ...input,
      inCorpus: false,
      bestLink: doi ? `https://doi.org/${doi}` : undefined,
    };
  }
}
