/** Dənizin səthi (WebGL). Hər piksel üçün dalğanın hündürlüyü, işığın əksi və köpük hesablanır.
    Rənglər saytın gündüz və gecə tonlarına uyğundur. Kənar kitabxana işlənmir. */
const FRAGMENT = `precision highp float;
uniform vec2 size;     // kətanın ölçüsü
uniform float time;    // saniyə
uniform float height;  // dalğanın hündürlüyü
uniform float night;   // 0 gündüz, 1 gecə
uniform float light;   // günəş və ya ay nə qədər qalxıb, 0-1
uniform float focal;   // perspektiv
uniform float camera;  // baxış nöqtəsinin hündürlüyü
uniform float middle;  // günəşin üfüqi yeri, 0-1

vec2 direction(float i) { float a = (fract(i * 0.618034 + 0.13) - 0.5) * 2.5; return vec2(sin(a), cos(a)); }

// Müxtəlif istiqamətli dalğaların cəmi: iti zirvə, enli çuxur
float waves(vec2 p, float count) {
  float sum = 0.0, total = 0.0, w = 1.0, f = 0.92, v = 1.25;
  for (float i = 0.0; i < 14.0; i++) {
    if (i >= count) break;
    vec2 d = direction(i);
    float x = dot(p, d) * f + time * v, e = exp(sin(x) - 1.0);
    p -= d * e * cos(x) * w * 0.34;
    sum += e * w; total += w;
    w *= 0.79; f *= 1.21; v *= 1.085;
  }
  return sum / total;
}

float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453); }
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + 1.0), f.x), f.y);
}

vec3 sky(float y, float x) {
  float glow = exp(-x * x * 3.0);
  vec3 day = mix(vec3(0.985, 0.81, 0.64), vec3(1.0, 0.79, 0.5), glow * light);
  vec3 dark = mix(vec3(0.3, 0.41, 0.52), vec3(0.47, 0.59, 0.71), glow * light);
  return mix(mix(day, vec3(0.72, 0.84, 0.83), smoothstep(0.04, 0.6, y)), mix(dark, vec3(0.12, 0.18, 0.26), smoothstep(0.0, 0.6, y)), night);
}

void main() {
  vec2 q = vec2(gl_FragCoord.x - size.x * middle, size.y - gl_FragCoord.y) / focal;
  vec3 ray = normalize(vec3(q.x, -max(q.y, 0.0012), 1.0));
  float top = height * 0.78, eye = camera + top;
  vec3 from = vec3(0.0, eye, 0.0);

  // Şüanın dalğa ilə görüşdüyü yer
  float start = (eye - top) / -ray.y, end = eye / -ray.y, t = start, before = start;
  float stride = (min(end, start + 24.0) - start) / 20.0;
  for (int i = 0; i < 21; i++) {
    vec3 p = from + ray * t;
    if (p.y < height * waves(p.xz, 6.0)) {
      float a = before, b = t;
      for (int j = 0; j < 5; j++) { float m = (a + b) * 0.5; vec3 o = from + ray * m; if (o.y < height * waves(o.xz, 6.0)) b = m; else a = m; }
      t = b; break;
    }
    before = t; t += stride;
  }

  vec3 p = from + ray * t;
  float far = length(p.xz), e = max(0.012 + 0.0035 * far, 0.5 * t * t / (focal * eye));
  float h = waves(p.xz, 14.0);
  vec3 n = normalize(vec3(-(waves(p.xz + vec2(e, 0.0), 14.0) - h) * height / e, 1.0, -(waves(p.xz + vec2(0.0, e), 14.0) - h) * height / e));
  n = normalize(mix(n, vec3(0.0, 1.0, 0.0), 0.86 * (1.0 - exp(-far * 0.03))));

  // Küləyin xırda qırışları: yaxında işığı parıltılara bölür. Pikseldən kiçik olanı söndürülür, yoxsa zolaq yaranır
  float foot = t / (focal * max(dot(n, -ray), 0.02)), a1 = 1.0 / (1.0 + pow(foot * 26.0, 2.0)), a2 = 1.0 / (1.0 + pow(foot * 62.0, 2.0));
  vec2 w1 = p.xz * vec2(7.0, 11.0) + vec2(time * 0.35, -time * 0.8), w2 = p.xz * vec2(19.0, 27.0) + vec2(-time * 0.6, -time * 1.3);
  vec2 ripple = vec2(noise(w1 + vec2(0.35, 0.0)) - noise(w1 - vec2(0.35, 0.0)), noise(w1 + vec2(0.0, 0.35)) - noise(w1 - vec2(0.0, 0.35))) * 0.34 * a1
    + vec2(noise(w2 + vec2(0.4, 0.0)) - noise(w2 - vec2(0.4, 0.0)), noise(w2 + vec2(0.0, 0.4)) - noise(w2 - vec2(0.0, 0.4))) * 0.22 * a2;
  n = normalize(n + vec3(ripple.x, 0.0, ripple.y) * 0.72);

  // Suyun rəngi və səmanın əksi
  float crest = clamp((h - 0.2) / 0.5, 0.0, 1.0), fresnel = 0.03 + 0.97 * pow(1.0 - max(dot(n, -ray), 0.0), 5.0);
  vec3 r = reflect(ray, n); r.y = abs(r.y);
  vec3 deep = mix(vec3(0.05, 0.32, 0.38), vec3(0.05, 0.11, 0.18), night), glassy = mix(vec3(0.2, 0.56, 0.55), vec3(0.17, 0.3, 0.41), night);
  vec3 c = mix(deep + glassy * crest * crest * 0.4, sky(r.y, r.x / max(r.z, 0.2)), clamp(fresnel * 1.15 + 0.03, 0.0, 1.0));

  // İşıq: zirvədən keçən və səthdə parıldayan
  float behind = pow(max(dot(ray, normalize(vec3(0.0, 0.08, 1.0))), 0.0), 6.0);
  c = mix(c, mix(vec3(0.62, 0.82, 0.68), vec3(0.44, 0.6, 0.73), night), crest * crest * behind * light * 0.3);
  float shine = max(dot(r, normalize(vec3(0.0, 0.17, 1.0))), 0.0);
  float glint = (pow(shine, 420.0) * 3.4 + pow(shine, 90.0) * 0.75 + pow(shine, 18.0) * 0.16) * light;
  float spark = 1.0 - exp(-glint * 1.5);
  c = mix(c, mix(mix(vec3(1.0, 0.7, 0.38), vec3(1.0, 0.94, 0.76), spark), vec3(0.88, 0.94, 1.0), night), spark * mix(0.94, 0.88, night));

  // Köpük: yalnız ən hündür zirvələrdə, nazik
  vec2 f = p.xz + vec2(time * 0.05, time * 0.22);
  float patches = noise(f * vec2(1.6, 3.4)), torn = noise(f * vec2(8.0, 21.0)) * 0.6 + noise(f * vec2(21.0, 47.0)) * 0.4;
  float foam = smoothstep(0.86, 1.06, crest + (patches - 0.5) * 0.3) * smoothstep(0.42, 0.78, torn) * 0.34;
  c = mix(c, mix(vec3(0.9, 0.94, 0.9), vec3(0.6, 0.71, 0.81), night), foam * exp(-far * 0.05));

  c = mix(c, sky(0.0, q.x), 1.0 - exp(-far * far * 0.0003)); // üfüqdə duman
  gl_FragColor = vec4(min(c, 1.0), 1.0);
}`;

const UNIFORMS = ['time', 'height', 'night', 'light', 'focal', 'camera', 'middle'] as const;
type Values = Record<(typeof UNIFORMS)[number], number>;

/** Dənizi ayrıca kətanda çəkir. WebGL yoxdursa null qaytarır, onda CSS dənizi qalır. */
export function createWater() {
  const canvas = document.createElement('canvas');
  const gl = canvas.getContext('webgl', { alpha: false, antialias: false, preserveDrawingBuffer: true });
  if (!gl) return null;
  const program = gl.createProgram();
  const sources: [number, string][] = [[gl.VERTEX_SHADER, 'attribute vec2 a; void main() { gl_Position = vec4(a, 0.0, 1.0); }'], [gl.FRAGMENT_SHADER, FRAGMENT]];
  for (const [type, source] of sources) {
    const shader = gl.createShader(type);
    if (!program || !shader) return null;
    gl.shaderSource(shader, source);
    gl.compileShader(shader);
    gl.attachShader(program, shader);
  }
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) return null;
  gl.useProgram(program);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.bindAttribLocation(program, 0, 'a');
  gl.vertexAttribPointer(gl.getAttribLocation(program, 'a'), 2, gl.FLOAT, false, 0, 0);
  const place = Object.fromEntries(['size', ...UNIFORMS].map((name) => [name, gl.getUniformLocation(program, name)]));

  return {
    canvas,
    lost: () => gl.isContextLost(),
    draw(width: number, height: number, values: Values) {
      if (canvas.width !== width || canvas.height !== height) { canvas.width = width; canvas.height = height; }
      gl.viewport(0, 0, width, height);
      gl.uniform2f(place.size, width, height);
      for (const name of UNIFORMS) gl.uniform1f(place[name], values[name]);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    },
  };
}
