'use strict';

const $ = selector => document.querySelector(selector);
const root = document.documentElement;
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const clamp = (value, min, max) => Math.min(max, Math.max(min, value));
const zone = 'America/Argentina/Rio_Gallegos';
const clock = new Intl.DateTimeFormat('es-AR', {
  timeZone: zone, hourCycle: 'h23', hour: '2-digit', minute: '2-digit', second: '2-digit'
});

const header = $('.masthead');
const menu = $('.menu');
function setMenu(open) {
  header.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
}
menu.addEventListener('click', () => setMenu(!header.classList.contains('open')));
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) setMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && header.classList.contains('open')) {
    setMenu(false);
    menu.focus();
  }
});
header.addEventListener('focusout', event => {
  if (event.relatedTarget && !header.contains(event.relatedTarget)) setMenu(false);
});

// Líneas de nivel de la superficie del agua.
const contours = document.createDocumentFragment();
for (let i = 0; i < 31; i++) {
  const path = document.createElementNS('http://www.w3.org/2000/svg', 'path');
  let d = '';
  for (let j = 0; j < 190; j++) {
    const angle = j * 2 * Math.PI / 190;
    const radius = 88 + i * 6.1 + Math.sin(angle * 3 + i * .15) * 9 +
      Math.cos(angle * 6 - i * .09) * 5 + Math.sin(angle * 2) * i * .55;
    d += (j ? 'L' : 'M') + (300 + Math.cos(angle) * radius).toFixed(1) + ' ' +
      (190 + Math.sin(angle) * radius * .63).toFixed(1);
  }
  path.setAttribute('d', d + 'Z');
  path.setAttribute('opacity', 1 - i / 36);
  contours.append(path);
}
$('#ripples').append(contours);

const scenes = {
  amanecer: { water: 39.6, air: 6, wind: 12, hour: '07' },
  dorada: { water: 40.5, air: 14, wind: 18, hour: '19' },
  noche: { water: 38.8, air: 2, wind: 7, hour: '23' }
};
const lights = $('.lights');
const switches = [...lights.querySelectorAll('[data-time]')];
let current = 'amanecer';
let lastScene = scenes.amanecer;
let switchedAt = -2000;
try {
  const saved = localStorage.getItem('tds-light');
  if (Object.hasOwn(scenes, saved)) current = saved;
} catch { /* El modo sigue disponible en sesiones sin almacenamiento. */ }

function updateReadings() {
  const now = performance.now();
  const fraction = reduced.matches ? 1 : clamp((now - switchedAt) / 1200, 0, 1);
  const scene = scenes[current];
  const value = key => lastScene[key] + fraction * (scene[key] - lastScene[key]);
  const phase = now / 1000;
  const water = value('water') + .23 * Math.sin(phase / 6) + .09 * Math.sin(phase / 2.5);
  $('#water-value').textContent = water.toFixed(1).replace('.', ',') + ' °C';
  $('#air-value').textContent = Math.round(value('air') + .61 * Math.sin(phase / 22)) + ' °C';
  $('#wind-value').textContent = Math.round(value('wind') + 1.3 * Math.sin(phase / 10)) + ' km/h';
  const localTime = clock.format(new Date());
  $('#scene-time').textContent = scene.hour + localTime.slice(2, 5);
  $('#local').textContent = localTime;
}

function setLight(mode, store = true) {
  if (store && current === mode) return;
  if (store) {
    switchedAt = performance.now();
    lastScene = scenes[current];
    try { localStorage.setItem('tds-light', mode); } catch { /* Almacenamiento opcional. */ }
  }
  current = mode;
  root.dataset.light = mode;
  switches.forEach(button => {
    const selected = button.dataset.time === mode;
    button.setAttribute('aria-checked', String(selected));
    button.tabIndex = selected ? 0 : -1;
  });
  updateReadings();
  if (heroVisible && !document.hidden) renderAtmosphere();
}
switches.forEach((button, index) => {
  button.addEventListener('click', () => setLight(button.dataset.time));
  button.addEventListener('keydown', event => {
    let next;
    switch (event.key) {
      case 'ArrowRight': case 'ArrowDown': next = (index + 1) % switches.length; break;
      case 'ArrowLeft': case 'ArrowUp': next = (index + switches.length - 1) % switches.length; break;
      case 'Home': next = 0; break;
      case 'End': next = switches.length - 1; break;
      default: return;
    }
    event.preventDefault();
    switches[next].focus({ preventScroll: true });
    setLight(switches[next].dataset.time);
  });
});

// Ruido periódico en X. Las texturas se calculan una vez y se desplazan a velocidades distintas.
function noiseField(columns, rows) {
  const field = Float32Array.from({ length: columns * (rows + 1) }, () => Math.random());
  const smooth = x => x * x * (3 - 2 * x);
  return (x, y) => {
    const u = x * columns;
    const v = y * rows;
    const a = Math.floor(u);
    const b = Math.floor(v);
    const tx = smooth(u - a);
    const ty = smooth(v - b);
    const line = row => field[row * columns + a] * (1 - tx) + field[row * columns + (a + 1) % columns] * tx;
    return line(b) * (1 - ty) + line(b + 1) * ty;
  };
}

function vaporTexture() {
  const tile = document.createElement('canvas');
  const w = tile.width = 512;
  const h = tile.height = 140;
  const ctx = tile.getContext('2d');
  const frame = ctx.createImageData(w, h);
  const fields = [4, 8, 16, 32, 64].map(n => noiseField(n * 2, n));
  for (let y = 0; y < h; y++) {
    for (let x = 0; x < w; x++) {
      const u = x / w;
      const v = y / h;
      const center = .49 + .28 * (fields[0](u, .3) - .5);
      const band = Math.exp(-24 * (v - center) ** 2);
      let sum = 0;
      for (let k = 0; k < fields.length; k++) sum += fields[k](u, v) / (2 ** k);
      frame.data[(y * w + x) * 4 + 3] = 255 * band * Math.max(0, sum - .63) ** 1.8;
    }
  }
  ctx.putImageData(frame, 0, 0);
  return tile;
}

const hero = $('.hero');
const photo = $('#panorama');
const copy = $('.hero-copy');
const rails = document.querySelectorAll('.rail');
const slot = $('.light-slot');
const cabin = $('.interior img');
const frame = $('.interior');
const fog = $('#mist').getContext('2d');
const sky = $('#sky').getContext('2d');
const tiles = [vaporTexture(), vaporTexture()];
const stars = Array.from({ length: 530 }, () => [Math.random(), Math.random() * .35, Math.random(), Math.random() * 6]);
let width, height, heroVisible = false, sizeChanged = true;
let animation = 0, elapsed = 0, previous = 0;
let scrollFrame = 0;

function resizeAtmosphere() {
  width = hero.clientWidth;
  height = hero.clientHeight;
  const ratio = Math.min(devicePixelRatio || 1, 2);
  for (const ctx of [fog, sky]) {
    ctx.canvas.width = Math.round(width * ratio);
    ctx.canvas.height = Math.round(height * ratio);
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  }
}

function drawMist(t) {
  const band = Math.max(width * .85, height);
  fog.clearRect(0, height * .32, width, height * .61);
  fog.save();
  for (let i = 0; i < 3; i++) {
    const x = ((t * (5 + 2 * i) + band * .34 * i) % band) - band;
    const y = height * (.34 + i * .092 + Math.sin(t * .21 + i) * .012);
    fog.globalAlpha = [.42, .62, .36][i];
    for (let offset = x; offset < width; offset += band) {
      fog.drawImage(tiles[i % 2], offset, y, band + .5, height * .39);
    }
  }
  fog.globalCompositeOperation = 'source-in';
  fog.globalAlpha = 1;
  fog.fillStyle = getComputedStyle(fog.canvas).color;
  fog.fillRect(0, height * .32, width, height * .61);
  fog.restore();
}

function drawNight(t) {
  sky.clearRect(0, 0, width, height);
  sky.save();
  // El contorno sigue las cumbres de la foto, incluso en el recorte vertical.
  const scale = Math.max(width / 1344, height / 756);
  const align = parseFloat(getComputedStyle(photo).objectPosition) / 100;
  const dx = (width - 1344 * scale) * align;
  const dy = (height - 756 * scale) * .4;
  const ridge = [[0,119],[155,153],[181,150],[206,168],[247,110],[258,149],[284,123],
    [309,104],[330,96],[349,138],[411,161],[452,163],[507,210],[544,193],[596,222],
    [657,202],[752,258],[888,244],[975,250],[1040,211],[1103,221],[1137,189],
    [1179,201],[1254,176],[1344,185]];
  sky.beginPath();
  sky.moveTo(0, 0);
  for (const [x, y] of ridge) sky.lineTo(dx + x * scale, dy + y * scale);
  sky.lineTo(width, 0);
  sky.clip();
  for (const [x, y, radius, phase] of stars) {
    sky.fillStyle = 'rgba(231,251,255,' + (.58 + .3 * Math.sin(t + phase)) + ')';
    sky.beginPath();
    sky.arc(x * width, y * height, .22 + radius ** 3, 0, Math.PI * 2);
    sky.fill();
  }
  sky.globalCompositeOperation = 'lighter';
  for (let layer = 0; layer < 2; layer++) {
    const gradient = sky.createLinearGradient(0, -height * .18, 0, height * .05);
    gradient.addColorStop(0, 'transparent');
    gradient.addColorStop(.45, layer ? '#9e83e735' : '#37bba837');
    gradient.addColorStop(.78, layer ? '#72ddef59' : '#61ffb890');
    gradient.addColorStop(1, 'transparent');
    for (let x = 0; x < width; x += 2) {
      const u = x / width;
      const y = height * (.14 + layer * .05 + Math.sin(u * 8 + t * .15 + layer) * .045 +
        Math.sin(u * 14 - t * .22) * .02);
      sky.save();
      sky.translate(x, y);
      sky.transform(1, 0, -.22, 1, 0, 0);
      sky.fillStyle = gradient;
      sky.globalAlpha = (.55 + .15 * Math.sin(x * .34 + t) + .1 * Math.cos(x * .051)) * Math.sin(u * Math.PI);
      sky.fillRect(0, -height * .18, 2.2, height * .23);
      sky.restore();
    }
  }
  sky.restore();
}

function renderAtmosphere() {
  drawMist(elapsed);
  if (current === 'noche') drawNight(elapsed);
}
function animate(now) {
  if (now - previous >= 1000 / 24) {
    elapsed += Math.min(now - previous, 100) / 1000;
    previous = now;
    renderAtmosphere();
  }
  animation = requestAnimationFrame(animate);
}
function syncAnimation() {
  cancelAnimationFrame(animation);
  if (!heroVisible || document.hidden) return;
  renderAtmosphere();
  if (!reduced.matches) animation = requestAnimationFrame(animate);
}
function updateScroll() {
  scrollFrame = 0;
  const bounds = hero.getBoundingClientRect();
  const inside = bounds.bottom > 0 && bounds.top < innerHeight;
  const cabinBounds = frame.getBoundingClientRect();
  const dock = slot.getBoundingClientRect().bottom <= 0;
  if (sizeChanged) resizeAtmosphere();
  lights.classList.toggle('docked', dock);
  if (reduced.matches) {
    [photo, copy, sky.canvas, fog.canvas, cabin].forEach(el => el.style.removeProperty('transform'));
  } else {
    if (inside) {
      const offset = Math.max(0, -bounds.top);
      const shift = 'translate3d(0,' + offset * .27 + 'px,0) scale(' + (1 + offset / height * .065) + ')';
      photo.style.transform = shift;
      sky.canvas.style.transform = shift;
      fog.canvas.style.transform = 'translate3d(0,' + offset * .16 + 'px,0)';
      copy.style.transform = 'translate3d(0,' + offset * -.09 + 'px,0)';
      for (const rail of rails) rail.style.marginTop = offset * -.32 + 'px';
      copy.style.opacity = String(clamp(1 - offset / (height * .75), 0, 1));
    }
    if (cabinBounds.top < innerHeight && cabinBounds.bottom > 0) {
      const progress = (innerHeight - cabinBounds.top) / (innerHeight + cabinBounds.height);
      cabin.style.transform = 'translate3d(0,' + (progress - .5) * cabinBounds.height * .18 + 'px,0)';
    }
  }
  if (inside !== heroVisible || sizeChanged) {
    heroVisible = inside;
    sizeChanged = false;
    syncAnimation();
  }
}
function scrollUpdate() {
  if (!scrollFrame) scrollFrame = requestAnimationFrame(updateScroll);
}
addEventListener('scroll', scrollUpdate, { passive: true });
addEventListener('resize', () => { sizeChanged = true; scrollUpdate(); });
reduced.addEventListener('change', () => { sizeChanged = true; scrollUpdate(); });
document.addEventListener('visibilitychange', () => {
  syncAnimation();
  if (!document.hidden) updateReadings();
});
setLight(current, false);
updateScroll();
setInterval(() => { if (!document.hidden) updateReadings(); }, 400);

// En móvil el selector acoplado no tiene margen libre: se retira mientras el formulario ocupa la pantalla.
const narrow = matchMedia('(max-width: 760px)');
let formInView = false;
function syncTuck() { lights.classList.toggle('tucked', formInView && narrow.matches); }
new IntersectionObserver(([entry]) => { formInView = entry.isIntersecting; syncTuck(); },
  { rootMargin: '-12% 0px -12% 0px' }).observe(document.getElementById('booking-form'));
narrow.addEventListener('change', syncTuck);

// Precios en centavos de USD para conservar la tasa exacta.
const form = $('#booking-form');
const nights = $('#nights');
const minus = $('#minus');
const plus = $('#plus');
const guests = $('#guests');
const arrival = $('#arrival');
const currency = new Intl.NumberFormat('es-AR', { minimumFractionDigits: 0, maximumFractionDigits: 2 });
const cents = new Intl.NumberFormat('es-AR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
const money = value => 'USD ' + (value % 100 ? cents : currency).format(value / 100);
const amounts = new Map();
let guestCount = 2;
let totalAmount = 0;
let priceFrame = 0;

function setAmount(selector, target, animatePrice) {
  const node = $(selector);
  const from = amounts.get(node)?.value ?? target;
  const value = animatePrice && !reduced.matches ? from : target;
  amounts.set(node, { from: value, target, value });
  node.textContent = money(value);
}
function animatePrices(start) {
  const progress = clamp((performance.now() - start) / 380, 0, 1);
  for (const [node, amount] of amounts) {
    if (amount.value === amount.target) continue;
    const next = amount.target + (amount.from - amount.target) * (1 - progress) ** 3;
    amount.value = progress === 1 ? amount.target : Math.round(next / 100) * 100;
    node.textContent = money(amount.value);
  }
  if (progress < 1) priceFrame = requestAnimationFrame(() => animatePrices(start));
}
function updateBooking(animatePrice = true) {
  cancelAnimationFrame(priceFrame);
  const suite = form.querySelector('[name="suite"]:checked');
  const max = Number(suite.dataset.max);
  guestCount = clamp(guestCount, 1, max);
  minus.disabled = guestCount === 1;
  plus.disabled = guestCount === max;
  const count = nights.valueAsNumber;
  $('#night-count').value = count;
  guests.value = guestCount;
  const guestText = guestCount === 1 ? '1 huésped' : guestCount + ' huéspedes';
  const suiteName = suite.closest('label').querySelector('strong').textContent;
  const description = suiteName + ' · ' + count + ' noches · ' + guestText;
  $('#selection').textContent = description;
  $('#accommodation').textContent = 'Subtotal · ' + count + ' noches';
  $('#trek-label').textContent = 'Trekking × ' + guestText;
  $('#bath-label').textContent = 'Baño privado × ' + count + ' noches';
  const subtotal = Number(suite.dataset.rate) * count * 100;
  let extras = 0;
  for (const [key, units] of [['flight', 2], ['bath', count], ['trek', guestCount]]) {
    const input = $('#' + key);
    const cost = input.checked ? Number(input.dataset.price) * units * 100 : 0;
    $('#' + key + '-row').hidden = !input.checked;
    setAmount('#' + key + '-cost', cost, animatePrice);
    extras += cost;
  }
  const tax = Math.round((subtotal + extras) * 3 / 100);
  totalAmount = subtotal + extras + tax;
  setAmount('#subtotal', subtotal, animatePrice);
  setAmount('#extra-cost', extras, animatePrice);
  setAmount('#eco', tax, animatePrice);
  setAmount('#total', totalAmount, animatePrice);
  $('#announce').textContent = description + '. Total ' + money(totalAmount);
  if (animatePrice && !reduced.matches) animatePrices(performance.now());
}
$('.choices').addEventListener('input', () => updateBooking());
minus.addEventListener('click', () => { guestCount--; updateBooking(); });
plus.addEventListener('click', () => { guestCount++; updateBooking(); });

function today() {
  return new Intl.DateTimeFormat('sv-SE', {
    timeZone: zone, year: 'numeric', month: '2-digit', day: '2-digit'
  }).format(new Date());
}
const fields = [$('#name'), $('#email'), arrival];
function validate(field) {
  let error = '';
  const value = field.value.trim();
  if (field.id === 'name' && !/\p{L}/u.test(value)) error = 'Ingresá tu nombre para la reserva.';
  if (field.id === 'email' && (!value || !field.validity.valid || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(value))) {
    error = 'Ingresá un correo válido, por ejemplo ana@ejemplo.com.';
  }
  if (field === arrival) {
    arrival.min = today();
    if (!value || !field.validity.valid || value < arrival.min) error = 'Elegí una fecha válida a partir de hoy.';
  }
  field.setAttribute('aria-invalid', String(Boolean(error)));
  $('#' + field.id + '-error').textContent = error;
  return !error;
}
fields.forEach(field => {
  field.addEventListener('input', () => {
    if (field.getAttribute('aria-invalid') === 'true') validate(field);
  });
});
arrival.min = today();
arrival.addEventListener('focus', () => { arrival.min = today(); });
const visitDate = new Intl.DateTimeFormat('es-AR', { timeZone: 'UTC', dateStyle: 'long' });
form.addEventListener('submit', event => {
  event.preventDefault();
  if (form.classList.contains('complete')) return;
  const invalid = fields.filter(field => !validate(field));
  if (invalid.length) {
    invalid[0].focus();
    return;
  }
  updateBooking(false);
  const start = arrival.valueAsNumber;
  const end = start + nights.valueAsNumber * 86400000;
  const alphabet = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  const bytes = crypto.getRandomValues(new Uint8Array(6));
  $('#code').textContent = 'TDS-' + Array.from(bytes, n => alphabet[n % alphabet.length]).join('');
  $('#visit').textContent = 'Gracias, ' + $('#name').value.trim() + '. Llegada el ' +
    visitDate.format(start) + ' y salida el ' + visitDate.format(end) + '.';
  form.classList.add('complete');
  $('.confirmation').hidden = false;
  $('.confirmation').focus({ preventScroll: true });
  $('.summary').scrollIntoView({ block: 'center' });
});
$('#again').addEventListener('click', () => {
  form.reset();
  guestCount = 2;
  form.classList.remove('complete');
  $('.confirmation').hidden = true;
  $('#visit').textContent = '';
  $('#code').textContent = '';
  fields.forEach(field => field.removeAttribute('aria-invalid'));
  updateBooking(false);
  form.querySelector(':checked').focus({ preventScroll: true });
  $('#reserva').scrollIntoView();
});
updateBooking(false);
