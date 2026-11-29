import cors from "cors";
import express from "express";
import { z } from "zod";
import { RetrievalEngine } from "./retrieval/engine.js";

const SearchSchema = z.object({
  q: z.string().min(2),
  limit: z.coerce.number().int().min(1).max(50).default(20),
});

const PaperSchema = z.object({
  paperId: z.string().min(1),
});

const ExpandSchema = z.object({
  text: z.string(),
  cursorLine: z.number().int().min(0),
});

const CiteSchema = z.object({
  doi: z.string().optional(),
  key: z.string().optional(),
  text: z.string().optional(),
});

export function createApp(engine: RetrievalEngine) {
  const app = express();
  app.use(cors());
  app.use(express.json({ limit: "2mb" }));

  app.get("/health", (_req, res) => res.json({ ok: true }));

  app.get("/api/search", (req, res) => {
    const parsed = SearchSchema.safeParse(req.query);
    if (!parsed.success) return res.status(400).json({ error: parsed.error.flatten() });
    const rows = engine.search(parsed.data.q, parsed.data.limit);
    res.json({
      query: parsed.data.q,
      count: rows.length,
      rows,
    });
  });

  app.get("/api/paper/:paperId", (req, res) => {
    const parsed = PaperSchema.safeParse(req.params);
    if (!parsed.success) return res.status(400).json({ error: parsed.error.flatten() });
    const out = engine.getPaperById(parsed.data.paperId);
    if (!out.entry) return res.status(404).json({ error: "paper not found" });
    res.json(out);
  });

  app.post("/api/expand", (req, res) => {
    const parsed = ExpandSchema.safeParse(req.body);
    if (!parsed.success) return res.status(400).json({ error: parsed.error.flatten() });
    res.json(engine.expandContext(parsed.data.text, parsed.data.cursorLine));
  });

  app.post("/api/citation/resolve", (req, res) => {
    const parsed = CiteSchema.safeParse(req.body);
    if (!parsed.success) return res.status(400).json({ error: parsed.error.flatten() });
    res.json(engine.resolveCitation({ ...parsed.data, inCorpus: false }));
  });

  return app;
}
