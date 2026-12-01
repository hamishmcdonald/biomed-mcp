import { useCallback, useEffect, useState, type ReactNode } from "react";
import { useStore } from "../lib/store";
import { END, expandBackward, expandForward, markerPos, sentenceEnd, visibleCiteIndexes } from "../lib/text";
import type { Anchor, WireBlock, WireCite } from "../lib/types";
import { BlockView, prefetchCite } from "./BlockView";
import { Chevron } from "./Chevron";
import { MAX_CITE_DEPTH, useOpenPaper } from "./context";

/** Paragraphs to keep cached beyond each edge of a passage. */
const PREFETCH = 6;

type Pos = { b: number; o: number };

export function useOpenCites(): [Set<string>, (c: WireCite) => void] {
  const [open, setOpen] = useState<Set<string>>(() => new Set());
  const toggle = useCallback((c: WireCite) => {
    setOpen((prev) => {
      const next = new Set(prev);
      if (next.has(c.id)) next.delete(c.id);
      else {
        next.add(c.id);
        prefetchCite(c);
      }
      return next;
    });
  }, []);
  return [open, toggle];
}

/** Render one block plus the citation panels opened from markers inside its visible slice. */
export function renderBlockWithCites(opts: {
  block: WireBlock;
  from?: number;
  to?: number;
  highlight?: [number, number];
  open: Set<string>;
  toggle: (c: WireCite) => void;
  depth: number;
  ancestry: string[];
  id?: string;
}): ReactNode[] {
  const { block, open, toggle, depth, ancestry } = opts;
  const from = opts.from ?? 0;
  const to = Math.min(opts.to ?? block.text.length, block.text.length);

  // Split the paragraph after each sentence with an open citation so the claim sits under it.
  const pieces: { start: number; end: number; cites: WireCite[] }[] = [];
  let start = from;
  for (const ci of visibleCiteIndexes(block, from, to)) {
    const c = block.cites[ci];
    if (!open.has(c.id)) continue;
    const cut = sentenceEnd(block.text, markerPos(block, ci), to);
    const last = pieces[pieces.length - 1];
    if (last && cut <= last.end) last.cites.push(c);
    else {
      pieces.push({ start, end: cut, cites: [c] });
      start = cut;
    }
  }
  if (start < to || !pieces.length) pieces.push({ start, end: to, cites: [] });

  const nodes: ReactNode[] = [];
  pieces.forEach((p, k) => {
    nodes.push(
      <BlockView
        key={`b${block.i}:${k}`}
        id={k === 0 ? opts.id : undefined}
        block={block}
        from={p.start}
        to={p.end}
        lead={k === 0 && p.start > 0}
        tail={k === pieces.length - 1 && p.end < block.text.length}
        joined={k > 0}
        highlight={opts.highlight}
        openCites={open}
        onToggleCite={toggle}
      />,
    );
    for (const c of p.cites) {
      nodes.push(<CitePanel key={c.id} cite={c} depth={depth} ancestry={ancestry} onClose={() => toggle(c)} />);
    }
  });
  return nodes;
}

type PassageProps = {
  anchor: Anchor;
  depth: number;
  /** `${doc}:${block}` of every claim already open above this one (cycle guard) */
  ancestry: string[];
  highlight: boolean;
};

/**
 * A window onto one paper that starts at `anchor` and grows a paragraph (or the rest of
 * the current paragraph) at a time via the up/down chevrons.
 */
export function Passage({ anchor, depth, ancestry, highlight }: PassageProps) {
  const store = useStore();
  const doc = anchor.doc;
  const meta = store.meta(doc);
  const count = meta?.blockCount;
  const [top, setTop] = useState<Pos>({ b: anchor.block, o: anchor.start });
  const [bottom, setBottom] = useState<Pos>({ b: anchor.block, o: anchor.end });
  const [open, toggle] = useOpenCites();
  const [error, setError] = useState("");
  const [retry, setRetry] = useState(0);

  useEffect(() => {
    let live = true;
    setError("");
    store
      .ensure([
        { doc, from: top.b, to: bottom.b },
        { doc, from: top.b - PREFETCH, to: top.b - 1 },
        { doc, from: bottom.b + 1, to: bottom.b + PREFETCH },
      ])
      .catch((e: Error) => live && setError(e.message));
    return () => {
      live = false;
    };
  }, [store, doc, top.b, bottom.b, retry]);

  if (count !== undefined && anchor.block >= count) {
    return <div className="passage-missing">This passage is no longer in the corpus index.</div>;
  }

  // top.o < 0 means "the tail end of that paragraph" and bottom.o === END "a step from its start";
  // both are resolved here once the paragraph text is loaded.
  const topBlock = store.block(doc, top.b);
  const topO = top.o >= 0 ? top.o : topBlock ? expandBackward(topBlock.text, topBlock.text.length) : 0;
  const bottomBlock = store.block(doc, bottom.b);
  const bottomLen = bottomBlock?.text.length;
  const bottomO =
    bottom.o !== END || !bottomBlock ? bottom.o : expandForward(bottomBlock.text, bottom.b === top.b ? topO : 0);
  const atTop = top.b <= 0 && topO <= 0;
  const atBottom =
    count !== undefined && bottom.b >= count - 1 && bottomLen !== undefined && bottomO >= bottomLen;
  const expanded = top.b !== anchor.block || top.o !== anchor.start || bottom.b !== anchor.block || bottom.o !== anchor.end;

  const up = () => {
    if (atTop) return;
    if (topO > 0) {
      setTop({ b: top.b, o: topBlock ? expandBackward(topBlock.text, topO) : 0 });
      return;
    }
    let pb = top.b - 1;
    // A heading belongs to the text below it, so step over it to real content as well.
    while (store.block(doc, pb)?.type === "h" && pb > 0) pb -= 1;
    const prev = store.block(doc, pb);
    setTop({ b: pb, o: prev ? (prev.type === "h" ? 0 : expandBackward(prev.text, prev.text.length)) : -1 });
  };

  const down = () => {
    if (atBottom || !bottomBlock || bottomLen === undefined) return;
    if (bottomO < bottomLen) {
      setBottom({ b: bottom.b, o: expandForward(bottomBlock.text, bottomO) });
      return;
    }
    let nb = bottom.b + 1;
    if (count !== undefined && nb >= count) return;
    while (store.block(doc, nb)?.type === "h" && (count === undefined || nb + 1 < count)) nb += 1;
    const next = store.block(doc, nb);
    setBottom({ b: nb, o: next ? expandForward(next.text, 0) : END });
  };

  const reset = () => {
    setTop({ b: anchor.block, o: anchor.start });
    setBottom({ b: anchor.block, o: anchor.end });
  };

  const rows: ReactNode[] = [];
  for (let b = top.b; b <= bottom.b; b++) {
    const blk = store.block(doc, b);
    if (!blk) {
      rows.push(
        <div key={`l${b}`} className="loading-line">
          {error ? (
            <>
              Couldn't load this paragraph. <button type="button" className="link-btn" onClick={() => setRetry((r) => r + 1)}>Retry</button>
            </>
          ) : (
            "Loading…"
          )}
        </div>,
      );
      continue;
    }
    rows.push(
      ...renderBlockWithCites({
        block: blk,
        from: b === top.b ? topO : 0,
        to: b === bottom.b ? bottomO : blk.text.length,
        highlight: highlight && b === anchor.block ? [anchor.start, anchor.end] : undefined,
        open,
        toggle,
        depth,
        ancestry,
      }),
    );
  }

  const section = topBlock?.section;

  return (
    <div className="passage">
      <div className="edge top">
        <div className="edge-gutter">
          {!atTop && (
            <button type="button" className="chev-btn" onClick={up} aria-label="Show more above" title="Show more above">
              <Chevron dir="up" />
            </button>
          )}
        </div>
        <div className="edge-text">
          {atTop ? "Start of paper" : section && <span className="edge-section">{section}</span>}
        </div>
        {expanded && (
          <button type="button" className="link-btn collapse" onClick={reset}>
            Collapse
          </button>
        )}
      </div>
      <div className="passage-body">{rows}</div>
      <div className="edge bottom">
        <div className="edge-gutter">
          {!atBottom && (
            <button
              type="button"
              className="chev-btn"
              onClick={down}
              disabled={bottomLen === undefined}
              aria-label="Show more below"
              title="Show more below"
            >
              <Chevron />
            </button>
          )}
        </div>
        <div className="edge-text">{atBottom ? "End of paper" : ""}</div>
      </div>
    </div>
  );
}

const LINK_LABEL: Record<NonNullable<WireCite["link"]>["kind"], string> = {
  doi: "View at publisher (may be paywalled)",
  pubmed: "View on PubMed",
  scholar: "Search Google Scholar",
  site: "View online",
};

function ExternalCite({ cite, onClose }: { cite: WireCite; onClose: () => void }) {
  const detail =
    cite.refText ||
    [`Reference ${cite.label}`, cite.doi && `doi:${cite.doi}`, cite.pmid && `PMID ${cite.pmid}`].filter(Boolean).join(" · ");
  return (
    <div className="cite-panel external">
      <div className="cite-head">
        <span className="badge out">Not in corpus</span>
        <button type="button" className="link-btn close" onClick={onClose} aria-label="Collapse citation" title="Collapse citation">
          <Chevron dir="up" />
        </button>
      </div>
      {detail && <div className="ext-ref">{detail}</div>}
      {cite.link ? (
        <a className="ext-link" href={cite.link.url} target="_blank" rel="noreferrer">
          {LINK_LABEL[cite.link.kind]} ↗
        </a>
      ) : (
        <div className="muted">No online location is known for this reference.</div>
      )}
    </div>
  );
}

export function CitePanel({
  cite,
  depth,
  ancestry,
  onClose,
}: {
  cite: WireCite;
  depth: number;
  ancestry: string[];
  onClose: () => void;
}) {
  if (!cite.inCorpus || !cite.target) return <ExternalCite cite={cite} onClose={onClose} />;
  return <CorpusCite cite={cite} target={cite.target} depth={depth} ancestry={ancestry} onClose={onClose} />;
}

function CorpusCite({
  cite,
  target,
  depth,
  ancestry,
  onClose,
}: {
  cite: WireCite;
  target: string;
  depth: number;
  ancestry: string[];
  onClose: () => void;
}) {
  const store = useStore();
  const openPaper = useOpenPaper();
  const meta = store.meta(target);
  const [error, setError] = useState("");

  useEffect(() => {
    if (store.meta(target)) return;
    store.ensure([{ doc: target, from: 0, to: 5 }]).catch((e: Error) => setError(e.message));
  }, [store, target]);

  const anchor: Anchor | null =
    cite.claim ?? (meta ? { doc: target, block: meta.firstBodyBlock, start: 0, end: END } : null);
  const key = anchor ? `${anchor.doc}:${anchor.block}` : target;
  const cycle = ancestry.includes(key);
  const tooDeep = depth + 1 > MAX_CITE_DEPTH;
  const approx = cite.claim && cite.claimScore !== undefined && cite.claimScore < 0.3;

  return (
    <div className="cite-panel corpus">
      <div className="cite-head">
        <button type="button" className="claim-title" onClick={() => openPaper(target, cite.claim)}>
          {meta?.title || "Loading paper…"}
        </button>
        {meta?.year && <span className="muted"> ({meta.year})</span>}
        {!cite.claim && meta && <span className="badge note">No specific passage matched — showing the opening</span>}
        {approx && <span className="badge note">Approximate match</span>}
        <button type="button" className="link-btn close" onClick={onClose} aria-label="Collapse citation" title="Collapse citation">
          <Chevron dir="up" />
        </button>
      </div>
      {error && <div className="error-inline">{error}</div>}
      {cycle ? (
        <div className="muted">Circular citation: this claim is already open above.</div>
      ) : tooDeep ? (
        <div className="muted">
          Citation chain is {MAX_CITE_DEPTH} levels deep.{" "}
          <button type="button" className="link-btn" onClick={() => openPaper(target, cite.claim)}>
            Open the paper
          </button>{" "}
          to keep following it.
        </div>
      ) : anchor ? (
        <Passage
          key={`${anchor.doc}:${anchor.block}:${anchor.start}`}
          anchor={anchor}
          depth={depth + 1}
          ancestry={[...ancestry, key]}
          highlight={!!cite.claim}
        />
      ) : (
        !error && <div className="loading-line">Loading…</div>
      )}
    </div>
  );
}
