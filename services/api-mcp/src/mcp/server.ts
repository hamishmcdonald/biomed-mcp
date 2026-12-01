import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { LIMITS, parseCiteId, type Engine } from "../retrieval/engine.js";
import { plain } from "../retrieval/store.js";
import type { IndexDoc, WireCite } from "../types/domain.js";

const text = (t: string) => ({ content: [{ type: "text" as const, text: t }] });

function docHeader(engine: Engine, doc: IndexDoc): string {
  const m = engine.docMeta(doc);
  const bits = [m.year, m.authors, m.doi ? `doi:${m.doi}` : "", m.contentType].filter(Boolean).join(" · ");
  return `"${m.title}"${bits ? ` (${bits})` : ""} [doc=${m.id}, ${m.blockCount} paragraphs]`;
}

function paragraphs(engine: Engine, doc: IndexDoc, from: number, to: number): string[] {
  const out: string[] = [];
  const lo = Math.max(0, from);
  const hi = Math.min(doc.blocks.length - 1, to);
  if (lo === 0) out.push("(start of paper)");
  for (let i = lo; i <= hi; i++) out.push(`¶${i} ${engine.blockText(doc, i)}`);
  if (hi === doc.blocks.length - 1) out.push("(end of paper)");
  return out;
}

/** One-line summary of what a citation points at, including the cited claim when we hold the paper. */
function describeCite(engine: Engine, c: WireCite, maxChars = 400): string {
  if (c.inCorpus && c.target) {
    const target = engine.doc(c.target)!;
    const claim = c.claim ? engine.plainSnippet(c.claim) : "";
    const where = c.claim ? ` at ¶${c.claim.block}` : "";
    const approx = c.claimScore !== undefined && c.claimScore < 0.3 ? " (approximate match)" : "";
    return (
      `[${c.label}→${c.id}] IN CORPUS ${docHeader(engine, target)}${where}${approx}` +
      (claim ? `\n    claim: "${claim.slice(0, maxChars)}${claim.length > maxChars ? "…" : ""}"` : "")
    );
  }
  const ref = c.refText ? ` ${c.refText}` : c.key ? ` key=${c.key}` : "";
  return `[${c.label}→${c.id}] NOT IN CORPUS${ref}${c.link ? ` — ${c.link.url} (may be paywalled)` : " — no known online location"}`;
}

function citesIn(engine: Engine, doc: IndexDoc, from: number, to: number): WireCite[] {
  const out: WireCite[] = [];
  const seen = new Set<string>();
  for (let i = Math.max(0, from); i <= Math.min(doc.blocks.length - 1, to); i++) {
    for (let c = 0; c < doc.blocks[i].cites.length; c++) {
      const wc = engine.wireCite(doc, i, c);
      const key = wc.doi || wc.key || wc.id;
      if (seen.has(key)) continue;
      seen.add(key);
      out.push(wc);
    }
  }
  return out;
}

export async function startMcpServer(engine: Engine): Promise<void> {
  const server = new McpServer({ name: "biomed-corpus-mcp", version: "0.2.0" });

  server.tool(
    "search_corpus",
    "Hybrid semantic + keyword search over paragraph passages of the corpus. Each result already includes " +
      "surrounding paragraphs and the cited claims behind every citation in the matched passage, so follow-up " +
      "calls are rarely needed. Citation ids look like [label→doc#block.index]; pass them to resolve_citations. " +
      "Use read_passage with doc + ¶ number to read further up or down.",
    {
      query: z.string().min(1).max(500),
      limit: z.number().int().min(1).max(20).optional(),
      context: z.number().int().min(0).max(4).optional().describe("Paragraphs before/after each match (default 1)"),
    },
    async ({ query, limit, context }) => {
      const ctx = context ?? 1;
      const { semantic, hits } = await engine.search(query, limit ?? 8);
      if (!hits.length) return text(`No passages matched "${query}".`);
      const parts = [`${hits.length} results for "${query}" (${semantic ? "semantic+keyword" : "keyword only"})`];
      hits.forEach((h, n) => {
        const doc = engine.doc(h.anchor.doc)!;
        const b = doc.blocks[h.anchor.block];
        const lines = [
          `\n## [${n + 1}] ${docHeader(engine, doc)}`,
          `section: ${h.section || "(none)"} · score ${h.score} · match at ¶${h.anchor.block}[${h.anchor.start}:${h.anchor.end}]`,
        ];
        for (const p of paragraphs(engine, doc, h.anchor.block - ctx, h.anchor.block - 1)) lines.push(p);
        const before = h.anchor.start > 0 ? engine.blockText(doc, h.anchor.block, [0, h.anchor.start]) + " " : "";
        const after = h.anchor.end < b.text.length ? " " + engine.blockText(doc, h.anchor.block, [h.anchor.end, b.text.length]) : "";
        lines.push(`¶${h.anchor.block} ${before}>>> ${engine.blockText(doc, h.anchor.block, [h.anchor.start, h.anchor.end])} <<<${after}`);
        for (const p of paragraphs(engine, doc, h.anchor.block + 1, h.anchor.block + ctx)) lines.push(p);
        const cites = citesIn(engine, doc, h.anchor.block, h.anchor.block);
        if (cites.length) {
          lines.push("citations in matched paragraph:");
          for (const c of cites) lines.push("  " + describeCite(engine, c));
        }
        parts.push(lines.join("\n"));
      });
      return text(parts.join("\n"));
    },
  );

  server.tool(
    "read_passage",
    "Read paragraphs of one paper around a paragraph number (¶). Returns several paragraphs at once plus the " +
      "cited claims for citations inside them. Reports start/end of paper.",
    {
      doc: z.string().min(1),
      paragraph: z.number().int().min(0),
      before: z.number().int().min(0).max(15).optional(),
      after: z.number().int().min(0).max(15).optional(),
    },
    async ({ doc: docId, paragraph, before, after }) => {
      const doc = engine.doc(docId);
      if (!doc) return text(`Unknown doc "${docId}". Use ids returned by search_corpus.`);
      if (paragraph >= doc.blocks.length)
        return text(`Paper has ${doc.blocks.length} paragraphs (¶0–¶${doc.blocks.length - 1}); ¶${paragraph} is past the end.`);
      const from = paragraph - (before ?? 2);
      const to = paragraph + (after ?? 4);
      const lines = [docHeader(engine, doc), ...paragraphs(engine, doc, from, to)];
      const cites = citesIn(engine, doc, from, to);
      if (cites.length) {
        lines.push("\ncitations in these paragraphs:");
        for (const c of cites) lines.push("  " + describeCite(engine, c, 250));
      }
      return text(lines.join("\n"));
    },
  );

  server.tool(
    "resolve_citations",
    "Resolve citation ids (doc#block.index) to the exact cited claim in the referenced paper, with surrounding " +
      "paragraphs, or to the best online link when the paper is not in the corpus. Batch many ids per call.",
    {
      cite_ids: z.array(z.string()).min(1).max(25),
      context: z.number().int().min(0).max(3).optional(),
    },
    async ({ cite_ids, context }) => {
      const ctx = context ?? LIMITS.claimRadius;
      const out: string[] = [];
      for (const id of cite_ids) {
        const p = parseCiteId(id);
        const doc = p ? engine.doc(p.doc) : undefined;
        const cite = p && doc?.blocks[p.block]?.cites[p.index] ? engine.wireCite(doc, p.block, p.index) : undefined;
        if (!p || !doc || !cite) {
          out.push(`## ${id}\ninvalid citation id`);
          continue;
        }
        const citing = plain(doc.blocks[p.block].text).trim();
        const lines = [`## ${id}`, `cited from ${docHeader(engine, doc)} ¶${p.block}: "${citing.slice(0, 300)}${citing.length > 300 ? "…" : ""}"`];
        if (cite.inCorpus && cite.target) {
          const target = engine.doc(cite.target)!;
          const at = cite.claim?.block ?? engine.docMeta(target).firstBodyBlock;
          lines.push(`→ ${docHeader(engine, target)}`);
          if (cite.claim) {
            lines.push(`claim (¶${cite.claim.block}, similarity ${cite.claimScore ?? "?"}): "${engine.plainSnippet(cite.claim)}"`);
          } else {
            lines.push("no specific matching passage; showing the opening of the paper");
          }
          lines.push(...paragraphs(engine, target, at - ctx, at + ctx));
        } else {
          lines.push(describeCite(engine, cite));
        }
        out.push(lines.join("\n"));
      }
      return text(out.join("\n\n"));
    },
  );

  server.tool(
    "get_paper",
    "Paper metadata, outline (headings with ¶ numbers) and opening paragraph. Pass from/to to read a range of paragraphs (max 60).",
    {
      doc: z.string().min(1),
      from: z.number().int().min(0).optional(),
      to: z.number().int().min(0).optional(),
    },
    async ({ doc: docId, from, to }) => {
      const doc = engine.doc(docId);
      if (!doc) return text(`Unknown doc "${docId}".`);
      const m = engine.docMeta(doc);
      const lines = [docHeader(engine, doc), `format: ${m.sourceFormat} · quality: ${m.quality}${m.siteUrl ? ` · ${m.siteUrl}` : ""}`];
      if (from === undefined) {
        lines.push("\noutline:");
        doc.blocks.forEach((b, i) => {
          if (b.type === "h") lines.push(`${"  ".repeat(Math.max(0, (b.level || 2) - 1))}¶${i} ${b.text}`);
        });
        lines.push("\nopening:", ...paragraphs(engine, doc, m.firstBodyBlock, m.firstBodyBlock + 1));
      } else {
        const end = Math.min(to ?? from + 20, from + 59);
        lines.push(...paragraphs(engine, doc, from, end));
      }
      return text(lines.join("\n"));
    },
  );

  await server.connect(new StdioServerTransport());
}
