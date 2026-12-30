// Сборка прототипа одним HTML-файлом: открывается двойным щелчком, без сервера и интернета.
// Запуск: npx vite build --config vite.single.config.ts && python3 -I scripts/inline_single.py
import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  base: './',
  build: {
    outDir: 'dist-single',
    // Шрифты, картинки и иконки — внутрь CSS/JS (data:), чтобы файл был самодостаточным
    assetsInlineLimit: 100_000_000,
    cssCodeSplit: false,
    rollupOptions: { output: { inlineDynamicImports: true } }
  }
})
