
import { apiFetch } from './client'

export interface ChatRequest {
  message: string
}

export interface ChatResponse {
  response: string
  model: string
}

export async function sendChatMessage(
  message: string,
): Promise<ChatResponse> {
  return apiFetch<ChatResponse>('/api/v1/chat', {
    method: 'POST',
    body: JSON.stringify({ message } satisfies ChatRequest),
  })
}
