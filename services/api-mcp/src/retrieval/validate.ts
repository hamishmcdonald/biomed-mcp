import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { Embedder } from "./embedder.js";
import { Engine, LIMITS } from "./engine.js";
import { loadCorpusIndex } from "./store.js";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const serviceRoot = path.resolve(__dirname, "..", "..");
const root = path.resolve(serviceRoot, "..", "..");

async function main() {
  const index = loadCorpusIndex(root);
  const embedder = index.embeddings ? new Embedder(serviceRoot, index.model) : null;
  await embedder?.ready();
  const engine = new Engine(index, embedder);

  const problems: string[] = [];
  let citesTotal = 0;
  let citesInCorpus = 0;
  let claims = 0;
  for (const doc of index.docs) {
    doc.blocks.forEach((b, i) => {
      const markers = [...b.text.matchAll(/\uE000(\d+)\uE001/g)].map((m) => Number(m[1]));
      for (const n of markers) if (n >= b.cites.length) problems.push(`${doc.id}#${i}: marker ${n} has no cite`);
      b.cites.forEach((_, c) => {
        citesTotal++;
        const wc = engine.wireCite(doc, i, c);
        if (wc.inCorpus) citesInCorpus++;
        if (wc.claim) {
          claims++;
          const t = index.docsById.get(wc.claim.doc);
          if (!t || !t.blocks[wc.claim.block]) problems.push(`${wc.id}: claim anchor out of range`);
        }
      });
    });
  }

  const queries = ["bioelectric regeneration memory", "xenobot collective intelligence", "Kir4.1 left-right asymmetry"];
  const searches = [];
  for (const q of queries) {
    const t0 = Date.now();
    const { semantic, hits } = await engine.search(q, 10);
    const payload = engine.searchPayload(hits);
    const ms = Date.now() - t0;
    for (const h of hits) {
      const have = new Set((payload.blocks[h.anchor.doc] || []).map((b) => b.i));
      for (let d = -LIMITS.hitRadius; d <= LIMITS.hitRadius; d++) {
        const i = h.anchor.block + d;
        if (i >= 0 && i < index.docsById.get(h.anchor.doc)!.blocks.length && !have.has(i))
          problems.push(`search "${q}": block ${h.anchor.doc}#${i} not prefetched`);
      }
    }
    searches.push({
      query: q,
      semantic,
      ms,
      payloadBytes: JSON.stringify(payload).length,
      top: hits.slice(0, 3).map((h) => ({
        doc: h.anchor.doc,
        title: index.docsById.get(h.anchor.doc)?.title,
        section: h.section,
        score: h.score,
        snippet: engine.plainSnippet(h.anchor).slice(0, 200),
      })),
    });
  }

  const out = {
    generatedAt: new Date().toISOString(),
    index: engine.stats,
    citations: { total: citesTotal, inCorpus: citesInCorpus, withClaim: claims },
    searches,
    problems: problems.slice(0, 200),
    problemCount: problems.length,
  };
  const outPath = path.join(root, "levin_archive", "api_mcp_validation.json");
  fs.writeFileSync(outPath, JSON.stringify(out, null, 2) + "\n", "utf-8");
  console.log(`wrote ${outPath} (${problems.length} problems)`);
  embedder?.close();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
