/** Səmadakı günəş və ya ay, buludlar, ulduzlar və dəniz. Kətanda (canvas) çəkilir.
    Yerlər CSS-dən oxunur (Sky.astro): --horizon, --sun-radius, --sun-visible, --sun-x.
    data-moving olan bölmədə dəniz daim hərəkət edir, olmayanda bir kadrdır. */
import { drawMoon, drawMoonOnWater, loadMoon } from './moon';
import { createWater } from './sea-shader';
import { drawSun, drawSunOnWater, rgba, type Rgb } from './sun';

const WAVE_HEIGHT = 0.75;  // C1, yüngül dalğa
const RISE = 2.2;          // günəşin və ya ayın qalxması, saniyə
const SINK = 0.55;         // rejim dəyişəndə batması
const FADE = 0.45;         // rənglərin keçidi
const STILL_MOMENT = 8;    // sakit kadrda dalğaların vəziyyəti
const SLOW = 1;             // dayanmazdan əvvəl yavaşlama, saniyə
const FRAME = 30;          // ms: dəniz saniyədə təxminən 30 kadr çəkilir, batareyaya qənaət

const clamp = (v: number, a = 0, b = 1) => Math.min(b, Math.max(a, v));
const smooth = (t: number) => t * t * (3 - 2 * t);
const easeOut = (t: number) => 1 - (1 - t) ** 3;
const mix = (a: Rgb, b: Rgb, t: number): Rgb => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];

// Həmişə eyni «təsadüfi» yerlər: səhifə hər açılanda ulduzlar və buludlar yerindədir
let seed = 4711;
const random = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
const stars = Array.from({ length: 90 }, () => ({ x: random(), y: random(), size: 0.5 + random() ** 3 * 1.3, phase: random() * 7, speed: 0.4 + random() }));
const clouds = [[0.16, 0.63, 0.2, 0.018], [0.27, 0.7, 0.13, 0.012], [0.79, 0.54, 0.22, 0.02], [0.9, 0.65, 0.12, 0.011], [0.66, 0.75, 0.1, 0.009]]
  .map(([x, y, width, height]) => ({ x, y, width, height, puffs: Array.from({ length: 22 }, () => [random() + random() - 1, (random() - 0.5) * 1.3, 0.35 + random() * 0.65]) }));

export function mountSea(section: HTMLElement) {
  const canvas = section.querySelector<HTMLCanvasElement>('canvas.sea');
  const g = canvas?.getContext('2d');
  if (!canvas || !g) return null;
  const root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const moving = () => 'moving' in section.dataset && !calm.matches;
  const rises = 'moving' in section.dataset; // günəş yalnız ana səhifənin girişində qalxıb batır
  const isNight = () => (root.dataset.theme === 'dark' ? 1 : 0);

  const water = createWater();
  let width = 0, height = 0, ratio = 1, horizon = 0, radius = 0, visible = 0, middle = 0.5, wide = true;
  let night = isNight(), previous = night, changed = -Infinity, opened = 0, sankFrom = 0;
  let clock = STILL_MOMENT, last = 0, frame = 0, paused = false, onScreen = true;
  let stopAt = Infinity; // Say hello-da hərəkətin bitdiyi an
  let quality = 1, slow = 0, weak = false, words: { left: number; right: number; top: number; bottom: number }[] = [];

  function measure() {
    const style = getComputedStyle(section), px = (name: string) => parseFloat(style.getPropertyValue(name));
    width = canvas!.clientWidth; height = canvas!.clientHeight; ratio = Math.min(2, devicePixelRatio || 1); wide = width >= 700;
    horizon = height - px('--horizon'); radius = px('--sun-radius'); visible = px('--sun-visible'); middle = parseFloat(style.getPropertyValue('--sun-x') || '50') / 100;
    // Mətnin arxasında ulduz çəkilmir ki, yazı aydın oxunsun
    const box = canvas!.getBoundingClientRect();
    words = [...section.querySelectorAll('h1, h2, p, li')].map((element) => element.getBoundingClientRect())
      .map((r) => ({ left: r.left - box.left - 4, right: r.right - box.left + 4, top: r.top - box.top - 4, bottom: r.bottom - box.top + 4 }));
    canvas!.width = width * ratio; canvas!.height = height * ratio;
  }

  /** Günəş və ya ay: 0 öz yerindədir, 1 suyun altındadır. */
  function depth(now: number) {
    if (!rises || !moving()) return 0;
    const since = (now - changed) / 1000;
    if (since < SINK) return sankFrom + (1 - sankFrom) * smooth(since / SINK);
    if (Number.isFinite(since)) return 1 - easeOut(clamp((since - SINK) / RISE));
    return 1 - easeOut(clamp((now - opened - 200) / 1000 / RISE));
  }

  /** Günəş və ya ay. */
  function disc(x: number, y: number, dark: boolean, up: number, alpha: number) {
    (dark ? drawMoon : drawSun)(g!, x, y, radius, horizon, up, alpha);
  }

  function draw(now: number) {
    frame = 0;
    if (!width || !(horizon > 0)) return; // bölmə gizlidir
    if (moving() && now - last < FRAME) { frame = requestAnimationFrame(draw); return; }
    const gap = now - last; last = now;
    // Cihaz çatdırmırsa, keyfiyyət azalır, sonra dəniz sakit qalır
    if (moving() && gap > 50 && gap < 400) { if (++slow > 10) { slow = 0; if (quality > 0.35) quality *= 0.65; else weak = true; } } else slow = Math.max(0, slow - 1);
    if (moving() && !paused && !weak) clock += Math.min(0.1, gap / 1000) * smooth(clamp((stopAt - now) / 1000 / SLOW));
    if (now >= stopAt) { stopAt = Infinity; section.toggleAttribute('data-moving', false); }

    const since = (now - changed) / 1000, tone = calm.matches || since > FADE ? night : previous + (night - previous) * smooth(clamp(since / FADE));
    const down = depth(now), light = radius ? 1 - clamp(down * 1.25) : 0, x = width * middle, y = horizon + radius - visible + down * (visible + 14);
    g!.setTransform(ratio, 0, 0, ratio, 0, 0); g!.clearRect(0, 0, width, height);

    for (const star of tone > 0.02 ? stars : []) {
      const sx = star.x * width, sy = star.y * horizon * 0.9;
      if (words.some((r) => sx > r.left && sx < r.right && sy > r.top && sy < r.bottom)) continue;
      const twinkle = rises && moving() ? 0.7 + 0.3 * Math.sin(clock * star.speed * 1.6 + star.phase) : 1;
      g!.fillStyle = `rgba(222,234,246,${tone * (0.25 + 0.28 * star.size) * twinkle})`;
      g!.beginPath(); g!.arc(sx, sy, star.size, 0, 7); g!.fill();
    }
    const cloudTone = mix([255, 243, 226], [109, 138, 166], tone), cloudAlpha = 0.3 - 0.17 * tone;
    for (const cloud of clouds) {
      const w = cloud.width * width * (wide ? 1 : 1.5), h = cloud.height * 677, cx = (((cloud.x + clock * 0.0011) % 1.2) - 0.1) * width, cy = cloud.y * horizon;
      for (const [px, py, size] of cloud.puffs) {
        const r = w * 0.23 * size, puff = g!.createRadialGradient(0, 0, 0, 0, 0, r);
        puff.addColorStop(0, rgba(cloudTone, cloudAlpha)); puff.addColorStop(1, rgba(cloudTone, 0));
        g!.save(); g!.translate(cx + px * w, cy + py * h); g!.scale(1, (h / w) * 2.1); g!.fillStyle = puff; g!.fillRect(-r, -r, 2 * r, 2 * r); g!.restore();
      }
    }

    g!.save(); g!.beginPath(); g!.rect(0, 0, width, horizon); g!.clip();
    const warm: Rgb = mix([255, 184, 119], [127, 159, 188], tone), band = g!.createLinearGradient(0, horizon - 150, 0, horizon);
    band.addColorStop(0, rgba(warm, 0)); band.addColorStop(1, rgba(warm, (0.5 - 0.22 * tone) * (0.4 + 0.6 * light)));
    g!.fillStyle = band; g!.fillRect(0, horizon - 150, width, 150);
    if (!radius) { /* 404-də ikinci günəş yoxdur */ }
    else if (rises && moving()) disc(x, y, since < SINK ? !!previous : !!night, light, 1);
    else { if (tone < 1) disc(x, y, false, 1, 1 - tone); if (tone > 0) disc(x, y, true, 1, tone); }
    g!.restore();

    if (water && !water.lost()) {
      const scale = Math.max(1.5, ratio) * quality, h = height - horizon;
      water.draw(Math.round(width * scale), Math.round(h * scale), { time: clock, height: WAVE_HEIGHT, night: tone, light, focal: (wide ? 430 : 300) * scale, camera: wide ? 1.05 : 1.15, middle });
      g!.drawImage(water.canvas, 0, horizon, width, h);
    }
    if (radius && tone < 1) drawSunOnWater(g!, x, radius, horizon, width, height, light * (1 - tone));
    if (radius && tone > 0) drawMoonOnWater(g!, x, radius, horizon, width, height, light * tone);
    section.dataset.sea = 'ready';

    const settling = since < SINK + RISE + 0.1 || (moving() && now - opened < 2600);
    if (onScreen && ((moving() && !paused && !weak) || (settling && !calm.matches))) frame = requestAnimationFrame(draw);
  }
  const wake = () => { if (!frame) frame = requestAnimationFrame(draw); };

  measure(); opened = performance.now(); last = opened - FRAME;
  // Gecə şəkil dərhal, gündüz səhifə açılandan sonra yüklənir ki, rejim dəyişəndə hazır olsun
  const moon = () => loadMoon(wake);
  if (night) moon(); else setTimeout(moon, 2500);
  new ResizeObserver(() => { measure(); cancelAnimationFrame(frame); draw(performance.now()); }).observe(canvas);
  new IntersectionObserver(([entry]) => { onScreen = entry.isIntersecting; if (onScreen) { last = performance.now(); wake(); } }).observe(section);
  new MutationObserver(() => {
    const next = isNight();
    if (next === night) return;
    const now = performance.now();
    sankFrom = depth(now); previous = night; night = next; moon(); changed = now; wake();
  }).observe(root, { attributes: true, attributeFilter: ['data-theme'] });
  calm.addEventListener('change', wake);

  return {
    pause(value: boolean) { paused = value; last = performance.now(); wake(); },
    /** Say hello: dəniz hərəkətə başlayır, çəkiləndə və ya seconds bitəndə yavaşlayıb dayanır. */
    move(value: boolean, seconds = Infinity) {
      if (!value && !('moving' in section.dataset)) return;
      const now = performance.now();
      if (value && !('moving' in section.dataset)) last = now;
      if (value) section.toggleAttribute('data-moving', true);
      stopAt = value ? now + seconds * 1000 : Math.min(stopAt, now + SLOW * 1000);
      wake();
    },
  };
}
