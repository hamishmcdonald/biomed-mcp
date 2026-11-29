import path from "node:path";
import { fileURLToPath } from "node:url";
import { RetrievalEngine } from "./retrieval/engine.js";
import { loadCorpusStore } from "./retrieval/store.js";
import { startMcpServer } from "./mcp/server.js";
import { createApp } from "./server.js";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

async function main() {
  const root = path.resolve(__dirname, "..", "..", "..");
  const store = loadCorpusStore(root);
  const engine = new RetrievalEngine(store);

  if (process.argv.includes("--mcp")) {
    await startMcpServer(engine);
    return;
  }

  const app = createApp(engine);
  const port = Number(process.env.PORT || 8787);
  app.listen(port, () => {
    // Keep this short for log parsers.
    console.log(`api-mcp listening on ${port}`);
  });
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
