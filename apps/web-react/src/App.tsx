import { useCallback, useEffect, useLayoutEffect, useRef, useState, type FormEvent } from "react";
import { API_BASE, fetchHealth } from "./lib/api";
import { paperHash, searchHash, useRoute } from "./lib/nav";
import { useTheme } from "./lib/theme";
import type { Anchor } from "./lib/types";
import { OpenPaperContext } from "./components/context";
import { PaperView } from "./components/PaperView";
import { SearchView } from "./components/SearchView";
import "./App.css";

function SunIcon() {
  return (
    <svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" fill="currentColor">
      <path d="M8 12a4 4 0 1 1 0-8 4 4 0 0 1 0 8Zm0-1.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5Zm5.657-8.157a.75.75 0 0 1 0 1.061l-1.061 1.06a.749.749 0 0 1-1.06-1.06l1.06-1.06a.75.75 0 0 1 1.06 0Zm-9.193 9.193a.75.75 0 0 1 0 1.06l-1.06 1.061a.75.75 0 1 1-1.061-1.06l1.06-1.061a.75.75 0 0 1 1.061 0ZM8 0a.75.75 0 0 1 .75.75v1.5a.75.75 0 0 1-1.5 0V.75A.75.75 0 0 1 8 0ZM3 8a.75.75 0 0 1-.75.75H.75a.75.75 0 0 1 0-1.5h1.5A.75.75 0 0 1 3 8Zm13 0a.75.75 0 0 1-.75.75h-1.5a.75.75 0 0 1 0-1.5h1.5A.75.75 0 0 1 16 8Zm-8 5a.75.75 0 0 1 .75.75v1.5a.75.75 0 0 1-1.5 0v-1.5A.75.75 0 0 1 8 13Zm3.536-1.464a.75.75 0 0 1 1.06 0l1.061 1.06a.75.75 0 0 1-1.06 1.061l-1.061-1.06a.75.75 0 0 1 0-1.061ZM2.343 2.343a.75.75 0 0 1 1.061 0l1.06 1.061a.751.751 0 0 1-.018 1.042.751.751 0 0 1-1.042.018l-1.06-1.06a.75.75 0 0 1 0-1.06Z" />
    </svg>
  );
}

function MoonIcon() {
  return (
    <svg viewBox="0 0 16 16" width="16" height="16" aria-hidden="true" fill="currentColor">
      <path d="M9.598 1.591a.749.749 0 0 1 .785-.175 7.001 7.001 0 1 1-8.967 8.967.75.75 0 0 1 .961-.96 5.5 5.5 0 0 0 7.046-7.046.75.75 0 0 1 .175-.786Zm1.616 1.945a7 7 0 0 1-7.678 7.678 5.499 5.499 0 1 0 7.678-7.678Z" />
    </svg>
  );
}

export default function App() {
  const route = useRoute();
  const [lastQuery, setLastQuery] = useState(route.view === "search" ? route.q : "");
  const [input, setInput] = useState(lastQuery);
  const [apiDown, setApiDown] = useState(false);
  const [theme, toggleTheme] = useTheme();
  const searchScroll = useRef(0);
  const prevView = useRef(route.view);

  useEffect(() => {
    fetchHealth()
      .then(() => setApiDown(false))
      .catch(() => setApiDown(true));
  }, []);

  useEffect(() => {
    if (route.view === "search") {
      setLastQuery(route.q);
      setInput(route.q);
    }
  }, [route]);

  useLayoutEffect(() => {
    if (route.view === "search" && prevView.current === "paper") window.scrollTo(0, searchScroll.current);
    prevView.current = route.view;
  }, [route.view]);

  const openPaper = useCallback(
    (doc: string, anchor?: Anchor) => {
      if (route.view === "search") searchScroll.current = window.scrollY;
      window.location.hash = paperHash(doc, anchor);
    },
    [route.view],
  );

  const submit = (e: FormEvent) => {
    e.preventDefault();
    const q = input.trim();
    if (!q) return;
    const next = searchHash(q);
    if (window.location.hash === next) {
      // Re-run the same query (e.g. after the API came back up).
      setLastQuery("");
      requestAnimationFrame(() => setLastQuery(q));
    } else {
      window.location.hash = next;
    }
  };

  return (
    <OpenPaperContext.Provider value={openPaper}>
      <header className="topbar">
        <div className="topbar-side" aria-hidden="true" />
        <form className="search-form" onSubmit={submit} role="search">
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Search papers, e.g. bioelectric control of regeneration"
            maxLength={500}
            aria-label="Search the corpus"
          />
          <button type="submit" disabled={!input.trim()}>
            Search
          </button>
        </form>
        <div className="topbar-right">
          <button
            type="button"
            className="theme-btn"
            onClick={toggleTheme}
            aria-label={theme === "dark" ? "Switch to light mode" : "Switch to dark mode"}
            title={theme === "dark" ? "Switch to light mode" : "Switch to dark mode"}
          >
            {theme === "dark" ? <SunIcon /> : <MoonIcon />}
          </button>
        </div>
      </header>
      {apiDown && (
        <div className="banner">
          Can't reach the API at {API_BASE}. Start it with <code>npm run dev</code> in <code>services/api-mcp</code>, then search again.
        </div>
      )}
      <main className="page">
        <div hidden={route.view !== "search"}>
          <SearchView query={lastQuery} />
        </div>
        {route.view === "paper" && (
          <PaperView
            key={`${route.doc}:${route.anchor?.block ?? ""}:${route.anchor?.start ?? ""}`}
            doc={route.doc}
            anchor={route.anchor}
          />
        )}
      </main>
    </OpenPaperContext.Provider>
  );
}
