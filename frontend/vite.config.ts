import vue from '@vitejs/plugin-vue'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  server: {
    proxy: {
      "/api": {
        target: "http://127.0.0.1:8765",
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ""),
      },
      "/api/health": {
        target: "http://127.0.0.1:8765/api/health",
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api\/health/, ""),
      },
      "/api/catalog": {
        target: "http://127.0.0.1:8765/api/catalog",
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api\/catalog/, ""),
      }
    },
  },
  plugins: [vue()],
})
