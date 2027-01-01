import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  // Saytın açıq ünvanı. Öz domeni qoşulanda yalnız bu sətir dəyişir
  site: 'https://xumar-aliyeva.github.io',
  compressHTML: true,
  integrations: [sitemap()],
});
