import fs from "node:fs";
import path from "node:path";
import type { IndexDoc, IndexUnit } from "../types/domain.js";

export const MARK_RE = /\uE000(\d+)\uE001/g;
const MARK_GROUP_RE = /\s*(?:\uE000\d+\uE001(?:\s*[,;–-]\s*)?)+/g;

const STOPWORDS = new Set(
  (
    "a an and are as at be been being but by can could did do does for from had has have how i if in into is it its " +
    "may might no not of on or our so such than that the their them then there these they this those to was we were " +
    "what when where which while who why will with would you your also between both each more most other some only"
  ).split(" "),
);

export function plain(text: string): string {
  return text
    .replace(MARK_GROUP_RE, " ")
    .replace(/[ \t]+([,.;:])/g, "$1")
    .replace(/([,;])(?:\s*[,;])+/g, "$1")
    .replace(/[ \t]{2,}/g, " ");
}

export function tokenize(text: string): string[] {
  return text
    .toLowerCase()
    .split(/[^a-z0-9]+/g)
    .filter((t) => t.length > 1 && !STOPWORDS.has(t));
}

export type CorpusIndex = {
  root: string;
  model: string;
  dim: number;
  docs: IndexDoc[];
  docsById: Map<string, IndexDoc>;
  units: IndexUnit[];
  /** unit id -> unit, keyed by `${doc}:${block}` for lookups from blocks */
  unitsByBlock: Map<string, number[]>;
  embeddings: Float32Array | null;
  postings: Map<string, Uint32Array>;
  unitLen: Uint16Array;
  avgLen: number;
};

function readJsonl<T>(file: string): T[] {
  const out: T[] = [];
  const raw = fs.readFileSync(file, "utf-8");
  let start = 0;
  while (start < raw.length) {
    let end = raw.indexOf("\n", start);
    if (end < 0) end = raw.length;
    const line = raw.slice(start, end).trim();
    if (line) out.push(JSON.parse(line) as T);
    start = end + 1;
  }
  return out;
}

export function loadCorpusIndex(root: string): CorpusIndex {
  const dir = process.env.SEARCH_INDEX_DIR
    ? path.resolve(root, process.env.SEARCH_INDEX_DIR)
    : path.join(root, "levin_archive", "search");
  const metaPath = path.join(dir, "meta.json");
  if (!fs.existsSync(metaPath)) {
    throw new Error(`Search index missing at ${dir}. Run: python build_search_index.py`);
  }
  const meta = JSON.parse(fs.readFileSync(metaPath, "utf-8")) as { model: string; dim: number };
  const docs = readJsonl<IndexDoc>(path.join(dir, "docs.jsonl"));
  const units = readJsonl<IndexUnit>(path.join(dir, "units.jsonl"));
  const docsById = new Map(docs.map((d) => [d.id, d]));

  let embeddings: Float32Array | null = null;
  const embPath = path.join(dir, "embeddings.f32");
  if (fs.existsSync(embPath)) {
    const buf = fs.readFileSync(embPath);
    const copy = buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength);
    embeddings = new Float32Array(copy);
    if (embeddings.length !== units.length * meta.dim) {
      console.error(`embeddings size mismatch (${embeddings.length} vs ${units.length}x${meta.dim}); semantic search off`);
      embeddings = null;
    }
  }

  const unitsByBlock = new Map<string, number[]>();
  const lists = new Map<string, number[]>();
  const unitLen = new Uint16Array(units.length);
  let total = 0;
  for (const u of units) {
    const key = `${u.doc}:${u.block}`;
    const arr = unitsByBlock.get(key);
    if (arr) arr.push(u.id);
    else unitsByBlock.set(key, [u.id]);

    const block = docsById.get(u.doc)?.blocks[u.block];
    const toks = block ? tokenize(plain(block.text.slice(u.start, u.end))) : [];
    unitLen[u.id] = Math.min(toks.length, 65535);
    total += toks.length;
    const seen = new Set<string>();
    for (const t of toks) {
      if (seen.has(t)) continue;
      seen.add(t);
      const l = lists.get(t);
      if (l) l.push(u.id);
      else lists.set(t, [u.id]);
    }
  }
  const postings = new Map<string, Uint32Array>();
  for (const [t, l] of lists) postings.set(t, Uint32Array.from(l));

  return {
    root,
    model: meta.model,
    dim: meta.dim,
    docs,
    docsById,
    units,
    unitsByBlock,
    embeddings,
    postings,
    unitLen,
    avgLen: units.length ? total / units.length : 1,
  };
}
