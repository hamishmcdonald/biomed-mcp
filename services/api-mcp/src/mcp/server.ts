import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";
import { RetrievalEngine } from "../retrieval/engine.js";

export async function startMcpServer(engine: RetrievalEngine): Promise<void> {
  const server = new McpServer({ name: "biomed-corpus-mcp", version: "0.1.0" });

  server.tool(
    "search_corpus",
    "Vector/hybrid-style search over normalized corpus chunks.",
    {
      query: z.string().min(2),
      limit: z.number().int().min(1).max(50).optional(),
    },
    async ({ query, limit }) => {
      const rows = engine.search(query, limit ?? 20);
      return {
        content: [
          {
            type: "text",
            text: JSON.stringify({ count: rows.length, rows }, null, 2),
          },
        ],
      };
    },
  );

  server.tool(
    "get_paper",
    "Fetch full paper text + metadata by manifest paper id.",
    {
      paperId: z.string(),
    },
    async ({ paperId }) => {
      const out = engine.getPaperById(paperId);
      return {
        content: [
          {
            type: "text",
            text: JSON.stringify(out, null, 2),
          },
        ],
      };
    },
  );

  server.tool(
    "expand_context",
    "Expand up/down around a line cursor with boundary flags.",
    {
      text: z.string(),
      cursorLine: z.number().int().min(0),
    },
    async ({ text, cursorLine }) => {
      const out = engine.expandContext(text, cursorLine);
      return {
        content: [
          {
            type: "text",
            text: JSON.stringify(out, null, 2),
          },
        ],
      };
    },
  );

  server.tool(
    "resolve_citation",
    "Resolve citation DOI/text to in-corpus paper or best external link.",
    {
      doi: z.string().optional(),
      key: z.string().optional(),
      text: z.string().optional(),
    },
    async ({ doi, key, text }) => {
      const out = engine.resolveCitation({ doi, key, text, inCorpus: false });
      return {
        content: [
          {
            type: "text",
            text: JSON.stringify(out, null, 2),
          },
        ],
      };
    },
  );

  const transport = new StdioServerTransport();
  await server.connect(transport);
}
