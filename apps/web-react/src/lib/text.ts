import type { WireBlock } from "./types";

/** Sentinel for "to the end of the paragraph"; always clamp against the real length. */
export const END = Number.MAX_SAFE_INTEGER;

export type Seg = { kind: "text"; text: string; hl: boolean } | { kind: "cite"; index: number };

/**
 * Split block text in [from, to) into plain-text runs and citation markers
 * (\uE000{n}\uE001), marking the part inside `hl` for highlighting.
 */
export function segments(text: string, from: number, to: number, hl?: [number, number]): Seg[] {
  const out: Seg[] = [];
  const pushText = (s: number, e: number) => {
    if (e <= s) return;
    if (!hl) {
      out.push({ kind: "text", text: text.slice(s, e), hl: false });
      return;
    }
    const a = Math.max(s, Math.min(e, hl[0]));
    const b = Math.max(s, Math.min(e, hl[1]));
    if (a > s) out.push({ kind: "text", text: text.slice(s, a), hl: false });
    if (b > a) out.push({ kind: "text", text: text.slice(a, b), hl: true });
    if (e > b) out.push({ kind: "text", text: text.slice(b, e), hl: false });
  };
  const re = /\uE000(\d+)\uE001/g;
  let pos = from;
  let m: RegExpExecArray | null;
  while ((m = re.exec(text))) {
    const ms = m.index;
    const me = ms + m[0].length;
    if (me <= from) continue;
    if (ms >= to) break;
    pushText(pos, ms);
    out.push({ kind: "cite", index: Number(m[1]) });
    pos = me;
  }
  pushText(pos, to);
  return out.filter(
    (s, i) =>
      !(
        s.kind === "text" &&
        CITE_SEP_RE.test(s.text) &&
        out[i - 1]?.kind === "cite" &&
        out[i + 1]?.kind === "cite"
      ),
  );
}

const CITE_SEP_RE = /^\s*[,;–-]?\s*$/;
const EMPHASIS_RE = /(^|[\s(“"'])[*_](\S(?:[^*_\n]*?\S)?)[*_](?=[\s).,;:!?”"']|$)/g;

/** Drop Markdown emphasis markers that survived normalisation. */
export function stripEmphasis(text: string): string {
  return text.replace(EMPHASIS_RE, "$1$2");
}

export function markerPos(block: WireBlock, index: number): number {
  return block.text.indexOf(`\uE000${index}\uE001`);
}

/** Cites whose marker falls inside the visible slice, in reading order. */
export function visibleCiteIndexes(block: WireBlock, from: number, to: number): number[] {
  const out: number[] = [];
  block.cites.forEach((_, i) => {
    const p = markerPos(block, i);
    if (p >= from && p < to) out.push(i);
  });
  return out;
}

const SENTENCE_END_RE = /[.!?]["'”’)\]]*(?:\s*\uE000\d+\uE001(?:\s*[,;]\s*)?)*(?=\s|$)/g;

/** End of the sentence containing `pos` (including trailing citation markers), capped at `limit`. */
export function sentenceEnd(text: string, pos: number, limit: number): number {
  SENTENCE_END_RE.lastIndex = pos;
  const m = SENTENCE_END_RE.exec(text);
  return m ? Math.min(m.index + m[0].length, limit) : limit;
}

/** Most characters a single expand step reveals from a long paragraph. */
export const MAX_EXPAND = 1200;
/** Don't leave a remainder shorter than this; reveal it with the current step instead. */
const MIN_REMAINDER = 300;

/** Where to stop when revealing forward from `from`: a sentence end within MAX_EXPAND, else a word break. */
export function expandForward(text: string, from: number): number {
  if (text.length - from <= MAX_EXPAND + MIN_REMAINDER) return text.length;
  const limit = from + MAX_EXPAND;
  let best = -1;
  SENTENCE_END_RE.lastIndex = from;
  let m: RegExpExecArray | null;
  while ((m = SENTENCE_END_RE.exec(text))) {
    const e = m.index + m[0].length;
    if (e > limit) break;
    best = e;
  }
  best = Math.max(best, text.lastIndexOf("\n", limit));
  if (best > from + MAX_EXPAND / 4) return best;
  const space = text.lastIndexOf(" ", limit);
  return space > from ? space : limit;
}

/** Where to start when revealing backward from `to`: a sentence start within MAX_EXPAND, else a word break. */
export function expandBackward(text: string, to: number): number {
  if (to <= MAX_EXPAND + MIN_REMAINDER) return 0;
  const lo = to - MAX_EXPAND;
  const starts: number[] = [];
  SENTENCE_END_RE.lastIndex = lo;
  const m = SENTENCE_END_RE.exec(text);
  if (m) {
    let s = m.index + m[0].length;
    while (s < to && /\s/.test(text[s])) s++;
    starts.push(s);
  }
  const nl = text.indexOf("\n", lo);
  if (nl >= 0) starts.push(nl + 1);
  const s = Math.min(...starts, to);
  if (s < to - MAX_EXPAND / 4) return s;
  const space = text.indexOf(" ", lo);
  return space >= 0 && space < to ? space + 1 : lo;
}

export function plainText(text: string): string {
  return text.replace(/\s*(?:\uE000\d+\uE001(?:\s*[,;–-]\s*)?)+/g, " ").replace(/\s{2,}/g, " ").trim();
}
