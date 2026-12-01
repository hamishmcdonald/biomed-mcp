import path from "node:path";
import { fileURLToPath } from "node:url";
import { Embedder } from "./retrieval/embedder.js";
import { Engine } from "./retrieval/engine.js";
import { loadCorpusIndex } from "./retrieval/store.js";
import { startMcpServer } from "./mcp/server.js";
import { createApp } from "./server.js";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const serviceRoot = path.resolve(__dirname, "..");
const repoRoot = path.resolve(serviceRoot, "..", "..");

async function main() {
  const mcp = process.argv.includes("--mcp");
  const log = (msg: string) => console.error(msg);
  const t0 = Date.now();
  const index = loadCorpusIndex(repoRoot);
  log(`index loaded: ${index.docs.length} papers, ${index.units.length} passages in ${Date.now() - t0}ms`);

  const embedder = index.embeddings ? new Embedder(serviceRoot, index.model) : null;
  const engine = new Engine(index, embedder);
  embedder?.ready().then((ok) => log(ok ? "semantic search ready" : "semantic search unavailable; keyword only"));

  const shutdown = () => {
    embedder?.close();
    process.exit(0);
  };
  process.on("SIGINT", shutdown);
  process.on("SIGTERM", shutdown);

  if (mcp) {
    await startMcpServer(engine);
    return;
  }

  const port = Number(process.env.PORT || 8787);
  createApp(engine).listen(port, () => log(`api-mcp listening on ${port}`));
}

main().catch((err) => {
  console.error(err instanceof Error ? err.message : err);
  process.exit(1);
});
