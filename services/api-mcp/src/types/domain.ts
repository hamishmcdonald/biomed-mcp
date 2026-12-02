/** On-disk shapes written by build_search_index.py */
export type IndexCite = {
  key?: string;
  doi?: string;
  pmid?: string;
  label?: string;
  text?: string;
  /** in-corpus doc id when the DOI resolves to a paper we hold */
  target?: string;
  /** unit id of the best-matching passage in `target` (the cited claim) */
  claim?: number;
  score?: number;
};

export type BlockType = "p" | "h" | "list" | "table" | "pre";

export type IndexBlock = {
  type: BlockType;
  level?: number;
  /** display text; cites appear as \uE000{n}\uE001 markers indexing `cites` */
  text: string;
  section: string;
  cites: IndexCite[];
};

/** Website access-control hint derived from OA licence metadata. */
export type Redistribution = "public_ok" | "oa_nc" | "private_only" | "unknown";

export type IndexDoc = {
  id: string;
  title: string;
  year: string;
  doi: string;
  authors: string;
  content_type: string;
  source_format: string;
  quality: string;
  site_url: string;
  /** Short licence id (e.g. cc-by-4.0); empty when unknown */
  license?: string;
  license_url?: string;
  /** unpaywall | openalex | crossref | europepmc | none */
  license_source?: string;
  /** Gate full-text exposure: public_ok | oa_nc | private_only | unknown */
  redistribution?: Redistribution;
  /** Unpaywall/OpenAlex OA status when known */
  oa_status?: string;
  blocks: IndexBlock[];
};

export type IndexUnit = { id: number; doc: string; block: number; start: number; end: number };

/** Wire shapes shared by REST and MCP */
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
  license?: string;
  licenseUrl?: string;
  licenseSource?: string;
  redistribution?: Redistribution;
  oaStatus?: string;
  blockCount: number;
  /** first non-heading block, used when a cited paper has no matching passage */
  firstBodyBlock: number;
};

export type Anchor = { doc: string; block: number; start: number; end: number };

export type LinkKind = "doi" | "pubmed" | "scholar" | "site";

export type WireCite = {
  /** `${doc}#${block}.${index}` */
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
  link?: { url: string; kind: LinkKind };
};

export type WireBlock = {
  i: number;
  type: BlockType;
  level?: number;
  text: string;
  section: string;
  cites: WireCite[];
};

/** Greedy bundle: everything the client may need for the next few interactions. */
export type Payload = {
  docs: Record<string, DocMeta>;
  blocks: Record<string, WireBlock[]>;
};

export type SearchHit = {
  anchor: Anchor;
  section: string;
  score: number;
};

export type BlockRange = { doc: string; from: number; to: number };
