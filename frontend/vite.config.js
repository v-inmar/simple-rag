import { defineConfig } from 'vite';
import { svelte } from '@sveltejs/vite-plugin-svelte';

export default defineConfig({
  plugins: [svelte()],
  preview: {
    cors: false,
    proxy: {
      '/api/': {
        target: 'http://app:8000',
        changeOrigin: false,
      },
    },
  },
});
