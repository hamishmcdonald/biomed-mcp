import type { BlockRange, Payload, SearchResponse } from "./types";

export const API_BASE = (import.meta.env.VITE_API_BASE as string | undefined) || "http://localhost:8787";

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  let res: Response;
  try {
    res = await fetch(`${API_BASE}${path}`, init);
  } catch (err) {
    if (err instanceof DOMException && err.name === "AbortError") throw err;
    throw new Error(`Can't reach the API at ${API_BASE}. Is services/api-mcp running?`);
  }
  if (!res.ok) {
    let msg = `Request failed (${res.status})`;
    try {
      const body = await res.json();
      if (typeof body?.error === "string") msg = body.error;
    } catch {
      // non-JSON error body
    }
    throw new Error(msg);
  }
  return res.json() as Promise<T>;
}

export function searchCorpus(q: string, signal?: AbortSignal, limit = 20): Promise<SearchResponse> {
  const params = new URLSearchParams({ q, limit: String(limit) });
  return request<SearchResponse>(`/api/search?${params}`, { signal });
}

export function fetchDoc(id: string): Promise<{ payload: Payload }> {
  return request(`/api/doc/${encodeURIComponent(id)}`);
}

export function fetchWindows(ranges: BlockRange[], claims = true, claimRadius = 1): Promise<{ payload: Payload }> {
  return request(`/api/windows`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ ranges, claims, claimRadius }),
  });
}

export function fetchHealth(): Promise<{ ok: boolean; docs: number; units: number; semantic: boolean }> {
  return request(`/api/health`);
}
