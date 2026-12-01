import cors from "cors";
import express from "express";
import { z } from "zod";
import { LIMITS, type Engine } from "./retrieval/engine.js";

const SearchSchema = z.object({
  q: z.string().trim().min(1).max(500),
  limit: z.coerce.number().int().min(1).max(LIMITS.searchMax).default(LIMITS.searchDefault),
});

const WindowsSchema = z.object({
  ranges: z
    .array(
      z.object({
        doc: z.string().min(1),
        from: z.number().int(),
        to: z.number().int(),
      }),
    )
    .min(1)
    .max(LIMITS.maxRanges),
  claims: z.boolean().default(true),
  claimRadius: z.number().int().min(0).max(3).default(LIMITS.claimRadius),
});

export function createApp(engine: Engine) {
  const app = express();
  app.use(cors());
  app.use(express.json({ limit: "256kb" }));

  app.get("/api/health", (_req, res) => res.json({ ok: true, ...engine.stats }));

  app.get("/api/search", async (req, res, next) => {
    const parsed = SearchSchema.safeParse(req.query);
    if (!parsed.success) return res.status(400).json({ error: "Enter a search query." });
    try {
      const { semantic, hits } = await engine.search(parsed.data.q, parsed.data.limit);
      res.json({ query: parsed.data.q, semantic, hits, payload: engine.searchPayload(hits) });
    } catch (err) {
      next(err);
    }
  });

  app.get("/api/doc/:id", (req, res) => {
    const payload = engine.docPayload(req.params.id);
    if (!payload) return res.status(404).json({ error: "Paper not found in corpus." });
    res.json({ payload });
  });

  app.post("/api/windows", (req, res) => {
    const parsed = WindowsSchema.safeParse(req.body);
    if (!parsed.success) return res.status(400).json({ error: parsed.error.flatten() });
    const { ranges, claims, claimRadius } = parsed.data;
    res.json({ payload: engine.windowsPayload(ranges, claims, claimRadius) });
  });

  app.use((err: unknown, _req: express.Request, res: express.Response, _next: express.NextFunction) => {
    console.error(err);
    res.status(500).json({ error: "Internal error" });
  });

  return app;
}
