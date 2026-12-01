import { createContext, useContext } from "react";
import type { Anchor } from "../lib/types";

export type OpenPaper = (doc: string, anchor?: Anchor) => void;

export const OpenPaperContext = createContext<OpenPaper>(() => {});

export function useOpenPaper(): OpenPaper {
  return useContext(OpenPaperContext);
}

/** Maximum nesting of citation → claim → citation panels before we ask the user to open the paper. */
export const MAX_CITE_DEPTH = 8;
