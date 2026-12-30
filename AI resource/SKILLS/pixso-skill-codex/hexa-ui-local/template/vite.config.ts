import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import reviewComments from './review-plugin'

export default defineConfig({
  plugins: [react(), reviewComments()],
  // свой кэш у каждого сервера: параллельные серверы с общим кэшем ломают страницу (bug-catalog H15)
  cacheDir: process.env.VITE_CACHE_DIR || 'node_modules/.vite'
})
