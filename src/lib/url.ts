/** Daxili ünvana saytın alt-qovluğunu (base) əlavə edir. Lövbər (#…) olduğu kimi qalır. */
export function sitePath(path = ''): string {
  if (path.startsWith('#')) return path;
  const base = import.meta.env.BASE_URL.replace(/\/+$/, '');
  return `${base}/${path.replace(/^\/+/, '')}`;
}
