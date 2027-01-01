/** Say hello-nun dənizi. Siçan linkdə olanda dalğalanır. Qalan hallarda 5 saniyədən qısa müddət dalğalanıb
    yavaşca dayanır (A-08): klaviatura linkə gələndə, telefonda bölmə görünəndə və linkə basanda. */
import { mountSea } from './sea';

const SECONDS = 4.5;

export function mountContactSea(contact: HTMLElement) {
  const top = contact.querySelector<HTMLElement>('.top');
  const sea = top && mountSea(top);
  if (!sea) return;
  const touch = matchMedia('(hover: none), (pointer: coarse)').matches;
  for (const link of contact.querySelectorAll('a')) {
    link.addEventListener('pointerenter', (event) => { if (event.pointerType === 'mouse') sea.move(true); });
    link.addEventListener('pointerleave', (event) => { if (event.pointerType === 'mouse') sea.move(false); });
    // click: barmaqla sürüşdürmək sayılmır, yoxsa dəniz hər dəfə yenidən başlayır və dayanmır
    if (touch) link.addEventListener('click', () => sea.move(true, SECONDS));
    else link.addEventListener('focus', () => { if (link.matches(':focus-visible')) sea.move(true, SECONDS); });
  }
  if (!touch) return;
  // Bölmə görünəndə bir dəfə. Yenidən yalnız bölmə ekrandan tam çıxıb qayıdanda
  let shown = false;
  new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) shown = false;
    else if (!shown && entry.intersectionRatio >= 0.6) { shown = true; sea.move(true, SECONDS); }
  }, { threshold: [0, 0.6] }).observe(top);
}
