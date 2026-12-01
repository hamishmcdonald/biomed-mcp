import { useSyncExternalStore } from "react";
import { fetchDoc, fetchWindows } from "./api";
import type { BlockRange, DocMeta, Payload, WireBlock } from "./types";

/** Server limits for POST /api/windows. */
const MAX_RANGES = 40;
const MAX_RANGE = 80;

/**
 * Client-side cache of paragraphs ("blocks") and paper metadata.
 * Every API response is a greedy payload that gets merged here, so expanding a
 * passage or opening a citation usually renders from memory with no request.
 */
class CorpusStore {
  private docs = new Map<string, DocMeta>();
  private blocks = new Map<string, Map<number, WireBlock>>();
  private inflight = new Map<string, Promise<void>>();
  private fullDocs = new Map<string, Promise<void>>();
  private queued: BlockRange[] = [];
  private queuedPromise: Promise<void> | null = null;
  private listeners = new Set<() => void>();
  private version = 0;

  subscribe = (fn: () => void) => {
    this.listeners.add(fn);
    return () => this.listeners.delete(fn);
  };

  getVersion = () => this.version;

  merge(p: Payload): void {
    for (const [id, meta] of Object.entries(p.docs)) this.docs.set(id, meta);
    for (const [id, list] of Object.entries(p.blocks)) {
      let m = this.blocks.get(id);
      if (!m) {
        m = new Map();
        this.blocks.set(id, m);
      }
      for (const b of list) m.set(b.i, b);
    }
    this.version++;
    for (const fn of this.listeners) fn();
  }

  meta(doc: string): DocMeta | undefined {
    return this.docs.get(doc);
  }

  block(doc: string, i: number): WireBlock | undefined {
    return this.blocks.get(doc)?.get(i);
  }

  private clamp(r: BlockRange): BlockRange | null {
    const count = this.docs.get(r.doc)?.blockCount;
    const from = Math.max(0, r.from);
    const to = count === undefined ? r.to : Math.min(count - 1, r.to);
    return from > to ? null : { doc: r.doc, from, to };
  }

  /** Requests made in the same tick are merged into one /api/windows call. */
  private schedule(ranges: BlockRange[]): Promise<void> {
    this.queued.push(...ranges);
    if (!this.queuedPromise) {
      this.queuedPromise = new Promise<void>((resolve, reject) => {
        setTimeout(() => {
          const batch = this.queued;
          this.queued = [];
          this.queuedPromise = null;
          const chunks: BlockRange[][] = [];
          for (let i = 0; i < batch.length; i += MAX_RANGES) chunks.push(batch.slice(i, i + MAX_RANGES));
          Promise.all(chunks.map((c) => fetchWindows(c, true, 1).then(({ payload }) => this.merge(payload))))
            .then(() => resolve(), reject)
            .finally(() => {
              for (const r of batch) for (let i = r.from; i <= r.to; i++) this.inflight.delete(`${r.doc}:${i}`);
            });
        }, 15);
      });
    }
    return this.queuedPromise;
  }

  /** Fetch any blocks in `ranges` that are neither cached nor already being fetched. */
  ensure(ranges: BlockRange[]): Promise<void> {
    const waits: Promise<void>[] = [];
    const want: BlockRange[] = [];
    for (const raw of ranges) {
      const r = this.clamp(raw);
      if (!r) continue;
      let runStart = -1;
      for (let i = r.from; i <= r.to + 1; i++) {
        const key = `${r.doc}:${i}`;
        const needs = i <= r.to && !this.block(r.doc, i) && !this.inflight.has(key);
        if (i <= r.to && this.inflight.has(key)) waits.push(this.inflight.get(key)!);
        if (needs && runStart < 0) runStart = i;
        if (needs && i - runStart + 1 > MAX_RANGE) {
          want.push({ doc: r.doc, from: runStart, to: i - 1 });
          runStart = i;
        }
        if (!needs && runStart >= 0) {
          want.push({ doc: r.doc, from: runStart, to: i - 1 });
          runStart = -1;
        }
      }
    }
    if (want.length) {
      const req = this.schedule(want);
      for (const r of want) for (let i = r.from; i <= r.to; i++) this.inflight.set(`${r.doc}:${i}`, req);
      waits.push(req);
    }
    return Promise.all(waits).then(() => undefined);
  }

  /** Load every paragraph of a paper (paper view). */
  ensureDoc(id: string): Promise<void> {
    const meta = this.docs.get(id);
    const map = this.blocks.get(id);
    if (meta && map && map.size >= meta.blockCount) return Promise.resolve();
    let p = this.fullDocs.get(id);
    if (!p) {
      p = fetchDoc(id)
        .then(({ payload }) => this.merge(payload))
        .catch((err) => {
          this.fullDocs.delete(id);
          throw err;
        });
      this.fullDocs.set(id, p);
    }
    return p;
  }
}

export const store = new CorpusStore();

/** Re-render whenever new blocks arrive in the cache. */
export function useStore(): CorpusStore {
  useSyncExternalStore(store.subscribe, store.getVersion);
  return store;
}
