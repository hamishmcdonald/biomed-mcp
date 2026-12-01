import react from '@vitejs/plugin-react'
import os from 'node:os'
import path from 'node:path'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  // OneDrive locks node_modules/.vite while syncing, which breaks dependency re-optimisation.
  cacheDir: path.join(os.tmpdir(), 'vite-cache', 'biomed-web-react'),
})
