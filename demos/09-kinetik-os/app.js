'use strict';

const $ = (selector, root = document) => root.querySelector(selector);
const all = (selector, root = document) => [...root.querySelectorAll(selector)];
const clamp = (value, min, max) => Math.min(max, Math.max(min, value));
const icon = name => '<svg aria-hidden="true"><use href="#i-' + name + '"/></svg>';
const mobile = matchMedia('(max-width: 860px)');
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const motion = { duration: 220, easing: 'cubic-bezier(.16,1,.3,1)' };
const TAU = Math.PI * 2;

function button(label, glyph, action) {
  const node = document.createElement('button');
  node.type = 'button';
  node.setAttribute('aria-label', label);
  node.title = label;
  node.innerHTML = icon(glyph);
  node.addEventListener('click', action);
  return node;
}

function pressed(node, value) {
  node.setAttribute('aria-pressed', String(value));
}

let noticeTimer;
function notify(message) {
  clearTimeout(noticeTimer);
  $('#notice').textContent = message;
  noticeTimer = setTimeout(() => { $('#notice').textContent = ''; }, 2800);
}

function download(blob, name) {
  if (!blob) return notify('No se pudo crear la descarga. Inténtalo de nuevo.');
  const link = document.createElement('a');
  link.href = URL.createObjectURL(blob);
  link.download = name;
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
}

// Window geometry lives in viewport coordinates, independently of stack order.
const apps = [
  ['case-studies', 'Casos', 'folder', 424, 356],
  ['kinetic-lab', 'Lab', 'wave', 385, 352],
  ['terminal', 'Terminal', 'terminal', 372, 217],
  ['booking', 'Reserva', 'calendar', 380, 360]
].map(([id, short, glyph, minW, minH]) => {
  const node = document.getElementById(id);
  return {
    id, node, short, glyph, minW, minH, title: $('h2', node).textContent,
    state: node.hidden ? 'minimized' : 'open', maximized: false, custom: null
  };
});
const [cases, lab, terminal, booking] = apps;
let stack = [terminal, lab, cases];
let active = cases;
let gesture = null;

function workspace() {
  const width = document.documentElement.clientWidth;
  const height = document.documentElement.clientHeight;
  const top = height >= 760 ? 62 : 48;
  const inset = width >= 1260 ? 36 : 12;
  const gap = width >= 1260 ? 24 : 14;
  const right = width >= 1260 ? 40 : 12;
  const available = width - inset - right - gap;
  const leftW = Math.round(available * 690 / 1340);
  const rightW = available - leftW;
  const x = inset + leftW + gap;
  const room = height - top - (height >= 760 ? 95 : 84);
  const upper = Math.max(lab.minH, Math.round((room - 18) * 430 / 725));
  const lower = Math.max(terminal.minH, room - upper - 18);
  const briefW = Math.min(width - 40, 580);
  const briefH = Math.min(Math.max(360, room), 640);
  return {
    width, height,
    bounds: { x: 6, y: 46, w: width - 12, h: Math.max(150, height - (height > 510 ? 130 : 52)) },
    defaults: [
      { x: inset, y: top, w: leftW, h: Math.min(room, Math.max(540, leftW * .74)) },
      { x, y: top, w: rightW, h: upper },
      { x, y: top + room - lower, w: rightW, h: lower },
      { x: (width - briefW) / 2, y: top + (room - briefH) / 2, w: briefW, h: briefH }
    ]
  };
}

function constrain(app, rect, bounds) {
  const w = clamp(rect.w, app.minW, bounds.w);
  const h = clamp(rect.h, app.minH, bounds.h);
  return {
    w, h, x: clamp(rect.x, bounds.x, bounds.x + bounds.w - w),
    y: clamp(rect.y, bounds.y, bounds.y + bounds.h - h)
  };
}

function place(app, rect) {
  app.rect = rect;
  Object.assign(app.node.style, {
    width: rect.w + 'px', height: rect.h + 'px',
    transform: 'translate3d(' + rect.x + 'px,' + rect.y + 'px,0)'
  });
}

function layout() {
  if (mobile.matches) return;
  const { bounds, defaults } = workspace();
  apps.forEach((app, index) => {
    place(app, app.maximized ? bounds : constrain(app, app.custom || defaults[index], bounds));
  });
}

function syncWindows() {
  $('#active-title').textContent = active?.title || 'Escritorio';
  for (const app of apps) {
    const current = active === app;
    app.node.hidden = mobile.matches ? !current : app.state !== 'open';
    app.node.style.zIndex = stack.indexOf(app) + 1;
    app.node.classList.toggle('active', current);
    app.node.classList.toggle('maximized', app.maximized);
    app.launcher.dataset.state = current ? 'active' : app.state;
    pressed(app.launcher, current);
    pressed(app.tab, current);
    const label = app.maximized ? 'Restaurar' : 'Maximizar';
    app.max.title = label;
    app.max.setAttribute('aria-label', label);
    app.max.innerHTML = icon(app.maximized ? 'restore' : 'max');
  }
  if (mobile.matches) active?.tab.scrollIntoView({ block: 'nearest', inline: 'nearest' });
}

function lift(app) {
  if (active === app) return;
  active = app;
  app.state = 'open';
  stack = stack.filter(item => item !== app);
  stack.push(app);
  syncWindows();
}

function activate(app, focus = true) {
  const opening = app.node.hidden || Boolean(app.hiding);
  app.hiding?.cancel();
  app.hiding = null;
  app.node.inert = false;
  lift(app);
  if (opening && !reduced.matches) {
    app.node.animate([{ opacity: .25, scale: '.96' }, { opacity: 1, scale: '1' }], motion);
  }
  if (focus) {
    const target = app === terminal && !mobile.matches ? $('#command') : app.node;
    target.focus({ preventScroll: true });
  }
}

function hideWindow(app, state) {
  if (app.hiding) return;
  const finish = () => {
    app.hiding = null;
    app.node.inert = false;
    app.state = state;
    if (state === 'closed') {
      app.custom = null;
      app.maximized = false;
      layout();
    }
    stack = stack.filter(item => item !== app);
    if (active === app) active = stack.at(-1);
    syncWindows();
    if (document.activeElement === document.body) app.launcher.focus({ preventScroll: true });
  };
  if (reduced.matches) return finish();
  app.node.inert = true;
  app.hiding = app.node.animate([
    { opacity: 1, scale: 1, translate: '0 0' },
    { opacity: 0, scale: state === 'closed' ? .95 : .8, translate: state === 'closed' ? '0 0' : '0 48px' }
  ], motion);
  app.hiding.onfinish = finish;
}

function maximize(app) {
  if (mobile.matches) return;
  app.maximized = !app.maximized;
  layout();
  syncWindows();
}

function startGesture(event, app, resize) {
  if (gesture || mobile.matches || app.maximized || event.button !== 0 || event.target.closest('button')) return;
  event.preventDefault();
  const handle = event.currentTarget;
  if (!app.node.contains(document.activeElement)) app.node.focus({ preventScroll: true });
  handle.setPointerCapture(event.pointerId);
  gesture = {
    app, resize, id: event.pointerId, x: event.clientX, y: event.clientY,
    start: app.rect, bounds: workspace().bounds
  };
  document.body.classList.add('moving');
}

function finishGesture(event) {
  if (!gesture || (event.pointerId != null && gesture.id !== event.pointerId)) return;
  gesture = null;
  document.body.classList.remove('moving');
}

window.addEventListener('pointermove', event => {
  if (gesture?.id !== event.pointerId) return;
  const { app, start, x, y, resize, bounds } = gesture;
  const dx = event.clientX - x;
  const dy = event.clientY - y;
  const rect = resize ? {
    ...start,
    w: Math.min(bounds.x + bounds.w - start.x, start.w + dx),
    h: Math.min(bounds.y + bounds.h - start.y, start.h + dy)
  } : { ...start, x: start.x + dx, y: start.y + dy };
  app.custom = constrain(app, rect, bounds);
  place(app, app.custom);
});
for (const type of ['pointerup', 'pointercancel', 'lostpointercapture', 'blur']) {
  window.addEventListener(type, finishGesture);
}

for (const app of apps) {
  const node = app.node;
  const bar = $('.titlebar', node);
  node.tabIndex = -1;
  node.addEventListener('pointerdown', () => {
    if (active !== app && !node.contains(document.activeElement)) node.focus({ preventScroll: true });
    lift(app);
  }, true);
  node.addEventListener('focusin', () => lift(app));
  $('h2', node).insertAdjacentHTML('afterbegin', icon(app.glyph));
  app.max = button('Maximizar', 'max', () => maximize(app));
  bar.append(
    button('Minimizar', 'min', () => hideWindow(app, 'minimized')),
    app.max, button('Cerrar', 'close', () => hideWindow(app, 'closed'))
  );
  bar.addEventListener('dblclick', event => {
    if (!event.target.closest('button')) maximize(app);
  });
  bar.addEventListener('pointerdown', event => startGesture(event, app, false));
  const grip = document.createElement('div');
  grip.className = 'grip';
  grip.innerHTML = icon('resize');
  grip.title = 'Redimensionar';
  grip.addEventListener('pointerdown', event => startGesture(event, app, true));
  node.append(grip);

  app.launcher = button(app.title, app.glyph, () => activate(app));
  app.launcher.dataset.tip = app.title;
  app.launcher.setAttribute('aria-controls', app.id);
  app.launcher.removeAttribute('title');
  app.tab = button(app.title, app.glyph, () => activate(app, false));
  app.tab.setAttribute('aria-controls', app.id);
  app.tab.append(app.short);
  $('#deck').append(app.tab);
  $('#dock').insertBefore(app.launcher, $('#dock .palette-trigger'));
}
window.addEventListener('resize', event => {
  finishGesture(event);
  layout();
});
mobile.addEventListener('change', () => {
  for (const app of apps) app.hiding?.finish();
  if (!active && mobile.matches) activate(cases, false);
  layout();
  syncWindows();
});
layout();
syncWindows();

// Theme and system instruments
const themes = [
  ['nordic-dark', 'Obsidiana Nórdica', 'dark'],
  ['warm-stone', 'Piedra Cálida', 'stone'],
  ['atelier-cobalt', 'Cobalto Taller', 'cobalt']
];
let themeIndex = 0;
let colors;
let wallpaperDirty = true;
let fieldDirty = true;

function setTheme(index) {
  themeIndex = index;
  document.documentElement.dataset.theme = themes[index][0];
  const style = getComputedStyle(document.documentElement);
  const token = name => style.getPropertyValue('--' + name).trim();
  colors = { ink: token('ink-primary'), accent: token('accent'), warm: token('accent-warm') };
  $('meta[name="theme-color"]').content = token('bg-desktop');
  $('#theme').title = themes[index][1] + ' · Cambiar tema';
  wallpaperDirty = fieldDirty = true;
}
setTheme(0);
$('#theme').onclick = () => {
  setTheme((themeIndex + 1) % themes.length);
  notify(themes[themeIndex][1]);
};

const clockFormat = new Intl.DateTimeFormat('es-ES', { timeStyle: 'medium', hourCycle: 'h23' });
function tick() {
  const date = new Date();
  $('#clock').dateTime = date.toISOString();
  $('#clock').textContent = clockFormat.format(date);
}
tick();
setInterval(tick, 1000);

let audioContext, master, muteTimer;
let playing = false;
async function toggleAudio() {
  const control = $('#audio');
  if (control.disabled) return;
  control.disabled = true;
  try {
    if (!audioContext) {
      audioContext = new AudioContext();
      master = audioContext.createGain();
      master.gain.value = 0;
      master.connect(audioContext.destination);
      for (const [frequency, level] of [[110, .38], [164.81, .22], [220.2, .16], [329.63, .08], [440.4, .045]]) {
        const tone = audioContext.createOscillator();
        const gain = audioContext.createGain();
        tone.frequency.value = frequency;
        gain.gain.value = level;
        tone.connect(gain).connect(master);
        tone.start();
      }
    }
    clearTimeout(muteTimer);
    await audioContext.resume();
    playing = !playing;
    const now = audioContext.currentTime;
    const gain = master.gain;
    const current = gain.value;
    gain.cancelScheduledValues(now);
    gain.setValueAtTime(current, now);
    gain.linearRampToValueAtTime(playing ? .15 : 0, now + .65);
    if (!playing) muteTimer = setTimeout(() => audioContext.suspend().catch(() => {}), 750);
    pressed(control, playing);
    control.innerHTML = icon(playing ? 'audio' : 'mute');
    control.title = playing ? 'Silenciar ambiente' : 'Activar ambiente';
  } catch {
    notify('No se pudo iniciar el audio. Revisa los permisos del navegador.');
  } finally {
    control.disabled = false;
  }
}
$('#audio').onclick = toggleAudio;

// Print plates share a 1000 × 560 artboard. Render once and reuse for thumbnails.
const projects = [
  {
    name: 'Nordic Acoustic Lab', short: 'Nordic', year: 2026,
    description: 'Identidad y archivo sonoro para un laboratorio de acústica. Cada frecuencia se traduce en una estructura espacial.',
    role: 'Identidad y web', stack: 'WebGL, Web Audio', metric: '32 módulos',
    draw: acoustic, alt: 'Pabellón de treinta y dos arcos acústicos de piedra clara.'
  },
  {
    name: 'Solis Spatial Commerce', short: 'Solis', year: 2025,
    description: 'Tienda espacial de mobiliario modular. El configurador combina piezas, acabados y luz en una misma escena.',
    role: 'Diseño de producto', stack: 'Three.js, Shopify', metric: '8 piezas',
    draw: solis, alt: 'Composición de ocho piezas modulares de laca naranja.'
  },
  {
    name: 'Monolith Horology', short: 'Monolith', year: 2025,
    description: 'Interfaz de precisión para un reloj de estudio. Una esfera de grafito separa la lectura de minutos y segundos.',
    role: 'Interfaz de reloj', stack: 'C++, LVGL', metric: '60 divisiones',
    draw: monolith, alt: 'Detalle de una esfera de grafito con índices de metal y segundero naranja.'
  },
  {
    name: 'Vespera Editorial OS', short: 'Vespera', year: 2024,
    description: 'Sistema editorial y tienda para una colección de arte. Una retícula compartida conecta los libros con su edición digital.',
    role: 'Dirección de arte', stack: 'Astro, Sanity', metric: '12 columnas',
    draw: vespera, alt: 'Portada de Vespera con tipografía editorial y un pliego azul ultramar.'
  }
];

function ramp(ctx, coords, ...stops) {
  const fill = ctx.createLinearGradient(...coords);
  stops.forEach((color, i) => fill.addColorStop(i / (stops.length - 1), color));
  return fill;
}

function polygon(ctx, color, ...points) {
  ctx.fillStyle = color;
  ctx.beginPath();
  points.forEach(([x, y]) => ctx.lineTo(x, y));
  ctx.closePath();
  ctx.fill();
}

function shadow(ctx, x, y, w, h, angle, opacity) {
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(angle);
  ctx.scale(w, h);
  const fill = ctx.createRadialGradient(0, 0, 0, 0, 0, 1);
  fill.addColorStop(0, 'rgba(20,15,11,' + opacity + ')');
  fill.addColorStop(1, 'rgba(20,15,11,0)');
  ctx.fillStyle = fill;
  ctx.fillRect(-1, -1, 2, 2);
  ctx.restore();
}

function acoustic(ctx) {
  ctx.fillStyle = ramp(ctx, [65, 0, 875, 560], '#cac6bb', '#f0ede5', '#b8b3a8');
  ctx.fillRect(0, 0, 1000, 560);
  shadow(ctx, 548, 418, 555, 110, -.045, .46);
  shadow(ctx, 712, 441, 310, 52, -.3, .7);
  shadow(ctx, 298, 359, 295, 55, -.31, .63);
  for (let i = 31; i >= 0; i--) {
    const t = i / 31;
    const x = 85 + 401 * t;
    const y = 410 - 130 * t;
    const h = 344 - 107 * Math.sin(t * Math.PI) + 29 * Math.sin(t * TAU) - 64 * t;
    const width = 430;
    const thick = 64 + 18 * Math.cos(t * TAU);
    // Parallel, bevelled arch profiles projected onto the drafting plane.
    ctx.save();
    ctx.transform(1, .215, 0, 1, x, y);
    const arch = new Path2D();
    arch.moveTo(0, 0);
    arch.lineTo(0, -h * .32);
    arch.bezierCurveTo(0, -h * .78, 84, -h, 215, -h);
    arch.bezierCurveTo(346, -h, width, -h * .78, width, -h * .32);
    arch.lineTo(width, 0);
    arch.lineTo(width - thick, 0);
    arch.lineTo(width - thick, -h * .32);
    arch.bezierCurveTo(width - thick, -h * .65, 296, -h + thick, 215, -h + thick);
    arch.bezierCurveTo(134, -h + thick, thick, -h * .65, thick, -h * .32);
    arch.lineTo(thick, 0);
    arch.closePath();
    ctx.fillStyle = ramp(ctx, [0, -h, 0, 0], '#fffef8', '#a39a86', '#756d5f', '#463f34', '#2f2922');
    for (let j = 7; j > 0; j--) {
      ctx.save();
      ctx.translate(j, -j * .54);
      ctx.fill(arch);
      ctx.restore();
    }
    ctx.fillStyle = i === 0
      ? ramp(ctx, [0, -h, 260, 0], '#fffef8', '#f1ebdf', '#d3cabc')
      : ramp(ctx, [410, -h, 288, -40], '#faf7ee', '#beb5a6', '#5d5447', '#1d1b17');
    ctx.fill(arch);
    ctx.strokeStyle = '#fffaeb96';
    ctx.lineWidth = .85;
    ctx.stroke(arch);
    ctx.restore();
  }
  ctx.fillStyle = '#242421';
  [14, 26, 39, 27, 17, 33, 23, 11].forEach((size, i) => ctx.fillRect(38 + i * 6, 54 - size / 2, 4, size));
  ctx.font = '600 19px "Space Grotesk"';
  ctx.fillText('Nordic Acoustic Lab', 99, 61);
  ctx.font = '16px "JetBrains Mono"';
  ctx.fillText('NAL / 032', 859, 522);
}

function solis(ctx) {
  ctx.fillStyle = ramp(ctx, [0, 0, 110, 560], '#9d260b', '#f5591f', '#ff7b3a');
  ctx.fillRect(0, 0, 1000, 560);
  shadow(ctx, 580, 475, 460, 75, -.06, .82);
  for (let i = 0; i < 8; i++) {
    ctx.save();
    ctx.translate(500 + 45 * Math.sin(i * .9), 428 - 47 * i);
    const d = 84 + Math.sin(i * .85) * 65;
    const w = 238;
    const side = 130;
    const a = [-w, -d], b = [-w + side, -d - 83], c = [w, d - 83], e = [w - side, d];
    polygon(ctx, ramp(ctx, [-w, -d, w, d], '#631100', '#dd3508', '#ff672b'), a, e, [e[0], d + 33], [-w, 33 - d]);
    polygon(ctx, '#601500', e, c, [w, d - 50], [e[0], d + 33]);
    polygon(ctx, ramp(ctx, [0, -125, 0, d], '#ffb883', '#ff6d2a', '#ff9a54'), a, b, c, e);
    ctx.restore();
  }
  ctx.font = '700 87px "Space Grotesk"';
  ctx.fillStyle = '#fff3ce';
  ctx.fillText('Solis', 34, 106);
}

function monolith(ctx) {
  ctx.fillStyle = '#191a1b';
  ctx.fillRect(0, 0, 1000, 560);
  ctx.translate(557, 330);
  function disc(radius, ...colors) {
    ctx.fillStyle = ramp(ctx, [-280, -280, 280, 250], ...colors);
    ctx.beginPath();
    ctx.arc(0, 0, radius, 0, TAU);
    ctx.fill();
  }
  disc(451, '#0b0b09', '#c8c2af', '#2e2f31', '#faf5e5', '#515254');
  disc(422, '#7a7771', '#18191a', '#bab9b9', '#171717');
  disc(403, '#050505', '#696864', '#141514');
  disc(386, '#434442', '#1a1b1b', '#090909');
  for (let i = 0; i < 60; i++) {
    const major = i % 5 === 0;
    ctx.fillStyle = major ? '#fff6da' : '#bdbab2';
    ctx.fillRect(major ? -5 : -1, -364, major ? 10 : 2, major ? 55 : 18);
    ctx.rotate(TAU / 60);
  }
  ctx.fillStyle = '#e7e4dc';
  ctx.font = '500 29px "Space Grotesk"';
  ctx.textAlign = 'center';
  ctx.fillText('M O N O L I T H', 0, -165);
  ctx.rotate(-1.06);
  ctx.fillRect(-11, -197, 22, 225);
  ctx.rotate(2.03);
  ctx.fillRect(-7, -314, 14, 336);
  ctx.rotate(1.3);
  ctx.fillStyle = '#fe6325';
  ctx.fillRect(-2, -344, 4, 420);
  disc(17, '#ddd', '#5e5b54', '#aaa');
}

function vespera(ctx) {
  ctx.fillStyle = '#c2bdab';
  ctx.fillRect(0, 0, 1000, 560);
  ctx.translate(470, 282);
  ctx.rotate(-.22);
  ctx.shadowColor = '#12122085';
  ctx.shadowBlur = 30;
  ctx.shadowOffsetY = 28;
  ctx.fillStyle = '#182e9c';
  ctx.fillRect(-240, -204, 674, 427);
  ctx.fillStyle = '#f7f1e5';
  ctx.fillRect(-317, -226, 505, 480);
  ctx.shadowColor = 'transparent';
  ctx.fillStyle = '#181711';
  ctx.font = '155px "Instrument Serif"';
  ctx.fillText('Vespera', -298, -91);
  ctx.fillRect(-294, -63, 455, 2);
  ctx.fillStyle = '#172e9a';
  for (let i = 0; i < 12; i++) {
    ctx.fillRect(-291 + 38 * i, 40 - 72 * Math.sin(i * .56), 32, 137);
  }
  ctx.fillStyle = '#f7f1e5';
  ctx.font = 'italic 124px "Instrument Serif"';
  ctx.fillText('Ve', 246, 163);
}

function createPlate(project) {
  const canvas = document.createElement('canvas');
  canvas.width = 2000;
  canvas.height = 1120;
  const ctx = canvas.getContext('2d');
  ctx.scale(2, 2);
  project.draw(ctx);
  // Seeded paper grain keeps zoomed plates and small proofs identical.
  const pixels = ctx.getImageData(0, 0, canvas.width, canvas.height);
  let seed = 97;
  for (let i = 0; i < pixels.data.length; i += 4) {
    seed = (1664525 * seed + 1013904223) >>> 0;
    const noise = 18 * (seed / 4294967296 - .5);
    for (let c = i; c < i + 3; c++) pixels.data[c] += noise;
  }
  ctx.putImageData(pixels, 0, 0);
  return canvas;
}

function copyPlate(canvas, source, width) {
  canvas.width = width;
  canvas.height = Math.round(width * .56);
  const ctx = canvas.getContext('2d');
  ctx.imageSmoothingQuality = 'high';
  ctx.drawImage(source, 0, 0, canvas.width, canvas.height);
}

let selectedProject = 0;
function selectProject(index) {
  selectedProject = index;
  const project = projects[index];
  projects.forEach((item, i) => pressed(item.button, i === index));
  const lastSpace = project.name.lastIndexOf(' ');
  const italic = document.createElement('em');
  italic.textContent = project.name.slice(lastSpace);
  $('.project-title h3').replaceChildren(project.name.slice(0, lastSpace), italic);
  $('.project-title time').textContent = project.year;
  $('.details p').textContent = project.description;
  $('.details dl').replaceChildren(...[
    ['Rol', project.role], ['Stack', project.stack], ['Lámina', project.metric]
  ].map(([label, value]) => {
    const item = document.createElement('div');
    const dt = document.createElement('dt');
    const dd = document.createElement('dd');
    dt.textContent = label;
    dd.textContent = value;
    item.append(dt, dd);
    return item;
  }));
  if (project.plate) copyPlate($('#plate'), project.plate, 1500);
  $('#preview').setAttribute('aria-label', 'Ampliar ' + project.name + '. ' + project.alt);
  $('#project').scrollTop = 0;
}

projects.forEach((project, index) => {
  const tile = document.createElement('button');
  const thumb = document.createElement('canvas');
  tile.setAttribute('aria-label', project.name);
  tile.title = project.name;
  tile.append(thumb, project.short);
  tile.onclick = () => selectProject(index);
  $('#projects').append(tile);
  project.button = tile;
});

function prepareGallery() {
  for (const project of projects) {
    project.plate = createPlate(project);
    copyPlate($('canvas', project.button), project.plate, 360);
  }
  copyPlate($('#plate'), projects[selectedProject].plate, 1500);
  $('#preview').disabled = false;
}
selectProject(0);
$('#preview').disabled = true;
$('#preview').onclick = () => {
  const project = projects[selectedProject];
  copyPlate($('#viewer canvas'), project.plate, 2000);
  $('#viewer').setAttribute('aria-label', project.alt);
  $('#viewer').showModal();
};

// DPR-aware drafting surface and kinetic instrument.
function surface(canvas) {
  const ctx = canvas.getContext('2d');
  const view = { canvas, ctx, width: 0, height: 0, dpr: 0 };
  function size() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h) return;
    const dpr = Math.min(3, devicePixelRatio || 1);
    if (w === view.width && h === view.height && dpr === view.dpr) return;
    Object.assign(view, { width: w, height: h, dpr });
    canvas.width = Math.round(w * dpr);
    canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    wallpaperDirty = fieldDirty = true;
  }
  new ResizeObserver(size).observe(canvas);
  view.size = size;
  size();
  return view;
}
const wall = surface($('#desktop'));
const field = surface($('#field'));
const pointer = { x: 0, y: 0, targetX: 0, targetY: 0, velocity: 0 };
window.addEventListener('pointermove', event => {
  pointer.velocity = Math.min(65, pointer.velocity + Math.hypot(event.clientX - pointer.targetX, event.clientY - pointer.targetY) * .12);
  pointer.targetX = event.clientX;
  pointer.targetY = event.clientY;
  const coord = value => String(Math.round(value)).padStart(4, '0');
  $('#position').textContent = 'X ' + coord(event.clientX) + '   Y ' + coord(event.clientY);
});

function wallpaper(time) {
  const { ctx, width: w, height: h } = wall;
  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = colors.ink;
  ctx.lineWidth = 1;
  ctx.globalAlpha = .045;
  ctx.beginPath();
  for (let x = 0; x <= w; x += 32) { ctx.moveTo(x + .5, 0); ctx.lineTo(x + .5, h); }
  for (let y = 0; y <= h; y += 32) { ctx.moveTo(0, y + .5); ctx.lineTo(w, y + .5); }
  ctx.stroke();
  ctx.globalAlpha = .2;
  ctx.beginPath();
  for (let x = 0; x < w; x += 128) {
    for (let y = 0; y < h; y += 128) {
      ctx.moveTo(x - 3, y + .5);
      ctx.lineTo(x + 4, y + .5);
      ctx.moveTo(x + .5, y - 3);
      ctx.lineTo(x + .5, y + 4);
    }
  }
  ctx.stroke();
  ctx.strokeStyle = themeIndex === 1 ? '#704423' : colors.accent;
  ctx.lineWidth = .75;
  ctx.globalAlpha = .21;
  ctx.beginPath();
  const rows = 30;
  let previous = [];
  for (let row = 0; row <= rows; row++) {
    const v = row / rows;
    const line = [];
    for (let x = -20, i = 0; x <= w + 20; x += 12, i++) {
      const y = h * (.765 + .142 * v) + Math.sin(x / 136 + v * 2.8 + time) * 36
        - Math.cos(x / 91 - v * 1.25 - time * .7) * 22;
      const influence = Math.exp(-((x - pointer.x) ** 2 + (y - pointer.y) ** 2) / 38000);
      const px = x + (v - .5) * 35;
      const py = y - influence * (17 + pointer.velocity);
      line.push([px, py]);
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
      if (row && i % 2 === 0) { ctx.lineTo(...previous[i]); ctx.moveTo(px, py); }
    }
    previous = line;
  }
  ctx.stroke();
  ctx.globalAlpha = 1;
}

const sliders = all('.sliders input');
const modes = all('#modes button');
const presets = [[65, 55, 40], [78, 42, 62], [50, 78, 28]];
const sample = document.createElement('canvas');
const touch = { x: 0, y: 0, down: false, inside: false, force: 0 };
let mode = 0, phase = 0, paused = reduced.matches;
let specimenKey = '';
let amplitude, density, speed;

function settings() {
  for (const slider of sliders) {
    const value = Number(slider.value);
    const min = Number(slider.min);
    const level = (value - min) / (Number(slider.max || 100) - min);
    slider.style.setProperty('--level', level * 100 + '%');
    slider.previousElementSibling.value = slider.id === 'speed' ? (value / 40).toFixed(2) + 'x' : value;
  }
  [amplitude, density, speed] = sliders.map(input => Number(input.value));
  fieldDirty = true;
}

function setMode(index, preset = false) {
  mode = index;
  modes.forEach((item, i) => pressed(item, i === index));
  if (preset) sliders.forEach((slider, i) => { slider.value = presets[index][i]; });
  settings();
}

function pause(value) {
  paused = value;
  const control = $('#pause');
  control.title = paused ? 'Reanudar animación' : 'Pausar animación';
  control.setAttribute('aria-label', control.title);
  pressed(control, paused);
  control.innerHTML = icon(paused ? 'play' : 'pause');
  fieldDirty = true;
}

$('#controls').oninput = settings;
$('#controls').onsubmit = event => event.preventDefault();
$('#controls').onreset = event => {
  event.preventDefault();
  $('#phrase').value = 'KINETIK';
  phase = touch.force = 0;
  setMode(0, true);
  pause(reduced.matches);
};
modes.forEach((node, i) => { node.onclick = () => setMode(i); });
$('#pause').onclick = () => pause(!paused);
$('#snapshot').onclick = () => {
  if (fieldDirty) drawField();
  field.canvas.toBlob(blob => download(blob, 'kinetik-' + modes[mode].textContent.toLowerCase() + '-' + Date.now() + '.png'));
};
reduced.addEventListener('change', () => {
  pause(reduced.matches);
  pointer.velocity = 0;
  wallpaperDirty = true;
});
pause(paused);
settings();

function track(event) {
  const rect = field.canvas.getBoundingClientRect();
  touch.x = event.clientX - rect.left;
  touch.y = event.clientY - rect.top;
  touch.inside = true;
  fieldDirty = true;
}
field.canvas.onpointermove = track;
field.canvas.onpointerdown = event => {
  field.canvas.setPointerCapture(event.pointerId);
  touch.down = true;
  track(event);
};
field.canvas.onpointerleave = () => { touch.inside = false; };
field.canvas.onlostpointercapture = event => {
  touch.down = false;
  touch.inside = event.pointerType === 'mouse' && field.canvas.matches(':hover');
  fieldDirty = true;
};

function typeset(w, h, dpr) {
  const text = $('#phrase').value;
  const key = [text, w, h, dpr].join('|');
  if (key === specimenKey) return;
  specimenKey = key;
  sample.width = field.canvas.width;
  sample.height = field.canvas.height;
  const ctx = sample.getContext('2d');
  ctx.scale(dpr, dpr);
  ctx.textAlign = 'center';
  ctx.font = 'italic 100px "Instrument Serif"';
  const size = Math.min(h * .53, w * 72 / Math.max(1, ctx.measureText(text).width), w * .25);
  ctx.font = 'italic ' + size + 'px "Instrument Serif"';
  const metrics = ctx.measureText(text);
  const baseline = (h + metrics.actualBoundingBoxAscent - metrics.actualBoundingBoxDescent) / 2;
  ctx.fillStyle = '#F2EFE9';
  ctx.fillText(text, w / 2 - size * .035, baseline);
}

function drawField() {
  const { ctx, width: w, height: h, dpr } = field;
  if (!w || !h) return;
  ctx.fillStyle = themeIndex === 2 ? '#091324' : '#101114';
  ctx.fillRect(0, 0, w, h);
  const amber = themeIndex === 1 ? '#ffab62' : colors.warm;
  ctx.fillStyle = '#f2efe92b';
  for (let x = 12; x < w; x += 22) {
    for (let y = 12; y < h; y += 22) ctx.fillRect(x, y, 1, 1);
  }

  const rows = 10 + Math.round(density * .73);
  const columns = Math.ceil(w / (mode === 2 ? 11 : 5));
  const power = amplitude * h / 310;
  const radius = Math.min(145, w * .29);
  const falloff = radius * radius;
  const displacement = (x, y) => {
    const distance = ((x - touch.x) ** 2 + (y - touch.y) ** 2) / falloff;
    return distance < 1 ? touch.force * (1 - distance) ** 2 : 0;
  };
  const last = new Float32Array((columns + 1) * 2);
  ctx.lineWidth = mode === 2 ? .85 : .9;
  ctx.strokeStyle = amber;
  for (let row = 0; row <= rows; row++) {
    const v = row / rows;
    const depth = v - .5;
    ctx.globalAlpha = .24 + .62 * Math.cos(depth * 2.9) ** 2;
    ctx.beginPath();
    for (let i = 0; i <= columns; i++) {
      const u = i / columns;
      const x = u * w;
      let y;
      if (mode === 0) {
        const a = u * 8.3 + phase;
        y = h * (.5 + depth * .48) + power * (1.02 * Math.sin(a + v * 4.1)
          + .52 * Math.cos(u * 11 - v * 2.7 - phase * .78) + .36 * Math.sin(u * 4.2 - v * 4.2 + phase));
      } else if (mode === 1) {
        y = h * (.5 + depth * .69) + power * Math.sin(16 * u - phase * 1.8 + 3 * v)
          * (.63 + .38 * Math.cos(9 * u + phase));
      } else {
        y = h * (.5 + depth * .76) + power * .73 * Math.sin(17 * Math.hypot(u - .5, depth * .52) - phase * 1.5);
      }
      const force = displacement(x, y);
      const px = x + (x - touch.x) * force;
      const py = y + (y - touch.y) * force;
      if (i === 0) ctx.moveTo(px, py);
      else ctx.lineTo(px, py);
      if (mode === 2 && row) {
        ctx.lineTo(last[2 * i], last[2 * i + 1]);
        ctx.moveTo(px, py);
      }
      last[2 * i] = px;
      last[2 * i + 1] = py;
    }
    ctx.stroke();
  }
  ctx.globalAlpha = 1;
  // Draw narrow columns of the live typeset phrase along the moving field.
  typeset(w, h, dpr);
  const step = Math.max(2, Math.round(dpr * 3));
  ctx.save();
  ctx.resetTransform();
  for (let x = 0; x < sample.width; x += step) {
    const u = x / sample.width;
    const bend = Math.sin(u * (mode === 1 ? 18 : 8) + phase * 1.4) * power * .125;
    const force = displacement(x / dpr, h / 2);
    const offset = bend + force * (h / 2 - touch.y) * .54;
    ctx.drawImage(sample, x, 0, step, sample.height, x, offset * dpr, step, sample.height);
  }
  ctx.restore();
}

let prior = 0, lastWall = 0, fpsTime = 0, frames = 0;
function animate(now) {
  if (!prior) fpsTime = now;
  const dt = Math.min(50, now - prior);
  prior = now;
  if (wall.dpr !== Math.min(3, devicePixelRatio || 1)) {
    wall.size();
    field.size();
  }
  if (wallpaperDirty || (!reduced.matches && now - lastWall >= 40)) {
    pointer.x += (pointer.targetX - pointer.x) * .32;
    pointer.y += (pointer.targetY - pointer.y) * .32;
    pointer.velocity *= .8;
    wallpaper(reduced.matches ? 0 : now * .00016);
    wallpaperDirty = false;
    lastWall = now;
  }
  if (!lab.node.hidden) {
    const target = touch.inside ? (touch.down ? -.93 : 1.32) : 0;
    const changing = Math.abs(target - touch.force) > .001;
    touch.force += (target - touch.force) * (reduced.matches ? 1 : .22);
    const running = !paused && speed > 0;
    if (running) phase += dt * .000021 * speed;
    if (running || fieldDirty || changing) {
      drawField();
      frames++;
      fieldDirty = false;
    }
    if (!running || now - fpsTime >= 650) {
      const value = running ? Math.round(frames * 1000 / (now - fpsTime)) + ' FPS' : '0 FPS';
      if ($('#fps').textContent !== value) $('#fps').textContent = value;
      fpsTime = now;
      frames = 0;
    }
  } else {
    frames = 0;
    fpsTime = now;
  }
  requestAnimationFrame(animate);
}
Promise.allSettled([
  document.fonts.load('600 19px "Space Grotesk"'),
  document.fonts.load('400 16px "JetBrains Mono"'),
  document.fonts.load('400 155px "Instrument Serif"'),
  document.fonts.load('italic 100px "Instrument Serif"')
]).then(() => {
  specimenKey = '';
  fieldDirty = true;
  prepareGallery();
});
requestAnimationFrame(animate);

// Terminal. Responses and command echoes always use text nodes.
const glyphs = {
  K: [17, 18, 20, 24, 20, 18, 17], I: [31, 4, 4, 4, 4, 4, 31],
  N: [17, 25, 25, 21, 19, 19, 17], E: [31, 16, 16, 30, 16, 16, 31],
  T: [31, 4, 4, 4, 4, 4, 4]
};
let dots = '';
[...'KINETIK'].forEach((letter, index) => {
  glyphs[letter].forEach((bits, y) => {
    for (let x = 0; x < 5; x++) {
      if (bits & (16 >> x)) dots += '<circle cx="' + (index * 6 + x + .5) + '" cy="' + (y + .5) + '" r=".41"/>';
    }
  });
});
$('#matrix').innerHTML = dots;
const commands = [];
let cursor = 0, draft = '';
const input = $('#command');
input.placeholder = ' ';
const historyLog = $('#history');

function interpret(line) {
  const [command, ...args] = line.toLowerCase().split(/\s+/);
  const arg = args.join(' ');
  switch (command) {
    case 'help':
      return [
        'projects   Ver proyectos del estudio', 'stack      Herramientas de trabajo',
        'theme      dark | stone | cobalt', 'contact    Preparar un brief',
        'status     Estado del escritorio', 'open       cases | lab | terminal | booking',
        'clear      Limpiar terminal'
      ].join('\n');
    case 'projects':
      return projects.map(item => item.year + '  ' + item.name).join('\n') + '\nUsa «open cases» para explorar las láminas.';
    case 'stack':
      return 'Diseño: Figma, Blender\nWeb: Astro, Three.js, WebGL, Web Audio\nHardware: C++, LVGL';
    case 'theme': {
      if (!arg) return themes[themeIndex][1] + ' · Usa theme dark, theme stone o theme cobalt.';
      const index = themes.findIndex(([id, , key]) => arg === key || arg === id);
      if (index < 0) return 'Tema desconocido. Usa dark, stone o cobalt.';
      setTheme(index);
      return 'Tema activo: ' + themes[index][1];
    }
    case 'contact':
      return 'Kinetik Studio · Estocolmo / Madrid\nEscribe «open booking» para preparar un brief y proponer una llamada.';
    case 'status':
      return themes[themeIndex][1] + ' · Audio ' + (playing ? 'activo' : 'silenciado') +
        '\nVentanas abiertas: ' + stack.map(app => app.short).join(', ');
    case 'open': {
      const found = apps.find(app => [app.id, app.short.toLowerCase(), app.title.toLowerCase()].includes(arg))
        || ({ cases, projects: cases, brief: booking, lab, casos: cases })[arg];
      if (!apps.includes(found)) return 'Usa open cases, open lab, open terminal u open booking.';
      activate(found);
      return 'Abriendo ' + found.title;
    }
    default:
      return 'Comando desconocido. Escribe «help» para ver las opciones.';
  }
}

function runCommand(raw) {
  const line = raw.trim();
  if (!line) return;
  if (commands.at(-1) !== line) commands.push(line);
  if (commands.length > 120) commands.shift();
  cursor = commands.length;
  input.value = draft = '';
  if (line.toLowerCase() === 'clear') {
    historyLog.replaceChildren();
  } else {
    const block = document.createElement('div');
    const prompt = document.createElement('b');
    prompt.textContent = 'kinetik@studio:~$ ';
    block.append(prompt, line + '\n' + interpret(line) + '\n\n');
    historyLog.append(block);
    if (historyLog.childElementCount > 120) historyLog.firstElementChild.remove();
  }
  $('#console').scrollTop = $('#console').scrollHeight;
  if (active === terminal && !mobile.matches) input.focus({ preventScroll: true });
}

$('#prompt').onsubmit = event => { event.preventDefault(); runCommand(input.value); };
input.onkeydown = event => {
  if (!['ArrowUp', 'ArrowDown'].includes(event.key)) return;
  event.preventDefault();
  if (cursor === commands.length) draft = input.value;
  cursor = clamp(cursor + (event.key === 'ArrowUp' ? -1 : 1), 0, commands.length);
  input.value = commands[cursor] ?? draft;
  input.setSelectionRange(input.value.length, input.value.length);
};
$('#console').onclick = event => {
  if (!event.target.closest('button') && !window.getSelection().toString()) input.focus();
};
all('#quick button').forEach(node => { node.onclick = () => runCommand(node.textContent); });

// Brief composer. Suggested times are illustrative, never a remote booking.
const brief = $('#brief-form');
const receipt = $('#receipt');
const scopeButtons = all('#scopes button');
const selectedScopes = () => scopeButtons.filter(item => item.getAttribute('aria-pressed') === 'true');
const dateFormat = new Intl.DateTimeFormat('es-ES', {
  timeZone: 'Europe/Madrid', weekday: 'long', day: 'numeric', month: 'long', year: 'numeric'
});
const date = new Date();
for (let i = 0; i < 4;) {
  date.setUTCDate(date.getUTCDate() + 1);
  date.setUTCHours(12, 0, 0, 0);
  if ([0, 6].includes(date.getUTCDay())) continue;
  const slot = dateFormat.format(date) + (i % 2 ? ' · 16:00' : ' · 10:30');
  $('#slot').add(new Option(slot, slot));
  i++;
}
function clearError() {
  $('#error').textContent = '';
  all('[aria-invalid]', brief).forEach(item => item.removeAttribute('aria-invalid'));
}
scopeButtons.forEach(item => {
  item.onclick = () => {
    pressed(item, !selectedScopes().includes(item));
    clearError();
  };
});
brief.oninput = clearError;

function invalid(node, message) {
  node.setAttribute('aria-invalid', 'true');
  $('#error').textContent = message;
  node.focus();
}

let reference;
brief.onsubmit = event => {
  event.preventDefault();
  clearError();
  const scopes = selectedScopes().map(item => item.textContent);
  if (!scopes.length) return invalid(scopeButtons[0], 'Elige al menos un área del proyecto.');
  const { plazo, presupuesto, cita, nombre, correo, notas } = brief.elements;
  if (!plazo.value) return invalid(plazo, 'Elige un plazo o selecciona «Flexible».');
  if (!presupuesto.value) return invalid(presupuesto, 'Elige un rango o selecciona «Por definir».');
  if (!nombre.value.trim()) return invalid(nombre, 'Escribe tu nombre.');
  if (!correo.validity.valid || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(correo.value)) {
    return invalid(correo, 'Escribe un correo válido, por ejemplo tu@estudio.com.');
  }
  reference = 'KNT-' + crypto.getRandomValues(new Uint32Array(1))[0].toString(16).toUpperCase().padStart(8, '0');
  $('pre', receipt).textContent = [
    'Referencia: ' + reference, 'Nombre: ' + nombre.value.trim(), 'Correo: ' + correo.value,
    'Alcance: ' + scopes.join(', '), 'Plazo: ' + plazo.value, 'Presupuesto: ' + presupuesto.value,
    'Propuesta de llamada (Madrid): ' + cita.value,
    notas.value.trim() && 'Notas: ' + notas.value.trim()
  ].filter(Boolean).join('\n');
  brief.hidden = true;
  receipt.hidden = false;
  $('.brief').scrollTop = 0;
  receipt.focus();
};
$('#save').onclick = () => {
  const body = 'Kinetik Studio · Brief local\n' + $('pre', receipt).textContent + '\nCita sin confirmar.';
  download(new Blob([body], { type: 'text/plain;charset=utf-8' }), reference + '.txt');
};
$('#edit').onclick = () => {
  receipt.hidden = true;
  brief.hidden = false;
  scopeButtons[0].focus();
};

// Native dialog owns focus trapping and restores the invoking control.
const palette = $('#palette');
const query = $('#query');
const options = $('#options');
let actions = [], matches = [], current = 0;
function listActions() {
  return [
    ...apps.map(app => ({
      name: app.title, type: 'Aplicación', terms: app.id + ' ' + app.short, glyph: app.glyph,
      run: () => activate(app)
    })),
    ...projects.map((project, index) => ({
      name: project.name, type: 'Proyecto', glyph: 'folder',
      run: () => { selectProject(index); activate(cases); }
    })),
    ...themes.map(([id, name, key], index) => ({
      name, type: 'Tema', terms: id + ' ' + key + ' theme', glyph: 'theme',
      run: () => setTheme(index)
    })),
    ...modes.map((item, index) => ({
      name: item.textContent, type: 'Laboratorio', terms: 'preset modo lab', glyph: 'wave',
      run: () => { setMode(index, true); activate(lab); }
    })),
    {
      name: playing ? 'Silenciar ambiente' : 'Activar sonido ambiente',
      type: 'Audio', glyph: playing ? 'mute' : 'audio', run: toggleAudio
    }
  ];
}
const normalize = text => text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
function score(action, term) {
  if (!term) return 0;
  const name = normalize(action.name);
  const text = normalize([action.name, action.type, action.terms].join(' '));
  if (name.startsWith(term)) return 0;
  if (text.includes(term)) return 1;
  let offset = -1;
  for (const letter of term) {
    offset = text.indexOf(letter, offset + 1);
    if (offset < 0) return Infinity;
  }
  return 2 + offset;
}
function highlight(index, scroll = true) {
  if (!matches.length) return;
  current = (index + matches.length) % matches.length;
  const nodes = all('button', options);
  nodes.forEach((node, i) => node.setAttribute('aria-selected', String(i === current)));
  query.setAttribute('aria-activedescendant', nodes[current].id);
  if (scroll) nodes[current].scrollIntoView({ block: 'nearest' });
}
function choose(index) {
  const item = matches[index];
  if (!item) return;
  palette.close();
  item.run();
}
function search() {
  const term = normalize(query.value.trim());
  matches = actions.map(item => ({ item, rank: score(item, term) }))
    .filter(entry => Number.isFinite(entry.rank))
    .sort((a, b) => a.rank - b.rank).map(entry => entry.item);
  options.replaceChildren(...matches.map((action, index) => {
    const node = button(action.name, action.glyph, () => choose(index));
    node.id = 'action-' + index;
    node.tabIndex = -1;
    node.setAttribute('role', 'option');
    node.removeAttribute('title');
    const category = document.createElement('small');
    category.textContent = action.type;
    node.append(action.name, category);
    node.onpointermove = () => { if (index !== current) highlight(index, false); };
    return node;
  }));
  query.removeAttribute('aria-activedescendant');
  $('#empty').hidden = matches.length > 0;
  options.scrollTop = 0;
  highlight(0, false);
}
function openPalette() {
  if (palette.open) return palette.close();
  if ($('#viewer').open) $('#viewer').close();
  actions = listActions();
  query.value = '';
  search();
  palette.showModal();
  query.focus();
}

all('.palette-trigger').forEach(item => { item.onclick = openPalette; });
all('dialog').forEach(dialog => {
  $('.dismiss', dialog).onclick = () => dialog.close();
  dialog.onclick = event => {
    if (event.target !== dialog) return;
    const box = dialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) dialog.close();
  };
});
query.oninput = search;
window.addEventListener('keydown', event => {
  if (event.isComposing) return;
  if ((event.metaKey || event.ctrlKey) && event.key.toLowerCase() === 'k') {
    event.preventDefault();
    if (!event.repeat) openPalette();
  } else if (palette.open) {
    if (event.key === 'Escape') {
      event.preventDefault();
      palette.close();
    } else if (event.key === 'ArrowDown' || event.key === 'ArrowUp') {
      event.preventDefault();
      highlight(current + (event.key === 'ArrowDown' ? 1 : -1));
    } else if (event.key === 'Enter' && event.target === query) {
      event.preventDefault();
      choose(current);
    }
  }
});
