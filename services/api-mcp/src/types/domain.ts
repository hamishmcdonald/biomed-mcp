export type ManifestEntry = {
  id: string;
  content_type?: string;
  category?: string;
  year?: string;
  authors?: string;
  title?: string;
  doi?: string;
  site_url?: string;
  source_page?: string;
  status?: string;
  format?: string | null;
  local_path?: string | null;
  resolved_url?: string | null;
  notes?: string;
  citation_depth?: number;
  discovery_parent?: string | null;
  discovery_source?: string | null;
  access_state?: string | null;
};

export type ChunkRow = {
  chunk_id: string;
  paper_id: string;
  title: string;
  year: string;
  doi: string;
  source_format: string;
  source_path: string;
  section: string;
  chunk_index: number;
  text: string;
  cite_keys: string[];
  char_len: number;
  parent_section: string;
};

export type SearchResultRow = {
  chunkId: string;
  paperId: string;
  paperTitle: string;
  section: string;
  snippet: string;
  score: number;
  paperPath?: string;
  prefetch: {
    up: string[];
    down: string[];
    citations: CitationExpansion[];
  };
};

export type CitationExpansion = {
  key?: string;
  doi?: string;
  text?: string;
  inCorpus: boolean;
  paperId?: string;
  paperTitle?: string;
  bestLink?: string;
};
