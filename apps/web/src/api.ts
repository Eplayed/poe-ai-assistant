const API_BASE = import.meta.env.VITE_API_BASE ?? 'http://127.0.0.1:8000'

export async function fetchJson<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`)
  if (!response.ok) {
    throw new Error(`Request failed: ${response.status}`)
  }
  return response.json() as Promise<T>
}

export function getSummary() {
  return fetchJson<ReleaseSummary>('/api/v1/data/summary')
}

export function searchSkills(query: string) {
  return fetchJson<SearchResult>(`/api/v1/data/skills/search?q=${encodeURIComponent(query)}`)
}

export function searchEquipment(query: string) {
  return fetchJson<SearchResult>(`/api/v1/data/equipment/search?q=${encodeURIComponent(query)}`)
}

export interface ReleaseSummary {
  releaseDir: string
  ladder: {
    updatedAt?: string
    totalPlayers?: number
    sampledPlayers?: number
    classCount: number
    topSkillCount: number
    topEquipmentCount: number
  }
  buildIndex: {
    updatedAt?: string
    totalPlayers?: number
    skillCount: number
    equipmentCount: number
  }
  economy: {
    updatedAt?: string
    league?: string
    itemCount?: number
    selectedItemCount?: number
    coreRates: Record<string, number>
  }
  cnMarket: {
    updatedAt?: string
    source?: string
    itemCount: number
  }
}

export interface SearchResult {
  query: string
  items: Array<{
    id: string
    name: string
    originalName?: string
    count?: number
    percent?: number
    detailPath?: string
    source: string
    classes?: Array<{ name: string; displayName?: string; count: number }>
  }>
}
