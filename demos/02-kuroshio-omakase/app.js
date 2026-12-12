'use strict';

const $ = selector => document.querySelector(selector);
const all = selector => Array.from(document.querySelectorAll(selector));
const clamp = n => Math.max(0, Math.min(n, 1));
const reduced = matchMedia('(prefers-reduced-motion: reduce)');

function svgElement(tag, attributes, parent) {
  const node = document.createElementNS('http://www.w3.org/2000/svg', tag);
  for (const [name, value] of Object.entries(attributes)) node.setAttribute(name, value);
  parent.append(node);
  return node;
}

function makeButton(parent, key, value) {
  const button = document.createElement('button');
  button.type = 'button';
  button.dataset[key] = value;
  parent.append(button);
  return button;
}

const header = $('#header');
const menu = $('#menu');
function toggleNav(open) {
  header.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', open);
  if (open) $('nav a').focus({ preventScroll: true });
  menu.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
  $('#menu path').setAttribute('d', open ? 'M4 4l20 20M4 24 24 4' : 'M1 10h26M1 18h26');
}
menu.addEventListener('click', () => toggleNav(!header.classList.contains('open')));
document.addEventListener('click', event => {
  if (header.classList.contains('open') && !menu.contains(event.target)) toggleNav(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && header.classList.contains('open')) {
    toggleNav(false);
    menu.focus();
  }
});
header.addEventListener('focusout', event => {
  if (event.relatedTarget && !header.contains(event.relatedTarget)) toggleNav(false);
});

// Cada perfil usa la misma escala de 0 a 10, en sentido horario desde umami.
const courses = [
  { short: 'Sakizuke', name: 'Sakizuke', kanji: '先付', translation: 'Apertura de tomate de mar y yuzu', origin: 'Kioto', days: 1,
    sake: 'Tedorigawa', region: 'Ishikawa', style: 'Junmai Ginjo', temp: 8, taste: [7, 5, 8, 9, 1] },
  { short: 'Hassun', name: 'Hassun', kanji: '八寸', translation: 'Bocados de invierno, castaña y caballa curada', origin: 'Kioto', days: 3,
    sake: 'Kokuryu', region: 'Fukui', style: 'Ginjo', temp: 10, taste: [7, 7, 6, 4, 3] },
  { short: 'Otsukuri', name: 'Otsukuri', kanji: '造り', translation: 'Cortes finos de lenguado con kombu', origin: 'Toyama', days: 4,
    sake: 'Hakkaisan', region: 'Niigata', style: 'Junmai Ginjo', temp: 9, taste: [8, 3, 6, 5, 1] },
  { short: 'Hotate', name: 'Hotate', translation: 'Vieira a la brasa, espuma de dashi y shiso', origin: 'Hokkaidō', days: 1,
    sake: 'Otokoyama', region: 'Hokkaidō', style: 'Tokubetsu Junmai', temp: 14, taste: [8, 8, 5, 3, 9], image: './assets/dish-kaiseki.jpg' },
  { short: 'Chawanmushi', name: 'Chawanmushi', kanji: '茶碗蒸', translation: 'Flan salado al vapor con erizo', origin: 'Nagasaki', days: 0,
    sake: 'Banshu Ikkon', region: 'Hyōgo', style: 'Junmai Ginjo', temp: 16, taste: [10, 6, 8, 1, 2] },
  { short: 'Nigiri', name: 'Nigiri de otoro', translation: 'Ventresca de atún sobre arroz avinagrado', origin: 'Ōma, Aomori', days: 14,
    sake: 'Denshu', region: 'Aomori', style: 'Tokubetsu Junmai', temp: 18, taste: [10, 7, 4, 6, 1], image: './assets/hero-omakase.jpg' },
  { short: 'Yakimono', name: 'Kinmedai yakimono', kanji: '焼物', translation: 'Alfonsino asado con miso blanco', origin: 'Shizuoka', days: 5,
    sake: 'Kikusui', region: 'Niigata', style: 'Junmai Ginjo', temp: 12, taste: [9, 6, 7, 3, 8] },
  { short: 'Shokuji', name: 'Shokuji', kanji: '食事', translation: 'Arroz en olla de barro con anguila lacada', origin: 'Aichi', days: 2,
    sake: 'Masumi', region: 'Nagano', style: 'Junmai', temp: 40, taste: [9, 8, 6, 2, 7] },
  { short: 'Mizugashi', name: 'Mizugashi', kanji: '水菓子', translation: 'Caqui de invierno y té tostado hōjicha', origin: 'Nara', days: 7,
    sake: 'Dassai 45', region: 'Yamaguchi', style: 'Junmai Daiginjo', temp: 7, taste: [2, 10, 1, 5, 4] }
];

const rail = $('#courses');
const nodes = courses.map((item, i) => {
  const button = makeButton(rail, 'course', i + 1);
  button.setAttribute('aria-controls', 'course');
  button.setAttribute('aria-label', `Tiempo ${i + 1}, ${item.name}`);
  button.innerHTML = `<span class="data">${i + 1}</span>${item.short}`;
  button.addEventListener('click', () => selectCourse(i));
  return button;
});
for (let i = 0; i < 27; i++) svgElement('use', { href: '#wave', y: i * 5 }, $('#waves'));

const coordinates = (i, value) => {
  const angle = i * 2 * Math.PI / 5;
  return [165 + 9.6 * value * Math.sin(angle), 128 - 9.6 * value * Math.cos(angle)];
};
const points = values => values.map((value, i) => coordinates(i, value).join(',')).join(' ');
for (let n = 2; n <= 10; n += 2) {
  svgElement('polygon', { points: points(Array(5).fill(n)) }, $('#axes'));
}
const vertices = courses[0].taste.map((_, i) => {
  const [x2, y2] = coordinates(i, 10);
  svgElement('line', { x1: 165, y1: 128, x2, y2 }, $('#axes'));
  return svgElement('circle', { r: 3.7 }, $('#vertices'));
});
let index = 0;
let values = courses[0].taste;
let morph = null;

function drawRadar(taste) {
  values = taste;
  $('#flavor').setAttribute('points', points(values));
  vertices.forEach((vertex, i) => {
    const [x, y] = coordinates(i, values[i]);
    vertex.setAttribute('cx', x);
    vertex.setAttribute('cy', y);
  });
}

function selectCourse(i) {
  const item = courses[i];
  index = i;
  nodes.forEach((button, n) => {
    button.setAttribute('aria-pressed', i === n);
    button.tabIndex = i === n ? 0 : -1;
  });
  $('#prev').disabled = i === 0;
  $('#next-course').disabled = i === courses.length - 1;
  $('#count').textContent = `${i + 1} / ${courses.length}`;
  $('.progress').setAttribute('aria-valuenow', i + 1);
  $('.progress div').style.transform = `scaleX(${(i + 1) / courses.length})`;
  $('#name').textContent = item.name;
  $('#translation').textContent = item.translation;
  $('#origin').textContent = item.origin;
  $('#age').textContent = item.days + (item.days === 1 ? ' día' : ' días');
  $('#sake').innerHTML = `${item.sake} · ${item.region}<br>${item.style} · <span class="data">${item.temp} °C</span>`;
  $('#kanji').textContent = item.kanji || '';
  const photo = $('#course-image');
  if (item.image && photo.getAttribute('src') !== item.image) photo.src = item.image;
  photo.hidden = !item.image;
  $('.course-art').classList.toggle('has-photo', Boolean(item.image));
  const axes = all('.axis-labels text').map((label, n) => label.textContent + ' ' + item.taste[n]);
  $('#radar').setAttribute('aria-label', 'Intensidad sobre diez. ' + axes.join(', '));
  if (reduced.matches || item.taste === values) {
    morph = null;
    drawRadar(item.taste);
  } else {
    morph = { from: values, to: item.taste, start: performance.now() };
    requestFrame();
  }
  const selected = nodes[i];
  if (rail.scrollHeight > rail.clientHeight) {
    const y = selected.offsetTop;
    if (y < rail.scrollTop || y + selected.offsetHeight > rail.scrollTop + rail.clientHeight) {
      rail.scrollTop = y - (rail.clientHeight - selected.offsetHeight) / 2;
    }
  }
}
rail.addEventListener('keydown', event => {
  const moves = { ArrowLeft: index - 1, ArrowUp: index - 1, ArrowRight: index + 1,
    ArrowDown: index + 1, Home: 0, End: nodes.length - 1 };
  if (!Object.prototype.hasOwnProperty.call(moves, event.key)) return;
  event.preventDefault();
  selectCourse((moves[event.key] + nodes.length) % nodes.length);
  nodes[index].focus({ preventScroll: true });
});
$('#prev').addEventListener('click', () => selectCourse(index - 1));
$('#next-course').addEventListener('click', () => selectCourse(index + 1));
selectCourse(0);

// Fechas civiles de Santiago. El mediodía UTC sirve de referencia al cambiar de mes.
const calendar = new Intl.DateTimeFormat('es-CL', {
  timeZone: 'America/Santiago', year: 'numeric', month: '2-digit', day: '2-digit',
  hour: '2-digit', minute: '2-digit', hourCycle: 'h23'
});
function nowInSantiago() {
  const parts = Object.fromEntries(calendar.formatToParts(new Date()).map(p => [p.type, p.value]));
  return { date: `${parts.year}-${parts.month}-${parts.day}`, time: parts.hour + ':' + parts.minute };
}
const describe = (date, options) => new Date(date + 'T12:00:00Z').toLocaleDateString('es-CL', { ...options, timeZone: 'UTC' });
const fullDate = date => describe(date, { weekday: 'long', day: 'numeric', month: 'long' });
const money = value => 'CLP ' + value.toLocaleString('es-CL');
const shifts = all('[name="time"]');
const pairings = all('[name="pairing"]');
const chips = all('#chips button');
const form = $('#reservar');
const confirmButton = $('#confirm');
const storageKey = 'kuroshio.reservas.v1';
const selectedSeats = new Set();
let day;
let reservations = [];
let storageReady = true;
let busy = false;
let confirmed = false;

function loadReservations() {
  try {
    const data = JSON.parse(localStorage.getItem(storageKey) || '[]');
    if (!Array.isArray(data) || !data.every(r => r && Array.isArray(r.seats))) throw new Error();
    reservations = data;
    storageReady = true;
  } catch {
    storageReady = false;
    $('#error').textContent = 'No se pudo leer el historial. Habilita el almacenamiento local y vuelve a intentarlo.';
  }
}

function buildCalendar() {
  const now = nowInSantiago();
  const start = new Date(now.date + 'T12:00:00Z');
  if (now.time >= shifts[1].value) start.setUTCDate(start.getUTCDate() + 1);
  $('#days').textContent = '';
  const months = new Set();
  let firstOpen;
  for (let n = 0; n < 14; n++) {
    const date = start.toISOString().slice(0, 10);
    const closed = [1, 2].includes(start.getUTCDay());
    const button = makeButton($('#days'), 'date', date);
    if (!closed && !firstOpen) firstOpen = date;
    months.add(describe(date, { month: 'long' }));
    button.disabled = closed;
    button.setAttribute('aria-label', fullDate(date) + (closed ? ', cerrado' : ''));
    button.innerHTML = `${describe(date, { weekday: 'short' }).replace('.', '')}<span class="data">${start.getUTCDate()}</span>`;
    button.addEventListener('click', () => {
      if (day !== date) chooseDate(date);
    });
    start.setUTCDate(start.getUTCDate() + 1);
  }
  $('#month').textContent = [...months].join(' / ');
  chooseDate(firstOpen);
}

function chooseDate(date) {
  day = date;
  const now = nowInSantiago();
  all('[data-date]').forEach(b => b.setAttribute('aria-pressed', b.dataset.date === day));
  shifts.forEach(r => { r.disabled = day === now.date && r.value <= now.time; });
  if (shifts.some(r => r.disabled && r.checked)) {
    const next = shifts.find(r => !r.disabled);
    if (next) next.checked = true;
  }
  resetSeats();
}

// La semilla mantiene el mismo plano para una fecha y un turno, incluso al recargar.
function occupied(slot) {
  let seed = 17;
  for (const character of slot) seed = (Math.imul(seed, 31) + character.charCodeAt(0)) >>> 0;
  const count = 2 + seed % 2;
  const available = [1, 2, 3, 4, 5, 6, 7, 8];
  const taken = new Set();
  for (let n = 0; n < count; n++) {
    seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0;
    taken.add(available.splice(Math.floor(seed / 4294967296 * available.length), 1)[0]);
  }
  return taken;
}
const currentTime = () => form.elements.time.value;
function mine() {
  return new Set(reservations.filter(r => r.date === day && r.time === currentTime()).flatMap(r => r.seats));
}

// La barra es un arco de círculo: el itamae trabaja en el centro, los ocho asientos miran hacia él.
const BAR = { cx: 180, cy: -57, outer: 187, inner: 161, seat: 210, from: 148.5, to: 31.5, h: 180 };
const polar = (r, deg, dx = 0) => {
  const a = deg * Math.PI / 180;
  return [+(BAR.cx + dx + r * Math.cos(a)).toFixed(2), +(BAR.cy + r * Math.sin(a)).toFixed(2)];
};
const arcLine = (r, dx = 0) => {
  const [x0, y0] = polar(r, BAR.from, dx);
  const [x1, y1] = polar(r, BAR.to, dx);
  return `M${x0} ${y0}A${r} ${r} 0 0 0 ${x1} ${y1}`;
};
const [ix, iy] = polar(BAR.inner, BAR.to);
const [jx, jy] = polar(BAR.inner, BAR.from);
const counterShape = `${arcLine(BAR.outer)}L${ix} ${iy}A${BAR.inner} ${BAR.inner} 0 0 1 ${jx} ${jy}Z`;
['#arc-body', '#arc-clip'].forEach(id => $(id).setAttribute('d', counterShape));
$('#arc-shadow').setAttribute('d', counterShape);
$('#arc-shadow').setAttribute('transform', 'translate(0 7)');
$('#arc-front').setAttribute('d', arcLine(BAR.outer - .6));
$('#arc-back').setAttribute('d', arcLine(BAR.inner + .6));
for (let r = BAR.inner + 1.4, i = 0; r < BAR.outer - 1; r += 1.15 + (i % 3) * .55, i++) {
  svgElement('path', { d: arcLine(r, Math.sin(i * 1.7) * 2.6), 'stroke-width': i % 5 ? .22 : .5 }, $('#grain'));
}
const seatAngles = Array.from({ length: 8 }, (_, i) => 140 - i * (100 / 7));
const settings = seatAngles.map(angle => {
  const [x, y] = polar((BAR.outer + BAR.inner) / 2, angle);
  const g = svgElement('g', { transform: `translate(${x} ${y}) rotate(${(angle - 90).toFixed(2)})`, class: 'setting' }, $('#settings'));
  svgElement('rect', { x: -8, y: -7, width: 16, height: 8, rx: 1.4 }, g);
  svgElement('path', { d: 'M-7 5.2H7M-7 7.4H7' }, g);
  return g;
});
const seats = seatAngles.map((angle, i) => {
  const number = i + 1;
  const button = makeButton($('#seats'), 'seat', number);
  button.innerHTML = `<span>${number}</span>`;
  button.addEventListener('click', () => {
    if (selectedSeats.has(number)) selectedSeats.delete(number);
    else if (selectedSeats.size < 4) selectedSeats.add(number);
    else {
      $('#seat-note').textContent = 'Máximo cuatro asientos. Deselecciona uno para cambiarlo.';
      return;
    }
    renderSeats();
  });
  return button;
});

function resetSeats() {
  selectedSeats.clear();
  renderSeats();
}
// Los taburetes se alejan del borde cuando el área táctil mínima (44 px) pesa más que el dibujo.
function placeSeats() {
  const w = $('.counter').clientWidth || 600;
  const r = BAR.outer + 3 + Math.max(44, w * .086) / 2 * 360 / w;
  seats.forEach((button, i) => {
    const [x, y] = polar(r, seatAngles[i]);
    button.style.left = (x / 360 * 100) + '%';
    button.style.top = (y / BAR.h * 100) + '%';
  });
}
placeSeats();
function renderSeats() {
  const taken = occupied(day + currentTime());
  const saved = mine();
  seats.forEach((button, i) => {
    const n = i + 1;
    const selected = selectedSeats.has(n);
    button.classList.toggle('taken', taken.has(n));
    button.classList.toggle('mine', saved.has(n));
    settings[i].classList.toggle('is-taken', taken.has(n));
    settings[i].classList.toggle('is-mine', saved.has(n));
    settings[i].classList.toggle('is-chosen', selected && !saved.has(n));
    button.disabled = saved.has(n) || taken.has(n);
    button.setAttribute('aria-pressed', selected && !saved.has(n));
    const status = saved.has(n) ? 'tuyo' : taken.has(n) ? 'ocupado' : selected ? 'seleccionado' : 'libre';
    button.setAttribute('aria-label', `Asiento ${n}, ${status}`);
  });
  $('#seat-note').textContent = seats.every(b => b.disabled) ? 'Turno completo. Elige otra fecha u horario.' : '';
  updateSummary();
}
function booking() {
  const seats = [...selectedSeats].sort((a, b) => a - b);
  const pairing = Number(form.elements.pairing.value);
  const restrictions = chips.filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.textContent);
  return { date: day, time: currentTime(), seats, restrictions, pairing, total: seats.length * (185000 + pairing) };
}
function updateSummary() {
  const data = booking();
  const count = data.seats.length;
  $('#when').innerHTML = `${fullDate(day)} · <span class="data">${data.time}</span>`;
  $('#who').textContent = count ? `${count} ${count === 1 ? 'invitado · Asiento' : 'invitados · Asientos'} ${data.seats.join(', ')}` : 'Elige tus asientos';
  $('#total').textContent = money(data.total);
  confirmButton.disabled = busy || confirmed || !count;
  if (storageReady) $('#error').textContent = '';
}
shifts.forEach(r => r.addEventListener('change', resetSeats));
pairings.forEach(r => r.addEventListener('change', updateSummary));
chips.forEach(button => {
  const mark = svgElement('svg', { 'aria-hidden': true }, button);
  svgElement('use', { href: '#check' }, mark);
  button.prepend(mark);
  button.addEventListener('click', () => {
    const active = button.getAttribute('aria-pressed') !== 'true';
    button.setAttribute('aria-pressed', active);
    if (button.id === 'alcohol-free') {
      if (active) pairings[0].checked = true;
      pairings.slice(1).forEach(r => { r.disabled = active; });
    }
    updateSummary();
  });
});

async function saveBooking(data) {
  loadReservations();
  if (!storageReady) return;
  const now = nowInSantiago();
  if (data.date + data.time <= now.date + now.time) {
    buildCalendar();
    $('#error').textContent = 'Este turno ya comenzó. Revisa la fecha y elige tus asientos de nuevo.';
    return;
  }
  const saved = mine();
  if (data.seats.some(n => saved.has(n))) {
    resetSeats();
    $('#error').textContent = 'La disponibilidad cambió. Elige otros asientos.';
    return;
  }
  let code;
  do {
    code = 'KRS-' + Math.floor(Math.random() * 36 ** 4).toString(36).padStart(4, '0').toUpperCase();
  } while (reservations.some(r => r.code === code));
  const next = [...reservations, { ...data, code }];
  localStorage.setItem(storageKey, JSON.stringify(next));
  reservations = next;
  confirmed = true;
  renderSeats();
  $('#code').textContent = code;
  $('#receipt').hidden = false;
  $('#again').hidden = false;
  confirmButton.hidden = true;
  $('#receipt').focus();
}
form.addEventListener('submit', async event => {
  event.preventDefault();
  if (busy || confirmed || !selectedSeats.size) return;
  const data = booking();
  busy = true;
  $('#options').disabled = true;
  confirmButton.disabled = true;
  confirmButton.textContent = 'Reservando…';
  confirmButton.setAttribute('aria-busy', 'true');
  try {
    await new Promise(resolve => setTimeout(resolve, 650));
    if (navigator.locks) await navigator.locks.request(storageKey, () => saveBooking(data));
    else await saveBooking(data);
  } catch {
    $('#error').textContent = 'No se pudo guardar la reserva. Revisa el espacio y los permisos de este navegador e inténtalo de nuevo.';
  } finally {
    busy = false;
    $('#options').disabled = confirmed;
    confirmButton.textContent = 'Confirmar reserva';
    confirmButton.removeAttribute('aria-busy');
    confirmButton.disabled = confirmed || !selectedSeats.size;
  }
});
$('#again').addEventListener('click', () => {
  confirmed = false;
  $('#options').disabled = false;
  $('#receipt').hidden = true;
  $('#again').hidden = true;
  confirmButton.hidden = false;
  chips.forEach(b => b.setAttribute('aria-pressed', false));
  pairings.forEach(r => { r.disabled = false; });
  pairings[0].checked = true;
  loadReservations();
  const now = nowInSantiago();
  if (day + currentTime() <= now.date + now.time) buildCalendar();
  else chooseDate(day);
  $('#days [aria-pressed="true"]').focus({ preventScroll: true });
  form.scrollIntoView();
});
window.addEventListener('storage', event => {
  if ((event.key === storageKey || !event.key) && !busy) {
    loadReservations();
    if (!confirmed) {
      const saved = mine();
      selectedSeats.forEach(n => { if (saved.has(n)) selectedSeats.delete(n); });
      renderSeats();
    }
  }
});
loadReservations();
buildCalendar();

// Un único reloj para el desplazamiento, las brasas y la interpolación del radar.
const hero = $('.hero');
const otoro = $('#otoro');
const canvas = $('#embers');
const context = canvas.getContext('2d');
const chapter = $('.chapter-image');
const dish = $('.chapter-image .stack');
const storyArticles = all('.stories article');
const chapters = $('#capitulos');
const nav = all('nav a').map(link => ({ link, target: $(link.hash) }));
let frame = 0;
let lastTime = 0;
let dirty = true;
let heroVisible = false;
let chapterVisible = false;
let heroProgress = 0;
let dishProgress = 0;
let heroTarget = 0;
let dishTarget = 0;
let width, height, dpr;
let particles = [];

function requestFrame() {
  if (!frame && !document.hidden) frame = requestAnimationFrame(animate);
}
let activeLink;
function measure() {
  const box = hero.getBoundingClientRect();
  const story = chapters.getBoundingClientRect();
  const viewport = window.innerHeight;
  heroVisible = box.bottom > 0 && box.top < viewport;
  chapterVisible = story.bottom > 0 && story.top < viewport;
  heroTarget = clamp(-box.top / box.height);
  dishTarget = clamp((viewport - story.top) / (viewport + story.height));
  let chapterIndex = 0;
  storyArticles.forEach((article, i) => { if (article.getBoundingClientRect().top < viewport * .55) chapterIndex = i; });
  if (chapter.dataset.chapter !== String(chapterIndex)) chapter.dataset.chapter = chapterIndex;
  const limit = header.offsetHeight + 48;
  const active = nav.filter(({ target }) => target.getBoundingClientRect().top <= limit).pop();
  header.classList.toggle('solid', window.scrollY > 28);
  if (active !== activeLink) {
    if (activeLink) activeLink.link.removeAttribute('aria-current');
    if (active) active.link.setAttribute('aria-current', 'location');
    activeLink = active;
  }
  dirty = false;
}
function resize() {
  dirty = true;
  placeSeats();
  if (context && !reduced.matches) {
    width = hero.clientWidth;
    height = hero.clientHeight;
    dpr = window.devicePixelRatio || 1;
    canvas.width = Math.round(width * dpr);
    canvas.height = Math.round(height * dpr);
    context.setTransform(dpr, 0, 0, dpr, 0, 0);
    particles = Array.from({ length: Math.min(38, Math.ceil(width / 39)) }, (_, i) => ({
      x: width * (.15 + Math.random() * .84),
      phase: Math.random() * Math.PI * 2,
      age: Math.random(),
      life: 7 + Math.random() * 12,
      radius: .65 + Math.random() * 1.25,
      smoke: i % 6 === 0
    }));
  }
  requestFrame();
}
function paintEmbers(dt) {
  context.clearRect(0, 0, width, height);
  for (const p of particles) {
    p.age += dt / p.life;
    if (p.age >= 1) {
      p.age = 0;
      p.x = width * (.15 + Math.random() * .84);
    }
    const x = p.x + 21 * Math.sin(p.phase + p.age * 8) - p.age * 35;
    const y = height * (.97 - .91 * p.age);
    const fade = Math.sin(Math.PI * p.age);
    if (p.smoke) {
      const radius = 30 + p.age * 80;
      const cloud = context.createRadialGradient(x, y, 0, x, y, radius);
      cloud.addColorStop(0, 'rgba(216,195,165,.047)');
      cloud.addColorStop(1, 'rgba(216,195,165,0)');
      context.fillStyle = cloud;
      context.globalAlpha = fade;
      context.fillRect(x - radius, y - radius, radius * 2, radius * 2);
    } else {
      context.fillStyle = '#de8c44';
      context.globalAlpha = fade * (.52 + .21 * Math.sin(p.phase + p.age * 22));
      context.beginPath();
      context.ellipse(x, y, p.radius * .7, p.radius, .45, 0, Math.PI * 2);
      context.fill();
    }
  }
}
function animate(time) {
  frame = 0;
  if (document.hidden) return;
  if (dirty) measure();
  if (reduced.matches) return;
  const elapsed = time - lastTime;
  if (elapsed < 1000 / 60 - .3) {
    requestFrame();
    return;
  }
  lastTime = time;
  const dt = Math.min(elapsed / 1000, .05);
  const blend = 1 - Math.exp(-dt * 10);
  heroProgress += (heroTarget - heroProgress) * blend;
  dishProgress += (dishTarget - dishProgress) * blend;
  if (heroVisible && (heroTarget !== 0 || heroProgress > .0001 || otoro.style.transform)) {
    if (Math.abs(heroTarget - heroProgress) < .0001) heroProgress = heroTarget;
    otoro.style.transform = `translate3d(0,${heroProgress * 17}%,0) scale(${1 + heroProgress * .075})`;
    if (!heroProgress) otoro.style.transform = '';
  }
  if (heroVisible && context) paintEmbers(dt);
  if (chapterVisible) {
    const reveal = clamp((dishProgress - .045) * 2.85);
    chapter.style.clipPath = `inset(${(1 - reveal) * 9}% ${(1 - reveal) * 6}% 0)`;
    dish.style.transform = `translate3d(0,${(dishProgress - .5) * 14}%,0) scale(${1.07 - reveal * .07})`;
  }
  if (morph) {
    const t = clamp((time - morph.start) / 525);
    const eased = 1 - (1 - t) ** 3;
    drawRadar(morph.from.map((v, n) => v + (morph.to[n] - v) * eased));
    if (t === 1) morph = null;
  }
  if ((heroVisible && context) || morph || (chapterVisible && Math.abs(dishTarget - dishProgress) > .0001)) requestFrame();
}
function markScroll() {
  dirty = true;
  requestFrame();
}
reduced.addEventListener('change', () => {
  if (reduced.matches) {
    morph = null;
    drawRadar(courses[index].taste);
    otoro.style.transform = dish.style.transform = chapter.style.clipPath = '';
    particles = [];
    canvas.width = 0;
  }
  resize();
});
window.addEventListener('scroll', markScroll, { passive: true });
window.addEventListener('resize', resize);
document.addEventListener('visibilitychange', () => {
  if (document.hidden) {
    cancelAnimationFrame(frame);
    frame = 0;
  } else markScroll();
});
resize();
