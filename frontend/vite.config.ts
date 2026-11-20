import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],

  server: {
    port: 5173,
    proxy: {
      // All requests starting with /api are forwarded to the FastAPI backend.
      // This avoids CORS during development — the browser only talks to
      // localhost:5173, and Vite forwards the request server-side.
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
        // Rewrite is not needed since /api is the same prefix FastAPI uses.
      },
    },
  },
})
