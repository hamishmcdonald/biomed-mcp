import { useEffect, useState } from "react";
import type { Anchor } from "./types";

export type Route =
  | { view: "search"; q: string }
  | { view: "paper"; doc: string; anchor?: Anchor };

export function parseHash(hash: string): Route {
  const h = hash.replace(/^#/, "");
  const [path, query = ""] = h.split("?");
  const params = new URLSearchParams(query);
  const m = /^\/paper\/(.+)$/.exec(path);
  if (m) {
    const doc = decodeURIComponent(m[1]);
    const b = params.get("b");
    const s = params.get("s");
    const e = params.get("e");
    const anchor =
      b !== null && s !== null && e !== null ? { doc, block: Number(b), start: Number(s), end: Number(e) } : undefined;
    return { view: "paper", doc, anchor: anchor && [anchor.block, anchor.start, anchor.end].every(Number.isFinite) ? anchor : undefined };
  }
  return { view: "search", q: params.get("q") || "" };
}

export function searchHash(q: string): string {
  return q ? `#/?q=${encodeURIComponent(q)}` : "#/";
}

export function paperHash(doc: string, anchor?: Anchor): string {
  const base = `#/paper/${encodeURIComponent(doc)}`;
  return anchor ? `${base}?b=${anchor.block}&s=${anchor.start}&e=${anchor.end}` : base;
}

export function useRoute(): Route {
  const [route, setRoute] = useState(() => parseHash(window.location.hash));
  useEffect(() => {
    const on = () => setRoute(parseHash(window.location.hash));
    window.addEventListener("hashchange", on);
    return () => window.removeEventListener("hashchange", on);
  }, []);
  return route;
}
