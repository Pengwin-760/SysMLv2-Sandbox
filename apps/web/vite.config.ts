import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/files': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
      '/examples': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
      '/translate': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
      '/health': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
    },
  },
})
