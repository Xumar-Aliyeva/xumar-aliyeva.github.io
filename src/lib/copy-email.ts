/** Email linki: poçt proqramını açır və ünvanı kopyalayır. Kompüterdə poçt proqramı qurulmayıbsa, brauzer
    heç nə etmir, ona görə ziyarətçi ən azı ünvanın kopyalandığını görür. */
async function copy(text: string) {
  try { await navigator.clipboard.writeText(text); return true; } catch { /* icazə yoxdur, köhnə üsul */ }
  const field = document.createElement('textarea');
  field.value = text; field.style.cssText = 'position:fixed;opacity:0';
  const focused = document.activeElement as HTMLElement | null;
  document.body.append(field); field.select();
  const done = document.execCommand('copy');
  field.remove(); focused?.focus({ preventScroll: true });
  return done;
}

export function copyEmailOnClick(contact: HTMLElement) {
  const link = contact.querySelector<HTMLAnchorElement>('a[href^="mailto:"]');
  const status = contact.querySelector<HTMLElement>('[role="status"]');
  const message = link?.querySelector<HTMLElement>('.copied')?.textContent ?? '';
  let timer = 0;
  link?.addEventListener('click', async () => {
    if (!(await copy(link.href.replace(/^mailto:/, '').split('?')[0]))) return;
    link.dataset.copied = '';
    if (status) status.textContent = message;
    clearTimeout(timer);
    timer = window.setTimeout(() => { delete link.dataset.copied; if (status) status.textContent = ''; }, 4000);
  });
}
