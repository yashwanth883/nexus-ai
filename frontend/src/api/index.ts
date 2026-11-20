/**
 * Public re-exports for the api module.
 * Consumers import from '@/api' rather than from individual files.
 */
export { apiFetch, ApiError } from './client'
export { fetchHealth } from './health'
export type { HealthCheckResponse } from './health'

