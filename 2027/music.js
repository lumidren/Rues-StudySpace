// Auld Lang Syne (traditional) on a small synthesised music box.
const Music = (() => {
  let ctx, out, on = true, timer, nextAt = 0, step = 0;
  const BEAT = 0.68;
  // [semitones from F, beats]
  const VERSE = [[-5,1],[0,1.5],[0,.5],[0,1],[4,1],[2,1.5],[0,.5],[2,1],[4,1],[0,1.5],[0,.5],[4,1],[7,1],[9,3],
                 [9,1],[7,1.5],[4,.5],[4,1],[0,1],[2,1.5],[0,.5],[2,1],[4,1],[0,1.5],[-3,.5],[-3,1],[-5,1],[0,3]];
  const CHORUS = [[9,1],[7,1.5],[4,.5],[4,1],[0,1],[2,1.5],[0,.5],[2,1],[9,1],[7,1.5],[4,.5],[4,1],[7,1],[9,3],
                  [9,1],[7,1.5],[4,.5],[4,1],[0,1],[2,1.5],[0,.5],[2,1],[4,1],[0,1.5],[-3,.5],[-3,1],[-5,1],[0,3]];
  const F = [0,4,7], C = [-5,-1,2], B = [-7,-3,0], D = [-3,0,4];
  const CHORDS = [F,C,F,B,F,C,D,F];
  const EVENTS = [];
  let LENGTH = 0;
  for (const part of [VERSE, CHORUS]) {
    const from = LENGTH;
    let t = from;
    for (const [n, d] of part) { EVENTS.push([t, n + 12, .5]); t += d; }
    CHORDS.forEach((c, bar) => {
      const b = from + 1 + bar * 4;
      EVENTS.push([b, c[0] - 12, .3], [b + 1, c[1], .13], [b + 2, c[2], .15], [b + 3, c[1], .11]);
    });
    LENGTH = t;
  }
  LENGTH += 4;
  EVENTS.sort((a, b) => a[0] - b[0]);

  function pluck(at, semi, vol) {
    const f = 349.23 * 2 ** (semi / 12);
    for (const [mul, gain, len] of [[1, 1, 2.4], [2, .22, 1.1], [5.4, .09, .22]]) {
      const o = ctx.createOscillator(), g = ctx.createGain();
      o.frequency.value = f * mul;
      g.gain.setValueAtTime(0, at);
      g.gain.linearRampToValueAtTime(vol * gain, at + .006);
      g.gain.exponentialRampToValueAtTime(.0001, at + len);
      o.connect(g).connect(out);
      o.start(at); o.stop(at + len + .05);
    }
  }
  function schedule() {
    while (nextAt + EVENTS[step][0] * BEAT < ctx.currentTime + .6) {
      const [b, n, v] = EVENTS[step];
      pluck(Math.max(ctx.currentTime, nextAt + b * BEAT), n, v);
      if (++step === EVENTS.length) { step = 0; nextAt += LENGTH * BEAT; }
    }
  }
  return {
    start() {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC || ctx) return;
      ctx = new AC();
      out = ctx.createGain();
      out.gain.value = .34;
      const echo = ctx.createDelay(1), back = ctx.createGain(), wet = ctx.createGain();
      echo.delayTime.value = .31; back.gain.value = .33; wet.gain.value = .3;
      out.connect(ctx.destination);
      out.connect(echo); echo.connect(back).connect(echo); echo.connect(wet).connect(ctx.destination);
      ctx.resume();
      nextAt = ctx.currentTime + .5;
      timer = setInterval(schedule, 200);
    },
    boom() {
      if (!ctx || !on || ctx.state !== 'running') return;
      const len = .9, buf = ctx.createBuffer(1, ctx.sampleRate * len, ctx.sampleRate), d = buf.getChannelData(0);
      for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.exp(-i / d.length * 7);
      const s = ctx.createBufferSource(), low = ctx.createBiquadFilter(), g = ctx.createGain();
      s.buffer = buf; low.type = 'lowpass'; low.frequency.value = 420; g.gain.value = .22;
      s.connect(low).connect(g).connect(ctx.destination); s.start();
    },
    // Some phones only allow sound after a full click, so try again on the next one.
    wake() { if (ctx && on && ctx.state !== 'running') ctx.resume(); },
    toggle() { on = !on; if (ctx) on ? ctx.resume() : ctx.suspend(); return on; },
    pause(hidden) { if (ctx && on) hidden ? ctx.suspend() : ctx.resume(); },
  };
})();
