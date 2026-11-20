/**
 * Health check API — mirrors backend HealthCheckResponse schema.
 *
 * This is the single source of truth for the shape of data returned by
 * GET /api/v1/health. If the backend schema changes, update this type.
 */

import { apiFetch } from './client'

/** Mirrors backend `app/schemas/health.py → HealthCheckResponse` */
export interface HealthCheckResponse {
  status: string
  app_name: string
  environment: string
  version: string
}

/**
 * Fetches the versioned health endpoint.
 * Throws ApiError on non-2xx responses.
 */
export async function fetchHealth(): Promise<HealthCheckResponse> {
  return apiFetch<HealthCheckResponse>('/api/v1/health')
}

