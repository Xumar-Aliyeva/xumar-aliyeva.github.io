import type { ImageMetadata } from 'astro';

const files = import.meta.glob<{ default: ImageMetadata }>('/src/assets/images/**/*.{webp,png,jpg}', { eager: true });

/** Məzmun faylındakı yolu (images/…) real şəkil faylına bağlayır. */
export function getImageFile(src: string): ImageMetadata {
  const file = files[`/src/assets/${src}`];
  if (!file) throw new Error(`Şəkil tapılmadı: src/assets/${src}`);
  return file.default;
}
