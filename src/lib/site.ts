import { getEntry } from 'astro:content';

/** Saytın ümumi mətnləri: src/content/site.yaml */
export async function getSite() {
  const entry = await getEntry('site', 'site');
  if (!entry) throw new Error('src/content/site.yaml tapılmadı');
  return entry.data;
}
