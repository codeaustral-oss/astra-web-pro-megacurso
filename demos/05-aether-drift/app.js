(() => {
  'use strict';

  const $ = (id) => document.getElementById(id);
  const game = $('game'),
    canvas = /** @type {HTMLCanvasElement} */ ($('world')),
    ctx = canvas.getContext('2d', { alpha: false });
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const TAU = 2 * Math.PI,
    sin = Math.sin,
    cos = Math.cos;
  const clamp = (n, lo, hi) => Math.max(lo, Math.min(n, hi));
  const mix = (a, b, t) => a + (b - a) * t;
  const ease = (t) => t * t * (3 - 2 * t);
  const mod = (v, n) => ((v % n) + n) % n;
  const storeKey = 'aether-drift:v1';
  const upgrades = {
    engine: ['Propulsor', 'Aumenta la duración del boost un 35 % por nivel.', [10, 25, 55]],
    magnet: ['Imán', 'Atrae fragmentos desde más lejos en cada nivel.', [8, 20, 45]],
    shield: ['Escudo', 'Absorbe un golpe por nivel en cada vuelo.', [15, 35, 70]],
  };
  const letters = /^[A-ZÁÉÍÓÚÜÑ]{3}$/;
  const integer = (n) => (Number.isSafeInteger(n) && n >= 0 ? n : 0);
  const order = (a, b) => b.score - a.score;
  let local = true;
  function readData() {
    let saved = {};
    try {
      saved = JSON.parse(localStorage.getItem(storeKey)) || {};
    } catch {
      local = false;
    }
    const data = {
      fragments: integer(saved.fragments),
      best: integer(saved.best),
      muted: saved.muted === true,
      leaderboard: Array.isArray(saved.leaderboard)
        ? saved.leaderboard
            .filter((r) => r && typeof r.name === 'string' && letters.test(r.name) && integer(r.score))
            .sort(order)
            .slice(0, 5)
        : [],
      upgrades: {},
    };
    for (const key in upgrades) data.upgrades[key] = Math.min(3, integer(saved.upgrades?.[key]));
    data.best = Math.max(data.best, data.leaderboard[0]?.score || 0);
    return data;
  }
  const data = readData();
  const state = {
    mode: 'title',
    autopilot: false,
    score: 0,
    distance: 0,
    multiplier: 1,
    energy: 100,
    shields: 0,
    boosting: false,
    y: 0.5,
    vy: 0,
    speed: 0,
    get fragments() {
      return data.fragments;
    },
  };
  let dirty = false;
  function save() {
    try {
      localStorage.setItem(storeKey, JSON.stringify(data));
      local = true;
    } catch {
      local = false;
    }
    dirty = false;
  }

  // The audio graph is unlocked by a trusted gesture. All voices share a muted master.
  let ac, master, hum, tone, filter, noise;
  function unlock() {
    const Audio = window.AudioContext || Reflect.get(window, 'webkitAudioContext');
    if (!Audio) return;
    if (!ac) {
      ac = new Audio();
      master = ac.createGain();
      master.gain.value = data.muted ? 0 : 0.43;
      master.connect(ac.destination);
      hum = ac.createGain();
      hum.gain.value = 0;
      filter = ac.createBiquadFilter();
      tone = ac.createOscillator();
      tone.type = 'sawtooth';
      tone.connect(filter).connect(hum).connect(master);
      tone.start();
      noise = ac.createBuffer(1, ac.sampleRate, ac.sampleRate);
      const samples = noise.getChannelData(0);
      for (let i = 0; i < samples.length; i++) samples[i] = Math.random() * 2 - 1;
    }
    if (ac.state === 'suspended') ac.resume().catch(() => {});
  }
  function engineSound() {
    if (!ac) return;
    const t = ac.currentTime;
    const flying = state.mode === 'playing' && !document.hidden;
    hum.gain.setTargetAtTime(flying ? 0.114 : 0, t, 0.08);
    tone.frequency.setTargetAtTime(35 + state.speed * 53, t, 0.12);
    filter.frequency.setTargetAtTime(100 + state.speed * 290, t, 0.1);
  }
  const notes = [523.25, 659.25, 783.99, 1046.5, 1318.51];
  function effect(kind) {
    if (!ac || data.muted || state.mode !== 'playing') return;
    const start = ac.currentTime;
    const count = kind === 'ring' ? 1 + state.multiplier / 2 : 1;
    for (let i = 0; i < count; i++) {
      const t = start + i * 0.068;
      const v = ac.createGain();
      let voice;
      if (kind === 'boost') {
        voice = ac.createBufferSource();
        voice.buffer = noise;
        const band = ac.createBiquadFilter();
        band.type = 'bandpass';
        band.frequency.setValueAtTime(240, t);
        band.frequency.exponentialRampToValueAtTime(2600, t + 0.25);
        voice.connect(band).connect(v);
      } else {
        voice = ac.createOscillator();
        voice.frequency.value = kind === 'ring' ? notes[i] : 1480;
        if (kind === 'hit') {
          voice.type = 'triangle';
          voice.frequency.setValueAtTime(156, t);
          voice.frequency.exponentialRampToValueAtTime(27, t + 0.35);
        }
        voice.connect(v);
      }
      const length = kind === 'coin' ? 0.12 : 0.64;
      v.connect(master);
      v.gain.setValueAtTime(0, t);
      v.gain.linearRampToValueAtTime(kind === 'hit' ? 0.96 : kind === 'coin' ? 0.067 : 0.24, t + 0.01);
      v.gain.exponentialRampToValueAtTime(0.0001, t + length);
      voice.start(t);
      voice.stop(t + length);
    }
  }

  // Landscape plates are painted at resize time. Their edges repeat in world space.
  let W, H, dpr, portrait, unit, sx, sy, radius, sky, haze, cliffs, mountains, mesas, dunes, floor, hoop;
  let seed,
    time = 0,
    scroll = 0,
    flash = 0,
    shake = 0;
  let ground, goldTrail, boostTrail, goldJet, boostJet;
  function ribbon(accent, tip) {
    const g = ctx.createLinearGradient(-1, 0, 0, 0);
    g.addColorStop(0, accent + '00');
    g.addColorStop(0.68, accent);
    g.addColorStop(1, tip);
    return g;
  }
  const stars = [],
    rocks = [],
    sand = [];
  function random() {
    seed = (Math.imul(1664525, seed) + 1013904223) >>> 0;
    return seed / 4294967296;
  }
  function plate(w, h, ratio, paint) {
    const tile = document.createElement('canvas');
    tile.width = Math.ceil(w * ratio);
    tile.height = Math.ceil(h * ratio);
    const c = tile.getContext('2d');
    c.scale(tile.width / w, tile.height / h);
    paint(c);
    return tile;
  }
  function fill(c, color, ...points) {
    c.fillStyle = color;
    c.beginPath();
    c.moveTo(points[0], points[1]);
    for (let i = 2; i < points.length; i += 2) c.lineTo(points[i], points[i + 1]);
    c.closePath();
    c.fill();
  }
  function gradient(c, y, end, ...stops) {
    const g = c.createLinearGradient(0, y, 0, end);
    for (let i = 0; i < stops.length; i += 2) g.addColorStop(stops[i], stops[i + 1]);
    return g;
  }
  function glow(c, x, y, r, color, mid) {
    const g = c.createRadialGradient(x, y, 0, x, y, r);
    g.addColorStop(0, color);
    if (mid) g.addColorStop(0.55, mid);
    g.addColorStop(1, 'rgba(255,90,54,0)');
    c.fillStyle = g;
    c.fillRect(x - r, y - r, 2 * r, 2 * r);
  }
  function atmosphere(c) {
    c.fillStyle = gradient(
      c,
      0,
      H,
      0,
      '#0b1023',
      0.13,
      '#242048',
      0.27,
      '#57316b',
      0.38,
      '#a24371',
      0.49,
      '#ef5b58',
      0.59,
      '#ff803f',
      0.69,
      '#ffb45d',
      0.84,
      '#c4575a',
      1,
      '#301d47',
    );
    c.fillRect(0, 0, W, H);
    glow(c, sx, sy, radius * 2.8, '#ff8b26', '#ff633555');
    glow(c, sx, sy, radius * 1.36, '#ffdf68', '#ff9a34d9');
    // Negative bands widen as the disk meets the desert.
    c.save();
    c.beginPath();
    c.arc(sx, sy, radius, 0, TAU);
    c.clip();
    c.fillStyle = gradient(
      c,
      sy - radius,
      sy + radius,
      0,
      '#fffac6',
      0.32,
      '#ffdc75',
      0.63,
      '#ffab43',
      1,
      '#ff6535',
    );
    const bands = [
      -1, -0.17, -0.154, 0.008, 0.035, 0.175, 0.217, 0.334, 0.39, 0.49, 0.556, 0.638, 0.715, 0.782, 0.87, 0.92,
    ];
    for (let i = 0; i < bands.length; i += 2) {
      c.fillRect(sx - radius, sy + bands[i] * radius, 2 * radius, (bands[i + 1] - bands[i]) * radius);
    }
    c.restore();
    // Wind-sheared, broken ribbons of cloud and distant meteors.
    for (let i = 0; i < 28; i++) {
      const x = random() * W,
        y = (0.235 + random() * 0.345) * H;
      if (Math.abs(sx - x) < radius * 0.84) continue;
      const w = (0.038 + random() * 0.21) * W,
        h = random() * H * 0.011;
      c.save();
      c.translate(x, y);
      c.transform(1, -0.04, 0, 1, 0, 0);
      fill(
        c,
        y < 0.36 * H ? '#df77ab26' : '#ffa57644',
        -w,
        0,
        -0.23 * w,
        -h,
        0.13 * w,
        -0.85 * h,
        0.27 * w,
        -0.4 * h,
        w,
        0,
        -0.05 * w,
        0.17 * h,
      );
      fill(c, '#ffb58a48', -0.45 * w, h, 0, h * 0.74, w * 0.44, h * 0.52, 0, h * 1.01);
      c.restore();
    }
    for (const [x, y, l] of [
      [0.59, 0.18, 0.072],
      [0.92, 0.26, 0.04],
      [0.33, 0.12, 0.027],
    ]) {
      const g = c.createLinearGradient(x * W, y * H, (x + l) * W, y * H - 0.29 * l * W);
      g.addColorStop(0, '#ffe6cb9c');
      g.addColorStop(1, '#ffc1a300');
      fill(c, g, x * W, y * H, (x + l) * W, y * H - 0.29 * l * W, x * W + 1, y * H + 1.2);
    }
    // Fine luminance variation softens the large gradients without a per-frame filter.
    for (let i = 0; i < W * H * 0.054; i++) {
      c.fillStyle = i % 2 ? '#fff1c310' : '#1a0d2c0e';
      c.fillRect(random() * W, random() * H * 0.76, 1, 1);
    }
  }

  // Local rock coordinates run from the sunlit edge into the cliff face.
  function butte(c, x, y, width, height, dir, far) {
    c.save();
    c.translate(x, y);
    c.scale(dir * width, height);
    const dark = far ? '#683568' : '#161631';
    const light = far ? '#ee745a' : '#db594c';
    const face = gradient(c, 0, 1, 0, far ? '#8b4068' : '#48234b', 0.56, dark, 1, far ? '#c15c62' : '#12132b');
    fill(
      c,
      face,
      -0.46,
      1,
      -0.18,
      0.77,
      -0.146,
      0.66,
      -0.105,
      0.638,
      -0.085,
      0.45,
      -0.04,
      0.401,
      -0.027,
      0.318,
      0.012,
      0.304,
      0.046,
      0.05,
      0.09,
      0.04,
      0.108,
      0.006,
      0.33,
      0.011,
      0.42,
      0,
      0.8,
      0.027,
      0.86,
      0.08,
      0.91,
      0.09,
      0.93,
      0.38,
      1.04,
      0.49,
      1.15,
      0.84,
      1.37,
      1,
    );
    fill(
      c,
      far ? '#bd5060' : '#8f354e',
      -0.46,
      1,
      -0.18,
      0.77,
      -0.146,
      0.66,
      -0.105,
      0.638,
      -0.085,
      0.45,
      -0.04,
      0.401,
      -0.027,
      0.318,
      0.012,
      0.304,
      0.046,
      0.05,
      0.09,
      0.04,
      0.108,
      0.006,
      0.23,
      0.01,
      0.15,
      0.046,
      0.116,
      0.24,
      0.074,
      0.31,
      0.047,
      0.48,
      -0.036,
      0.55,
      -0.069,
      0.68,
      0.07,
      0.63,
    );
    fill(c, light, 0.33, 0.011, 0.12, 0.019, 0.084, 0.079, 0.036, 0.267, 0.046, 0.05, 0.09, 0.04, 0.108, 0.006);
    fill(
      c,
      light,
      -0.146,
      0.66,
      -0.105,
      0.638,
      -0.085,
      0.45,
      -0.04,
      0.401,
      -0.027,
      0.318,
      0.056,
      0.294,
      -0.003,
      0.34,
      -0.055,
      0.509,
      -0.076,
      0.642,
    );
    for (let i = 0; i < 19; i++) {
      const a = 0.13 + random() * 0.73,
        b = 0.03 + random() * 0.12,
        d = 0.16 + random() * 0.68;
      fill(
        c,
        i % 4 === 0 ? '#ff935726' : '#110e352a',
        a,
        b,
        a + 0.015 + random() * 0.079,
        b * 0.93,
        a - 0.03,
        d,
        a - 0.074,
        d + 0.025,
      );
    }
    for (let i = 0; i < 48; i++) {
      const b = 0.06 + random() * 0.82,
        a = 0.13 + random() * 0.7 - b * 0.24;
      fill(c, i % 3 ? '#140e322e' : '#ff8b6826', a, b, a + random() * 0.29, b - 0.012, a + 0.022, b + 0.006);
    }
    fill(c, '#0b10202e', -0.35, 1, 0.16, 0.63, 0.42, 0.57, 0.72, 0.35, 0.83, 0.29, 1, 1);
    c.restore();
  }
  function makeRange(kind, depth, start, height, draw) {
    const width = Math.max(W, unit * 1.95);
    const canvas = plate(width, height * H, Math.min(dpr, 1.35), (c) => {
      c.translate(0, -start * H);
      draw(c, width);
    });
    return { kind, depth, start, height, width, canvas };
  }
  function ridge(c, width, base, amp, color, segments) {
    const phase = random() * TAU;
    c.beginPath();
    c.moveTo(0, H);
    for (let i = 0; i <= segments; i++) {
      const t = (i / segments) * TAU;
      const y =
        base +
        amp *
          (0.4 * sin(t * 3 + phase) +
            0.23 * sin(t * 7) +
            0.14 * sin(t * 14 + phase) +
            0.12 * sin(t * 22) +
            (i && i < segments ? 0.26 * (random() - 0.5) : 0));
      c.lineTo((width * i) / segments, y * H);
    }
    c.lineTo(width, H);
    c.closePath();
    c.fillStyle = color;
    c.fill();
  }
  function landscape() {
    seed = 9876;
    sx = W * (portrait ? 0.645 : 0.727);
    sy = H * (portrait ? 0.475 : 0.46);
    radius = Math.min(W * (portrait ? 0.256 : 0.143), H * 0.203);
    sky = plate(W, H, Math.min(dpr, 1.4), atmosphere);
    stars.length = rocks.length = sand.length = 0;
    for (let i = 0; i < (reduced.matches ? 58 : 154); i++) {
      stars.push({
        x: random() * W,
        y: random() ** 1.25 * 0.37 * H,
        size: 0.46 + random() ** 4 * 1.6,
        phase: random() * TAU,
      });
    }
    mountains = makeRange('peaks', 0.016, 0.46, 0.43, (c, w) => {
      ridge(c, w, 0.602, 0.102, gradient(c, 0.51 * H, 0.7 * H, 0, '#9e486c', 1, '#f67e60'), 340);
      ridge(c, w, 0.65, 0.085, gradient(c, 0.55 * H, 0.73 * H, 0, '#853768', 1, '#fa8862'), 270);
    });
    mesas = makeRange('mesa', 0.053, 0.405, 0.48, (c, w) => {
      for (let i = 0; i < 13; i++) {
        const x = ((i + 0.5) * w) / 13,
          h = (0.135 + random() ** 2 * 0.174) * H;
        butte(c, x, H * 0.79 - h, unit * (0.024 + random() * 0.1), h, 1, true);
      }
      ridge(c, w, 0.696, 0.062, gradient(c, H * 0.64, H * 0.79, 0, '#793561', 1, '#fd9363'), 160);
      c.fillStyle = gradient(c, H * 0.57, H * 0.8, 0, '#ff815400', 0.72, '#ff9d6b69', 1, '#ffb065ab');
      c.fillRect(0, H * 0.57, w, H * 0.24);
    });
    haze = plate(W, H * 0.855, Math.min(1.5, dpr), (c) => {
      glow(c, sx, H * 0.666, radius * 1.5, '#ffb55ad9', '#fd7e5257');
    });
    // Near canyon formations live on a wide repeating plate (1.5 viewports) so they
    // drift past as the 4th parallax depth instead of framing the screen statically.
    cliffs = plate(W * 1.5, H * 0.855, Math.min(1.5, dpr), (c) => {
      c.save();
      c.translate(W * 0.25, 0);
      // A near pair frames the moving valley. Narrow columns break up the skyline.
      butte(c, W * 0.31, H * 0.44, W * 0.061, H * 0.365, -1, false);
      butte(c, W * 0.257, H * 0.375, W * 0.159, H * 0.44, -1, false);
      butte(c, W * 0.152, H * 0.266, W * 0.224, H * 0.577, -1, false);
      butte(c, W * 0.067, H * 0.187, W * 0.125, H * 0.658, -1, false);
      butte(c, W * 0.877, H * 0.552, W * 0.054, H * 0.25, 1, false);
      butte(c, W * 0.923, H * 0.405, W * 0.093, H * 0.414, 1, false);
      butte(c, W * 0.958, H * 0.325, W * 0.044, H * 0.504, 1, false);
      butte(c, W * 0.988, H * 0.238, W * 0.113, H * 0.586, 1, false);
      c.restore();
      c.fillStyle = gradient(c, 0.62 * H, 0.82 * H, 0, '#e4505a00', 1, '#e4505a70');
      c.fillRect(0, 0.62 * H, W * 1.5, 0.2 * H);
    });
    dunes = makeRange('dunes', 0.21, 0.63, 0.273, (c, w) => {
      ridge(c, w, 0.744, 0.066, gradient(c, 0.68 * H, 0.805 * H, 0, '#5f2954', 1, '#ca5157'), 85);
      ridge(c, w, 0.782, 0.037, gradient(c, 0.73 * H, 0.835 * H, 0, '#4c254d', 1, '#7c3452'), 115);
      ridge(c, w, 0.81, 0.024, '#312048', 132);
    });
    floor = plate(W, 0.2 * H, 1, (c) => {
      c.fillStyle = gradient(c, 0, 0.2 * H, 0, '#723450', 0.1, '#412449', 0.58, '#191834', 1, '#0a1023');
      c.fillRect(0, 0, W, 0.2 * H);
      c.save();
      c.scale(1, 0.13);
      glow(c, sx, 0, W * 0.4, '#ffb548c9', '#ff64302e');
      c.restore();
      for (let i = 0; i < 155; i++) {
        const x = random() * W,
          y = random() ** 3 * 0.12 * H;
        fill(
          c,
          i % 3 ? '#160f3055' : '#f0665257',
          x,
          y,
          x + random() * unit * 0.22,
          y - 1,
          x + 0.08 * unit,
          y + 1.4,
        );
      }
    });
    // Foreground lips of the canyon, with the open salt flat visible between them.
    ground = plate(W, H * 0.215, Math.min(dpr, 1.4), (c) => {
      for (let i = 0; i < 2; i++) {
        c.save();
        if (i) {
          c.translate(W, 0);
          c.scale(-1, 1);
        }
        c.scale(W * (i ? 0.33 : 0.46), H * 0.215);
        if (i) c.translate(0, 0.073);
        fill(c, '#b64a52', 0, 0.012, 0.14, 0.12, 0.37, 0.176, 0.395, 0.213, 0.7, 0.319, 1, 0.53, 0, 1.2);
        fill(c, '#201834', 0, 0.02, 0.14, 0.13, 0.39, 0.197, 0.44, 0.245, 0.73, 0.35, 1, 0.53, 0, 1.2);
        fill(c, '#101329', 0, 0.126, 0.24, 0.242, 0.419, 0.285, 0.84, 0.55, 1.45, 0.88, 1.8, 1.1, 0, 1.2);
        for (let j = 0; j < 38; j++) {
          const x = random() * 0.78,
            y = 0.23 + x * 0.47 + random() * 0.3;
          fill(
            c,
            j % 7 === 0 ? '#ff73503d' : '#70446d38',
            x,
            y,
            x + 0.05,
            y + 0.01,
            x + random() * 0.25,
            y + 0.08,
          );
        }
        c.restore();
      }
    });
    goldTrail = ribbon('#ff9626', '#fff7b2');
    boostTrail = ribbon('#2dd4bf', '#ecffff');
    goldJet = plate(40, 40, 2, (c) => glow(c, 20, 20, 17, '#fff998', '#ff961958'));
    boostJet = plate(40, 40, 2, (c) => glow(c, 20, 20, 17, '#acfff5', '#2dd4bf66'));
    for (let i = 0; i < 48; i++) sand.push({ x: random(), y: random(), len: random(), warm: i % 5 === 0 });
    for (const [x, y, s] of [
      [0.471, 0.456, 0.063],
      [0.552, 0.335, 0.093],
      [0.607, 0.386, 0.035],
      [0.887, 0.248, 0.113],
      [0.819, 0.306, 0.026],
      [1.1, 0.39, 0.07],
      [0.27, 0.25, 0.054],
    ]) {
      rocks.push({ x, y, s, phase: random() * TAU });
    }
    hoop = plate(160, 280, Math.min(dpr, 1.5), (c) => {
      c.translate(80, 140);
      for (let i = 0; i < 4; i++) {
        c.beginPath();
        c.ellipse(0, 0, 36, 108, 0, 0, TAU);
        c.strokeStyle = ['#ff8b1b24', '#ffab283f', '#ffd244', '#fffee0'][i];
        c.lineWidth = [18, 10, 6, 2.7][i];
        c.shadowBlur = i === 1 ? 18 : 0;
        c.shadowColor = '#ffae2b';
        c.stroke();
      }
      c.lineWidth = 1.6;
      c.strokeStyle = '#ffe88da1';
      for (let i = 0; i < 4; i++) {
        c.beginPath();
        c.ellipse(0, 0, 44, 120, 0, i * 1.571 + 0.12, i * 1.571 + 1.1);
        c.stroke();
      }
    });
  }
  function pan(layer) {
    const x = -mod(scroll * layer.depth, layer.width);
    const y = layer.start * H,
      h = layer.height * H;
    ctx.drawImage(layer.canvas, x, y, layer.width + 0.6, h);
    if (x + layer.width < W) ctx.drawImage(layer.canvas, x + layer.width, y, layer.width + 0.6, h);
  }
  const stone = new Path2D('M-19 -35 L8 -51 22 -38 13 25 -2 53 -17 22Z');
  const stoneEdge = new Path2D('M8 -51 22 -38 13 25 -2 53 6 18Z');
  const stoneShade = new Path2D('M-19 -35 6 18 -2 53 -17 22Z');
  const stoneRim = new Path2D('M8 -51 22 -38 13 25 17 -33Z');
  function monoliths() {
    for (const rock of rocks) {
      const size = unit * rock.s,
        period = W * 1.22;
      const x = mod(rock.x * W - scroll * 0.095 + W * 0.11, period) - W * 0.11;
      const y = rock.y * H + (reduced.matches ? 0 : sin(time * 0.68 + rock.phase) * size * 0.075);
      ctx.fillStyle = '#170d3866';
      ctx.beginPath();
      ctx.ellipse(x, H * 0.805, size * 0.49, size * 0.047, 0, 0, TAU);
      ctx.fill();
      ctx.save();
      ctx.translate(x, y);
      ctx.scale((x > sx ? -1 : 1) * size * 0.01, size * 0.01);
      ctx.rotate(0.19);
      ctx.fillStyle = '#402250';
      ctx.fill(stone);
      ctx.fillStyle = '#241c40';
      ctx.fill(stoneShade);
      ctx.fillStyle = '#b74c59';
      ctx.fill(stoneEdge);
      ctx.fillStyle = '#ff955b';
      ctx.fill(stoneRim);
      for (let i = 0; i < 4; i++) {
        ctx.save();
        ctx.translate(i % 2 ? -27 - i * 4 : 28 + i * 3, 15 + i * 14);
        ctx.scale(0.22 - i * 0.039, 0.22 - i * 0.039);
        ctx.fillStyle = '#44204b';
        ctx.fill(stone);
        ctx.fillStyle = '#dc6350';
        ctx.fill(stoneEdge);
        ctx.restore();
      }
      ctx.restore();
    }
  }
  function scene() {
    ctx.drawImage(sky, 0, 0, W, H);
    ctx.fillStyle = '#fff7dc';
    for (const s of stars) {
      ctx.globalAlpha = (0.61 + 0.33 * sin(time * 1.6 + s.phase)) * (1 - (s.y / H) * 1.9);
      ctx.fillRect(s.x, s.y, s.size, s.size);
      if (s.size > 1.75) {
        ctx.fillRect(s.x - 2, s.y + 0.6, 6, 0.7);
        ctx.fillRect(s.x + 0.7, s.y - 2, 0.7, 6);
      }
    }
    ctx.globalAlpha = 1;
    pan(mountains);
    pan(mesas);
    ctx.drawImage(haze, 0, 0, W, H * 0.855);
    {
      const period = W * 1.5;
      const cx = -W * 0.25 - mod(scroll * 0.12, period);
      ctx.drawImage(cliffs, cx, 0, period + 0.6, H * 0.855);
      ctx.drawImage(cliffs, cx + period, 0, period + 0.6, H * 0.855);
    }
    pan(dunes);
    ctx.drawImage(floor, 0, H * 0.8, W, H * 0.2);
    monoliths();
    for (const p of sand) {
      const depth = 0.05 + 0.95 * p.y * p.y;
      const x = mod(p.x * W * 1.4 - scroll * depth, W * 1.4) - 0.32 * W;
      const y = H * (0.801 + 0.199 * depth);
      const len = (0.04 + p.len * 0.27) * unit * depth;
      ctx.strokeStyle = p.warm ? '#ff834d8c' : '#8773b44f';
      ctx.lineWidth = 0.6 + depth * 1.4;
      ctx.beginPath();
      ctx.moveTo(x, y);
      ctx.lineTo(x + len, y + (sx - x) * -0.017 * depth);
      ctx.stroke();
    }
    ctx.drawImage(ground, 0, H * 0.785, W, H * 0.215);
  }

  // Flight coordinates are measured in viewport heights (y) and travel units (x).
  // A short axis on phones preserves reaction time as the visible horizon narrows.
  let pilotX, size, travel, nextGate, previousY, serial, bonus, invulnerable, pulse, cooldown;
  let tap = 0,
    targetY = 0,
    pointer = null,
    dragging = false,
    originY,
    originX,
    begun;
  const gates = [],
    coins = [],
    keys = new Set();
  const demo = () => state.mode === 'title';
  const pool = Array.from({ length: 240 }, () => ({
    life: 0,
    total: 0,
    x: 0,
    y: 0,
    dx: 0,
    dy: 0,
    radius: 0,
    color: '',
  }));
  const trail = new Float32Array(110);
  let poolIndex = 0,
    exhaust = 0,
    trailClock = 0;
  function emit(x, y, burst, teal) {
    const p = pool[poolIndex];
    poolIndex = (poolIndex + 1) % pool.length;
    p.x = x;
    p.y = y;
    p.dx = (Math.random() - 0.66) * size * (burst ? 4.8 : 2.25);
    p.dy = (Math.random() - 0.5) * size * (burst ? 4.8 : 0.36);
    p.life = p.total = 0.22 + Math.random() * 0.52;
    p.radius = 0.7 + Math.random() * 1.7;
    p.color = teal ? '#7cfff1' : Math.random() < 0.6 ? '#fff5a2' : '#ff9c28';
  }
  function burst(x, y, teal = false) {
    const n = reduced.matches ? 6 : 30;
    for (let i = 0; i < n; i++) emit(x, y, true, teal);
  }
  function geometry() {
    pilotX = W * (demo() ? (portrait ? 0.309 : 0.599) : portrait ? 0.232 : 0.245);
    size = demo() ? Math.min(W * (portrait ? 0.215 : 0.131), H * 0.217) : clamp(unit * 0.115, 48, 116);
    trail.fill(state.y);
    for (const p of pool) p.life = 0;
  }
  function resize() {
    const w = game.clientWidth,
      h = game.clientHeight,
      ratio = Math.min(devicePixelRatio || 1, 2);
    if (!w || !h || (W === w && H === h && dpr === ratio)) return;
    W = w;
    H = h;
    dpr = ratio;
    portrait = W <= H;
    unit = Math.min(H, W * 1.19);
    canvas.width = Math.round(W * dpr);
    canvas.height = Math.round(H * dpr);
    ctx.setTransform(canvas.width / W, 0, 0, canvas.height / H, 0, 0);
    geometry();
    landscape();
    if (demo()) titleRoute();
    else if (state.mode === 'playing') populate();
    draw();
  }
  const difficulty = () => Math.min(1, state.distance / 3600);
  function gate(x, y, top, bottom, ring, r) {
    const prior = gates[gates.length - 1];
    const px = prior ? prior.x : 0;
    const py = prior ? prior.y : state.y;
    gates.push({ x, y, top, bottom, ring, r, passed: false, hit: false, cleared: false });
    if (!demo() || prior) {
      for (let n = 1; n <= 3; n++) {
        const t = 0.21 + n * 0.15;
        coins.push({ x: mix(px, x, t), y: mix(py, y, ease(t)), caught: false });
      }
    }
  }
  function titleRoute() {
    travel = 0;
    gates.length = coins.length = 0;
    serial = 0;
    const span = W / unit;
    nextGate = span * (portrait ? 0.422 : 0.224);
    gate(-span * 0.14, 0.616, 0, 1, true, 0.096);
    gates[0].passed = true;
    gate(nextGate, 0.555, 0, 1, true, 0.096);
    nextGate += span * (portrait ? 0.66 : 0.337);
    populate();
  }
  function populate() {
    const d = difficulty();
    while (nextGate < travel + W / unit + 1.35) {
      serial++;
      if (demo()) {
        gate(nextGate, 0.575 + sin(serial * 2.3) * 0.046, 0, 1, true, 0.096);
        nextGate += (W / unit) * (portrait ? 0.66 : 0.337);
      } else {
        const gap = 0.177 - d * 0.055;
        let top = 0,
          bottom = 1;
        const y =
          serial === 1
            ? 0.55
            : serial === 2
              ? 0.38
              : clamp(previousY + (Math.random() - 0.5) * (0.44 + d * 0.22), 0.255, 0.755);
        const obstacle = serial > 1 && (serial % 2 === 0 || Math.random() < 0.16 + d * 0.47);
        if (obstacle) {
          if (y >= 0.51 || (serial > 5 && Math.random() < d * 0.68)) top = y - gap;
          if (y < 0.51 || (serial > 5 && Math.random() < d * 0.68)) bottom = y + gap;
        }
        gate(nextGate, y, top, bottom, !obstacle || serial % 3 === 0 || d > 0.7, 0.091 - d * 0.021);
        previousY = y;
        nextGate += 0.88 + Math.random() * 0.16 - d * 0.18;
      }
    }
  }
  function controlsOff() {
    keys.clear();
    dragging = false;
    pointer = null;
    tap = 0;
    state.boosting = false;
  }
  function reset() {
    Object.assign(state, {
      y: demo() ? 0.6 : 0.48,
      vy: 0,
      score: 0,
      distance: 0,
      speed: demo() ? 0.09 : 0.47,
      energy: 100,
      boosting: false,
      multiplier: 1,
      shields: data.upgrades.shield,
    });
    travel = bonus = serial = pulse = cooldown = invulnerable = shake = flash = 0;
    previousY = state.y;
    nextGate = 0.67;
    gates.length = coins.length = 0;
    controlsOff();
    geometry();
    if (demo()) titleRoute();
    else populate();
  }
  // Look past each gate only after the wings have cleared its narrowest point.
  function aim() {
    let goal = state.y;
    for (let i = 0; i < gates.length; i++) {
      const g = gates[i],
        dx = g.x - travel;
      if (dx < -0.045) continue;
      // Lead the interpolated flight path by the controller's settling delay.
      const prior = gates[i - 1];
      const x0 = prior ? prior.x : 0,
        y0 = prior ? prior.y : 0.48;
      const lead = state.speed * (demo() ? 0.65 : 0.142);
      const t = clamp((travel + lead - x0) / (g.x - x0), 0, 1);
      goal = mix(y0, g.y, ease(t));
      break;
    }
    return goal;
  }
  function movement(dt) {
    const auto = demo() || state.autopilot;
    const boost = !demo() && cooldown === 0 && (keys.has('Space') || tap > 0);
    if (boost && !state.boosting) effect('boost');
    state.boosting = boost;
    tap = Math.max(0, tap - dt);
    cooldown = Math.max(0, cooldown - dt);
    if (boost) {
      state.energy = Math.max(0, state.energy - (dt * 44) / (1 + 0.35 * data.upgrades.engine));
      if (!state.energy) {
        cooldown = 1.3;
        tap = 0;
      }
    } else state.energy = Math.min(100, state.energy + dt * 21);

    const push =
      Number(keys.has('KeyD') || keys.has('ArrowRight')) - Number(keys.has('KeyA') || keys.has('ArrowLeft'));
    const pace = demo()
      ? (W / unit) * (reduced.matches ? 0.009 : 0.032)
      : (0.47 + 0.36 * difficulty()) * (boost ? 1.48 : 1) * (1 + push * 0.115);
    state.speed += (pace - state.speed) * (1 - Math.exp(-dt * 6));
    if (auto || dragging) {
      const desired = auto ? aim() : targetY;
      const response = demo() ? 1.36 : auto ? 13 : 10;
      const acc = (desired - state.y) * response * response - 2 * state.vy * response;
      state.vy += clamp(acc, -9, 9) * dt;
    } else {
      const vertical =
        Number(keys.has('KeyS') || keys.has('ArrowDown')) - Number(keys.has('KeyW') || keys.has('ArrowUp'));
      // Lift approaches gravity at cruising speed, with extra lift near the sand.
      const lift = Math.max(0, state.y - 0.77) * 6 + (state.speed - 0.47) * 0.24;
      state.vy += (0.48 - lift + vertical * 3.6 - state.vy * (vertical ? 5.8 : 3.65)) * dt;
    }
    state.vy = clamp(state.vy, -1.12, 1.12);
    state.y += state.vy * dt;
    const ceiling = Math.min(0.215, Math.max(0.137, 102 / H));
    if (state.y < ceiling || state.y > 0.91) {
      state.y = clamp(state.y, ceiling, 0.91);
      state.vy = 0;
    }
    const step = state.speed * dt;
    travel += step;
    scroll += step * unit;
    if (!demo()) state.distance += step * 100;
    invulnerable = Math.max(0, invulnerable - dt);
    pulse = Math.max(0, pulse - dt);
    populate();
    while (gates.length && gates[0].x < travel - W / unit) gates.shift();
    while (coins.length && coins[0].x < travel - W / unit) coins.shift();

    for (const g of gates) {
      const dx = (g.x - travel) * unit;
      if (dx > size * 0.6) break;
      if (g.ring && !g.passed && dx <= 0) {
        g.passed = true;
        if (Math.abs(state.y - g.y) <= g.r * 0.81) {
          g.cleared = true;
          burst(pilotX, g.y * H);
          if (!demo()) {
            state.multiplier = Math.min(8, state.multiplier + (state.multiplier === 1 ? 1 : 2));
            bonus += 100 * state.multiplier;
            pulse = 0.55;
            if (state.multiplier >= 4) shake = 0.11;
            effect('ring');
          }
        } else state.multiplier = 1;
      }
      if (demo() || invulnerable || g.hit || Math.abs(dx) > size * 0.52) continue;
      const margin = (size * 0.103) / H;
      if (state.y - margin < g.top || state.y + margin > g.bottom) {
        g.hit = true;
        burst(pilotX, state.y * H, true);
        effect('hit');
        shake = 0.38;
        flash = 0.2;
        if (!state.shields) {
          finish();
          return;
        }
        state.shields--;
        invulnerable = 1.45;
      }
    }
    for (const coin of coins) {
      if (coin.caught) continue;
      const dx = (coin.x - travel) * unit,
        dy = (coin.y - state.y) * H;
      const dist = Math.hypot(dx, dy);
      if (dist < size * 0.3 + 5) {
        coin.caught = true;
        if (!demo()) {
          data.fragments++;
          dirty = true;
          effect('coin');
        }
      } else if (!demo() && dist < unit * 0.11 * data.upgrades.magnet) {
        const fraction = Math.min(1, (dt * unit * 1.65) / dist);
        coin.x -= (dx / unit) * fraction;
        coin.y -= (dy / H) * fraction;
      }
    }
    state.score = Math.floor(state.distance) + bonus;
    trailClock += dt;
    if (trailClock >= 1 / 100) {
      trailClock -= 0.01;
      trail.copyWithin(1, 0, trail.length - 1);
      trail[0] = state.y;
    }
    exhaust += dt * (reduced.matches ? 12 : boost ? 134 : 74);
    while (exhaust >= 1) {
      emit(pilotX - size * 0.35, state.y * H + size * 0.04, false, boost);
      exhaust--;
    }
  }
  function particles(dt) {
    shake = Math.max(0, shake - dt);
    flash = Math.max(0, flash - dt);
    for (const p of pool)
      if (p.life > 0) {
        p.life -= dt;
        p.x += (p.dx - size * 1.42) * dt;
        p.y += p.dy * dt;
      }
  }

  const shipParts = [
    ['#1a1837', 'M-48 -17 -22 -12 10 -6 49 1 5 9 -34 16 -24 6 -45 3 -38 -2Z'],
    ['#ff6333', 'M-50 -19 -29 -14 4 -3 -39 -5Z'],
    ['#ffdfb5', 'M-50 -19 -18 -11 8 -4 -4 -5Z'],
    ['#952449', 'M-39 -5 -50 -19 -32 -6 -9 -3Z'],
    ['#242447', 'M-36 -7 -17 -8 12 -3 -3 6 -35 5Z'],
    ['#ff7832', 'M-42 0 -26 -5 -6 -4 -22 2Z'],
    ['#fff9dc', 'M-36 -7 -15 -10 2 -9 54 0 5 4 -15 -2Z'],
    ['#ff532f', 'M-13 -9 2 -9 40 -2 10 -4Z'],
    ['#aba2bd', 'M54 0 10 8 -14 7 5 3Z'],
    ['#363252', 'M-14 -6 1 -6 19 0 -6 -1 -20 -4Z'],
    ['#82dded', 'M-14 -6 1 -6 14 -2 -5 -4Z'],
    ['#f7492d', 'M-13 0 39 2 4 7 -22 9 -41 19Z'],
    ['#fff2d7', 'M-6 0 29 2 -11 7 -41 19 -25 7Z'],
    ['#df3d29', 'M-23 6 12 3 -16 9 -41 19Z'],
    ['#982542', 'M-41 19 -10 10 16 5 3 9Z'],
    ['#ffe54c', 'M-36 -3 -32 -2 -32 3 -38 3Z'],
    ['#fffce6', 'M-37 -2 -33 -2 -34 2 -39 2Z'],
  ].map(([color, path]) => ({ color, shape: new Path2D(path) }));
  const diamond = new Path2D('M0 -12 7 0 0 12 -7 0Z');
  const facets = new Path2D('M0 -12 -7 0 0 1ZM0 1 7 0 0 12Z');
  const spire = [
    ['#311d46', 'M-1 0 -.77 .48 -.42 .62 0 1 .48 .68 .91 .41 1 0Z'],
    ['#643066', 'M-.66 0 -.42 .62 0 1 .13 .22Z'],
    ['#a84170', 'M.13 .22 0 1 .48 .68 .66 .11Z'],
    ['#ff695a', 'M0 1 .48 .68 .66 .11 .36 .66Z'],
    ['#ffd09a', 'M0 1 .36 .66 .14 .91Z'],
    ['#fc6055', 'M-.77 .48 -.42 .62 0 1 -.42 .67Z'],
    ['#201936', 'M-1 0 .09 .43 .63 .19 1.14 .5 .72 0Z'],
    ['#86395b', 'M.72 0 1.14 .5 .48 .28Z'],
    ['#ff795a', 'M.48 .28 1.14 .5 .73 .3Z'],
    ['#b04965', 'M-1 0 -1.13 .37 -.55 .19Z'],
  ].map(([color, path]) => ({ color, shape: new Path2D(path) }));
  function crystal(x, y, h) {
    ctx.save();
    ctx.translate(x, y);
    ctx.scale(size * 0.46, h);
    for (const part of spire) {
      ctx.fillStyle = part.color;
      ctx.fill(part.shape);
    }
    ctx.restore();
  }
  function obstacles() {
    for (const g of gates) {
      const x = pilotX + (g.x - travel) * unit;
      if (x < -size || x > W + size) continue;
      if (g.top > 0) crystal(x, 0, g.top * H);
      if (g.bottom < 1) crystal(x, H, (g.bottom - 1) * H);
      if (!g.ring) continue;
      if (g.passed) {
        if (!reduced.matches && g.cleared && x > pilotX - size) {
          const age = (pilotX - x) / size;
          ctx.save();
          ctx.globalAlpha = Math.max(0, 1 - age) * 0.78;
          ctx.strokeStyle = '#fff0ab';
          ctx.lineWidth = 2;
          ctx.beginPath();
          ctx.ellipse(x, g.y * H, g.r * H * (0.34 + age * 0.33), g.r * H * (1 + age * 0.35), 0.1, 0, TAU);
          ctx.stroke();
          ctx.restore();
        }
        continue;
      }
      const y = g.y * H,
        r = Math.min(g.r * H, unit * 0.19);
      const scale = r / 108;
      ctx.save();
      ctx.translate(x, y);
      ctx.rotate(0.103);
      ctx.scale(scale, scale);
      ctx.drawImage(hoop, -80, -140, 160, 280);
      ctx.fillStyle = '#fffde5';
      for (let j = 0; j < 9; j++) {
        const a = j * 2.4 + time * 1.32;
        ctx.fillRect(cos(a) * 42 - 1.5, sin(a) * 115 - 1.5, 3, 3);
      }
      ctx.restore();
    }
    for (const coin of coins) {
      if (coin.caught) continue;
      const x = pilotX + (coin.x - travel) * unit;
      if (x < 0 || x > W + 15) continue;
      const y = coin.y * H;
      const s = clamp(size / 114, 0.65, 1.02);
      ctx.save();
      ctx.translate(x, y);
      ctx.scale(s, s);
      ctx.rotate(0.13);
      ctx.strokeStyle = '#9b4328b3';
      ctx.lineWidth = 3.8;
      ctx.stroke(diamond);
      ctx.fillStyle = '#ffc535';
      ctx.fill(diamond);
      ctx.strokeStyle = '#fff3af';
      ctx.lineWidth = 1.6;
      ctx.stroke(diamond);
      ctx.fillStyle = '#fff4b1';
      ctx.fill(facets);
      ctx.restore();
    }
  }
  function plane() {
    const y = state.y * H;
    const boost = state.boosting;
    const angle = clamp(state.vy * (demo() ? 4.4 : 0.69), -0.45, 0.45) - (demo() ? 0.095 : 0.024);
    const tx = pilotX - cos(angle) * size * 0.34,
      ty = y - sin(angle) * size * 0.34;
    const overlap = demo() && !portrait;
    const len = Math.min(overlap ? tx - W * 0.395 : pilotX, size * (boost ? 3.7 : 2.54));
    ctx.save();
    ctx.translate(tx, ty);
    ctx.scale(len, len);
    ctx.strokeStyle = boost ? boostTrail : goldTrail;
    for (let j = 0; j < 4; j++) {
      ctx.globalAlpha = j === 0 ? 0.18 : j === 1 ? 0.46 : 1;
      ctx.lineWidth = (size / len) * (j === 0 ? 0.088 : j === 1 ? 0.04 : j === 2 ? 0.017 : 0.008);
      ctx.beginPath();
      ctx.moveTo(0, 0);
      for (let i = 1; i <= 50; i++) {
        const f = i / 50;
        const wave = demo() ? sin(f * 5.5 - time * 1.7) * size * f * 0.088 : 0;
        ctx.lineTo(-f, ((trail[2 * i] - state.y) * H + wave + f * size * (j === 3 ? 0.185 : 0.056)) / len);
      }
      ctx.stroke();
    }
    ctx.restore();
    for (const p of pool)
      if (p.life > 0) {
        ctx.globalAlpha = (p.life / p.total) * (overlap ? clamp((p.x / W - 0.395) * 9, 0, 1) : 1);
        ctx.fillStyle = p.color;
        ctx.fillRect(p.x, p.y, p.radius * (boost ? 4 : 1.6), p.radius);
      }
    ctx.globalAlpha = 1;
    if (boost && !reduced.matches) {
      ctx.fillStyle = '#cafffc7d';
      for (let i = 0; i < 23; i++) {
        const x = mod(i * 313 - time * W * 1.58, W * 1.25);
        ctx.fillRect(x, mod(i * 161.5, H), unit * (0.04 + (i % 6) * 0.024), 1);
      }
    }
    if (state.mode === 'over') return;
    ctx.save();
    ctx.translate(pilotX, y);
    ctx.rotate(angle);
    ctx.scale(size * 0.01, size * 0.01);
    if (invulnerable) {
      ctx.strokeStyle = '#76fff2';
      ctx.lineWidth = 1.2;
      ctx.beginPath();
      ctx.ellipse(0, 0, 60, 29, 0, 0, TAU);
      ctx.stroke();
      ctx.globalAlpha = 0.65 + sin(time * 28) * 0.33;
    }
    for (const part of shipParts) {
      ctx.fillStyle = part.color;
      ctx.fill(part.shape);
    }
    ctx.drawImage(boost ? boostJet : goldJet, -56, -20);
    ctx.restore();
    if (pulse && !demo()) {
      ctx.fillStyle = '#fff7cf';
      ctx.font = '700 17px "JetBrains Mono", monospace';
      ctx.globalAlpha = Math.min(1, pulse * 5);
      ctx.fillText('+' + state.multiplier * 100, pilotX + size * 0.14, y - size * 0.31 - (0.55 - pulse) * 44);
      ctx.globalAlpha = 1;
    }
  }
  function draw() {
    ctx.save();
    if (!reduced.matches && shake > 0) {
      const amount = shake * 13;
      ctx.translate(sin(time * 158) * amount, cos(time * 133) * amount);
      ctx.translate(-5, -5);
      ctx.scale(1 + 10 / W, 1 + 10 / H);
    }
    scene();
    obstacles();
    plane();
    if (flash) {
      ctx.globalAlpha = flash * (reduced.matches ? 0.4 : 1.45);
      ctx.fillStyle = '#ff9868';
      ctx.fillRect(0, 0, W, H);
    }
    ctx.restore();
  }

  // DOM updates are isolated from the high-frequency simulation.
  const pilots = document.querySelectorAll('.pilot');
  const initials = /** @type {HTMLInputElement} */ ($('initials'));
  const drawer = /** @type {HTMLDialogElement} */ ($('hangar'));
  const saveButton = /** @type {HTMLButtonElement} */ ($('save'));
  const points = $('points'),
    meters = $('meters'),
    combo = $('combo'),
    energy = /** @type {HTMLMeterElement} */ ($('energy'));
  let lastScore, lastMeters, lastCombo, lastWallet, lastShield, lastPower;
  function hud() {
    if (lastScore !== state.score) {
      lastScore = state.score;
      points.textContent = String(state.score).padStart(6, '0');
    }
    if (lastMeters !== Math.floor(state.distance)) {
      lastMeters = Math.floor(state.distance);
      meters.textContent = String(lastMeters);
    }
    if (lastCombo !== state.multiplier) {
      lastCombo = state.multiplier;
      combo.textContent = '×' + lastCombo;
    }
    if (lastWallet !== data.fragments) {
      lastWallet = data.fragments;
      $('wallet').textContent = String(lastWallet);
    }
    if (lastShield !== state.shields) {
      lastShield = state.shields;
      $('armor').hidden = !lastShield;
      $('lives').textContent = String(lastShield);
    }
    if (lastPower !== Math.ceil(state.energy)) {
      lastPower = Math.ceil(state.energy);
      energy.value = lastPower;
    }
  }
  function ranking() {
    const rows = /** @type {HTMLTableSectionElement} */ ($('rankings'));
    rows.replaceChildren();
    for (let i = 0; i < 5; i++) {
      const row = rows.insertRow();
      const entry = data.leaderboard[i];
      row.insertCell().textContent = String(i + 1).padStart(2, '0');
      row.insertCell().textContent = entry?.name || '—';
      row.insertCell().textContent = entry?.score ?? '—';
    }
    $('empty').hidden = data.leaderboard.length > 0;
  }
  function shop() {
    $('funds').textContent = String(data.fragments);
    for (const key in upgrades) {
      const [name, description, costs] = upgrades[key];
      const level = data.upgrades[key],
        cost = costs[level];
      let row = $('up-' + key);
      if (!row) {
        row = document.createElement('section');
        row.id = 'up-' + key;
        row.innerHTML =
          '<h3>' +
          name +
          '<small></small></h3><p>' +
          description +
          '</p>' +
          '<button class="glass" data-upgrade="' +
          key +
          '"><span></span>' +
          '<span class="cost"><svg aria-hidden="true"><use href="#shard"/></svg><b></b></span></button>';
        $('upgrades').append(row);
        row.querySelector('button').addEventListener('click', () => {
          const price = costs[data.upgrades[key]];
          if (!price || data.fragments < price) return;
          data.fragments -= price;
          data.upgrades[key]++;
          save();
          shop();
          hud();
          $('purchase').textContent =
            name +
            ' mejorado al nivel ' +
            data.upgrades[key] +
            '.' +
            (local ? '' : ' El navegador solo permite guardarlo en esta sesión.');
        });
      }
      row.querySelector('small').textContent = level + '/3';
      const button = row.querySelector('button');
      button.disabled = !cost || data.fragments < cost;
      button.querySelector('span').textContent = !cost ? 'Nivel máximo' : level ? 'Mejorar' : 'Desbloquear';
      button.querySelector('span.cost').toggleAttribute('hidden', !cost);
      button.querySelector('b').textContent = cost || '';
      button.setAttribute(
        'aria-label',
        cost ? 'Mejorar ' + name + ' por ' + cost + ' fragmentos' : name + ' al máximo',
      );
    }
  }
  function switchMode(mode) {
    state.mode = mode;
    game.dataset.mode = mode;
    $('intro').hidden = mode !== 'title';
    $('hud').hidden = $('pause-btn').hidden = mode !== 'playing';
    $('paused').hidden = mode !== 'paused';
    $('over').hidden = mode !== 'over';
    $('manual').inert = mode === 'playing';
    controlsOff();
    engineSound();
    if (dirty) save();
  }
  function startGame() {
    if (drawer.open) drawer.close();
    window.scrollTo({ top: 0, behavior: 'instant' });
    if (document.activeElement instanceof HTMLElement) document.activeElement.blur();
    switchMode('playing');
    reset();
    hud();
    draw();
    lastTime = performance.now();
  }
  function setAutopilot(value) {
    state.autopilot = Boolean(value);
    for (const b of pilots) b.setAttribute('aria-checked', String(state.autopilot));
    $('automatic').hidden = !state.autopilot;
  }
  function pause() {
    if (state.mode !== 'playing') return;
    switchMode('paused');
    $('resume').focus({ preventScroll: true });
  }
  function resume() {
    if (state.mode !== 'paused') return;
    if (document.activeElement instanceof HTMLElement) document.activeElement.blur();
    window.scrollTo({ top: 0, behavior: 'instant' });
    lastTime = performance.now();
    switchMode('playing');
  }
  function finish() {
    state.score = Math.floor(state.distance) + bonus;
    data.best = Math.max(data.best, state.score);
    dirty = true;
    switchMode('over');
    const qualifies = data.leaderboard.length < 5 || state.score > data.leaderboard[4].score;
    $('final-score').textContent = String(state.score);
    $('best').textContent = String(data.best);
    $('record').hidden = !qualifies;
    $('record-status').textContent = qualifies
      ? ''
      : 'Necesitas ' + (data.leaderboard[4].score + 1) + ' puntos para entrar en el Top 5.';
    initials.value = '';
    saveButton.disabled = true;
    $('retry').focus({ preventScroll: true });
  }
  initials.addEventListener('input', () => {
    initials.value = initials.value
      .toUpperCase()
      .replace(/[^A-ZÁÉÍÓÚÜÑ]/g, '')
      .slice(0, 3);
    saveButton.disabled = !letters.test(initials.value);
  });
  $('record').addEventListener('submit', (e) => {
    e.preventDefault();
    if (state.mode !== 'over' || $('record').hidden || !letters.test(initials.value)) return;
    const entry = { name: initials.value, score: state.score };
    data.leaderboard.push(entry);
    data.leaderboard.sort(order);
    data.leaderboard.length = Math.min(5, data.leaderboard.length);
    save();
    ranking();
    $('record').hidden = true;
    $('record-status').textContent =
      entry.name +
      ' · Puesto ' +
      (data.leaderboard.indexOf(entry) + 1) +
      (local ? ' en el Top 5' : ' en esta sesión. El almacenamiento está bloqueado.');
    $('retry').focus({ preventScroll: true });
  });
  for (const button of document.querySelectorAll('[data-upgrade="open"]')) {
    button.addEventListener('click', () => {
      $('purchase').textContent = '';
      shop();
      drawer.showModal();
    });
  }
  $('close-btn').addEventListener('click', () => drawer.close());
  drawer.addEventListener('click', (e) => {
    if (e.target === drawer && e.clientX < drawer.getBoundingClientRect().left) drawer.close();
  });
  for (const button of pilots) button.addEventListener('click', () => setAutopilot(!state.autopilot));
  for (const button of document.querySelectorAll('.back')) {
    button.addEventListener('click', () => {
      switchMode('title');
      reset();
      $('start-btn').focus({ preventScroll: true });
    });
  }
  $('start-btn').addEventListener('click', startGame);
  $('retry').addEventListener('click', startGame);
  $('pause-btn').addEventListener('click', pause);
  $('resume').addEventListener('click', resume);

  function icon(id, symbol, label) {
    const button = $(id);
    button.title = label;
    button.setAttribute('aria-label', label);
    button.querySelector('use').setAttribute('href', '#' + symbol);
  }
  function soundIcon() {
    icon('mute', data.muted ? 'silent' : 'sound', data.muted ? 'Activar sonido' : 'Silenciar sonido');
    $('mute').setAttribute('aria-pressed', String(data.muted));
    if (ac) master.gain.setTargetAtTime(data.muted ? 0 : 0.43, ac.currentTime, 0.02);
  }
  $('mute').addEventListener('click', () => {
    data.muted = !data.muted;
    soundIcon();
    save();
  });
  $('fullscreen').hidden = !document.fullscreenEnabled;
  $('fullscreen').addEventListener('click', async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await document.documentElement.requestFullscreen();
    } catch {
      $('fullscreen').hidden = true;
    }
  });
  document.addEventListener('fullscreenchange', () => {
    const full = !!document.fullscreenElement;
    icon('fullscreen', full ? 'shrink' : 'expand', full ? 'Salir de pantalla completa' : 'Pantalla completa');
  });

  const flightKeys = new Set([
    'ArrowUp',
    'ArrowDown',
    'ArrowLeft',
    'ArrowRight',
    'KeyW',
    'KeyA',
    'KeyS',
    'KeyD',
    'Space',
  ]);
  document.addEventListener('keydown', (e) => {
    if (drawer.open || e.target === initials || e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.code === 'Escape' || e.code === 'KeyP') {
      if (!e.repeat) {
        if (state.mode === 'playing') pause();
        else if (state.mode === 'paused') resume();
      }
      return;
    }
    if (state.mode !== 'playing' || !flightKeys.has(e.code)) return;
    e.preventDefault();
    keys.add(e.code);
    if (e.code === 'Space' && !e.repeat) tap = 0.14;
  });
  document.addEventListener('keyup', (e) => keys.delete(e.code));
  document.addEventListener('pointerdown', unlock, { once: true, capture: true });
  document.addEventListener('keydown', unlock, { once: true, capture: true });
  canvas.addEventListener('pointerdown', (e) => {
    if (state.mode !== 'playing' || pointer !== null || e.button !== 0) return;
    pointer = e.pointerId;
    originY = e.clientY;
    originX = e.clientX;
    begun = performance.now();
    canvas.setPointerCapture(pointer);
  });
  canvas.addEventListener('pointermove', (e) => {
    if (pointer !== e.pointerId) return;
    if (Math.abs(e.clientY - originY) > 4) dragging = true;
    targetY = clamp((e.clientY - canvas.getBoundingClientRect().top) / H, 0.12, 0.91);
  });
  function release(e) {
    if (pointer !== e.pointerId) return;
    if (
      e.type === 'pointerup' &&
      !dragging &&
      performance.now() - begun < 270 &&
      Math.hypot(originX - e.clientX, originY - e.clientY) < 14
    )
      tap = 0.55;
    pointer = null;
    dragging = false;
  }
  for (const event of ['pointerup', 'pointercancel', 'lostpointercapture'])
    canvas.addEventListener(event, release);
  window.addEventListener('blur', pause);
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      pause();
      if (ac) ac.suspend().catch(() => {});
    } else {
      lastTime = performance.now();
      if (ac) unlock();
    }
  });
  window.addEventListener('pagehide', () => {
    if (dirty) save();
  });
  window.addEventListener('resize', resize);
  reduced.addEventListener?.('change', () => {
    landscape();
    draw();
  });

  let lastTime = performance.now(),
    audioTime = 0,
    saveTime = 0;
  function frame(now) {
    let dt = clamp((now - lastTime) / 1000, 0, 0.05);
    lastTime = now;
    if (
      !document.hidden &&
      !drawer.open &&
      state.mode !== 'paused' &&
      (state.mode !== 'over' || flash > 0 || shake > 0)
    ) {
      time += dt;
      // Bounded substeps keep hit tests stable even on a dropped frame.
      while (dt > 0) {
        const step = Math.min(dt, 1 / 120);
        if (state.mode !== 'over') movement(step);
        particles(step);
        dt -= step;
      }
      draw();
      if (!demo()) hud();
      if (now - audioTime > 60) {
        engineSound();
        audioTime = now;
      }
      if (dirty && now - saveTime > 1000) {
        save();
        saveTime = now;
      }
    }
    requestAnimationFrame(frame);
  }
  /** @type {Window & {__aether?: object}} */
  const host = window;
  host.__aether = { state, startGame, setAutopilot, getScore: () => state.score };
  ranking();
  soundIcon();
  resize();
  reset();
  hud();
  requestAnimationFrame(frame);
})();
