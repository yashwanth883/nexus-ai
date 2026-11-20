/**
 * Base API client for Nexus AI backend.
 *
 * Uses the Vite proxy (/api → http://127.0.0.1:8000) in development so no
 * hardcoded backend URL is needed in the browser bundle. In production the
 * same prefix is served by the reverse proxy / CDN in front of the backend.
 *
 * VITE_API_BASE_URL can override the base in exceptional cases (e.g. staging).
 */

const API_BASE_URL: string =
  import.meta.env.VITE_API_BASE_URL?.replace(/\/$/, '') ?? ''

/**
 * Generic fetch wrapper that:
 * - Prepends the base URL
 * - Sets JSON content-type headers
 * - Throws a typed ApiError on non-2xx responses
 */
export class ApiError extends Error {
  public readonly status: number
  public readonly statusText: string

  constructor(status: number, statusText: string, message?: string) {
    super(message ?? `HTTP ${status}: ${statusText}`)
    this.name = 'ApiError'
    this.status = status
    this.statusText = statusText
  }
}

export async function apiFetch<T>(
  path: string,
  init?: RequestInit,
): Promise<T> {
  const url = `${API_BASE_URL}${path}`

  const response = await fetch(url, {
    headers: {
      'Content-Type': 'application/json',
      Accept: 'application/json',
      ...(init?.headers ?? {}),
    },
    ...init,
  })

  if (!response.ok) {
    throw new ApiError(response.status, response.statusText)
  }

  return response.json() as Promise<T>
}
