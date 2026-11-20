/**
 * useBackendStatus hook
 *
 * Polls GET /api/v1/health on mount and at a configurable interval.
 * Returns the latest health data, loading state, and any error.
 *
 * Architecture note: polling lives in a hook rather than a global store so it
 * can be dropped into any component tree without providers. When we add a state
 * manager (Zustand / TanStack Query) in a later phase, this hook becomes a
 * thin adapter around it.
 */

import { useCallback, useEffect, useRef, useState } from 'react'
import { ApiError, fetchHealth } from '../api'
import type { HealthCheckResponse } from '../api'

export type BackendStatus = 'idle' | 'loading' | 'online' | 'offline'

export interface UseBackendStatusResult {
  status: BackendStatus
  data: HealthCheckResponse | null
  error: string | null
  /** Trigger an immediate re-check */
  refresh: () => void
}

const DEFAULT_INTERVAL_MS = 30_000

export function useBackendStatus(
  intervalMs = DEFAULT_INTERVAL_MS,
): UseBackendStatusResult {
  const [status, setStatus] = useState<BackendStatus>('idle')
  const [data, setData] = useState<HealthCheckResponse | null>(null)
  const [error, setError] = useState<string | null>(null)
  const timerRef = useRef<ReturnType<typeof setInterval> | null>(null)

  const check = useCallback(async () => {
    setStatus('loading')
    try {
      const result = await fetchHealth()
      setData(result)
      setError(null)
      setStatus('online')
    } catch (err) {
      setData(null)
      if (err instanceof ApiError) {
        setError(`Server error ${err.status}: ${err.statusText}`)
      } else if (err instanceof TypeError) {
        // Network failure (backend not running / proxy not reachable)
        setError('Cannot reach backend — is it running?')
      } else {
        setError('Unknown error')
      }
      setStatus('offline')
    }
  }, [])

  useEffect(() => {
    // Initial check on mount
    check()

    // Periodic polling
    timerRef.current = setInterval(check, intervalMs)

    return () => {
      if (timerRef.current !== null) clearInterval(timerRef.current)
    }
  }, [check, intervalMs])

  return { status, data, error, refresh: check }
}
