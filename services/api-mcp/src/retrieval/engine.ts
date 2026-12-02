import type {
  Anchor,
  BlockRange,
  DocMeta,
  IndexDoc,
  Payload,
  SearchHit,
  WireBlock,
  WireCite,
} from "../types/domain.js";
import type { Embedder } from "./embedder.js";
import { MARK_RE, plain, tokenize, type CorpusIndex } from "./store.js";

export const LIMITS = {
  searchDefault: 20,
  searchMax: 50,
  hitsPerDoc: 3,
  /** paragraphs prefetched on each side of a search hit */
  hitRadius: 3,
  /** paragraphs prefetched on each side of a cited claim */
  claimRadius: 1,
  /** cap on claim windows bundled into one payload */
  claimBudget: 80,
  maxRanges: 40,
  maxRangeLen: 80,
  candidates: 200,
};

class MinHeap {
  ids: number[] = [];
  scores: number[] = [];
  constructor(private cap: number) {}
  push(id: number, score: number) {
    if (this.ids.length < this.cap) {
      this.ids.push(id);
      this.scores.push(score);
      this.up(this.ids.length - 1);
    } else if (score > this.scores[0]) {
      this.ids[0] = id;
      this.scores[0] = score;
      this.down(0);
    }
  }
  sorted(): Array<{ id: number; score: number }> {
    return this.ids.map((id, i) => ({ id, score: this.scores[i] })).sort((a, b) => b.score - a.score);
  }
  private swap(a: number, b: number) {
    [this.ids[a], this.ids[b]] = [this.ids[b], this.ids[a]];
    [this.scores[a], this.scores[b]] = [this.scores[b], this.scores[a]];
  }
  private up(i: number) {
    while (i > 0) {
      const p = (i - 1) >> 1;
      if (this.scores[p] <= this.scores[i]) break;
      this.swap(p, i);
      i = p;
    }
  }
  private down(i: number) {
    const n = this.ids.length;
    for (;;) {
      const l = i * 2 + 1;
      const r = l + 1;
      let m = i;
      if (l < n && this.scores[l] < this.scores[m]) m = l;
      if (r < n && this.scores[r] < this.scores[m]) m = r;
      if (m === i) break;
      this.swap(m, i);
      i = m;
    }
  }
}

export function citeId(doc: string, block: number, index: number): string {
  return `${doc}#${block}.${index}`;
}

export function parseCiteId(id: string): { doc: string; block: number; index: number } | null {
  const m = /^(.+)#(\d+)\.(\d+)$/.exec(id.trim());
  if (!m) return null;
  return { doc: m[1], block: Number(m[2]), index: Number(m[3]) };
}

function cleanLabel(label?: string, text?: string, key?: string): string {
  const l = (label || "").replace(/[.\s]+$/, "").trim();
  if (l) return l;
  const t = (text || "").trim();
  if (t && t.length <= 40) return t.replace(/[.\s]+$/, "");
  return (key || "ref").slice(0, 30);
}

class PayloadBuilder {
  payload: Payload = { docs: {}, blocks: {} };
  private seen = new Map<string, Set<number>>();
  claimsAdded = 0;

  constructor(private engine: Engine) {}

  addDoc(id: string): IndexDoc | undefined {
    const doc = this.engine.doc(id);
    if (doc && !this.payload.docs[id]) this.payload.docs[id] = this.engine.docMeta(doc);
    return doc;
  }

  addRange(docId: string, from: number, to: number): [number, number] | null {
    const doc = this.addDoc(docId);
    if (!doc || !doc.blocks.length) return null;
    const lo = Math.max(0, Math.min(from, to));
    const hi = Math.min(doc.blocks.length - 1, Math.max(from, to));
    if (lo > hi) return null;
    let seen = this.seen.get(docId);
    if (!seen) {
      seen = new Set();
      this.seen.set(docId, seen);
      this.payload.blocks[docId] = [];
    }
    for (let i = lo; i <= hi; i++) {
      if (seen.has(i)) continue;
      seen.add(i);
      this.payload.blocks[docId].push(this.engine.wireBlock(doc, i));
    }
    return [lo, hi];
  }

  /** Bundle the cited-claim window for every in-corpus cite in blocks [from, to]. */
  addClaims(docId: string, from: number, to: number, radius = LIMITS.claimRadius): void {
    const doc = this.engine.doc(docId);
    if (!doc) return;
    for (let i = Math.max(0, from); i <= Math.min(doc.blocks.length - 1, to); i++) {
      for (let c = 0; c < doc.blocks[i].cites.length; c++) {
        if (this.claimsAdded >= LIMITS.claimBudget) return;
        const wc = this.engine.wireCite(doc, i, c);
        if (!wc.inCorpus || !wc.target) continue;
        const at = wc.claim ? wc.claim.block : this.engine.docMeta(this.engine.doc(wc.target)!).firstBodyBlock;
        if (this.addRange(wc.target, at - radius, at + radius)) this.claimsAdded++;
      }
    }
  }

  build(): Payload {
    for (const list of Object.values(this.payload.blocks)) list.sort((a, b) => a.i - b.i);
    return this.payload;
  }
}

export class Engine {
  private metaCache = new Map<string, DocMeta>();

  constructor(
    readonly index: CorpusIndex,
    private readonly embedder: Embedder | null,
  ) {}

  get stats() {
    return {
      docs: this.index.docs.length,
      units: this.index.units.length,
      semantic: !!(this.embedder?.available && this.index.embeddings),
      model: this.index.model,
    };
  }

  doc(id: string): IndexDoc | undefined {
    return this.index.docsById.get(id);
  }

  docMeta(doc: IndexDoc): DocMeta {
    const cached = this.metaCache.get(doc.id);
    if (cached) return cached;
    const first = doc.blocks.findIndex((b) => b.type !== "h");
    const meta: DocMeta = {
      id: doc.id,
      title: doc.title,
      year: doc.year,
      doi: doc.doi,
      authors: doc.authors,
      contentType: doc.content_type,
      sourceFormat: doc.source_format,
      quality: doc.quality,
      siteUrl: doc.site_url,
      license: doc.license || undefined,
      licenseUrl: doc.license_url || undefined,
      licenseSource: doc.license_source || undefined,
      redistribution: doc.redistribution || "unknown",
      oaStatus: doc.oa_status || undefined,
      blockCount: doc.blocks.length,
      firstBodyBlock: first < 0 ? 0 : first,
    };
    this.metaCache.set(doc.id, meta);
    return meta;
  }

  anchorForUnit(unitId: number): Anchor | undefined {
    const u = this.index.units[unitId];
    return u ? { doc: u.doc, block: u.block, start: u.start, end: u.end } : undefined;
  }

  wireCite(doc: IndexDoc, block: number, index: number): WireCite {
    const c = doc.blocks[block].cites[index] || {};
    const label = cleanLabel(c.label, c.text, c.key);
    const refText = c.text && c.text.replace(/[.\s]+$/, "") !== label && c.text.length > 3 ? c.text : undefined;
    const targetDoc = c.target ? this.doc(c.target) : undefined;
    const out: WireCite = {
      id: citeId(doc.id, block, index),
      label,
      key: c.key,
      doi: c.doi,
      pmid: c.pmid,
      refText,
      inCorpus: !!targetDoc,
    };
    if (targetDoc) {
      out.target = targetDoc.id;
      if (typeof c.claim === "number") {
        const a = this.anchorForUnit(c.claim);
        if (a && a.doc === targetDoc.id) {
          out.claim = a;
          out.claimScore = c.score;
        }
      }
    }
    if (c.doi) out.link = { url: `https://doi.org/${c.doi}`, kind: "doi" };
    else if (c.pmid) out.link = { url: `https://pubmed.ncbi.nlm.nih.gov/${c.pmid}/`, kind: "pubmed" };
    else if (targetDoc?.site_url) out.link = { url: targetDoc.site_url, kind: "site" };
    else if (refText && refText.length >= 25)
      out.link = { url: `https://scholar.google.com/scholar?q=${encodeURIComponent(refText)}`, kind: "scholar" };
    return out;
  }

  wireBlock(doc: IndexDoc, i: number): WireBlock {
    const b = doc.blocks[i];
    return {
      i,
      type: b.type,
      level: b.level,
      text: b.text,
      section: b.section,
      cites: b.cites.map((_, c) => this.wireCite(doc, i, c)),
    };
  }

  // ---------- search ----------

  private lexical(query: string, k: number): Array<{ id: number; score: number }> {
    const { postings, unitLen, avgLen, units } = this.index;
    const terms = [...new Set(tokenize(query))];
    if (!terms.length) return [];
    const n = units.length;
    const acc = new Map<number, number>();
    const k1 = 1.2;
    const b = 0.75;
    const usable = terms.filter((t) => postings.has(t));
    for (const t of usable) {
      const list = postings.get(t)!;
      if (usable.length > 1 && list.length > n * 0.25) continue;
      const idf = Math.log(1 + (n - list.length + 0.5) / (list.length + 0.5));
      for (const id of list) {
        const norm = (k1 + 1) / (1 + k1 * (1 - b + (b * unitLen[id]) / avgLen));
        acc.set(id, (acc.get(id) || 0) + idf * norm);
      }
    }
    const heap = new MinHeap(k);
    for (const [id, s] of acc) heap.push(id, s);
    return heap.sorted();
  }

  private semantic(vec: Float32Array, k: number): Array<{ id: number; score: number }> {
    const emb = this.index.embeddings!;
    const dim = this.index.dim;
    const heap = new MinHeap(k);
    for (let u = 0, off = 0; u < this.index.units.length; u++, off += dim) {
      let s = 0;
      for (let j = 0; j < dim; j++) s += emb[off + j] * vec[j];
      heap.push(u, s);
    }
    return heap.sorted();
  }

  async search(query: string, limit = LIMITS.searchDefault): Promise<{ semantic: boolean; hits: SearchHit[] }> {
    const q = query.trim().slice(0, 500);
    if (!q) return { semantic: false, hits: [] };
    const vec = this.index.embeddings && this.embedder ? await this.embedder.embed(q) : null;
    const sem = vec ? this.semantic(vec, LIMITS.candidates) : [];
    const lex = this.lexical(q, LIMITS.candidates);

    const fused = new Map<number, { rrf: number; cos?: number; lex?: number }>();
    sem.forEach((r, rank) => fused.set(r.id, { rrf: 1 / (60 + rank), cos: r.score }));
    lex.forEach((r, rank) => {
      const cur = fused.get(r.id) || { rrf: 0 };
      cur.rrf += 1 / (60 + rank);
      cur.lex = r.score;
      fused.set(r.id, cur);
    });
    const ordered = [...fused.entries()].sort((a, b) => b[1].rrf - a[1].rrf);

    const perDoc = new Map<string, number>();
    const perBlock = new Set<string>();
    const hits: SearchHit[] = [];
    const maxLex = lex[0]?.score || 1;
    for (const [id, s] of ordered) {
      if (hits.length >= limit) break;
      const u = this.index.units[id];
      const bk = `${u.doc}:${u.block}`;
      if (perBlock.has(bk) || (perDoc.get(u.doc) || 0) >= LIMITS.hitsPerDoc) continue;
      perBlock.add(bk);
      perDoc.set(u.doc, (perDoc.get(u.doc) || 0) + 1);
      const doc = this.doc(u.doc)!;
      hits.push({
        anchor: { doc: u.doc, block: u.block, start: u.start, end: u.end },
        section: doc.blocks[u.block].section,
        score: Number((s.cos ?? (s.lex ?? 0) / maxLex).toFixed(4)),
      });
    }
    return { semantic: !!vec, hits };
  }

  // ---------- payloads ----------

  searchPayload(hits: SearchHit[]): Payload {
    const pb = new PayloadBuilder(this);
    for (const h of hits) pb.addRange(h.anchor.doc, h.anchor.block - LIMITS.hitRadius, h.anchor.block + LIMITS.hitRadius);
    for (const h of hits) pb.addClaims(h.anchor.doc, h.anchor.block - 1, h.anchor.block + 1);
    return pb.build();
  }

  docPayload(id: string): Payload | null {
    const doc = this.doc(id);
    if (!doc) return null;
    const pb = new PayloadBuilder(this);
    pb.addRange(id, 0, doc.blocks.length - 1);
    pb.addClaims(id, 0, doc.blocks.length - 1, 0);
    return pb.build();
  }

  windowsPayload(ranges: BlockRange[], claims = true, claimRadius = LIMITS.claimRadius): Payload {
    const pb = new PayloadBuilder(this);
    for (const r of ranges.slice(0, LIMITS.maxRanges)) {
      const to = Math.min(r.to, r.from + LIMITS.maxRangeLen - 1);
      const got = pb.addRange(r.doc, r.from, to);
      if (got && claims) pb.addClaims(r.doc, got[0], got[1], claimRadius);
    }
    return pb.build();
  }

  // ---------- text rendering (MCP) ----------

  blockText(doc: IndexDoc, i: number, range?: [number, number]): string {
    const b = doc.blocks[i];
    const raw = range ? b.text.slice(range[0], range[1]) : b.text;
    const body = raw.replace(MARK_RE, (_, n) => {
      const c = this.wireCite(doc, i, Number(n));
      return `[${c.label}→${c.id}]`;
    });
    if (b.type === "h") return `${"#".repeat(b.level || 2)} ${body}`;
    return body;
  }

  plainSnippet(a: Anchor): string {
    const b = this.doc(a.doc)?.blocks[a.block];
    return b ? plain(b.text.slice(a.start, a.end)).trim() : "";
  }
}
