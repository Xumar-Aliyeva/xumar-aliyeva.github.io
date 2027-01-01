/** Günəş (G3): ortası ağa yaxın, kənarı işığın içində əriyir. İşığı səmaya və suya yayılır. */
type Canvas = CanvasRenderingContext2D;
export type Rgb = [number, number, number];
export const rgba = (c: Rgb, alpha: number) => `rgba(${c.map(Math.round).join()},${alpha})`;

const SIZE = 0.9;
// Ətrafdakı işıq: [radiusa görə en, hündürlüyün enə nisbəti, rəng, güc]
const GLOW: [number, number, Rgb, number][] = [[10, 0.5, [255, 150, 74], 0.6], [5, 0.8, [255, 186, 92], 0.78], [2.5, 1, [255, 224, 132], 1]];
const EDGE = [[0, 1], [0.34, 1], [0.55, 0.92], [0.76, 0.5], [1, 0]]; // kənarın əriməsi: [məsafə, görünmə]
const CORE: Rgb = [255, 251, 233];
const HAZE: Rgb = [255, 222, 140];

/** Mərkəzdən kənara sönən oval işıq. */
export function glow(g: Canvas, x: number, y: number, width: number, height: number, color: Rgb, alpha: number) {
  const light = g.createRadialGradient(0, 0, 0, 0, 0, 1);
  for (let i = 0; i <= 8; i++) light.addColorStop(i / 8, rgba(color, alpha * (1 - i / 8) ** 2));
  g.save(); g.translate(x, y); g.scale(width, height); g.fillStyle = light; g.fillRect(-1, -1, 2, 2); g.restore();
}

/** up: nə qədər qalxıb, 0-1. */
export function drawSun(g: Canvas, x: number, y: number, radius: number, horizon: number, up: number, alpha: number) {
  const r = radius * SIZE, middle = y - (radius - r) * 0.55;
  for (const [reach, squash, color, power] of GLOW) glow(g, x, middle, r * reach, r * reach * squash, color, power * (0.3 + 0.7 * up) * alpha);
  const disc = g.createRadialGradient(x, middle, 0, x, middle, r);
  for (const [at, seen] of EDGE) disc.addColorStop(at, rgba(CORE, seen * alpha));
  g.fillStyle = disc; g.fillRect(x - r, middle - r, 2 * r, 2 * r);
  // Üfüqdəki duman: aşağısı bir az qızılı
  const haze = g.createLinearGradient(0, horizon - r * 0.62, 0, horizon);
  haze.addColorStop(0, rgba(HAZE, 0)); haze.addColorStop(1, rgba(HAZE, 0.34 * alpha));
  g.save(); g.beginPath(); g.arc(x, middle, r * 0.9, 0, 7); g.clip(); g.fillStyle = haze; g.fillRect(x - r, horizon - r * 0.62, 2 * r, r * 0.62); g.restore();
}

/** Günəşin üfüq xəttinin altında suya düşən işığı. */
export function drawSunOnWater(g: Canvas, x: number, radius: number, horizon: number, width: number, height: number, alpha: number) {
  const r = radius;
  g.save(); g.beginPath(); g.rect(0, horizon, width, height - horizon); g.clip();
  glow(g, x, horizon, r * 2.6, r * 0.34, HAZE, 0.95 * alpha); glow(g, x, horizon, r * 0.95, r * 1.15, HAZE, 0.4 * alpha);
  g.restore();
}
