import { useEffect, useState, type ReactNode } from "react";
import { useStore } from "../lib/store";
import type { Anchor } from "../lib/types";
import { Chevron } from "./Chevron";
import { renderBlockWithCites, useOpenCites } from "./Passage";

function MetaRow({ label, children }: { label: string; children: ReactNode }) {
  if (!children) return null;
  return (
    <>
      <dt>{label}</dt>
      <dd>{children}</dd>
    </>
  );
}

export function PaperView({ doc, anchor }: { doc: string; anchor?: Anchor }) {
  const store = useStore();
  const [status, setStatus] = useState<"loading" | "ready" | "error">("loading");
  const [error, setError] = useState("");
  const [retry, setRetry] = useState(0);
  const [flash, setFlash] = useState(false);
  const [open, toggle] = useOpenCites();

  useEffect(() => {
    window.scrollTo(0, 0);
    let live = true;
    setStatus("loading");
    store
      .ensureDoc(doc)
      .then(() => live && setStatus("ready"))
      .catch((e: Error) => {
        if (!live) return;
        setError(e.message);
        setStatus("error");
      });
    return () => {
      live = false;
    };
  }, [store, doc, retry]);

  const meta = store.meta(doc);
  const count = meta?.blockCount ?? 0;
  const validAnchor = anchor && anchor.block < count ? anchor : undefined;

  const jump = () => {
    if (!validAnchor) return;
    document.getElementById(`para-${validAnchor.block}`)?.scrollIntoView({ behavior: "smooth", block: "center" });
    setFlash(true);
    window.setTimeout(() => setFlash(false), 1600);
  };

  if (status === "error") {
    return (
      <div className="paper">
        <div className="error">
          {error}{" "}
          <button type="button" className="link-btn" onClick={() => setRetry((r) => r + 1)}>
            Retry
          </button>
        </div>
      </div>
    );
  }

  const rows: ReactNode[] = [];
  if (status === "ready" && meta) {
    for (let b = 0; b < count; b++) {
      const blk = store.block(doc, b);
      if (!blk) continue;
      // The H1 duplicates the page title.
      if (b === 0 && blk.type === "h" && (blk.level ?? 1) === 1) continue;
      rows.push(
        ...renderBlockWithCites({
          block: blk,
          id: `para-${b}`,
          highlight: validAnchor && validAnchor.block === b ? [validAnchor.start, validAnchor.end] : undefined,
          open,
          toggle,
          depth: 0,
          ancestry: [`${doc}:${b}`],
        }),
      );
    }
  }

  return (
    <article className={`paper${flash ? " flash" : ""}`}>
      <h1 className="paper-title">{meta?.title || (status === "loading" ? "Loading paper…" : doc)}</h1>
      {meta && (
        <details className="paper-meta">
          <summary>
            <Chevron dir="right" /> Paper details
          </summary>
          <dl>
            <MetaRow label="Authors">{meta.authors}</MetaRow>
            <MetaRow label="Year">{meta.year}</MetaRow>
            <MetaRow label="DOI">
              {meta.doi && (
                <a href={`https://doi.org/${meta.doi}`} target="_blank" rel="noreferrer">
                  {meta.doi}
                </a>
              )}
            </MetaRow>
            <MetaRow label="Type">{meta.contentType}</MetaRow>
            <MetaRow label="Source format">{meta.sourceFormat}</MetaRow>
            <MetaRow label="Normalisation">{meta.quality}</MetaRow>
            <MetaRow label="Source page">
              {meta.siteUrl && (
                <a href={meta.siteUrl} target="_blank" rel="noreferrer">
                  {meta.siteUrl}
                </a>
              )}
            </MetaRow>
            <MetaRow label="Paragraphs">{String(meta.blockCount)}</MetaRow>
            <MetaRow label="Corpus id">{meta.id}</MetaRow>
          </dl>
        </details>
      )}
      {validAnchor && status === "ready" && (
        <button type="button" className="jump-btn" onClick={jump}>
          Jump to matched passage <Chevron />
        </button>
      )}
      {anchor && !validAnchor && status === "ready" && (
        <div className="muted">The linked passage is outside this paper's current text.</div>
      )}
      {status === "loading" ? (
        <div className="status">Loading full text…</div>
      ) : (
        <div className="file paper-body">
          <div className="file-head">
            <span className="file-name">{meta?.id}</span>
            <span className="muted">
              {[meta && `${meta.blockCount} paragraphs`, meta?.sourceFormat].filter(Boolean).join(" · ")}
            </span>
          </div>
          {rows}
        </div>
      )}
      {status === "ready" && (
        <button
          type="button"
          className="to-top"
          onClick={() => window.scrollTo({ top: 0, behavior: "smooth" })}
          aria-label="Scroll to top"
          title="Scroll to top"
        >
          <Chevron dir="up" />
        </button>
      )}
    </article>
  );
}
