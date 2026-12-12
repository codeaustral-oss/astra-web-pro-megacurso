'use strict';

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => Array.from(root.querySelectorAll(selector));
const reduced = matchMedia('(prefers-reduced-motion: reduce)');

// Los dibujos comparten escala, 30 unidades SVG por metro.
const spaces = {
  estar: ['Sala de estar', 7.2, 5.4, 6.5, 'Noroeste', 'Hormigón visto, roble y vidrio de piso a cielo.'],
  comedor: ['Comedor', 6, 5.4, 5, 'Norte', 'Travertino al corte y madera de roble.'],
  terraza: ['Terraza', 7.2, 5.4, 7, 'Oeste', 'Hormigón lavado y baranda de vidrio.'],
  cocina: ['Cocina', 6, 5.4, 3, 'Sur', 'Piedra gris, roble y acero inoxidable.'],
  patio: ['Patio del olivo', 8.4, 7.2, 5.5, 'Noreste', 'Travertino, hormigón de tabla y piedra negra.'],
  acceso: ['Vestíbulo', 8.4, 3.6, 2, 'Este', 'Hormigón visto y puerta de roble macizo.'],
  principal: ['Suite principal', 6.6, 6, 5.5, 'Oeste', 'Roble natural, lino y hormigón visto.'],
  estudio: ['Estudio', 5.4, 6, 4.5, 'Norte', 'Roble aceitado y vidrio laminado.'],
  invitados: ['Dormitorio de invitados', 6, 6, 4, 'Noreste', 'Piso de roble y muros de hormigón.'],
  galeria: ['Galería', 12, 3, 2.5, 'Sur', 'Travertino y hormigón pulido.'],
  bano: ['Baño', 6, 3, 2, 'Este', 'Travertino apomazado y grifería de bronce.']
};

function room(id, label, x, y, w, h, baseline) {
  return `<g role="button" tabindex="0" data-room="${id}" aria-label="${spaces[id][0]}" aria-pressed="false">
    <rect class="zone" x="${x + 4}" y="${y + 4}" width="${w - 8}" height="${h - 8}"/>
    <text x="${x + w / 2}" y="${baseline}">${label}</text>
  </g>`;
}

function measure(x, y, length, label, vertical = false) {
  return `<g class="survey" transform="translate(${x} ${y}) rotate(${vertical ? -90 : 0})">
    <path d="M-10 0H${length + 10}M0 -15V17M-6 6 6 -6M${length} -15V17m-6 -11 12 -12"/>
    <text class="measure" x="${length / 2}" y="-10">${label}</text>
  </g>`;
}

function compass(section) {
  return `<g class="survey" transform="translate(788 61) rotate(${section ? -90 : 0})">
    <circle r="23"/><path d="M0 -31V32M-29 0H29M-7 12 0 -26 7 12 0 6Z"/>
    <path d="M0 -26V6L7 12Z" fill="currentColor"/>
    <text y="-37" class="measure">N</text></g>
    <g class="survey" transform="translate(636 465)">
      <path d="M0 -8V5H150V-8M30 5V-7M90 5V-7"/>
      <path d="M0 0h30v5H0zM90 0h60v5H90z" fill="currentColor"/>
      <text class="measure" y="-12">0</text><text class="measure" x="30" y="-12">1</text>
      <text class="measure" x="90" y="-12">3</text><text class="measure" x="150" y="-12">5 m</text>
    </g>`;
}

// Curvas de nivel, al oeste del muro de contención.
const contours = `<g class="terrain">${Array.from({ length: 8 }, (_, i) =>
  `<path transform="translate(${i * 10} ${i * -3})" d="M10 45Q-2 98 23 141T26 235C5 267 45 294 24 335S26 403 39 434Q60 465 163 481"/>`
).join('')}</g>`;

const ground = `
  ${contours}
  ${measure(96,59,216,'7.20')}${measure(312,59,180,'6.00')}${measure(492,59,252,'8.40')}
  ${measure(61,420,324,'10.80 m',true)}${measure(96,464,396,'13.20 m')}
  <g class="structure">
    <path class="trace" pathLength="1" d="M96 420V96H744V336M744 386V420H96M312 258H96M312 96v53m0 52v57M312 302v118M312 258H422m42 0h28V96m0 216h252"/>
    <path fill="url(#concrete)" d="M92 92H748V336H738V102H492V191H482V102H92Z
      M308 420V302H318V410H482V253H492V302H744V312H492V410H738V386H748V424H308Z"/>
    <path d="M101 96V258M96 103H482M103 258H295M96 412H308M492 318H738"/>
  </g>
  <g class="detail">
    <path d="M150 96v8m70-8v8m70-8v8m70-8v8m70-8v8M96 181h6m60 70v8m72-8v8
      M312 302h-40a40 40 0 0 1 40-40M422 258v-42a42 42 0 0 1 42 42M744 386h-50a50 50 0 0 1 50-50"/>
    <path d="M151 194h104v39H151zM158 194v32h90v-32M188 194v32m30 0v-32M176 166h54v18h-54z"/>
    <circle cx="131" cy="202" r="12"/><circle cx="276" cy="202" r="12"/>
    <rect x="362" y="181" width="80" height="32"/>
    <path d="M370 181v-10h15v10m10 0v-10h15v10m10 0v-10h15v10m-65 32v10h15v-10m10 0v10h15v-10m10 0v10h15v-10"/>
    <path d="M319 387H461V268H480M461 387v22M352 347h73v20h-73zM385 391h28v13h-28zM400 387v10"/>
    <path d="M523 189h82v97h-82zM528 194l72 87m-72 0 72-87"/>
    <path d="M622 213q-8-17 9-23-2-15 15-14 11-17 24-2 23-6 21 15 18 4 8 22 11 19-9 22-7 19-24 10-17 15-28-3-22 0-16-27Z
      M632 223l28-13 20-18m-20 18-13-21m13 21 19 16m-19-16 2 23m-2-23-26-7"/>
    <circle cx="660" cy="210" r="27" stroke-dasharray="2 4"/>
    <rect x="510" y="374" width="90" height="35" fill="url(#treads)"/>
    <path d="M520 391h70l-8-5m8 5-8 5M133 285h52v17h-52zM225 285h52v17h-52z"/>
  </g>
  ${room('estar','Estar',96,96,216,162,145)}
  ${room('comedor','Comedor',312,96,180,162,145)}
  ${room('patio','Patio',492,96,252,216,145)}
  ${room('terraza','Terraza',96,258,216,162,359)}
  ${room('cocina','Cocina',312,258,180,162,318)}
  ${room('acceso','Acceso',492,312,252,108,361)}`;

function bed(x, y) {
  return `<g transform="translate(${x} ${y})"><path d="M0 0h64v68H0zM0 47h64M6 51h23v12H6zM35 51h23v12H35zM-18 51h14v17h-14zM68 51h14v17H68z"/></g>`;
}
const lower = `
  ${contours}
  ${measure(150,78,198,'6.60')}${measure(348,78,162,'5.40')}${measure(510,78,180,'6.00')}
  ${measure(108,390,270,'9.00 m',true)}${measure(150,440,540,'18.00 m')}
  <g class="structure">
    <path class="trace" pathLength="1" d="M150 390V120H690V390H150M156 300H690M348 120V300M510 120V390"/>
    <path fill="url(#concrete)" d="M145 114H696V396H145V380H504V300H420V290H504V129H354V290H381V300H256V290H342V129H145Z
      M516 129H680V290H566V300H680V380H516Z M145 290h72v10h-72Z" fill-rule="evenodd"/>
    <path d="M156 120V380M161 126H680"/>
  </g>
  <g class="detail">
    ${bed(215,208)}${bed(568,208)}
    <path d="M217 300v-39a39 39 0 0 1 39 39M381 300v-39a39 39 0 0 1 39 39M527 300v-39a39 39 0 0 1 39 39
      M439 126v-6m-190 6v-6m339 6v-6M150 190h6m0 70h-6M150 330h6"/>
    <rect x="181" y="323" width="112" height="44" fill="url(#treads)"/>
    <path d="M191 345h96l-8-5m8 5-8 5M381 151h97v26h-97zM395 158h55v12h-55Z"/>
    <circle cx="429" cy="192" r="13"/>
    <path d="M634 313h37v58h-37zM634 313l37 58m-37 0 37-58"/>
  </g>
  ${room('principal','Suite',150,120,198,180,178)}
  ${room('estudio','Estudio',348,120,162,180,249)}
  ${room('invitados','Invitados',510,120,180,180,178)}
  ${room('galeria','Galería',150,300,360,90,350)}
  ${room('bano','Baño',510,300,180,90,350)}`;

// Corte norte-sur. Las líneas punteadas marcan los dos extremos anuales.
const solar = `
  <g class="survey">
    <path stroke-dasharray="5 6" d="M421 286 202 141M421 286 377 27M421 286H38"/>
    <path d="M311 286a110 110 0 0 1 92-109" stroke-dasharray="3 4"/>
    <text class="measure" x="79" y="273">+42.80</text>
    <text class="measure" x="747" y="382">+39.30</text>
  </g>
  ${measure(133,353,288,'9.60 m')}${measure(734,286,108,'3.60',true)}
  <g class="structure">
    <path class="trace" pathLength="1" d="M133 286H698V391H421V178H698V286M133 286V250H416M428 183V389M136 256H421"/>
    <path fill="url(#concrete)" d="M416 165H708V401H416V390H693V297H133V286H693V178H416Z"/>
    <path d="M421 401l-56 9-46 23-52 9-19 39M708 401l96 8"/>
  </g>
  <g class="detail">
    <path d="M244 250v36m86-36v36m275 0v-32h54v-29h13v61M463 286v-17h57v17M478 269v17M556 178v108
      M593 390v-23h73v-19h8v42M449 390v-18h48v18M473 372v18"/>
    <path class="terrain" d="M289 479l56-29 22-19 78-13 77 11 109-13 160 21M341 480l50-24 65-5 72 12 96-20 159 32"/>
  </g>
  ${room('terraza','Terraza',133,230,288,56,276)}
  ${room('estar','Estar',421,178,272,108,234)}
  ${room('principal','Suite',421,297,272,93,351)}
  <g class="sunray detail">
    <path d="M421 286H173M409 280l12 6-12 6"/>
    <circle cx="161" cy="286" r="12"/>
    <circle cx="161" cy="286" r="20" stroke-dasharray="1 6.85"/>
  </g>
  <text id="angle" class="measure sun-label" x="0" y="0"></text>`;

const tabs = $$('[role="tab"]');
const views = [ground, lower, solar];
const seasons = $$('.seasons button');
let selectedRoom;
let seasonIndex = 0;

function showRoom(target, force = false) {
  if (!force && selectedRoom === target) return;
  if (selectedRoom) selectedRoom.setAttribute('aria-pressed', 'false');
  selectedRoom = target;
  target.setAttribute('aria-pressed', 'true');
  const [name, width, depth, hours, aspect, materials] = spaces[target.dataset.room];
  const inSection = target.closest('#corte-solar');
  const daylight = inSection ? hours + [-2, 0, 1.5][seasonIndex] : hours;
  $('#room-name').textContent = name;
  $('#dimensions').textContent = `${width.toFixed(2)} × ${depth.toFixed(2)} m · ${(width * depth).toFixed(1)} m²`;
  $('#light').textContent = `${daylight} h · ${aspect}`;
  $('#light').style.setProperty('--sun', `${daylight / 12 * 100}%`);
  $('#materials').textContent = materials;
}

tabs.forEach((tab, index) => {
  const panel = document.getElementById(tab.dataset.floor);
  panel.insertAdjacentHTML('afterbegin', `<svg class="drawing" role="group" viewBox="0 0 840 500" aria-label="${tab.textContent}">
    ${views[index]}${compass(index === 2)}</svg>`);
  $$('[data-room]', panel).forEach(zone => {
    const inspect = () => showRoom(zone);
    zone.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') inspect(); });
    zone.addEventListener('click', inspect);
    zone.addEventListener('focus', inspect);
    zone.addEventListener('keydown', e => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        inspect();
      }
    });
  });
  tab.addEventListener('click', () => {
    tabs.forEach(item => {
      const active = item === tab;
      item.setAttribute('aria-selected', String(active));
      item.tabIndex = active ? 0 : -1;
      document.getElementById(item.dataset.floor).hidden = !active;
    });
    showRoom($('[data-room]', panel));
    measurePage();
  });
  tab.addEventListener('keydown', event => {
    const last = tabs.length - 1;
    const keys = { ArrowLeft: index ? index - 1 : last, ArrowRight: index === last ? 0 : index + 1, Home: 0, End: last };
    const next = tabs[keys[event.key]];
    if (!next) return;
    event.preventDefault();
    next.focus();
    next.click();
  });
});
showRoom($('[data-room]'));
function positionSun(index) {
  seasonIndex = index;
  seasons.forEach((button, i) => button.setAttribute('aria-pressed', String(index === i)));
  const angle = seasons[index].dataset.angle;
  $('.sunray').style.transform = `rotate(${angle}deg)`;
  $('#angle').textContent = angle + '°';
  // La etiqueta acompaña al sol: 260 unidades desde el origen del corte.
  const rad = angle * Math.PI / 180;
  $('#angle').style.transform = `translate(${421 - 260 * Math.cos(rad) + 26}px, ${286 - 260 * Math.sin(rad) - 12}px)`;
  showRoom(selectedRoom, true);
}
seasons.forEach((button, i) => button.addEventListener('click', () => positionSun(i)));
positionSun(0);

// Navegación y movimiento. Las medidas solo se leen al cambiar la distribución.
const header = $('.header');
const menu = $('.menu');
const links = $$('nav a');
const hero = $('.hero');
const landscape = $('.landscape');
const axes = $('.axes');
const telemetry = $('.telemetry');
const elevation = $('#elevation');
const azimuth = $('#azimuth');
const needle = $('#needle');
const lengthValue = $('#span-value');
const patio = $('#patio');
const curtain = $('.curtain');
const olive = $('.olive');
const clamp = value => Math.max(0, Math.min(1, value));
let heroHeight, patioTop, patioHeight, screenHeight, offsets;
let targetY = Math.max(0, window.scrollY);
let currentY = targetY;
let frameId = 0;
let lastTime = 0;
let previousHero, previousPatio;
let activeLink = -1;

function setMenu(open) {
  header.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
  $('span', menu).textContent = open ? 'Cerrar' : 'Menú';
  $('path', menu).setAttribute('d', open ? 'M4 4l16 16M20 4 4 20' : 'M1 8h22M1 16h22');
}
menu.addEventListener('click', () => setMenu(!header.classList.contains('open')));
document.addEventListener('click', e => {
  if (!menu.contains(e.target) && header.classList.contains('open')) setMenu(false);
});
document.addEventListener('focusin', e => {
  if (!header.contains(e.target) && header.classList.contains('open')) setMenu(false);
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape' && header.classList.contains('open')) {
    setMenu(false);
    menu.focus();
  }
});
matchMedia('(max-width: 875px)').addEventListener('change', () => setMenu(false));

function updateNavigation(y) {
  header.classList.toggle('solid', y > 36);
  const current = offsets.reduce((index, start, i) => y + screenHeight * .35 >= start ? i : index, -1);
  if (current === activeLink) return;
  if (activeLink >= 0) links[activeLink].removeAttribute('aria-current');
  activeLink = current;
  if (current >= 0) links[current].setAttribute('aria-current', 'location');
}

function drawHero(p) {
  if (p === previousHero) return;
  previousHero = p;
  const shift = heroHeight * p;
  landscape.style.transform = `translate3d(0,${shift * .32}px,0) scale(${1 + p * .045})`;
  axes.style.transform = `translate3d(0,${shift * .16}px,0)`;
  telemetry.style.transform = `translate3d(0,${shift * .23}px,0)`;
  telemetry.style.opacity = String(1 - clamp((p - .3) / .55));
  const angle = 284 + p * 28;
  elevation.textContent = (42.8 - p * 3.5).toFixed(2);
  lengthValue.textContent = (9.6 - p * 2.4).toFixed(2);
  azimuth.textContent = String(Math.round(angle));
  needle.style.transform = `rotate(${angle - 360}deg)`;
}

// La cortina se abre una sola vez: al volver hacia arriba el patio queda descubierto.
let curtainOpen = 0;
function drawPatio(p) {
  if (previousPatio === p) return;
  previousPatio = p;
  curtainOpen = Math.max(curtainOpen, clamp(p * (screenHeight + patioHeight) / (screenHeight * .88)));
  const open = curtainOpen;
  const eased = open * open * (3 - 2 * open);
  curtain.style.clipPath = `inset(0 ${(1 - eased) * 50}%)`;
  olive.style.transform = `translate3d(0,${(p - .5) * patioHeight * .12}px,0)`;
}

function animate(now) {
  frameId = 0;
  updateNavigation(targetY);
  if (reduced.matches) return;
  const dt = lastTime ? Math.min(now - lastTime, 64) : 16;
  lastTime = now;
  currentY += (targetY - currentY) * (1 - Math.exp(-dt / 75));
  if (Math.abs(targetY - currentY) < .25) currentY = targetY;
  const progress = clamp(currentY / heroHeight);
  const courtyard = clamp((currentY + screenHeight - patioTop) / (screenHeight + patioHeight));
  drawHero(progress);
  drawPatio(courtyard);
  const moving = currentY !== targetY;
  const heroMoving = moving && progress < 1;
  for (const element of [landscape, axes, telemetry]) {
    element.style.willChange = heroMoving ? 'transform' : 'auto';
  }
  const revealing = moving && courtyard > 0 && courtyard < 1;
  curtain.style.willChange = revealing ? 'clip-path' : 'auto';
  olive.style.willChange = revealing ? 'transform' : 'auto';
  if (moving) requestFrame();
  else lastTime = 0;
}
function requestFrame() {
  if (!frameId) frameId = requestAnimationFrame(animate);
}
function onScroll() {
  targetY = Math.max(0, window.scrollY);
  requestFrame();
}
function measurePage() {
  screenHeight = window.innerHeight;
  heroHeight = hero.offsetHeight;
  patioHeight = patio.offsetHeight;
  patioTop = patio.getBoundingClientRect().top + window.scrollY;
  offsets = links.map(link => $(link.hash).getBoundingClientRect().top + window.scrollY);
  previousHero = previousPatio = undefined;
  onScroll();
  currentY = targetY;
}
function configureMotion() {
  if (reduced.matches) {
    drawHero(0);
    for (const layer of [landscape, axes, telemetry, curtain, olive, needle]) layer.removeAttribute('style');
  }
  measurePage();
}
window.addEventListener('scroll', onScroll, { passive: true });
window.addEventListener('resize', measurePage);
window.addEventListener('pageshow', measurePage);
new ResizeObserver(measurePage).observe($('main'));
reduced.addEventListener('change', configureMotion);
configureMotion();

// El diálogo modal nativo aísla la página y restaura el foco al cerrarse.
const drawer = $('#drawer');
const form = $('form', drawer);
const fields = $$('input,select,textarea', form);
const confirmation = $('.confirmation');
const submit = $('[type="submit"]', form);
const problems = {
  nombre: 'Falta tu nombre. Escribe al menos dos letras.',
  correo: 'Falta el correo. Escribe una dirección como nombre@dominio.cl.',
  ubicacion: 'Falta la ubicación. Indica la localidad o región del terreno.',
  superficie: 'Elige un rango de superficie o selecciona «Por definir».',
  presupuesto: 'Elige un presupuesto o selecciona «Por definir».',
  plazo: 'Indica cuándo quieres comenzar o selecciona «Por definir».'
};
let sending;

function validate(field) {
  const value = field.value.trim();
  let error = '';
  if (field.required && !value) error = problems[field.name];
  else if (field.name === 'nombre' && (value.match(/\p{L}/gu) || []).length < 2) {
    error = 'El nombre está incompleto. Escribe al menos dos letras.';
  } else if (field.name === 'correo' && (field.validity.typeMismatch || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value))) {
    error = 'El correo está incompleto. Usa el formato nombre@dominio.cl.';
  } else if (field.name === 'ubicacion' && value.length < 2) {
    error = 'La ubicación es muy breve. Escribe el nombre de una localidad.';
  }
  document.getElementById(field.getAttribute('aria-describedby')).textContent = error;
  field.setAttribute('aria-invalid', String(Boolean(error)));
  return !error;
}
fields.forEach(field => {
  const message = document.createElement('span');
  message.id = 'error-' + field.name;
  message.className = 'error';
  message.setAttribute('aria-live', 'polite');
  field.after(message);
  field.setAttribute('aria-describedby', message.id);
  field.addEventListener('blur', () => {
    if (drawer.open && !sending && field.value) validate(field);
  });
  field.addEventListener('input', () => {
    if (field.getAttribute('aria-invalid') === 'true') validate(field);
  });
});

function setBusy(busy) {
  submit.disabled = busy;
  $('fieldset', form).disabled = busy;
  $('span', submit).textContent = busy ? 'Enviando…' : 'Enviar solicitud';
  form.setAttribute('aria-busy', String(busy));
}

$$('[data-request]').forEach(button => button.addEventListener('click', () => {
  if (header.classList.contains('open')) {
    setMenu(false);
    menu.focus();
  }
  drawer.showModal();
  drawer.scrollTop = 0;
}));
$$('[data-close]').forEach(button => button.addEventListener('click', () => drawer.close()));
drawer.addEventListener('click', e => { if (e.target === drawer) drawer.close(); });
drawer.addEventListener('keydown', e => {
  if (e.key !== 'Tab') return;
  const focusable = $$('button:enabled, input:enabled, select:enabled, textarea:enabled', drawer)
    .filter(element => element.getClientRects().length);
  const first = focusable[0];
  const last = focusable[focusable.length - 1];
  const focused = document.activeElement;
  if (!focusable.includes(focused) || (e.shiftKey ? focused === first : focused === last)) {
    e.preventDefault();
    (e.shiftKey ? last : first).focus();
  }
});
drawer.addEventListener('close', () => {
  clearTimeout(sending);
  sending = null;
  setBusy(false);
  if (!confirmation.hidden) {
    form.reset();
    confirmation.hidden = true;
    form.hidden = false;
  }
});
form.addEventListener('submit', event => {
  event.preventDefault();
  if (sending) return;
  const invalid = fields.filter(field => !validate(field));
  if (invalid.length) {
    invalid[0].focus();
    return;
  }
  setBusy(true);
  sending = setTimeout(() => {
    sending = null;
    $('strong', confirmation).textContent = 'CB-2026-' + Math.floor(1000 + Math.random() * 9000);
    form.hidden = true;
    confirmation.hidden = false;
    drawer.scrollTop = 0;
    $('h3', confirmation).focus();
  }, 1100);
});
