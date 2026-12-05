import tailwindcss from '@tailwindcss/vite'
import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// Painel local lendo a API da VM (uso: launch "painel-vm", modo "vm", com
// VITE_API_URL=http://localhost:5180/vm em .env.vm.local). A API so libera o
// CORS para a origem da Vercel; aqui o Vite repassa /vm para a VM e o
// navegador ve tudo na mesma origem.
export default defineConfig({
  root: __dirname,
  plugins: [react(), tailwindcss()],
  server: {
    proxy: {
      '/vm': {
        target: 'https://tcc-iluminacao-publica.duckdns.org',
        changeOrigin: true,
        rewrite: (p) => p.replace(/^\/vm/, ''),
      },
    },
  },
})
