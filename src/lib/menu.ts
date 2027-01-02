/** Menyuda olduğun yeri göstərir: bölməyə (Work, About, Contact) basanda və ya oraya sürüşəndə xətt həmin linkə keçir.
    Eyni anda yalnız bir link fərqlənir və aria-current yalnız ondadır. Heç bir bölmə seçilməyəndə səhifənin öz linki
    cari sayılır: ana səhifədə ad, case study-də Work. Onu Menu.astro yazır. */
export function followSections(nav: HTMLElement) {
  const links = [...nav.querySelectorAll<HTMLAnchorElement>('.link')];
  const pageLink = links.find((link) => 'active' in link.dataset);
  const all = [...nav.querySelectorAll('a')];
  const home = all.find((link) => link.hasAttribute('aria-current'));
  const homeValue = home?.getAttribute('aria-current') ?? 'true';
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
    for (const link of links) link.toggleAttribute('data-active', link === active);
    const current = active ?? home;
    for (const link of all) {
      if (link === current) link.setAttribute('aria-current', link === home ? homeValue : 'true');
      else link.removeAttribute('aria-current');
    }
  }
  const later = () => { if (!waiting) { waiting = true; requestAnimationFrame(update); } };
  const choose = (link?: HTMLAnchorElement) => {
    if (!link || !document.getElementById(link.hash.slice(1))) return;
    requestAnimationFrame(() => requestAnimationFrame(() => { chosen = { link, y: scrollY }; update(); }));
  };

  for (const link of links) {
    if (!link.hash) continue;
    // ?utm_campaign=cv ilə açılan səhifədə «/#work» səhifəni yenidən yükləyirdi: parametr linkdə də qalmalıdır
    if (link.pathname === location.pathname && document.getElementById(link.hash.slice(1))) link.search = location.search;
    link.addEventListener('click', () => choose(link));
  }
  addEventListener('scroll', later, { passive: true });
  addEventListener('resize', later);
  if (location.hash) choose(links.find((link) => link.hash === location.hash));
  update();
}
