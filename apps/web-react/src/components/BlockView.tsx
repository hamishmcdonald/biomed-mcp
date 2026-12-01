import { store } from "../lib/store";
import { segments, stripEmphasis } from "../lib/text";
import type { WireBlock, WireCite } from "../lib/types";
import { Chevron } from "./Chevron";

type Props = {
  block: WireBlock;
  from?: number;
  to?: number;
  highlight?: [number, number];
  openCites: Set<string>;
  onToggleCite: (cite: WireCite) => void;
  id?: string;
  /** show "…" because the paragraph continues before `from` / after `to` (defaults: from > 0 / to < length) */
  lead?: boolean;
  tail?: boolean;
  /** continuation of the same paragraph after an inline citation panel */
  joined?: boolean;
};

/** Warm the cache for a citation's claim (and the claims it cites) before the user clicks. */
export function prefetchCite(cite: WireCite): void {
  if (!cite.inCorpus || !cite.target) return;
  const at = cite.claim?.block ?? store.meta(cite.target)?.firstBodyBlock ?? 0;
  void store.ensure([{ doc: cite.target, from: at - 2, to: at + 3 }]).catch(() => {});
}

function CiteChip({ cite, open, onToggle }: { cite: WireCite; open: boolean; onToggle: () => void }) {
  const target = cite.target ? store.meta(cite.target) : undefined;
  const title = cite.inCorpus
    ? `Cited claim in: ${target?.title ?? "paper in corpus"}`
    : cite.refText || (cite.doi ? `doi:${cite.doi}` : "Reference not in corpus");
  return (
    <button
      type="button"
      className={`cite-chip ${cite.inCorpus ? "in" : "out"}${open ? " open" : ""}`}
      title={title}
      aria-expanded={open}
      onClick={onToggle}
      onMouseEnter={() => prefetchCite(cite)}
      onFocus={() => prefetchCite(cite)}
    >
      {cite.label}
      <Chevron dir={open ? "up" : "down"} />
    </button>
  );
}

export function BlockView({ block, from = 0, to, highlight, openCites, onToggleCite, id, lead, tail, joined }: Props) {
  const end = Math.min(to ?? block.text.length, block.text.length);
  const start = Math.min(from, end);
  const segs = segments(block.text, start, end, highlight);
  const body = segs.map((s, k) =>
    s.kind === "cite" ? (
      block.cites[s.index] ? (
        <CiteChip
          key={k}
          cite={block.cites[s.index]}
          open={openCites.has(block.cites[s.index].id)}
          onToggle={() => onToggleCite(block.cites[s.index])}
        />
      ) : null
    ) : s.hl ? (
      <mark key={k}>{stripEmphasis(s.text)}</mark>
    ) : (
      <span key={k}>{stripEmphasis(s.text)}</span>
    ),
  );
  const leadEl = (lead ?? start > 0) ? <span className="ellipsis">… </span> : null;
  const tailEl = (tail ?? end < block.text.length) ? <span className="ellipsis"> …</span> : null;
  const hl = segs.some((s) => s.kind === "text" && s.hl) ? " hl" : "";

  if (block.type === "h") {
    const level = Math.min(Math.max(block.level ?? 2, 2), 5);
    return (
      <div id={id} className={`blk heading h${level}${hl}`} role="heading" aria-level={level}>
        {body}
      </div>
    );
  }
  return (
    <div id={id} className={`blk ${block.type}${joined ? " joined" : ""}${hl}`}>
      {leadEl}
      {body}
      {tailEl}
    </div>
  );
}
