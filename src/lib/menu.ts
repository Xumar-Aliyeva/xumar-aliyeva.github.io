/** Menyuda olduğun yeri göstərir: bölməyə (Work, About, Contact) basanda və ya oraya sürüşəndə xətt həmin linkə keçir.
    Eyni anda yalnız bir link fərqlənir. Səhifənin öz linkini (case study-də Work) Menu.astro yazır. */
export function followSections(nav: HTMLElement) {
  const links = [...nav.querySelectorAll<HTMLAnchorElement>('.link')];
  const pageLink = links.find((link) => 'active' in link.dataset);
  const linkTo = (id: string) => links.find((link) => link.hash === `#${id}`);
  let chosen: { link: HTMLAnchorElement; y: number } | null = null;
  let waiting = false;

  const passed = (id: string, line: number) => {
    const section = document.getElementById(id);
    return !!section && section.getBoundingClientRect().top < innerHeight * line;
  };
  function find() {
    // Basılan link səhifə yenidən sürüşənə qədər seçili qalır: qısa səhifədə sürüşməyə yer olmaya bilər
    if (chosen && Math.abs(scrollY - chosen.y) < 2) return chosen.link;
    chosen = null;
    const end = scrollY > 0 && scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
    if (scrollY > 0 && (end || passed('contact', 0.4))) return linkTo('contact');
    if (scrollY > 0 && passed('about', 0.4)) return linkTo('about');
    if (scrollY > 0 && passed('work', 0.4)) return linkTo('work');
    return pageLink;
  }
  function update() {
    waiting = false;
    if (!nav.isConnected) return;
    const active = find();
    for (const link of links) {
      link.toggleAttribute('data-active', link === active);
      if (link === pageLink) continue;
      if (link === active) link.setAttribute('aria-current', 'true');
      else link.removeAttribute('aria-current');
    }
  }
  const later = () => { if (!waiting) { waiting = true; requestAnimationFrame(update); } };
  const choose = (link?: HTMLAnchorElement) => {
    if (!link || !document.getElementById(link.hash.slice(1))) return;
    requestAnimationFrame(() => requestAnimationFrame(() => { chosen = { link, y: scrollY }; update(); }));
  };

  for (const link of links) if (link.hash) link.addEventListener('click', () => choose(link));
  addEventListener('scroll', later, { passive: true });
  addEventListener('resize', later);
  if (location.hash) choose(links.find((link) => link.hash === location.hash));
  update();
}
