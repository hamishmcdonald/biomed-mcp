import fs from "node:fs";
import path from "node:path";
import type { ChunkRow, ManifestEntry } from "../types/domain.js";

export type CorpusStore = {
  root: string;
  manifest: ManifestEntry[];
  chunks: ChunkRow[];
  normalizedByTitle: Map<string, string>;
  manifestByDoi: Map<string, ManifestEntry>;
  manifestById: Map<string, ManifestEntry>;
};

function parseFrontmatter(body: string): Record<string, string> {
  const out: Record<string, string> = {};
  if (!body.startsWith("---")) return out;
  const end = body.indexOf("\n---", 4);
  if (end < 0) return out;
  const fm = body.slice(4, end).split("\n");
  for (const line of fm) {
    const m = line.match(/^([A-Za-z0-9_]+):\s*"?([^"]*)"?\s*$/);
    if (m) out[m[1]] = m[2];
  }
  return out;
}

export function loadCorpusStore(root: string): CorpusStore {
  const manifestPath = path.join(root, "levin_archive", "manifest.json");
  const chunksPath = path.join(root, "levin_archive", "rag", "chunks.jsonl");
  const normalizedDir = path.join(root, "levin_archive", "normalized");

  const manifestJson = JSON.parse(fs.readFileSync(manifestPath, "utf-8")) as {
    entries: ManifestEntry[];
  };
  const manifest = manifestJson.entries || [];

  const chunks: ChunkRow[] = [];
  if (fs.existsSync(chunksPath)) {
    const lines = fs.readFileSync(chunksPath, "utf-8").split("\n");
    for (const line of lines) {
      if (!line.trim()) continue;
      try {
        chunks.push(JSON.parse(line) as ChunkRow);
      } catch {
        // skip malformed rows
      }
    }
  }

  const normalizedByTitle = new Map<string, string>();
  if (fs.existsSync(normalizedDir)) {
    for (const fn of fs.readdirSync(normalizedDir)) {
      if (!fn.endsWith(".md") || fn === "README.md") continue;
      const full = path.join(normalizedDir, fn);
      const txt = fs.readFileSync(full, "utf-8");
      const fm = parseFrontmatter(txt);
      const title = (fm.title || "").trim().toLowerCase();
      if (title) normalizedByTitle.set(title, full);
    }
  }

  const manifestByDoi = new Map<string, ManifestEntry>();
  const manifestById = new Map<string, ManifestEntry>();
  for (const e of manifest) {
    if (e.id) manifestById.set(e.id, e);
    const doi = (e.doi || "").toLowerCase().replace(/^https?:\/\/doi\.org\//, "").trim();
    if (doi) manifestByDoi.set(doi, e);
  }

  return {
    root,
    manifest,
    chunks,
    normalizedByTitle,
    manifestByDoi,
    manifestById,
  };
}
