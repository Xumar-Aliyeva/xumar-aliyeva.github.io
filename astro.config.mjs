import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  // Planlanan domen hələ alınmayıb. Ona qədər ünvanı deploy.yml verir (SITE_URL)
  site: process.env.SITE_URL ?? 'https://xumaraliyeva.com',
  compressHTML: true,
  integrations: [sitemap()],
});
