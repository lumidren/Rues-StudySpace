// Draws everything as characters in a grid: the year, the fireworks, the bouquet.
const $ = id => document.getElementById(id);
const canvas = $('sky'), g = canvas.getContext('2d', { alpha: false });
const NIGHT = [19, 15, 30];
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

const N = P.x.length;
const X = Float32Array.from(P.x), Y = Float32Array.from(P.y), Z = Float32Array.from(P.z);
const NX = Float32Array.from(P.nx), NY = Float32Array.from(P.ny), NZ = Float32Array.from(P.nz);
const AO = Float32Array.from(P.ao), COL = Uint16Array.from(P.c), OWN = Int8Array.from(P.own);
const LUCK = Float32Array.from({ length: N }, rnd);

const OLD = ink('#9a8bab'), NEW = ['#ff7fa6', '#ff98a4', '#ffb397', '#ffcd84'].map(h => ink(h));
const EMBER = COLORS.length; ['#ff7fa6', '#ff98a4', '#ffb397', '#ffcd84'].forEach(h => ink(h, 'spark'));
const STAR = ink('#d9d2ee', 'spark'), HEART = ink('#ff5f8a', 'heart');
const FLAME = ink('#ffb02e'), CORE = ink('#fff3c4'), SMOKE = ink('#b8adc4', 'spark');
const SPARKS = ['#ff8fb0', '#ffd27a', '#a98bff', '#8fd8ff', '#ffffff', '#ff7a5c'].map(h => ink(h, 'spark'));

/* ---------- the year ---------- */

// Points for each digit, taken from the browser's heaviest font.
function digitCloud(ch) {
  const c = document.createElement('canvas'); c.width = 150; c.height = 200;
  const q = c.getContext('2d', { willReadFrequently: true });
  q.font = '900 220px "Arial Black", system-ui, sans-serif';
  const m = q.measureText(ch), h = m.actualBoundingBoxAscent + m.actualBoundingBoxDescent;
  const w = m.actualBoundingBoxLeft + m.actualBoundingBoxRight;
  q.setTransform(150 / w, 0, 0, 200 / h, m.actualBoundingBoxLeft * 150 / w, m.actualBoundingBoxAscent * 200 / h);
  q.fillText(ch, 0, 0);
  const a = q.getImageData(0, 0, 150, 200).data, inside = (x, y) => x >= 0 && y >= 0 && x < 150 && y < 200 && a[(y * 150 + x) * 4 + 3] > 127;
  const face = [], edge = [];
  for (let y = 0; y < 200; y++) for (let x = 0; x < 150; x++) if (inside(x, y)) {
    face.push([x / 150 - .5, .5 - y / 200]);
    if (!inside(x - 2, y) || !inside(x + 2, y) || !inside(x, y - 2) || !inside(x, y + 2)) edge.push([x / 150 - .5, .5 - y / 200]);
  }
  return { face, edge };
}
const SLOT = .485, DW = .43, DH = .74, DEEP = .07, YEAR_Y = .16;
const clouds = Object.fromEntries([...'0267'].map(d => [d, digitCloud(d)]));
const slot = new Uint8Array(N), DX = new Float32Array(N), DY = new Float32Array(N), DZ = new Float32Array(N);
const EX = new Float32Array(N), EY = new Float32Array(N), DA = new Float32Array(N), FACE = new Int8Array(N);
const VX = new Float32Array(N), VY = new Float32Array(N), VZ = new Float32Array(N), WAIT = new Float32Array(N);
for (let i = 0; i < N; i++) {
  const s = i & 3, rim = rnd() < .3, at = rnd();
  const pick = d => { const list = rim ? clouds[d].edge : clouds[d].face; return list[floor(at * list.length)]; };
  const a = pick('2026'[s]), b = pick('2027'[s]);
  slot[i] = s; DX[i] = a[0] * DW; DY[i] = a[1] * DH; EX[i] = b[0] * DW; EY[i] = b[1] * DH;
  FACE[i] = rim ? 0 : rnd() < .75 ? 1 : -1;
  DZ[i] = rim ? (rnd() * 2 - 1) * DEEP : FACE[i] * DEEP;
  DA[i] = rim ? .5 : .95;
  const u = rnd() * 2 - 1, th = rnd() * TAU, v = (.55 + rnd() ** .5) * 1.75, k = Math.sqrt(1 - u * u);
  VX[i] = k * cos(th) * v; VY[i] = u * v + .35; VZ[i] = k * sin(th) * v * .7;
  WAIT[i] = .7 + (Y[i] + 1.1) / 2.4 * 2 + rnd() * .5;
}

/* ---------- the grid ---------- */

const LEVELS = 7, LIGHT = [.2, .34, .48, .62, .77, .91, 1.06];
let W, H, dpr, cw, ch, cols, rows, unit, midX, midY, sheet, perRow, sw, sh;
let depth, who, tint, near, drawn, floorY;

function resize() {
  W = innerWidth; H = innerHeight; dpr = min(3, devicePixelRatio || 1);
  const panel = $('panel').offsetHeight, top = $('title').getBoundingClientRect().bottom + 6;
  const room = H - panel - top;
  unit = min(W / 1.98, room / 2.62);
  midX = W / 2; midY = top + room / 2;
  // Whole device pixels per cell keep the characters crisp.
  sw = max(4, Math.round(unit / (dpr >= 2 ? 58 : 47) * dpr)); sh = Math.round(sw * 1.72);
  cw = sw / dpr; ch = sh / dpr;
  canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
  cols = Math.ceil(canvas.width / sw); rows = Math.ceil(canvas.height / sh);
  depth = new Float32Array(cols * rows); who = new Int8Array(cols * rows); tint = new Int32Array(cols * rows); near = new Uint8Array(cols * rows);
  drawn = new Int32Array(cols * rows).fill(-2); floorY = H - panel - 6;
  makeSheet();
}

// Every colour, brightness and character, drawn once.
function makeSheet() {
  const total = COLORS.length * LEVELS * 2;
  perRow = max(1, floor(2048 / sw));
  sheet = document.createElement('canvas');
  sheet.width = perRow * sw; sheet.height = Math.ceil(total / perRow) * sh;
  const q = sheet.getContext('2d');
  q.textAlign = 'center'; q.textBaseline = 'middle';
  q.font = `700 ${sh * .98}px Menlo, Consolas, "Roboto Mono", "Courier New", monospace`;
  COLORS.forEach(({ rgb, ramp }, c) => {
    for (let l = 0; l < LEVELS; l++) for (let v = 0; v < 2; v++) {
      const n = (c * LEVELS + l) * 2 + v, x = n % perRow * sw, y = floor(n / perRow) * sh;
      const f = LIGHT[l], mix = rgb.map((k, i) => Math.round(f <= 1 ? NIGHT[i] + (k - NIGHT[i]) * f : k + (255 - k) * (f - 1) * 3));
      q.save(); q.beginPath(); q.rect(x, y, sw, sh); q.clip();
      q.fillStyle = `rgb(${NIGHT})`; q.fillRect(x, y, sw, sh);
      if (ramp !== 'spark' && ramp !== 'heart') { q.fillStyle = `rgba(${mix},.3)`; q.fillRect(x, y, sw, sh); }
      q.fillStyle = `rgb(${mix})`;
      if (ramp === 'heart') {
        const r = sw * .27, mx = x + sw / 2, my = y + sh * .42;
        q.beginPath(); q.arc(mx - r * .85, my, r, 0, TAU); q.arc(mx + r * .85, my, r, 0, TAU);
        q.moveTo(mx - r * 1.8, my + r * .3); q.lineTo(mx, my + r * 2.7); q.lineTo(mx + r * 1.8, my + r * .3); q.fill();
      } else q.fillText(RAMPS[ramp][l][v], x + sw / 2, y + sh * .53);
      q.restore();
    }
  });
}

function put(px, py, z, color, level, owner, variant) {
  const c = floor(px / cw), r = floor(py / ch);
  if (c < 0 || r < 0 || c >= cols || r >= rows) return;
  const k = r * cols + c;
  if (z <= depth[k]) return;
  depth[k] = z; who[k] = owner;
  tint[k] = (color * LEVELS + (level < 0 ? 0 : level >= LEVELS ? LEVELS - 1 : level | 0)) * 2 + variant;
}

/* ---------- sky ---------- */

const stars = Array.from({ length: 110 }, () => ({ x: rnd(), y: rnd(), b: rnd(), s: .4 + rnd() * 1.6 }));
const hearts = Array.from({ length: 13 }, () => ({ x: rnd(), y: rnd(), s: .012 + rnd() * .02, w: rnd() * TAU }));
let bursts = [];
function firework(x, y, delay = 0, quiet = false) {
  const color = SPARKS[floor(Math.random() * SPARKS.length)], two = SPARKS[floor(Math.random() * SPARKS.length)];
  const size = (.75 + Math.random() * .5) * unit * 1.05;
  bursts.push({ x, y, t: -delay - .55, color, two, quiet, rang: false,
    dots: Array.from({ length: 84 }, (_, i) => {
      const u = 1 - 2 * (i + .5) / 84, a = i * 2.39996, k = Math.sqrt(1 - u * u), v = size * (.92 + Math.random() * .16);
      return [k * cos(a) * v, u * v, Math.random()];
    }) });
}
function drawSky(dt) {
  for (const s of stars) {
    const b = s.b * .55 + .45 * (.5 + .5 * sin(clock * s.s + s.b * 40));
    put(s.x * W, s.y * floorY, -90, STAR, b * 6.5, -1, s.b > .5 ? 1 : 0);
  }
  if (stage === 'bouquet') for (const h of hearts) {
    h.y += h.s * dt; if (h.y > 1.02) h.y = -.02;
    put((h.x + .02 * sin(clock * .7 + h.w)) * W, h.y * floorY, -80, HEART, 3 + h.w % 3, -1, 0);
  }
  for (const b of bursts) {
    b.t += dt;
    if (b.t < -.55) continue;
    if (b.t < 0) {
      const k = 1 + b.t / .55, y = H + (b.y - H) * (1 - (1 - k) ** 2);
      for (let i = 0; i < 5; i++) put(b.x + sin(k * 9) * 2, y + i * ch * 1.3, -50, b.color, 6 - i * 1.2, -1, 0);
      continue;
    }
    if (!b.rang) { b.rang = true; if (!b.quiet) Music.boom(); }
    for (const [dx, dy, l] of b.dots) for (let i = 0; i < 4; i++) {
      const t = b.t - i * .055; if (t < 0) break;
      const r = (1 - Math.exp(-3.1 * t)) * .5, fade = 7.4 - b.t * (3.4 + l * 1.5) - i * 1.3;
      if (fade > 0) put(b.x + dx * r, b.y - dy * r + 34 * t * t, -50 - i, i ? b.two : b.color, fade, -1, l > .5 ? 1 : 0);
    }
  }
  bursts = bursts.filter(b => b.t < 2.2);
}

/* ---------- story ---------- */

// start -> year (2026 turns into 2027) -> fly (it bursts and becomes the bouquet) -> bouquet
let stage = 'start', clock = 0, since = 0, yaw = 0, spin = 0, tilt = .16, zoom = 1, lift = 0;
let chosen = -1, dim = 0, dimmed = -1, dragging = false, shown = 0;
const TURN = 2.4, HOLD = 6.2, BLOOM = 5.4;
const cue = new Set();
const once = (name, at, fn) => { if (since >= at && !cue.has(name)) { cue.add(name); fn(); } };

function go(next) { stage = next; since = 0; cue.clear(); }

function begin() {
  if (stage !== 'start') return;
  Music.start();
  $('sound').hidden = false; $('start').hidden = true;
  if (calm) { $('title').classList.add('on'); go('bouquet'); yaw = 0; showWhole(); return; }
  go('year');
}

function story(dt) {
  if (stage === 'year') {
    once('flip', TURN * .75, () => {
      $('title').classList.add('on'); say($('title').textContent);
      for (let i = 0; i < 9; i++)
        firework(W * (.14 + .72 * ((i * .618) % 1)), H * (.2 + .42 * ((i * .37) % 1)), i * .34);
    });
    if (since > HOLD) { go('fly'); Music.boom(); }
  } else if (stage === 'fly' && since > BLOOM) { go('bouquet'); showWhole(); }

  if (stage === 'start' || stage === 'year') {
    yaw = calm ? .25 : sin(clock * .7) * .38;
  } else if (!dragging) {
    if (chosen >= 0 && chosen < 12) {
      let d = (PI / 2 - FACING[chosen][0] - yaw) % TAU;          // shortest way round
      if (d > PI) d -= TAU; if (d < -PI) d += TAU;
      // Once the flower is in front, a drag is left where the finger put it.
      if (!settled) { yaw += d * (1 - Math.exp(-dt * 4)); if (abs(d) < .02) settled = true; }
      else { yaw += spin * dt; if (!calm) yaw += sin(clock * .8) * .0012; }
    } else yaw += ((calm ? 0 : .34) + spin) * dt;
    spin *= Math.exp(-dt * 2.2);
  }
  const ease = 1 - Math.exp(-dt * 3.4), one = chosen >= 0 && chosen < 12;
  tilt += ((stage === 'start' || stage === 'year' ? .06 : one ? FACING[chosen][1] : .16) - tilt) * ease;
  zoom += ((one ? 1.22 : 1) - zoom) * ease;
  lift += ((one ? (chosen === 6 ? .42 : .17) : 0) - lift) * ease;
  dim += ((chosen >= 0 ? 1 : 0) - dim) * ease;
  if (chosen >= 0) dimmed = chosen;
}
let settled = false;

/* ---------- drawing ---------- */

function drawPoints() {
  const cy = cos(yaw), sy = sin(yaw), ct = cos(tilt), st = sin(tilt);
  const S = unit * zoom, asYear = stage === 'start' || stage === 'year', flying = stage === 'fly';
  const turn = stage === 'year' ? smooth((since - .5) / TURN) : stage === 'start' ? 0 : 1;
  const spun = turn * PI * 3, flipC = cos(spun), flipS = sin(spun), after = spun > PI * 1.5;
  const wave = stage === 'start' ? -9 : stage === 'year' ? (since - TURN * .7) * 2.4 - 1.2 : 9;
  const burst = (1 - Math.exp(-2.6 * since)) / 2.6, fall = .2 * since * since, sway = calm ? 0 : sin(clock * 1.1) * .012;
  const veil = dim * 3.1;

  for (let i = 0; i < N; i++) {
    let x, y, z, nx, ny, nz, ao, color, own = OWN[i], cut = 0;
    if (asYear || flying) {
      const s = slot[i], home = (s - 1.5) * SLOT;
      let lx = DX[i], ly = DY[i], lz = DZ[i], fz = FACE[i], fx = fz ? 0 : lx > 0 ? .8 : -.8;
      if (s === 3) {
        if (after) { lx = -EX[i]; ly = EY[i]; lz = -lz; fz = -fz; fx = -fx; }
        const q = lx * flipC + lz * flipS; lz = lz * flipC - lx * flipS; lx = q;
        const m = fx * flipC + fz * flipS; fz = fz * flipC - fx * flipS; fx = m;
      }
      x = home + lx; y = YEAR_Y + ly; z = lz; nx = fx; ny = .2; nz = fz; ao = DA[i];
      color = x < wave ? NEW[clamp(floor((x + 1) * 2), 0, 3)] : OLD;
      if (x > wave - .12 && x < wave) ao = 1.4;
      if (flying) {
        const k = smooth((since - WAIT[i]) / 1.6);
        if (LUCK[i] > .07 + k * 1.1) continue;
        const bx = x + VX[i] * burst * 1.5, by = y + VY[i] * burst * 1.5 - fall * (1 - k), bz = z + VZ[i] * burst;
        x = bx + (X[i] - bx) * k; y = by + (Y[i] - by) * k; z = bz + (Z[i] - bz) * k;
        if (k > .35) { nx = NX[i]; ny = NY[i]; nz = NZ[i]; ao = AO[i]; color = COL[i]; }
        else { ao = 1.1; if (since > .12) color = EMBER + color - NEW[0]; cut = min(3, since * .9) * LUCK[i] * 12 % 3; }
      }
      own = -1;
    } else {
      x = X[i]; y = Y[i]; z = Z[i]; nx = NX[i]; ny = NY[i]; nz = NZ[i]; ao = AO[i]; color = COL[i];
      if (y > -.5) x += sway * (y + .5);
    }
    // turn, then tilt
    const x1 = x * cy - z * sy, z1 = x * sy + z * cy;
    y -= .14;
    const y2 = y * ct - z1 * st, z2 = y * st + z1 * ct;
    const m1 = nx * cy - nz * sy, m3 = nx * sy + nz * cy;
    let vy = ny * ct - m3 * st, vz = ny * st + m3 * ct, vx = m1;
    if (vz < 0) { vx = -vx; vy = -vy; vz = -vz; }
    const persp = 5.2 / (5.2 - z2);
    const lit = max(0, vx * -.36 + vy * .36 + vz * .86);
    let level = ao * (.3 + .8 * lit) * (.86 + .2 * z2) * 7 - cut;
    if (veil && own !== dimmed) level = min(level, 5) - veil;
    const py = midY - (y2 - lift) * S * persp;
    if (py > floorY - 30 && LUCK[i] < (py - floorY + 30) / 40) continue;   // thin out above the words
    put(midX + x1 * S * persp, py, z2, color, level, own, LUCK[i] > .5 ? 1 : 0);
  }
}

const behind = (a, b) => who[a] !== who[b] && depth[b] - depth[a] > .05;
// The candle: a flickering flame, or a little smoke once it is blown out.
let wishedAt = -1;
function drawCandle() {
  if (stage !== 'bouquet') return;
  const cy = cos(yaw), sy = sin(yaw), ct = cos(tilt), st = sin(tilt), S = unit * zoom;
  const dot = (dx, dy, color, level) => {
    const x = CANDLE.x * cy - CANDLE.z * sy + dx, z1 = CANDLE.x * sy + CANDLE.z * cy, y = CANDLE.y + CANDLE.tall + dy - .14;
    const z2 = y * st + z1 * ct + .03, persp = 5.2 / (5.2 - z2);
    put(midX + x * S * persp, midY - (y * ct - z1 * st - lift) * S * persp, z2, color, dimmed === 9 ? level : level - dim * 3.1, 9, 0);
  };
  if (wishedAt < 0) {
    const lean = calm ? 0 : sin(clock * 5.3) * .012 + sin(clock * 11.7) * .008, high = .15 + (calm ? 0 : sin(clock * 8.1) * .015);
    for (let k = 0; k <= 1; k += .06) {
      const w = .042 * sin(PI * (.18 + .82 * k)) ** .8;
      for (let u = -1; u <= 1; u += .25) dot(u * w + lean * k * k * 2, .015 + high * k, k < .5 && abs(u) < .6 ? CORE : FLAME, 6);
    }
  } else {
    const t = clock - wishedAt;
    for (let i = 0; i < 9; i++) {
      const a = t - i * .16;
      if (a > 0 && a < 2.4) dot(sin(a * 4 + i) * .03 * a, .03 + a * .17, SMOKE, 5 - a * 2);
    }
  }
}
function wish() {
  if (chosen !== 9 || wishedAt >= 0) return;
  wishedAt = clock;
  $('wish').hidden = true;
  type($('note'), WISHED); say(WISHED);
  for (let i = 0; i < 7; i++) firework(W * (.15 + .7 * ((i * .618 + .2) % 1)), H * (.14 + .3 * ((i * .37) % 1)), .5 + i * .28);
}

function paint() {
  // Close one-cell gaps inside a shape.
  near.fill(0);
  for (let r = 0; r < rows; r++) for (let c = 1; c < cols - 1; c++) {
    const k = r * cols + c;
    if (depth[k] < -40 && depth[k - 1] > -40 && depth[k + 1] > -40 && abs(depth[k - 1] - depth[k + 1]) < .2) near[k] = 1;
  }
  g.fillStyle = `rgb(${NIGHT})`;
  for (let r = 0, k = 0; r < rows; r++) for (let c = 0; c < cols; c++, k++) {
    let n = near[k] ? tint[k - 1] : depth[k] > -99 ? tint[k] : -1;
    // Darken a flower where another one passes in front, so each keeps its outline.
    if (n >= 0 && c && c < cols - 1 && depth[k] > -40 && (behind(k, k - 1) || behind(k, k + 1))) n -= 2 * min(2, (n >> 1) % LEVELS);
    if (n === drawn[k]) continue;         // only touch what changed since the last frame
    drawn[k] = n;
    if (n < 0) g.fillRect(c * sw, r * sh, sw, sh);
    else g.drawImage(sheet, n % perRow * sw, floor(n / perRow) * sh, sw, sh, c * sw, r * sh, sw, sh);
  }
}

function tick(dt) {
  clock += dt; since += dt;
  story(dt);
  depth.fill(-100); who.fill(-1);
  drawSky(dt);
  drawPoints();
  drawCandle();
  paint();
}
let last = 0;
function loop(now) {
  requestAnimationFrame(loop);
  if (now - last < 30) return;            // about 30 frames a second is plenty, and kinder to a phone
  tick(min(.05, (now - last) / 1000)); last = now;
}

/* ---------- words and buttons ---------- */

const say = text => { $('live').textContent = text; };
let typing;
function type(el, text) {
  clearInterval(typing);
  if (calm) { el.textContent = text; return; }
  const seen = document.createElement('span'), later = document.createElement('span');
  later.className = 'later'; el.replaceChildren(seen, later);
  let n = 0;
  const step = () => { n = min(text.length, n + 1); seen.textContent = text.slice(0, n); later.textContent = text.slice(n); if (n === text.length) clearInterval(typing); };
  step(); typing = setInterval(step, 28);
}
const today = new Date(), startAt = today.getFullYear() === 2027 ? today.getMonth() : 0;
const herDay = today.getMonth() === 9 && today.getDate() === 17;

function showWhole() {
  chosen = -1; $('card').hidden = true; $('whole').hidden = false;
  const words = herDay ? BIRTHDAY_INTRO : INTRO;
  type($('intro'), words); say(words);
}
function choose(m) {
  if (stage !== 'bouquet') return;
  if (m < 0 || m > 12) return showWhole();
  const n = NOTES[m];
  chosen = m; settled = false; spin = 0;
  $('whole').hidden = true; $('card').hidden = false;
  wishedAt = -1; $('wish').hidden = m !== 9;          // the candle is lit again on every visit
  $('month').textContent = n.heading || n.month; $('flower').textContent = n.flower;
  type($('note'), n.note); say(`${n.heading || n.month}, ${n.flower}. ${n.note}`);
  // October needs room for the wish button, so its neighbours are shortened.
  const name = k => m === 9 ? NOTES[k].month.slice(0, 3) : NOTES[k].month;
  $('prev').textContent = m ? `‹ ${name(m - 1)}` : '‹ All of them';
  $('next').textContent = m === 12 ? 'All of them ›' : m === 11 ? 'One more ›' : `${name(m + 1)} ›`;
}
$('title').textContent = herDay ? BIRTHDAY_TITLE : TITLE;
$('wish').onclick = () => { wish(); $('next').focus({ preventScroll: true }); };
$('first').textContent = `Start with ${NOTES[startAt].month}`;
$('go').onclick = begin;
$('first').onclick = () => { choose(startAt); $('next').focus({ preventScroll: true }); };
$('prev').onclick = () => choose(chosen - 1);
$('next').onclick = () => choose(chosen + 1);
$('sound').onclick = () => { $('sound').textContent = Music.toggle() ? 'Sound off' : 'Sound on'; };
addEventListener('keydown', e => {
  if (stage !== 'bouquet') return;
  if (e.key === 'ArrowRight') choose(chosen < 0 ? startAt : chosen + 1);
  if (e.key === 'ArrowLeft' && chosen >= 0) choose(chosen - 1);
  if (e.key === 'Escape') showWhole();
});
document.addEventListener('click', () => Music.wake());
document.addEventListener('visibilitychange', () => Music.pause(document.hidden));

/* ---------- touch ---------- */

let from = null;
canvas.addEventListener('pointerdown', e => {
  from = { x: e.clientX, y: e.clientY, last: e.clientX, at: performance.now(), moved: false };
  canvas.setPointerCapture(e.pointerId);
});
canvas.addEventListener('pointermove', e => {
  if (!from) return;
  if (!from.moved && hypot(e.clientX - from.x, e.clientY - from.y) > 8) { from.moved = true; from.last = e.clientX; }
  if (!from.moved || stage !== 'bouquet') return;
  dragging = settled = true; canvas.classList.add('dragging');
  const now = performance.now(), d = -(e.clientX - from.last) / unit * 1.3;
  yaw += d;
  spin = clamp(d / max(.008, (now - from.at) / 1000), -5, 5);
  from.last = e.clientX; from.at = now;
});
function release(e) {
  if (!from) return;
  const tap = !from.moved && e.type === 'pointerup';
  if (performance.now() - from.at > 90) spin = 0;
  from = null; dragging = false; canvas.classList.remove('dragging');
  if (!tap) return;
  if (stage === 'start') return begin();
  const m = stage === 'bouquet' ? ownerAt(e.clientX, e.clientY) : -2;
  if (m === 9 && chosen === 9) wish();
  else if (m >= 0) choose(m);
  else if (m === -2) firework(e.clientX, e.clientY);   // empty sky
}
canvas.addEventListener('pointerup', release);
canvas.addEventListener('pointercancel', release);

// Month under a finger: the closest flower cell, -1 for leaves and paper, -2 for sky.
function ownerAt(px, py) {
  const c0 = floor(px / cw), r0 = floor(py / ch);
  let best = -2, far = 1e9;
  for (let r = r0 - 2; r <= r0 + 2; r++) for (let c = c0 - 4; c <= c0 + 4; c++) {
    if (r < 0 || c < 0 || r >= rows || c >= cols) continue;
    const k = r * cols + c; if (depth[k] < -40) continue;
    const d = hypot((c - c0) * cw, (r - r0) * ch) + (who[k] < 0 ? 40 : 0);
    if (d < far) { far = d; best = who[k]; }
  }
  return best;
}

addEventListener('resize', resize);
resize();
requestAnimationFrame(loop);
