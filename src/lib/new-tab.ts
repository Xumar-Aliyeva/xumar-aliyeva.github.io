/** Başqa sayta gedən link yeni vərəqdə açılır ki, portfolio açıq qalsın. Email və saytın öz linkləri dəyişmir. */
export const isExternal = (url: string) => /^https?:/.test(url);
export const newTab = (url: string) => isExternal(url) ? { target: '_blank', rel: 'noopener' } : {};
