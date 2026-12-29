import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    // 解答データは app の外（../json）に置いているので、読み込みを許可する
    fs: { allow: ['..'] },
  },
})
