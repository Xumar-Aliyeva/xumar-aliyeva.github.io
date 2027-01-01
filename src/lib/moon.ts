/** Ay (A1): gümüşü, tünd yerləri real ayın dənizlərinin yerindədir. Səthi hazır şəkildir (yuxarı yarısı,
    aşağısı həmişə suyun altındadır), ətrafındakı işıq burada çəkilir. */
import moonUrl from '../assets/images/moon.webp?url';
import { glow, rgba, type Rgb } from './sun';
type Canvas = CanvasRenderingContext2D;

const PART = 0.53; // şəkil ayın hündürlüyünün bu hissəsidir
const GLOW: [number, number, Rgb, number][] = [[5, 0.8, [150, 180, 208], 0.3], [2, 1, [206, 222, 238], 0.5]]; // [en, nisbət, rəng, güc]
const HAZE: Rgb = [104, 132, 158], WATER: Rgb = [214, 228, 242], PLAIN = '#c9d2dc';

let surface: HTMLImageElement | null = null;
/** Şəkli yükləyir. ready: şəkil gələndə kadr yenidən çəkilir. */
export function loadMoon(ready: () => void) {
  if (!surface) { surface = new Image(); surface.src = moonUrl; }
  if (!surface.complete) surface.addEventListener('load', ready, { once: true });
}

/** up: nə qədər qalxıb, 0-1. */
export function drawMoon(g: Canvas, x: number, y: number, r: number, horizon: number, up: number, alpha: number) {
  for (const [reach, squash, color, power] of GLOW) glow(g, x, y, r * reach, r * reach * squash, color, power * (0.35 + 0.65 * up) * alpha);
  g.save(); g.globalAlpha = alpha;
  if (surface?.naturalWidth) g.drawImage(surface, x - r, y - r, 2 * r, 2 * r * PART);
  else { g.fillStyle = PLAIN; g.beginPath(); g.arc(x, y, r, 0, 7); g.fill(); } // şəkil hələ yüklənməyib
  const haze = g.createLinearGradient(0, horizon - r * 0.7, 0, horizon); // üfüqdəki duman
  haze.addColorStop(0, rgba(HAZE, 0)); haze.addColorStop(1, rgba(HAZE, 0.5));
  g.beginPath(); g.arc(x, y, r * 0.995, 0, 7); g.clip(); g.fillStyle = haze; g.fillRect(x - r, horizon - r * 0.7, 2 * r, r * 0.7);
  g.restore();
}

/** Ayın üfüq xəttinin altında suya düşən işığı. */
export function drawMoonOnWater(g: Canvas, x: number, r: number, horizon: number, width: number, height: number, alpha: number) {
  g.save(); g.beginPath(); g.rect(0, horizon, width, height - horizon); g.clip();
  glow(g, x, horizon, r * 2.2, r * 0.3, WATER, 0.35 * alpha); glow(g, x, horizon, r * 0.9, r * 1.2, WATER, 0.16 * alpha);
  g.restore();
}
