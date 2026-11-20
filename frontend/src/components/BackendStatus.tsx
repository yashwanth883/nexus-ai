/**
 * BackendStatus component
 *
 * Displays a small status banner driven by the useBackendStatus hook.
 * Shows:
 *   • A pulsing indicator dot (green = online, red = offline, grey = loading)
 *   • App name and version from the health response
 *   • A refresh button for manual re-check
 *
 * Intentionally self-contained with inline styles so it can be dropped
 * anywhere without CSS class collisions.
 */

import { useBackendStatus } from '../hooks/useBackendStatus'
import type { BackendStatus } from '../hooks/useBackendStatus'

const DOT_COLORS: Record<BackendStatus, string> = {
  idle: '#9ca3af',
  loading: '#9ca3af',
  online: '#22c55e',
  offline: '#ef4444',
}

const LABEL_COLORS: Record<BackendStatus, string> = {
  idle: 'var(--text)',
  loading: 'var(--text)',
  online: '#16a34a',
  offline: '#dc2626',
}

const STATUS_LABEL: Record<BackendStatus, string> = {
  idle: 'Initialising…',
  loading: 'Checking…',
  online: 'Online',
  offline: 'Offline',
}

export function BackendStatus() {
  const { status, data, error, refresh } = useBackendStatus(30_000)

  const dotColor = DOT_COLORS[status]
  const labelColor = LABEL_COLORS[status]
  const isLoading = status === 'loading' || status === 'idle'

  return (
    <div
      style={{
        display: 'inline-flex',
        alignItems: 'center',
        gap: '10px',
        padding: '8px 16px',
        borderRadius: '8px',
        border: '1px solid var(--border)',
        background: 'var(--code-bg)',
        fontSize: '13px',
        fontFamily: 'var(--mono)',
        color: 'var(--text)',
        userSelect: 'none',
      }}
      role="status"
      aria-label={`Backend ${STATUS_LABEL[status]}`}
      aria-live="polite"
    >
      {/* Status dot */}
      <span
        style={{
          width: '8px',
          height: '8px',
          borderRadius: '50%',
          backgroundColor: dotColor,
          flexShrink: 0,
          boxShadow: status === 'online' ? `0 0 0 3px rgba(34,197,94,0.2)` : undefined,
          transition: 'background-color 0.4s',
        }}
        aria-hidden="true"
      />

      {/* Label */}
      <span style={{ color: labelColor, fontWeight: 600, minWidth: '56px' }}>
        {STATUS_LABEL[status]}
      </span>

      {/* Detail */}
      {status === 'online' && data && (
        <span style={{ opacity: 0.7 }}>
          {data.app_name} v{data.version} · {data.environment}
        </span>
      )}
      {status === 'offline' && error && (
        <span style={{ opacity: 0.7, color: '#ef4444' }}>{error}</span>
      )}
      {isLoading && <span style={{ opacity: 0.5 }}>Backend API</span>}

      {/* Refresh button */}
      <button
        type="button"
        onClick={refresh}
        disabled={isLoading}
        aria-label="Refresh backend status"
        style={{
          marginLeft: '4px',
          background: 'none',
          border: 'none',
          cursor: isLoading ? 'not-allowed' : 'pointer',
          color: 'var(--accent)',
          fontSize: '12px',
          padding: '0 2px',
          opacity: isLoading ? 0.4 : 1,
          transition: 'opacity 0.2s',
        }}
      >
        ↻
      </button>
    </div>
  )
}

