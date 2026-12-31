// Builds the bouquet as a cloud of points: position, normal, colour, shade, owner.
// Owner 0..11 is the month a flower belongs to, 12 is rue, -1 is everything else.
const TAU = Math.PI * 2;
const { sin, cos, abs, min, max, floor, hypot, PI } = Math;
const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v;
const smooth = v => { v = clamp(v); return v * v * (3 - 2 * v); };

let seed = 2027;
function rnd() {
  seed = seed + 0x6D2B79F5 | 0;
  let t = Math.imul(seed ^ seed >>> 15, 1 | seed);
  t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t;
  return ((t ^ t >>> 14) >>> 0) / 4294967296;
}

// Characters from dark to light, two choices per step.
const RAMPS = {
  petal:  ['.:', ':;', '=+', '*%', '%&', '#%', '@#'],
  leaf:   ['.:', ':;', '-~', '=/', '/v', '%w', '#W'],
  paper:  ['..', ':.', '-:', '==', '=%', '%%', '#%'],
  seedy:  ['.:', 'oc', 'oc', '0o', '80', '08', '@0'],
  spark:  ['..', '.\'', '\'+', '++', '+*', '**', '**'],
  heart:  null,
};
const COLORS = [];
const known = new Map();
function ink(hex, ramp = 'petal') {
  const key = hex + ramp;
  if (!known.has(key)) {
    known.set(key, COLORS.length);
    COLORS.push({ rgb: [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16)), ramp });
  }
  return known.get(key);
}

const DENSITY = 4600;
const P = { x: [], y: [], z: [], nx: [], ny: [], nz: [], c: [], ao: [], own: [] };

const norm = v => { const l = hypot(...v) || 1; return [v[0] / l, v[1] / l, v[2] / l]; };
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];

function frame3(o, dir, scale = 1, roll = 0) {
  const z = norm(dir);
  const x0 = abs(z[1]) > .97 ? [1, 0, 0] : norm(cross([0, 1, 0], z));
  const y0 = cross(z, x0), c = cos(roll), s = sin(roll);
  const x = x0.map((v, i) => v * c + y0[i] * s);
  const y = y0.map((v, i) => v * c - x0[i] * s);
  return (a, b, d) => [0, 1, 2].map(i => o[i] + scale * (x[i] * a + y[i] * b + z[i] * d));
}
const WORLD = (a, b, d) => [a, b, d];

// Spread points evenly over a surface fn(s,t) with s,t in 0..1.
function surf(place, fn, paint, own, density = DENSITY) {
  const e = 1e-3;
  const at = (s, t) => place(...fn(s, t));
  const patch = (s, t) => {
    const s1 = s > .5 ? s - e : s, t1 = t > .5 ? t - e : t;
    const p = at(s1, t1), a = at(s1 + e, t1), b = at(s1, t1 + e);
    const n = cross([a[0] - p[0], a[1] - p[1], a[2] - p[2]], [b[0] - p[0], b[1] - p[1], b[2] - p[2]]);
    return [p, n, hypot(...n) / (e * e)];
  };
  let peak = 0;
  for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) peak = max(peak, patch((i + .5) / 9, (j + .5) / 9)[2]);
  const tries = Math.ceil(peak * density), s0 = rnd(), t0 = rnd();
  for (let i = 0; i < tries; i++) {
    const s = (s0 + i * .7548776662) % 1, t = (t0 + i * .5698402910) % 1;
    const [p, n, area] = patch(s, t);
    if (rnd() * peak > area) continue;
    const [c, ao] = paint(s, t), l = hypot(...n) || 1;
    P.x.push(p[0]); P.y.push(p[1]); P.z.push(p[2]);
    P.nx.push(n[0] / l); P.ny.push(n[1] / l); P.nz.push(n[2] / l);
    P.c.push(c); P.ao.push(ao); P.own.push(own);
  }
}

// One petal lying along angle `a`, rising towards the viewer by `cup`.
function petal(place, a, o, paint, own) {
  const { len, wid, r0 = .08, cup = .1, z0 = 0, tip = 1, fold = .25 } = o;
  const ca = cos(a), sa = sin(a);
  surf(place, (s, t) => {
    const r = r0 + len * s, v = t * 2 - 1;
    const w = wid * sin(PI * (.1 + .86 * s ** tip)) ** .7;
    return [ca * r - sa * v * w, sa * r + ca * v * w, z0 + cup * s * s + fold * v * v * w];
  }, (s, t) => paint(s, t * 2 - 1), own);
}
function dome(place, r, h, z0, color, own, ao = 1) {
  surf(place, (s, t) => [r * s * cos(TAU * t), r * s * sin(TAU * t), z0 + h * (1 - s * s)],
    s => [color, ao * (1 - .35 * s)], own);
}
// A round ruffled layer, used for the many-petalled flowers.
function ruffle(place, R, o, paint, own) {
  const { z0, rise, waves, amp, turn } = o;
  surf(place, (s, t) => {
    const a = TAU * t, r = R * (.12 + .88 * s) * (1 + .05 * s * sin(waves * a + turn));
    return [r * cos(a), r * sin(a), z0 + rise * s * s + amp * s * s * sin(waves * 1.5 * a + turn * 2)];
  }, paint, own);
}
function stalk(p, r, color, own, ao = .9) {
  surf(WORLD, (s, t) => {
    const q = p(s), a = TAU * t;
    return [q[0] + r * cos(a), q[1], q[2] + r * sin(a)];
  }, () => [color, ao], own);
}

const FLOWERS = {
  carnation(f, own) {
    const deep = ink('#f0608f'), pale = ink('#ffd0df'), mid = ink('#ff94b5');
    for (let k = 0; k < 5; k++)
      ruffle(f, 1 - .18 * k, { z0: .13 * k, rise: .1 + .07 * k, waves: 8 - k, amp: .09, turn: k * 1.7 },
        s => s > .84 ? [pale, 1.05] : s > .5 ? [mid, .5 + .4 * s] : [deep, .4 + .4 * s], own);
  },
  violet(f, own) {
    const main = ink('#8a5cf0'), dark = ink('#5b34c4'), white = ink('#efe6ff'), gold = ink('#ffc933', 'seedy');
    for (const [a, len, wid] of [[1.0, .85, .42], [2.14, .85, .42], [-.15, .75, .36], [3.29, .75, .36], [-PI / 2, .95, .5]])
      petal(f, a, { len, wid, cup: .12, tip: 1.3 },
        (s, v) => s < .2 ? [white, .95] : s < .55 && abs(sin(v * 7)) > .8 ? [dark, .8] : [main, .7 + .35 * s], own);
    dome(f, .13, .12, .06, gold, own);
  },
  daffodil(f, own) {
    const main = ink('#ffdc4a'), pale = ink('#fff0a0'), cup = ink('#ff9320'), lip = ink('#ffb84d');
    for (let i = 0; i < 6; i++)
      petal(f, i * TAU / 6 + .2, { len: .95, wid: .33, cup: i % 2 ? .02 : .14 },
        (s, v) => [s > .75 ? pale : main, .62 + .4 * s - (abs(v) < .1 ? .16 : 0)], own);
    surf(f, (s, t) => {
      const a = TAU * t, r = .25 + .17 * s ** 3 * (1 + .14 * sin(9 * a));
      return [r * cos(a), r * sin(a), .05 + .55 * s];
    }, s => s > .82 ? [lip, 1.1] : [cup, .5 + .45 * s], own);
    dome(f, .24, .04, .14, ink('#d8660c'), own, .6);
  },
  daisy(f, own) {
    const white = ink('#fffaf2'), shade = ink('#d9cfe6');
    for (let i = 0; i < 15; i++)
      petal(f, i * TAU / 15, { len: .82, wid: .15, r0: .2, cup: i % 2 ? .04 : .12 },
        (s, v) => abs(v) > .82 ? [shade, .6] : [white, .7 + .35 * s], own);
    dome(f, .3, .2, .06, ink('#ffc21f', 'seedy'), own, 1.05);
  },
  rose(f, own) {
    const main = ink('#e0244c'), dark = ink('#a3123a'), edge = ink('#ff7d92');
    const R = [1, .82, .63, .44, .25], rise = [.12, .34, .52, .62, .66];
    R.forEach((r, k) => surf(f, (s, t) => {
      const a = TAU * t, lobe = abs(sin(2.5 * a + k * 1.25)) ** .5;
      const q = r * (.3 + .7 * s ** .7) * (.88 + .12 * lobe);
      return [q * cos(a), q * sin(a), rise[k] * s - .16 * (k < 2) * s ** 5 + .06 * lobe * s];
    }, (s, t) => {
      const seam = abs(sin(2.5 * TAU * t + k * 1.25)) < .16;
      return s > .86 && !seam ? [edge, 1.05] : s > .45 && !seam ? [main, .45 + .5 * s] : [dark, .3 + .45 * s];
    }, own));
    dome(f, .1, .1, .5, edge, own);
  },
  poppy(f, own) {
    const main = ink('#ff4b2b'), edge = ink('#ff8a5c'), dark = ink('#5a1440');
    for (let i = 0; i < 4; i++)
      petal(f, i * TAU / 4 + .4, { len: .92, wid: .74, r0: .04, cup: i % 2 ? .3 : .46, tip: 1.5, fold: .06 },
        (s, v) => s < .26 ? [dark, .9] : s > .88 ? [edge, 1] : [main, .55 + .42 * s - (abs(sin(v * 9)) > .93 ? .15 : 0)], own);
    dome(f, .17, .22, .06, ink('#c9dd7c', 'seedy'), own);
    for (let i = 0; i < 14; i++) {
      const a = i * TAU / 14;
      dome((x, y, z) => f(x + .27 * cos(a), y + .27 * sin(a), z), .035, .03, .2, ink('#ffd27a', 'seedy'), own);
    }
  },
  aster(f, own) {
    const main = ink('#a98bff'), pale = ink('#dccfff');
    for (let k = 0; k < 2; k++) for (let i = 0; i < 17; i++)
      petal(f, (i + k * .5) * TAU / 17, { len: .8 - .16 * k, wid: .085, r0: .18, cup: .03 + .16 * k, z0: .05 * k },
        s => s > .7 ? [pale, 1.02] : [main, .5 + .5 * s], own);
    dome(f, .25, .16, .1, ink('#ffb52e', 'seedy'), own, 1.05);
  },
  marigold(f, own) {
    const deep = ink('#e8640a'), main = ink('#ff9416'), edge = ink('#ffc94a');
    for (let k = 0; k < 6; k++)
      ruffle(f, 1 - .155 * k, { z0: .12 * k, rise: .1, waves: 13 - k, amp: .07, turn: k * 2.3 },
        s => s > .84 ? [edge, 1.05] : s > .6 ? [main, .72] : [deep, .5], own);
  },
  chrysanthemum(f, own) {
    const white = ink('#fff4ea'), blush = ink('#ffc2c9'), base = ink('#d97f93');
    [[17, .92, .04], [15, .8, .26], [12, .64, .44], [9, .46, .56], [6, .28, .62]].forEach(([n, len, cup], k) => {
      for (let i = 0; i < n; i++)
        petal(f, (i + k * .5) * TAU / n, { len, wid: .125, r0: .05, cup, z0: .07 * k },
          s => s > .62 ? [white, 1.02] : s > .34 ? [blush, .75] : [base, .45], own);
    });
  },
  narcissus(f, own) {
    const white = ink('#fffdf4'), cream = ink('#efe3c8');
    for (let i = 0; i < 6; i++)
      petal(f, i * TAU / 6 + .5, { len: .92, wid: .36, cup: i % 2 ? .02 : .14 },
        (s, v) => abs(v) < .1 ? [cream, .7] : [white, .66 + .38 * s], own);
    surf(f, (s, t) => {
      const a = TAU * t, r = .17 + .15 * s * (1 + .1 * sin(8 * a));
      return [r * cos(a), r * sin(a), .06 + .2 * s];
    }, s => s > .7 ? [ink('#ff7a2e'), 1] : [ink('#ffc21f'), .8], own);
    dome(f, .18, .03, .1, ink('#e8a010', 'seedy'), own, .8);
  },
};

function lilyOfTheValley(az, own) {
  const out = [cos(az), 0, sin(az)], side = [-out[2], 0, out[0]];
  const white = ink('#f7fff4'), rim = ink('#cfe8d0'), green = ink('#7cc47a', 'leaf');
  for (let j = -1; j <= 1; j++) {
    const curve = s => [0, 1, 2].map(i =>
      out[i] * (.3 + .1 * s + .3 * s * s) + side[i] * j * (.05 + .17 * s) + (i === 1 ? .5 + (.52 - .06 * abs(j)) * sin(s * 1.75) : 0));
    stalk(curve, .011, green, own);
    for (let b = 0; b < 6; b++) {
      const q = curve(.42 + b * .115), size = .068 - b * .005, lean = (b % 2 ? 1 : -1) * .035;
      const o = q.map((v, i) => v + side[i] * lean + out[i] * .02);
      surf(WORLD, (s, t) => {
        const a = TAU * t, r = size * (sin(min(1, s * 1.15) * PI / 2) + (s > .8 ? (s - .8) * 1.4 : 0));
        return [o[0] + r * cos(a), o[1] - s * size * 1.7, o[2] + r * sin(a)];
      }, s => s > .82 ? [rim, .8] : [white, 1.05], own);
    }
  }
  for (const k of [-1, 1]) leaf(out.map((v, i) => v * .3 + side[i] * k * .1 + (i === 1 ? .5 : 0)),
    [out[0] * .35 + side[0] * k * .4, 1, out[2] * .35 + side[2] * k * .4], .48, .085, own);
}

function larkspur(own) {
  const blues = ['#4d6dff', '#6f7dff', '#8f86ff', '#b5a5ff'].map(h => ink(h)), eye = ink('#ffffff');
  for (const [az, lean, tall] of [[.3, .05, .86], [2.3, .2, .72], [4.4, .19, .76]]) {
    const curve = s => [cos(az) * (.05 + lean * s), .5 + tall * s, sin(az) * (.05 + lean * s)];
    stalk(curve, .012, ink('#5da765', 'leaf'), own);
    const n = 24;
    for (let i = 0; i < n; i++) {
      const s = .22 + .78 * i / n, a = i * 2.4, q = curve(s), size = .1 * (1 - .62 * i / n);
      const o = [q[0] + cos(a) * size * .75, q[1], q[2] + sin(a) * size * .75];
      const f = frame3(o, [cos(a), .3, sin(a)], size, a);
      for (let p = 0; p < 5; p++)
        petal(f, p * TAU / 5, { len: .9, wid: .4, cup: .2 }, u => u < .2 ? [eye, 1] : [blues[min(3, floor(s * 4))], .6 + .45 * u], own);
    }
  }
}

function leaf(o, dir, len, wid, own = -1) {
  const a = ink('#4fa35d', 'leaf'), b = ink('#9ad48f', 'leaf'), d = norm(dir);
  const f = frame3(o, cross(d, norm(cross([0, 1, 0], d))), 1);
  // The frame's y axis runs along the leaf once z is square to it.
  surf(f, (s, t) => {
    const v = t * 2 - 1, w = wid * sin(PI * s ** .8) ** .9;
    return [v * w, -len * s, .22 * len * s * s + .3 * abs(v) * w];
  }, (s, t) => abs(t - .5) < .07 ? [b, .95] : [a, .5 + .4 * s], own);
}

function rueSprig(az, el, reach) {
  const out = [cos(az) * cos(el), sin(el), sin(az) * cos(el)];
  const green = ink('#6fae9c', 'leaf'), gold = ink('#ffe84f'), heart = ink('#9fbf3a', 'seedy');
  const tip = out.map((v, i) => v * reach + (i === 1 ? .12 : 0));
  stalk(s => tip.map((v, i) => v * (.5 + .5 * s) + (i === 1 ? .06 * (1 - s) : 0)), .01, green, 12);
  const f = frame3(tip, out);
  [[0, 0, .04], [.08, .03, 0], [-.07, .05, 0], [.01, -.08, 0]].forEach(([x, y, z], i) => {
    const g = frame3(f(x, y, z), out, i ? .04 : .046, i);
    for (let p = 0; p < 4; p++) petal(g, p * TAU / 4, { len: .95, wid: .42, cup: .2 }, () => [gold, 1.12], 12);
    dome(g, .28, .2, .1, heart, 12);
  });
  for (let i = 0; i < 5; i++) {
    const a = i * TAU / 5 + az, r = .12;
    const g = frame3(f(r * cos(a), r * sin(a), -.07), out, .05, a);
    petal(g, 0, { len: 1, wid: .5, r0: 0, tip: 1.3 }, () => [green, .85], 12);
  }
}

function paper() {
  const pink = ink('#ff9dbb', 'paper'), rim = ink('#ffe9f0', 'paper'), under = ink('#d9628c', 'paper');
  for (const [grow, turn, lift, main] of [[1, 0, 0, pink], [1.09, .45, .07, under]])
    surf(WORLD, (s, t) => {
      const a = TAU * t, r = (.07 + .56 * s ** .9) * grow * (1 + .035 * s * sin(14 * a));
      return [r * cos(a), -.62 + (.6 + lift) * s + .075 * s ** 4 * abs(sin(3.5 * (a + turn))), r * sin(a)];
    }, (s, t) => [s > .93 ? rim : main, (1 + .25 * s) * (1 + .24 * sin(14 * TAU * t))], -1);

  const silk = ink('#fff1f5', 'paper'), fold = ink('#e9a9be', 'paper');
  surf(WORLD, (s, t) => [.095 * cos(TAU * t), -.66 + .085 * s, .095 * sin(TAU * t)], () => [silk, 1.3], -1);
  for (const face of [1, -1]) for (const k of [1, -1]) {
    surf(WORLD, (s, t) => [k * .29 * s, -.6 + .06 * s + (t - .5) * .21 * sin(PI * s ** .75), face * (.11 + .06 * sin(PI * s))],
      (s, t) => abs(t - .5) < .2 ? [fold, .8] : [silk, 1.25], -1);
    surf(WORLD, (s, t) => [k * (.02 + .17 * s) + (t - .5) * .075, -.62 - .33 * s, face * (.12 + .05 * sin(5 * s))],
      s => [silk, 1.25 - .2 * s], -1);
  }
  for (let i = 0; i < 15; i++) {
    const a = i * 2.4, r = .045 + .035 * (i % 3), end = -1.02 - .08 * rnd();
    stalk(s => [cos(a) * r * (.7 + 1.9 * s), -.62 + (end + .62) * s, sin(a) * r * (.7 + 1.9 * s)], .017,
      ink(i % 2 ? '#5fb068' : '#3f8f55', 'leaf'), -1);
  }
}

// Where each month sits: [name, azimuth step, elevation, size]
const PLACES = {
  0:  ['carnation', 0, .16, .3],      5: ['rose', 1, .16, .3],
  2:  ['daffodil', 2, .16, .31],      8: ['aster', 3, .16, .31],
  9:  ['marigold', 4, .16, .29],     10: ['chrysanthemum', 5, .16, .31],
  1:  ['violet', 1.5, .86, .25],      3: ['daisy', .3, .86, .27],
  7:  ['poppy', 3.9, .86, .27],      11: ['narcissus', 2.7, .86, .27],
};
// Azimuth and tilt used to bring a month to the front.
const FACING = Array.from({ length: 13 }, () => [0, .16]);

// The birthday candle stands in October's marigold; the scene lights it.
const CANDLE = (([, step], r) => ({ x: cos(step * TAU / 6) * r, z: sin(step * TAU / 6) * r, y: .2, tall: .3 }))(PLACES[9], .82);
function candle() {
  const wax = ink('#fff6f0', 'paper'), stripe = ink('#ff6f9c', 'paper'), { x, y, z, tall } = CANDLE;
  surf(WORLD, (s, t) => [x + .036 * cos(TAU * t), y + tall * s, z + .036 * sin(TAU * t)],
    (s, t) => [(s * 3.2 + t) % 1 < .4 ? stripe : wax, 1.3], 9, DENSITY * 1.5);
}

(function build() {
  paper();
  // Dark heart of the bouquet, so nothing shows through.
  surf(WORLD, (s, t) => {
    const a = TAU * t, e = -.25 + s * 1.8;
    return [.44 * cos(e) * cos(a), .14 + .44 * sin(e), .44 * cos(e) * sin(a)];
  }, () => [ink('#2f6b45', 'leaf'), .5], -1, DENSITY * .7);

  for (const m in PLACES) {
    const [name, step, el, size] = PLACES[m], az = step * TAU / 6;
    const out = [cos(az) * cos(el), sin(el), sin(az) * cos(el)];
    const reach = el < .5 ? .64 : .56;
    FLOWERS[name](frame3([out[0] * reach, .14 + out[1] * reach, out[2] * reach], out, size, rnd()), +m);
    FACING[m] = [az, el < .5 ? .2 : .52];
  }
  lilyOfTheValley(4.95 * TAU / 6, 4); FACING[4] = [4.95 * TAU / 6, .12];
  larkspur(6); FACING[6] = [.3, .06];

  for (let i = 0; i < 6; i++) rueSprig((i + .5) * TAU / 6, .4, .74);
  for (let i = 0; i < 5; i++) rueSprig((i * 1.2 + .95) * TAU / 6, 1.02, .76);
  for (let i = 0; i < 12; i++) {
    const a = (i + .25) * TAU / 12;
    leaf([cos(a) * .45, i % 2 ? -.02 : .1, sin(a) * .45], [cos(a), i % 2 ? .12 : .5, sin(a)], .44, .1);
  }
  candle();
})();
