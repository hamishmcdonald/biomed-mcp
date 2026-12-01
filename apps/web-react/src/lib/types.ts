export type DocMeta = {
  id: string;
  title: string;
  year: string;
  doi: string;
  authors: string;
  contentType: string;
  sourceFormat: string;
  quality: string;
  siteUrl: string;
  blockCount: number;
  firstBodyBlock: number;
};

export type Anchor = { doc: string; block: number; start: number; end: number };

export type WireCite = {
  id: string;
  label: string;
  key?: string;
  doi?: string;
  pmid?: string;
  refText?: string;
  inCorpus: boolean;
  target?: string;
  claim?: Anchor;
  claimScore?: number;
  link?: { url: string; kind: "doi" | "pubmed" | "scholar" | "site" };
};

export type BlockType = "p" | "h" | "list" | "table" | "pre";

export type WireBlock = {
  i: number;
  type: BlockType;
  level?: number;
  text: string;
  section: string;
  cites: WireCite[];
};

export type Payload = {
  docs: Record<string, DocMeta>;
  blocks: Record<string, WireBlock[]>;
};

export type SearchHit = { anchor: Anchor; section: string; score: number };

export type SearchResponse = { query: string; semantic: boolean; hits: SearchHit[]; payload: Payload };

export type BlockRange = { doc: string; from: number; to: number };
