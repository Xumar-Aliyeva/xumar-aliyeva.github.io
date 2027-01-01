/** Səhifə sürüşəndə səmadakı düymələr sabit menyunun altına düşür və yarısı görünürdü.
    Menyuya çatan düymə görünməz olur, aralananda qayıdır. Klaviatura ilə seçilən düymə gizlənmir (Sky.astro). */
const GAP = 8;

export function hideUnderMenu(controls: HTMLElement[]) {
  const menu = document.querySelector<HTMLElement>('.menu .bar');
  if (!menu || !controls.length) return;
  let waiting = false;
  const update = () => {
    waiting = false;
    const bar = menu.getBoundingClientRect();
    for (const control of controls) {
      const box = control.getBoundingClientRect();
      const meets = box.width > 0 && box.bottom > 0 && box.top < bar.bottom + GAP && box.left < bar.right && box.right > bar.left;
      control.toggleAttribute('data-under-menu', meets);
    }
  };
  const later = () => { if (!waiting) { waiting = true; requestAnimationFrame(update); } };
  addEventListener('scroll', later, { passive: true });
  addEventListener('resize', later);
  update();
}
