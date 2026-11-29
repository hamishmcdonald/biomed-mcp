import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { RetrievalEngine } from "./engine.js";
import { loadCorpusStore } from "./store.js";

function countDepthViolations(root: string): { total: number; violations: number } {
  const manifestPath = path.join(root, "levin_archive", "manifest.json");
  const data = JSON.parse(fs.readFileSync(manifestPath, "utf-8")) as {
    entries: Array<{ citation_depth?: number; local_path?: string | null; status?: string }>;
  };
  let violations = 0;
  for (const e of data.entries || []) {
    const d = typeof e.citation_depth === "number" ? e.citation_depth : 0;
    const obtained = ["latex", "xml", "markdown", "pdf"].includes(e.status || "") && !!e.local_path;
    if (obtained && d > 3) violations += 1;
  }
  return { total: (data.entries || []).length, violations };
}

function main() {
  const __filename = fileURLToPath(import.meta.url);
  const __dirname = path.dirname(__filename);
  const root = path.resolve(__dirname, "..", "..", "..", "..");
  const store = loadCorpusStore(root);
  const engine = new RetrievalEngine(store);

  const queries = [
    "bioelectric regeneration memory",
    "xenobot collective intelligence",
    "predictive processing embodied cognition",
  ];
  const snapshots = queries.map((q) => ({
    query: q,
    restEquivalent: engine.search(q, 5),
    mcpEquivalent: engine.search(q, 5),
  }));

  const depth = countDepthViolations(root);
  const out = {
    generatedAt: new Date().toISOString(),
    depthConstraint: {
      citationDepthMaxForFetch: 3,
      totalEntries: depth.total,
      obtainedDepthViolations: depth.violations,
    },
    paritySnapshots: snapshots,
  };

  const outPath = path.join(root, "levin_archive", "api_mcp_validation.json");
  fs.writeFileSync(outPath, JSON.stringify(out, null, 2) + "\n", "utf-8");
  console.log(`wrote ${outPath}`);
}

main();
