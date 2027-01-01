#!/usr/bin/env python3
"""Yığılmış Astro saytını Chromium-da, mənbə kodunu isə mətn kimi yoxlayır. Heç bir faylı dəyişmir.

İstifadə: npm run build, sonra
python3 check_site.py LAYİHƏ_QOVLUĞU [--strict] [--shots QOVLUQ] [--widths 320,360,768,1024,1440] [--target 48]
Çıxış kodu: 0 = FAIL yoxdur, 1 = FAIL var, 2 = yoxlama işləmədi və ya (--strict ilə) natamam qaldı.
--strict: axe-core yoxdursa və ya build köhnədirsə, nəticə uğurlu sayılmır. Yayımdan əvvəl və CI-da işlət.
Temalı saytda ölçü, 200% mətn, fokus və hərəkət yoxlamaları gündüz və gecə ayrıca aparılır.
Kontrast və digər avtomatik accessibility qaydaları axe-core ilə yoxlanılır (layihədə: npm i -DE axe-core).
Scenario-ları, dizayna uyğunluğu, ekran oxuyucunu və real cihazı YOXLAMIR.
"""
import argparse
import contextlib
import functools
import http.server
import json
import re
import sys
import threading
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

WIDTHS = (320, 360, 768, 1024, 1440)
PHONE = 360  # px, klaviatura, axe və 200% mətn bu endə yoxlanılır
LOOP_LIMIT_MS = 5200  # WCAG 2.2.2: 5 saniyədən uzun hərəkətə pauza lazımdır
MIN_TARGET = 48  # px, --target ilə dəyişir
CLS_GOOD = 0.1
PAGE_WEIGHT_MB = 2  # ilk açılışda yüklənən həcm, bizim hədd (standart deyil)
AXE_TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa"]

ANIMATION_LIBS = {"animejs", "gsap", "motion", "framer-motion", "lottie-web", "aos", "@motionone/dom"}
# (şablon, fayl növləri, səviyyə, izah)
SOURCE_RULES = [
    (r"\btransition\s*:\s*all\b", {".css", ".astro"}, "WARN", "transition: all, property-ləri say"),
    (r"(?<![&\w-])#(?:[0-9a-fA-F]{3,4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})\b(?=\s*[;,)\s])", {".css"}, "WARN", "tokens.css-dən kənarda HEX rəng"),
    (r"(?:color|background|fill|stroke|border)[\w-]*\s*[:=]\s*[\"']?#[0-9a-fA-F]{3,8}\b", {".astro", ".mdx"}, "WARN", "komponentdə HEX rəng, token istifadə et"),
    (r"\bconsole\.log\(", {".astro", ".ts", ".js", ".mjs"}, "WARN", "console.log qalıb"),
    (r"\bset:html\b", {".astro", ".mdx"}, "WARN", "set:html: məzmun etibarlıdırmı?"),
    (r"<ClientRouter\b", {".astro"}, "WARN", "ClientRouter: layihə qərarında varmı? Tema və script-ləri poza bilər"),
    (r"\bclient:(?:load|idle|visible|only|media)\b", {".astro", ".mdx"}, "WARN", "client:* direktivi: layihə qərarında UI framework varmı?"),
]

PAGE_JS = """(MIN) => {
  const name = (e) => e.tagName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.classList[0] ? '.' + e.classList[0] : '');
  const out = [];
  const add = (level, text) => out.push([level, text]);
  const h1 = document.querySelectorAll('h1').length;
  if (h1 !== 1) add('WARN', `h1 sayı ${h1}, 1 olmalıdır`);
  if (!document.documentElement.lang) add('FAIL', 'html lang yoxdur');
  if (!document.title.trim()) add('FAIL', 'title yoxdur');
  if (!document.querySelector('meta[name=viewport]')) add('FAIL', 'meta viewport yoxdur');
  if (!document.querySelector('meta[name=description]')) add('WARN', 'meta description yoxdur');
  if (!document.querySelector('main')) add('WARN', 'main elementi yoxdur');
  for (const i of document.images) {
    if (!i.hasAttribute('alt')) add('FAIL', `alt yoxdur: ${i.getAttribute('src')}`);
    if (!i.hasAttribute('width') || !i.hasAttribute('height')) add('WARN', `width/height yoxdur: ${i.getAttribute('src')}`);
  }
  for (const e of document.querySelectorAll('a[href],button')) {
    const label = e.getAttribute('aria-label') || e.getAttribute('aria-labelledby') || e.title || e.textContent.trim() ||
      [...e.querySelectorAll('img')].map((i) => i.alt).join('') || e.querySelector('svg title')?.textContent;
    if (!label) add('FAIL', `adı olmayan link/düymə: ${name(e)}`);
  }
  for (const e of document.querySelectorAll('div[onclick],span[onclick]')) add('FAIL', `kliklənən ${name(e)}: button və ya a olmalıdır`);
  for (const e of document.querySelectorAll('a[href],button,label:has(input)')) {
    if (e.closest('p,figcaption,[aria-hidden=true]') || !e.getClientRects().length) continue;
    const r = e.getBoundingClientRect();
    const after = getComputedStyle(e, '::after');
    if (after.position === 'absolute' && after.content !== 'none') continue; // bütün kart kliklənir
    if (r.width > 1 && (r.height < MIN || r.width < MIN)) add('WARN', `toxunma sahəsi ${Math.round(r.width)}×${Math.round(r.height)} px (hədəf ${MIN}): ${e.textContent.trim().slice(0, 30)}`);
  }
  if (!document.querySelector('link[rel=canonical]')) add('WARN', 'canonical yoxdur');
  if (!document.querySelector('meta[property="og:image"]')) add('WARN', 'og:image yoxdur');
  if (!document.querySelector('link[rel~=icon]')) add('WARN', 'favicon linki yoxdur');
  if (!document.querySelector('body a[href]')?.getAttribute('href').startsWith('#')) add('WARN', 'ilk link məzmuna keçid deyil (skip link)');
  const ids = [...document.querySelectorAll('[id]')].map((e) => e.id);
  for (const id of new Set(ids.filter((x, i) => ids.indexOf(x) !== i))) add('FAIL', `təkrar id: ${id}`);
  for (const a of document.querySelectorAll('a[href^="#"]')) {
    const id = decodeURIComponent(a.getAttribute('href').slice(1));
    if (id && id !== 'top' && !document.getElementById(id)) add('FAIL', `#${id} ünvanı səhifədə yoxdur`);
  }
  return out;
}"""

# opacity və visibility ilə gizli qalan mətn. hidden / display:none / aria-hidden qəsdən gizlidir.
HIDDEN_JS = """() => {
  const found = [], faded = [];
  const root = document.querySelector('main') || document.body;
  for (const e of root.querySelectorAll('h1,h2,h3,h4,p,li,a,button,img')) {
    if (e.closest('[aria-hidden=true],[hidden],dialog,template') || !e.getClientRects().length) continue;
    let opacity = 1;
    for (let n = e; n; n = n.parentElement) opacity *= parseFloat(getComputedStyle(n).opacity);
    const label = e.tagName.toLowerCase() + ': ' + (e.textContent.trim().slice(0, 40) || e.getAttribute('src') || '');
    if (opacity < 0.05 || getComputedStyle(e).visibility === 'hidden') found.push(label);
    else if (opacity < 0.95) faded.push(label);
  }
  return {found, faded};
}"""

# Görünən məzmun: JS-li və JS-siz səhifəni müqayisə etmək üçün. button və [data-js-only] sayılmır.
CONTENT_JS = """() => [...(document.querySelector('main') || document.body).querySelectorAll('h1,h2,h3,h4,p,li,a[href],img')]
  .filter((e) => !e.closest('[aria-hidden=true],[data-js-only],dialog') && e.getClientRects().length)
  .map((e) => e.tagName.toLowerCase() + ': ' + (e.textContent.trim().replace(/\\s+/g, ' ').slice(0, 40) || e.getAttribute('alt') || e.getAttribute('src') || ''))"""

# Kəsilən və bir-birinin üstünə düşən mətn. 100% və 200% nəticəsi müqayisə olunur.
TEXT_JS = """() => {
  const found = [], groups = new Map();
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (walker.nextNode()) {
    const text = walker.currentNode.textContent.trim(), parent = walker.currentNode.parentElement;
    if (!text || parent.closest('script,style,noscript,[aria-hidden=true]')) continue;
    const range = document.createRange();
    range.selectNodeContents(walker.currentNode);
    const rects = [...range.getClientRects()].filter((r) => r.width > 1 && r.height > 1);
    if (!rects.length) continue;
    let hidden = false, cut = false;
    for (let n = parent; n && n !== document.documentElement; n = n.parentElement) {
      const s = getComputedStyle(n), box = n.getBoundingClientRect();
      if (s.visibility === 'hidden' || s.opacity === '0' || (s.position === 'absolute' && ((box.width <= 8 && box.height <= 8) || /inset\\((50|100)%/.test(s.clipPath)))) { hidden = true; break; }
      const x = /hidden|clip/.test(s.overflowX), y = /hidden|clip/.test(s.overflowY);
      if (n !== document.body && rects.some((r) => (y && (r.bottom > box.bottom + 4 || r.top < box.top - 4)) || (x && (r.right > box.right + 4 || r.left < box.left - 4)))) cut = true;
      if (s.position === 'fixed') break;
    }
    if (hidden) continue;
    if (cut) found.push('mətn kəsilir: ' + text.slice(0, 40));
    const block = parent.closest('h1,h2,h3,h4,h5,h6,p,li,button,a,label,figcaption,dt,dd,td,th') || parent;
    if (!groups.has(block)) groups.set(block, []);
    groups.get(block).push(...rects);
  }
  const list = [...groups].slice(0, 300);
  list.forEach(([a, first], i) => list.slice(i + 1).forEach(([b, second]) => {
    if (a.contains(b) || b.contains(a)) return;
    if (first.some((p) => second.some((q) => Math.min(p.right, q.right) - Math.max(p.left, q.left) > 4 && Math.min(p.bottom, q.bottom) - Math.max(p.top, q.top) > Math.min(p.height, q.height) * 0.4)))
      found.push('mətnlər üst-üstə düşür: ' + a.textContent.trim().slice(0, 25) + ' / ' + b.textContent.trim().slice(0, 25));
  }));
  return found;
}"""

SNAP_JS = """() => [...document.body.querySelectorAll('*')].map((e) => {
  const r = e.getBoundingClientRect(), s = getComputedStyle(e);
  return [r.x, r.y, r.width, r.height].map((v) => v.toFixed(1)).join() + s.opacity + s.transform + s.strokeDashoffset + (e.getAttribute('d') || '');
})"""


AXE_JS = """async (tags) => (await axe.run(document, {runOnly: tags, resultTypes: ['violations', 'incomplete']}))"""

# Tab ilə gəzəndə: fokuslanan element görünürmü, üstü örtülüdürmü, fokus işarəsi varmı.
FOCUS_JS = """() => {
  let e = document.activeElement;
  if (!e || e === document.body) return null;
  const input = e;
  if (e.matches('input') && e.getBoundingClientRect().width <= 1) e = e.closest('label') || e;
  const r = e.getBoundingClientRect(), s = getComputedStyle(e);
  const text = (e.getAttribute('aria-label') || e.textContent.trim() || e.tagName).slice(0, 40);
  const inside = r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth && r.width > 1;
  const points = [[.5, .5], [.1, .5], [.9, .5], [.5, .15], [.5, .85]].map(([x, y]) => document.elementFromPoint(r.left + r.width * x, r.top + r.height * y));
  const covered = inside && points.every((t) => t && t !== e && !e.contains(t) && !t.contains(e));
  const marked = [s, getComputedStyle(e, '::after'), getComputedStyle(e, '::before')].some((x) => (x.outlineStyle !== 'none' && parseFloat(x.outlineWidth) > 0) || x.boxShadow !== 'none');
  if (!window.__seen) window.__seen = new Set();
  const again = window.__seen.has(input);
  window.__seen.add(input);
  return {text, inside, covered, marked, again};
}"""

# Tema açarını basır: input[name=theme] və ya [data-theme-toggle]. Açar tapılmasa, false.
SWITCH_JS = """() => {
  const now = document.documentElement.dataset.theme;
  const e = [...document.querySelectorAll('input[name="theme"]')].find((i) => i.value !== now) || document.querySelector('[data-theme-toggle]');
  if (e) e.click();
  return !!e;
}"""

# Barmaqla toxunmaq üçün görünən hədəf: açar düymədir və ya radio-nun label-idir.
TAP_JS = """() => {
  const now = document.documentElement.dataset.theme;
  const input = [...document.querySelectorAll('input[name="theme"]')].find((i) => i.value !== now);
  const e = (input && (input.closest('label') || input)) || document.querySelector('button[data-theme-toggle]');
  if (e) e.setAttribute('data-check-tap', '');
  return !!e;
}"""

OVERFLOW_JS = "() => document.documentElement.scrollWidth - document.documentElement.clientWidth"


class Quiet(http.server.SimpleHTTPRequestHandler):
    """dist/-i hosting kimi verir: sayt alt-qovluqdadırsa, prefiksdən kənar ünvan 404 olur."""

    def __init__(self, *args, prefix="", **kwargs):
        self.prefix = prefix
        super().__init__(*args, **kwargs)

    def translate_path(self, path):
        if self.prefix:
            if not (path + "/").startswith(self.prefix + "/"):
                return str(Path(self.directory) / "__yoxdur__")
            path = path[len(self.prefix):] or "/"
        return super().translate_path(path)

    def log_message(self, *args):
        pass


@contextlib.contextmanager
def serve(root, prefix):
    """dist/-i lokal ünvanda açır, ünvanı qaytarır."""
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=str(root), prefix=prefix))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()


class Page(HTMLParser):
    """Bir HTML faylının id-ləri, linkləri, title-ı və yönləndirməsi."""

    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.ids, self.links, self.title, self.refresh = set(), [], "", False
        self.in_title = self.in_svg = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.links.append(attrs["href"].strip())
        self.refresh |= tag == "meta" and (attrs.get("http-equiv") or "").lower() == "refresh"
        self.in_svg |= tag == "svg"
        self.in_title = tag == "title" and not self.in_svg

    def handle_endtag(self, tag):
        self.in_title = False
        if tag == "svg":
            self.in_svg = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data


def read_base(project):
    """astro.config-dəki `base`: '/portal/' → '/portal', yoxdursa ''."""
    for config in project.glob("astro.config.*"):
        found = re.search(r"^[^/\n]*?\bbase\s*:\s*[\"'`]([^\"'`]*)", config.read_text(encoding="utf-8"), re.M)
        if found:
            path = found.group(1).strip("/")
            return f"/{path}" if path else ""
    return ""


def breakpoints(root):
    """Yığılmış CSS-dəki en keçid nöqtələri, px."""
    found = set()
    for path in [*root.rglob("*.css"), *root.rglob("*.html")]:
        for query in re.findall(r"@media([^{]+)\{", path.read_text(encoding="utf-8")):
            for value, unit in re.findall(r"width\s*(?::|[<>]=?)\s*([\d.]+)(px|r?em)", query):
                found.add(round(float(value) * (1 if unit == "px" else 16)))
    return sorted(w for w in found if 320 < w < 2000)


def source_checks(project, report):
    package = project / "package.json"
    if package.exists():
        data = json.loads(package.read_text(encoding="utf-8"))
        used = set(data.get("dependencies", {})) | set(data.get("devDependencies", {}))
        for name in sorted(used & ANIMATION_LIBS):
            report("WARN", "package.json", f"animasiya kitabxanası {name}: layihə qərarında varmı?")
    if not (project / "package-lock.json").exists():
        report("WARN", "layihə", "package-lock.json yoxdur, GitHub yayımı ona ehtiyac duyur")
    for config in project.glob("astro.config.*"):
        text = config.read_text(encoding="utf-8")
        if read_base(project):
            report("WARN", config.name, "base ayarı var: yalnız alt-qovluqda lazımdır, öz domeninə keçəndə silinir")
        if not re.search(r"compressHTML\s*:\s*true", text):
            report("WARN", config.name, "compressHTML: true yoxdur, sözlərin arasındakı boşluq itə bilər")
    private = re.compile(r"docs\.google\.com|drive\.google\.com|figma\.com/(?:design|file|proto)")
    for path in sorted(project.rglob("*")):
        inside = path.relative_to(project).parts
        if {"node_modules", "dist", ".git", ".astro"} & set(inside) or path.suffix not in {".md", ".yaml", ".yml", ".astro", ".ts", ".css", ".mjs"}:
            continue
        if private.search(path.read_text(encoding="utf-8", errors="replace")):
            report("WARN", path.relative_to(project), "daxili sənəd və ya dizayn linki var: repository public-dirsə, sil")
    source = project / "src"
    for path in sorted(source.rglob("*")) if source.is_dir() else []:
        if not path.is_file() or path.name == "tokens.css":
            continue
        for pattern, suffixes, level, message in SOURCE_RULES:
            if path.suffix not in suffixes:
                continue
            for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if re.search(pattern, line) and "initial-value" not in line and not line.lstrip().startswith(("//", "/*", "*")):
                    report(level, f"{path.relative_to(project)}:{number}", message)


def link_checks(root, pages, prefix, report):
    """Daxili linklərin faylı və # ünvanı yığılmış saytda varmı. pages: {yol: Page}."""
    not_found = root / "404.html"
    if not not_found.exists():
        report("WARN", "sayt", "404.html yoxdur")
    elif "noindex" not in not_found.read_text(encoding="utf-8"):
        report("WARN", "404.html", "noindex yoxdur")
    for page, data in pages.items():
        rel = page.relative_to(root)
        for href in data.links:
            parts = urlsplit(href)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            path = unquote(parts.path)
            if path.startswith("/"):
                if prefix and not (path + "/").startswith(prefix + "/"):
                    report("FAIL", rel, f"linkdə {prefix} prefiksi yoxdur, yayımda sınacaq: {href}")
                    continue
                target = root / path[len(prefix):].lstrip("/")
            else:
                target = page.parent / path
            if target.is_dir():
                if not path.endswith("/"):
                    report("WARN", rel, f"link / ilə bitmir: {href}")
                target = target / "index.html"
            target = target.resolve()
            if not target.exists():
                report("FAIL", rel, f"sınıq link: {href}")
            elif parts.fragment and target in pages and unquote(parts.fragment) not in pages[target].ids:
                report("FAIL", rel, f"ünvan hədəf səhifədə yoxdur: {href}")


def scroll_through(page):
    height = page.evaluate("document.documentElement.scrollHeight")
    step = max(200, page.viewport_size["height"] // 2)
    for y in range(0, height + step, step):
        page.evaluate("y => window.scrollTo({top: y, behavior: 'instant'})", y)
        page.wait_for_timeout(120)
    page.wait_for_timeout(1200)


def moving(page, gap=350):
    first = page.evaluate(SNAP_JS)
    page.wait_for_timeout(gap)
    second = page.evaluate(SNAP_JS)
    return len(first) != len(second) or any(a != b for a, b in zip(first, second))


def run_axe(page, axe, rel, mode, report):
    page.evaluate(axe)
    result = page.evaluate(AXE_JS, AXE_TAGS)
    for item in result["violations"]:
        node = item["nodes"][0]
        report("FAIL", rel, f"accessibility{mode}: {item['id']} ({len(item['nodes'])} yer): {item['help']}: {' '.join(map(str, node['target']))}")
    for item in result["incomplete"]:
        report("WARN", rel, f"accessibility{mode}, əl ilə bax: {item['id']} ({len(item['nodes'])} yer): {' '.join(map(str, item['nodes'][0]['target']))}")


def tab_through(page, width, report, limit=80):
    for _ in range(limit):
        page.keyboard.press("Tab")
        page.wait_for_timeout(60)
        info = page.evaluate(FOCUS_JS)
        if not info or info["again"]:
            return
        if not info["inside"]:
            report("WARN", f"{width} px: klaviatura fokusu görünməyən elementdədir: {info['text']}")
        elif info["covered"]:
            report("FAIL", f"{width} px: fokuslanan element başqa hissənin altında qalır: {info['text']}")
        if not info["marked"]:
            report("WARN", f"fokus işarəsi (outline və ya box-shadow) tapılmadı: {info['text']}")


def check_page(browser, origin, prefix, rel, shots, report, widths, target, themed, axe, points):
    from playwright.sync_api import Error
    url = f"{origin}{prefix}/{rel.as_posix()}"
    phone = max(PHONE, widths[0])
    errors = set()
    outside = set()
    name = rel.with_suffix('').as_posix()  # qovluqla: /a/b/ və /a-b/ eyni ada düşməsin

    def open_page(width=1440, **options):
        context = browser.new_context(viewport={"width": width, "height": 800}, **options)
        page = context.new_page()
        page.on("pageerror", lambda e: errors.add(f"JS xətası: {e}"))
        page.on("console", lambda m: errors.add(f"konsol: {m.text}") if m.type == "error" and "favicon" not in m.location.get("url", "") else None)
        page.on("request", lambda r: outside.add(urlsplit(r.url).netloc) if r.url.startswith("http") and not r.url.startswith(origin) else None)
        page.on("response", lambda r: errors.add(f"{r.status}: {r.url}") if r.status >= 400 and "favicon" not in r.url else None)
        page.goto(url, wait_until="load")
        return context, page

    schemes = ("light", "dark") if themed else ("light",)
    light_rows = set()

    def note(scheme, level, text):
        """Eyni tapıntı hər iki temada varsa, bir dəfə yazılır. Yalnız gecə olan ayrıca göstərilir."""
        if scheme == "light":
            light_rows.add((level, text))
            report(level, rel, text)
        elif (level, text) not in light_rows:
            report(level, rel, f"gecə rejimi: {text}")

    def overflow(page, scheme, where):
        extra = page.evaluate(OVERFLOW_JS)
        if extra > 0:
            note(scheme, "FAIL", f"{where}: üfüqi sürüşmə, {extra} px artıq")

    if shots:
        (shots / name).parent.mkdir(parents=True, exist_ok=True)
    for scheme in schemes:
        for width in widths:
            context, page = open_page(width, color_scheme=scheme)
            if width == widths[0]:
                for level, text in page.evaluate(PAGE_JS, target):
                    note(scheme, level, text)
                if scheme == "dark" and page.evaluate("document.documentElement.dataset.theme") != "dark":
                    report("WARN", rel, "cihaz gecə rejimindədir, amma html data-theme=\"dark\" deyil")
            scroll_through(page)
            overflow(page, scheme, f"{width} px")
            hidden = page.evaluate(HIDDEN_JS)
            for item in hidden["found"]:
                note(scheme, "FAIL", f"{width} px: axıra qədər sürüşdürəndən sonra gizli qalır: {item}")
            for item in hidden["faded"]:
                note(scheme, "WARN", f"{width} px: yarımşəffaf qalır (yarımçıq animasiya?): {item}")
            if shots:
                page.evaluate("window.scrollTo({top: 0, behavior: 'instant'})")
                page.wait_for_timeout(300)
                page.screenshot(path=str(shots / f"{name}-{width}{'-dark' if scheme == 'dark' else ''}.png"), full_page=True)
            context.close()

        # Yatıq telefon, böyük monitor və hər keçid nöqtəsindən bir piksel əvvəl, özü, bir piksel sonra
        cases = [(844, 390, "yatıq telefon, 844×390"), (1920, 1080, "böyük monitor, 1920×1080")]
        cases += [(w, 800, f"keçid nöqtəsi {point} px, {w} px-də") for point in points for w in (point - 1, point, point + 1)]
        context, page = open_page(844, color_scheme=scheme, reduced_motion="reduce")
        for width, height, label in cases:
            page.set_viewport_size({"width": width, "height": height})
            page.wait_for_timeout(80)
            overflow(page, scheme, label)
        context.close()

        # Telefon kimi: toxunma, sıx piksel, mobil viewport. Chromium-dur, Safari-ni əvəz etmir.
        context, page = open_page(phone, color_scheme=scheme, is_mobile=True, has_touch=True, device_scale_factor=3, reduced_motion="reduce")
        overflow(page, scheme, f"telefon rejimi, {phone} px")
        if themed and scheme == "light" and page.evaluate(TAP_JS):
            old = page.evaluate("document.documentElement.dataset.theme")
            try:
                page.locator("[data-check-tap]").tap(timeout=3000)
            except Error:
                pass  # üstü örtülüdür: tema dəyişmir, aşağıda yazılır
            page.wait_for_timeout(100)
            if page.evaluate("document.documentElement.dataset.theme") == old:
                report("FAIL", rel, "tema açarı barmaqla toxunanda işləmir")
        context.close()

    # İlk açılış: sürüşdürmədən yüklənən həcm və tərpənmə (lokal ölçü, real istifadəçini əvəz etmir)
    context = browser.new_context(viewport={"width": phone, "height": 800})
    page = context.new_page()
    page.add_init_script("window.__cls = 0; new PerformanceObserver((l) => l.getEntries().forEach((e) => { if (!e.hadRecentInput) window.__cls += e.value; })).observe({type: 'layout-shift', buffered: true})")
    sizes = []
    page.on("requestfinished", lambda r: sizes.append(r.sizes()["responseBodySize"]))
    page.goto(url, wait_until="networkidle")
    weight = sum(sizes) / 1e6
    if weight > PAGE_WEIGHT_MB:
        report("WARN", rel, f"ilk açılışda {weight:.1f} MB yüklənir (hədd {PAGE_WEIGHT_MB} MB)")
    scroll_through(page)
    cls = page.evaluate("window.__cls")
    if cls > CLS_GOOD:
        report("WARN", rel, f"səhifə yüklənərkən tərpənir, CLS {cls:.2f} (hədəf {CLS_GOOD})")
    context.close()

    if axe:
        for mode, scheme in ((" (gündüz)", "light"), (" (gecə)", "dark")) if themed else (("", "light"),):
            context, page = open_page(phone, color_scheme=scheme, reduced_motion="reduce")
            run_axe(page, axe, rel, mode, report)
            context.close()
    for scheme in schemes:
        for width in (phone, widths[-1]):
            context, page = open_page(width, color_scheme=scheme, reduced_motion="reduce")
            tab_through(page, width, lambda level, text: note(scheme, level, text))
            context.close()

        # bypass_csp: saytın təhlükəsizlik siyasəti sınaq stilini bloklamasın
        context, page = open_page(phone, color_scheme=scheme, bypass_csp=True, reduced_motion="reduce")
        before = set(page.evaluate(TEXT_JS))
        for item in sorted(before):
            note(scheme, "WARN", f"{phone} px: {item}")
        page.add_style_tag(content="html { font-size: 200% !important; }")
        page.wait_for_timeout(200)
        overflow(page, scheme, f"mətn 200%, {phone} px")
        for item in page.evaluate(TEXT_JS):
            if item not in before:
                note(scheme, "WARN", f"mətn 200%, {phone} px: {item}")
        context.close()

        context, page = open_page(color_scheme=scheme)  # yalnız gecə tərpənən element də ola bilər (ulduz)
        page.wait_for_timeout(LOOP_LIMIT_MS)
        if moving(page):
            toggle = page.locator("[data-motion-toggle]:visible").first
            if not toggle.count():
                note(scheme, "FAIL", "hərəkət 5 saniyədən uzundur, görünən pauza düyməsi ([data-motion-toggle]) yoxdur")
            else:
                toggle.click()
                page.wait_for_timeout(300)
                if moving(page):
                    note(scheme, "FAIL", "pauza düyməsi hərəkəti dayandırmır")
        context.close()

        context, page = open_page(color_scheme=scheme, reduced_motion="reduce")
        page.wait_for_timeout(300)
        if moving(page):
            note(scheme, "FAIL", "reduced motion aktivdir, amma hərəkət var")
        for item in page.evaluate(HIDDEN_JS)["found"]:
            note(scheme, "FAIL", f"reduced motion: gizli qalır: {item}")
        context.close()

    context, page = open_page(reduced_motion="reduce")
    with_js = page.evaluate(CONTENT_JS)
    if themed:
        theme = "document.documentElement.dataset.theme"
        old = page.evaluate(theme)
        if not page.evaluate(SWITCH_JS):
            report("WARN", rel, "tema açarı tapılmadı (input[name=theme] və ya [data-theme-toggle]), yoxlanmadı")
        else:
            page.wait_for_timeout(100)
            if moving(page, 200):
                report("FAIL", rel, "reduced motion aktivdir, amma tema dəyişəndə hərəkət var")
            new = page.evaluate(theme)
            if new == old:
                report("FAIL", rel, "tema açarı basılır, amma tema dəyişmir")
            else:
                page.reload(wait_until="load")
                if page.evaluate(theme) != new:
                    report("FAIL", rel, "tema seçimi səhifə yenilənəndə itir")
    context.close()

    if themed:  # keçid bitməmiş təkrar klik: 4 dəfə tez basılır, tema əvvəlkinə qayıtmalı və hərəkət bitməlidir
        context, page = open_page()
        page.wait_for_timeout(1500)
        old = page.evaluate("document.documentElement.dataset.theme")
        clicked = 0
        for _ in range(4):
            clicked += page.evaluate(SWITCH_JS)
            page.wait_for_timeout(90)
        if clicked == 4:
            page.wait_for_timeout(LOOP_LIMIT_MS)
            if page.evaluate("document.documentElement.dataset.theme") != old:
                report("FAIL", rel, "tema açarı tez-tez basılanda tema səhv qalır")
            for item in page.evaluate(HIDDEN_JS)["found"]:
                report("FAIL", rel, f"tema tez-tez dəyişəndə gizli qalır: {item}")
        context.close()

    context, page = open_page(java_script_enabled=False)
    # JS söndürülü olanda da Playwright öz ölçmə kodunu işlədə bilir.
    for item in page.evaluate(HIDDEN_JS)["found"]:
        report("FAIL", rel, f"JS-siz: gizli qalır: {item}")
    without_js = page.evaluate(CONTENT_JS)
    lost = [item for item in with_js if item not in without_js]
    for item in lost[:5]:
        report("FAIL", rel, f"JS-siz: məzmun itir: {item}")
    if len(lost) > 5:
        report("FAIL", rel, f"JS-siz: daha {len(lost) - 5} element itir")
    context.close()

    for host in sorted(outside):
        report("WARN", rel, f"başqa serverdən yüklənir: {host}. Layihə qərarında varmı? (məxfilik, sürət)")
    for error in sorted(errors):
        report("FAIL", rel, error)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("project", type=Path, help="package.json olan qovluq")
    parser.add_argument("--shots", type=Path, help="screenshot-lar üçün qovluq")
    parser.add_argument("--widths", default=",".join(map(str, WIDTHS)), help="ekran enləri, px (kiçikdən böyüyə)")
    parser.add_argument("--target", type=int, default=MIN_TARGET, help="ən kiçik toxunma sahəsi, px")
    parser.add_argument("--strict", action="store_true", help="natamam yoxlama uğurlu sayılmır (yayım, CI)")
    args = parser.parse_args()
    try:
        widths = tuple(sorted(int(w) for w in args.widths.split(",")))
    except ValueError:
        parser.error("--widths nümunəsi: 360,768,1440")
    project = args.project.resolve()
    if not project.is_dir():
        print(f"Qovluq tapılmadı: {project}")
        return 2
    root = (project / "dist").resolve()
    if not root.is_dir():
        print(f"dist/ yoxdur: əvvəl {project} içində `npm run build` işlət.")
        return 2
    # Astro `redirects` səhifələri məzmun deyil: linkləri yoxlanılır, brauzerdə açılmır.
    pages = {p.resolve(): Page(p) for p in sorted(root.rglob("*.html"))}
    html = [p for p, data in pages.items() if not data.refresh]
    if not html:
        print(f"HTML faylı tapılmadı: {root}")
        return 2
    incomplete = []
    sources = [p for p in (project / "src").rglob("*") if p.is_file()] if (project / "src").is_dir() else []
    if sources and max(p.stat().st_mtime for p in sources) > max(p.stat().st_mtime for p in html):
        incomplete.append("src/ dist/-dən yenidir, nəticə köhnə build-ə aiddir: əvvəl `npm run build`")

    seen = []

    def report(level, where, message):
        row = (level, str(where), message)
        if row not in seen:
            seen.append(row)

    source_checks(project, report)
    themed = any("data-theme" in p.read_text(encoding="utf-8") or "dataset.theme" in p.read_text(encoding="utf-8") for p in html)
    images = [p for p in root.rglob("*") if p.suffix in {".png", ".webp", ".avif", ".jpg"} and "_astro" in p.parts]
    pngs = [p for p in images if p.suffix == ".png"]
    if len(pngs) > 5 and len(pngs) * 4 > len(images):
        report("WARN", "dist", f"{len(pngs)} PNG yaranıb, {sum(p.stat().st_size for p in pngs) / 1e6:.0f} MB: Picture-ə fallbackFormat=\"webp\" ver")
    prefix = read_base(project)
    link_checks(root, pages, prefix, report)
    titles = {}
    for path in html:
        if pages[path].title.strip():
            titles.setdefault(pages[path].title.strip(), []).append(str(path.relative_to(root)))
    for title, pages in titles.items():
        if len(pages) > 1:
            report("WARN", ", ".join(pages[:3]), f"eyni title bir neçə səhifədə: {title}")
    if not list(root.glob("sitemap*.xml")):
        report("WARN", "dist", "sitemap yoxdur")
    if not (root / "robots.txt").exists():
        report("WARN", "dist", "robots.txt yoxdur")
    axe_file = project / "node_modules/axe-core/axe.min.js"
    axe = axe_file.read_text(encoding="utf-8") if axe_file.exists() else None
    if not axe:
        incomplete.append("axe-core yoxdur, kontrast və accessibility qaydaları yoxlanmadı: npm i -DE axe-core")
    browser_ran = False
    unfinished = []
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        print("BRAUZER YOXLAMASI İŞLƏMƏDİ: pip install playwright && playwright install chromium")
    else:
        if args.shots:
            args.shots.mkdir(parents=True, exist_ok=True)
        points = [w for w in breakpoints(root)][:8]
        try:
            with serve(root, prefix) as origin, sync_playwright() as p:
                browser = p.chromium.launch()
                for path in html:
                    rel = path.relative_to(root)
                    try:
                        check_page(browser, origin, prefix, rel, args.shots, report, widths, args.target, themed, axe, points)
                    except Error as error:  # bir səhifənin nasazlığı qalanları dayandırmasın
                        unfinished.append(rel)
                        report("FAIL", rel, f"yoxlama yarımçıq qaldı: {str(error).splitlines()[0]}")
                browser.close()
            browser_ran = not unfinished
        except Error as error:
            print(f"BRAUZER YOXLAMASI YARIMÇIQ QALDI: {str(error).splitlines()[0]}")

    for level in ("FAIL", "WARN"):
        for row in seen:
            if row[0] == level:
                print(f"{level}  {row[1]}  {row[2]}")
    fails = sum(row[0] == "FAIL" for row in seen)
    print(f"\nSəhifə: {len(html)}  Tema: {'var' if themed else 'yoxdur'}  FAIL: {fails}  WARN: {len(seen) - fails}  Brauzer: {'işlədi' if browser_ran else 'YARIMÇIQ' if unfinished else 'İŞLƏMƏDİ'}")
    print(f"Yoxlanmadı: scenario-lar, dizayna uyğunluq, {'' if axe else 'kontrast, '}klaviatura sırasının məntiqi, ekran oxuyucu, mətnlər, Safari və real telefon.")
    for text in incomplete:
        print(f"NATAMAM: {text}")
    if fails:
        return 1
    if not browser_ran or (args.strict and incomplete):
        return 2
    print("NƏTİCƏ: avtomatik yoxlama keçdi" + (", amma natamamdır." if incomplete else "."))
    return 0


if __name__ == "__main__":
    sys.exit(main())
