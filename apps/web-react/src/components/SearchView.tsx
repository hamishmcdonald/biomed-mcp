import { useEffect, useRef, useState } from "react";
import { searchCorpus } from "../lib/api";
import { useStore } from "../lib/store";
import type { SearchHit } from "../lib/types";
import { Chevron } from "./Chevron";
import { useOpenPaper } from "./context";
import { Passage } from "./Passage";

type State =
  | { status: "idle" }
  | { status: "loading"; query: string }
  | { status: "error"; query: string; error: string }
  | { status: "done"; query: string; hits: SearchHit[]; semantic: boolean };

function ResultCard({ hit, rank }: { hit: SearchHit; rank: number }) {
  const store = useStore();
  const openPaper = useOpenPaper();
  const meta = store.meta(hit.anchor.doc);
  const byline = [meta?.authors, meta?.year, hit.section].filter(Boolean).join(" · ");
  return (
    <article className="result file">
      <header className="result-head file-head">
        <span className="rank">{rank}</span>
        <div className="result-title-wrap">
          <button type="button" className="result-title" onClick={() => openPaper(hit.anchor.doc, hit.anchor)}>
            {meta?.title || hit.anchor.doc}
          </button>
          {byline && <div className="byline">{byline}</div>}
        </div>
        <span className="score" title={`Similarity ${hit.score.toFixed(2)}`}>
          <span className="score-num">{hit.score.toFixed(2)}</span>
          <span className="diffstat" aria-hidden="true">
            {[0, 1, 2, 3, 4].map((k) => (
              <span key={k} className={k < Math.round(Math.min(Math.max(hit.score, 0), 1) * 5) ? "on" : ""} />
            ))}
          </span>
        </span>
      </header>
      <Passage anchor={hit.anchor} depth={0} ancestry={[`${hit.anchor.doc}:${hit.anchor.block}`]} highlight />
    </article>
  );
}

export function SearchView({ query }: { query: string }) {
  const store = useStore();
  const [state, setState] = useState<State>({ status: "idle" });
  const seq = useRef(0);
  const ctrl = useRef<AbortController | null>(null);

  useEffect(() => {
    ctrl.current?.abort();
    const q = query.trim();
    if (!q) {
      setState({ status: "idle" });
      return;
    }
    const id = ++seq.current;
    const c = new AbortController();
    ctrl.current = c;
    setState({ status: "loading", query: q });
    searchCorpus(q, c.signal)
      .then((r) => {
        if (id !== seq.current) return;
        store.merge(r.payload);
        setState({ status: "done", query: q, hits: r.hits, semantic: r.semantic });
      })
      .catch((e: Error) => {
        if (id !== seq.current || e.name === "AbortError") return;
        setState({ status: "error", query: q, error: e.message });
      });
    return () => c.abort();
  }, [query, store]);

  if (state.status === "idle") {
    return (
      <div className="empty">
        <p>Search the corpus by meaning or by exact terms (genes, drugs, techniques).</p>
        <p className="muted">
          Each result shows the matching passage. Use the <Chevron dir="up" /> <Chevron /> expander rows to read more around
          it, and the <Chevron /> on a citation to read the claim it points to.
        </p>
      </div>
    );
  }
  if (state.status === "loading") return <div className="status">Searching for “{state.query}”…</div>;
  if (state.status === "error") {
    return (
      <div className="error">
        {state.error}{" "}
        <button type="button" className="link-btn" onClick={() => setState({ status: "idle" })}>
          Dismiss
        </button>
      </div>
    );
  }
  return (
    <section className="results" aria-live="polite">
      <div className="status">
        {state.hits.length ? `${state.hits.length} passages for “${state.query}”` : `No passages matched “${state.query}”.`}
        {!state.semantic && state.hits.length > 0 && <span className="badge note">keyword matching only</span>}
      </div>
      {state.hits.map((h, i) => (
        <ResultCard key={`${state.query}:${h.anchor.doc}:${h.anchor.block}:${h.anchor.start}`} hit={h} rank={i + 1} />
      ))}
    </section>
  );
}
