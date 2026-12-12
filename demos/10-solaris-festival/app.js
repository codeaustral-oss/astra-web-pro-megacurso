'use strict';

const $ = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const icon = name => `<svg aria-hidden="true"><use href="#${name}"/></svg>`;
const days = ['Viernes 14', 'Sábado 15', 'Domingo 16'];
const stages = [
  { name: 'Monolith Main', rig: 'Pórticos de hormigón, sonido line array y proyección láser de gran formato.', density: 82 },
  { name: 'Aurora Dome', rig: 'Cúpula geodésica con proyección envolvente y sonido espacial de 360°.', density: 64 },
  { name: 'Subterranean Lab', rig: 'Nave industrial con subgraves en configuración cardioide y techo de luces cinéticas.', density: 43 }
];
const walking = [[0, 4, 6], [4, 0, 5], [6, 5, 0]];

// Festival nights continue through 05:59 on the following calendar date.
function festivalMinute(time) {
  const [hour, minute] = time.split(':').map(Number);
  return (hour < 6 ? hour + 24 : hour) * 60 + minute;
}

const schedule = [
  [
    ['19:00','20:15',1,'Sofia Kourtesis','House orgánico · Live'],
    ['20:00','21:30',0,'Rival Consoles','Electrónica · Live A/V'],
    ['21:30','23:00',0,'Bicep','CHROMA · A/V DJ set'],
    ['22:15','23:45',1,'Floating Points','Electrónica experimental · Live'],
    ['23:00','00:30',2,'Dasha Rush','Techno hipnótico · DJ set'],
    ['00:00','01:45',0,'Charlotte de Witte','Techno · DJ set'],
    ['01:15','02:45',2,'Objekt','Bass & breaks · DJ set'],
    ['02:45','04:30',1,'Jon Hopkins','Ambient techno · Live A/V']
  ], [
    ['19:00','20:30',2,'Bárbara Boeing','Disco & house · DJ set'],
    ['20:15','21:30',1,'Kelly Lee Owens','Dream pop · Live'],
    ['21:30','23:00',0,'Moderat','Electrónica · Live A/V'],
    ['22:00','23:30',2,'DJ Python','Deep reggaetón · DJ set'],
    ['23:15','00:45',1,'Max Cooper','Electrónica inmersiva · Live A/V'],
    ['00:15','02:00',0,'Four Tet','House & bass · DJ set'],
    ['01:30','03:00',2,'Helena Hauff','Electro · DJ set'],
    ['02:15','04:00',1,'Caribou','House psicodélico · Live']
  ], [
    ['18:30','19:45',1,'Nicola Cruz','Electrónica andina · Live'],
    ['19:30','21:00',2,'Lena Willikens','EBM · DJ set'],
    ['20:30','22:00',0,'Bonobo','Downtempo · Live'],
    ['21:30','23:00',1,'Ryoji Ikeda','Minimalismo digital · Live A/V'],
    ['22:30','00:15',0,'The Chemical Brothers','Big beat · Live A/V'],
    ['23:30','01:00',2,'Ben UFO','UK bass · DJ set'],
    ['00:30','02:00',1,'Nicolas Jaar','Electrónica experimental · Live'],
    ['01:45','03:45',0,'Amelie Lens','Techno · DJ set']
  ]
].flatMap((night, day) => night.map(([from, to, stage, artist, format], i) => {
  const start = festivalMinute(from);
  const end = festivalMinute(to);
  return { id: day * 8 + i, day, stage, artist, format, start, end, time: from + '–' + to };
}));

const storageKey = 'solaris-26-itinerario';
const suggested = [2, 5, 10];
function initialSelection() {
  try {
    const ids = JSON.parse(localStorage.getItem(storageKey));
    if (Array.isArray(ids)) return ids.filter(id => Number.isInteger(id) && schedule[id]);
  } catch { /* Private storage may be disabled. */ }
  return suggested;
}

const selected = new Set(initialSelection());
let activeDay = 0;
let filter = -1;
let inspected = 0;
let toastTimer;
const drawer = $('#drawer');
const query = $('#query');
const toast = $('#toast');

function notify(message) {
  clearTimeout(toastTimer);
  toast.textContent = message;
  if (toast.showPopover) {
    if (!toast.matches(':popover-open')) toast.showPopover();
  } else {
    (drawer.open ? drawer : document.body).append(toast);
    toast.classList.add('visible');
  }
  toastTimer = setTimeout(() => {
    if (toast.hidePopover) toast.hidePopover();
    toast.classList.remove('visible');
  }, 3200);
}

const savedSets = () => schedule.filter(set => selected.has(set.id));
const overlaps = (a, b) => a.id !== b.id && a.day === b.day && a.start < b.end && b.start < a.end;
const duration = minutes => {
  const hours = Math.floor(minutes / 60);
  const rest = minutes % 60;
  return [hours && hours + ' h', rest && rest + ' min'].filter(Boolean).join(' ') || '0 h';
};
const plural = (n, word) => n + ' ' + word + (n === 1 ? '' : 's');
const normalize = text => text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
const dot = stage => `<span class="dot" data-color="${stage}"></span>`;

function itinerary() {
  const sets = savedSets();
  const conflicts = new Map(sets.map(a => [a.id, sets.filter(b => overlaps(a,b))]));
  const count = [...conflicts.values()].reduce((n, list) => n + list.length, 0) / 2;
  const total = sets.reduce((sum, set) => sum + set.end - set.start, 0);
  const stats = [plural(sets.length, 'set'), duration(total), plural(count, 'conflicto')].join(' · ');
  return { sets, conflicts, count, stats };
}

function warning(conflicts, id) {
  if (!conflicts?.length) return '';
  return `<div class="warning">
    ${conflicts.map(other => `<span>${icon('warning')}Conflicto con ${other.artist} (${other.time})</span>`).join('')}
    <button data-keep="${id}" aria-label="Mantener ${schedule[id].artist} y quitar los sets en conflicto">Mantener este</button>
  </div>`;
}

function renderLineup(plan = itinerary()) {
  const term = normalize(query.value.trim());
  const matches = schedule.filter(set =>
    set.day === activeDay && (filter === -1 || set.stage === filter) &&
    normalize(set.artist + ' ' + set.format).includes(term)
  );
  all('#days button').forEach((tab, i) => {
    tab.setAttribute('aria-selected', i === activeDay);
    tab.tabIndex = i === activeDay ? 0 : -1;
  });
  $('#slots').setAttribute('aria-labelledby', 'day-' + activeDay);
  all('#filters button').forEach(button => button.setAttribute('aria-pressed', +button.dataset.filter === filter));
  $('#alert').innerHTML = plan.count ? `
    ${icon('warning')}<span>${plural(plan.count, 'conflicto')} en tu itinerario</span>
    <button data-open>Resolver</button>` : '';
  $('#slots').innerHTML = matches.map(set => {
    const added = selected.has(set.id);
    const conflicts = plan.conflicts.get(set.id);
    return `<div class="slot ${conflicts?.length ? 'conflict' : ''}" data-row="${set.id}">
      <span class="time">${set.time}</span>
      <div class="artist"><strong>${set.artist}</strong><span>${set.format}</span></div>
      <span class="stage">${dot(set.stage)}${stages[set.stage].name}</span>
      <span class="duration">${duration(set.end - set.start)}</span>
      <button class="toggle" data-toggle="${set.id}" aria-pressed="${added}"
        aria-label="${added ? 'Quitar a' : 'Añadir a'} ${set.artist} ${added ? 'de Mi Itinerario' : 'a Mi Itinerario'}">
        ${icon(added ? 'check' : 'plus')}${added ? (conflicts?.length ? 'Quitar' : 'En Itinerario') : 'Mi Itinerario'}
      </button>
      ${warning(conflicts, set.id)}
    </div>`;
  }).join('') || '<div class="empty">Sin resultados para este día.<button class="button ghost" data-reset>Restablecer filtros</button></div>';
  $('#updates').textContent = days[activeDay] + ' · ' + plural(matches.length, 'set') + ' · Guardados: ' + selected.size;
}

function renderDrawer(plan) {
  $('#stats').textContent = plan.stats;
  $('#saved').innerHTML = days.map((day, index) => {
    const sets = plan.sets.filter(set => set.day === index);
    if (!sets.length) return '';
    return `<h3>${day}</h3>` + sets.map(set => {
      const conflicts = plan.conflicts.get(set.id);
      return `<div class="saved-row ${conflicts.length ? 'conflict' : ''}">
        <div><strong>${set.artist}</strong>
          <span class="time">${set.time}</span>
          <span class="stage">${dot(set.stage)}${stages[set.stage].name}</span>
        </div>
        <button data-toggle="${set.id}" aria-label="Quitar a ${set.artist}">Quitar</button>
        ${warning(conflicts, set.id)}
      </div>`;
    }).join('');
  }).join('') || '<div class="empty">Tu itinerario está vacío.<button class="button ghost" data-suggest>Cargar Ruta Sugerida</button><a href="#lineup" data-cartel>Ver cartel</a></div>';
  all('.exports button').forEach(button => button.disabled = !plan.sets.length);
  $('#manual').hidden = true;
}

function refresh() {
  const plan = itinerary();
  $('.count').textContent = plan.sets.length;
  $('.itinerary').classList.toggle('has-conflict', plan.count > 0);
  $('.itinerary').setAttribute('aria-label', 'Mi Itinerario, ' + plan.stats);
  renderLineup(plan);
  renderDrawer(plan);
}

function save() {
  try {
    localStorage.setItem(storageKey, JSON.stringify([...selected]));
  } catch {
    notify('Almacenamiento bloqueado. Descarga tu itinerario antes de salir.');
  }
  refresh();
}

function exportText() {
  const { sets, stats, conflicts } = itinerary();
  const lines = ['SOLARIS 26 · Parque Industrial del Sur', 'Mi Itinerario · ' + stats];
  days.forEach((day, i) => {
    const night = sets.filter(set => set.day === i);
    if (night.length) lines.push('', day + ' de noviembre de 2026');
    night.forEach(set => {
      lines.push(`${set.time} · ${set.artist} · ${stages[set.stage].name}`);
      for (const other of conflicts.get(set.id)) lines.push('  Conflicto con ' + other.artist);
    });
  });
  lines.push('', 'Los sets de madrugada pertenecen a la noche indicada.');
  return lines.join('\n');
}

function selectDay(day) {
  activeDay = day;
  renderLineup();
}

$('#days').innerHTML = days.map((day, i) =>
  `<button role="tab" id="day-${i}" data-day="${i}" aria-controls="slots">${day}</button>`).join('');
$('#filters').innerHTML = '<button data-filter="-1">Todos los Escenarios</button>' +
  stages.map((stage, i) => `<button data-filter="${i}">${dot(i)}${stage.name}</button>`).join('');

$('#days').addEventListener('keydown', event => {
  const targets = { ArrowRight: (activeDay + 1) % 3, ArrowLeft: (activeDay + 2) % 3, Home: 0, End: 2 };
  if (!Object.hasOwn(targets, event.key)) return;
  event.preventDefault();
  selectDay(targets[event.key]);
  $('#day-' + activeDay).focus();
});
query.addEventListener('input', () => renderLineup());

document.addEventListener('click', event => {
  const button = event.target.closest('button');
  const row = event.target.closest('[data-row]');
  if (button?.hasAttribute('data-open')) {
    drawer.showModal();
    return;
  }
  if (event.target.closest('[data-cartel]')) drawer.close();
  if (!row && !button) return;
  const action = button?.dataset ?? {};
  if ('day' in action) return selectDay(+action.day);
  if ('filter' in action || 'reset' in action) {
    filter = 'filter' in action ? +action.filter : -1;
    if ('reset' in action) {
      query.value = '';
      query.focus();
    }
    renderLineup();
    return;
  }

  const fromDrawer = drawer.open;
  const previousIndex = all('#saved [data-toggle]').indexOf(button);
  let id;
  if ('keep' in action) {
    id = +action.keep;
    savedSets().filter(set => overlaps(set, schedule[id])).forEach(set => selected.delete(set.id));
  } else if ('toggle' in action || row) {
    id = +(action.toggle ?? row.dataset.row);
    if (selected.has(id)) selected.delete(id);
    else selected.add(id);
  } else if ('suggest' in action) {
    suggested.forEach(key => selected.add(key));
  } else if (button?.id === 'clear') {
    selected.clear();
  } else return;
  save();
  if (fromDrawer) {
    const buttons = all('#saved [data-toggle]');
    const next = $('#saved [data-toggle="' + id + '"]') || buttons[Math.min(Math.max(0, previousIndex), buttons.length - 1)];
    (next || $('[data-suggest]'))?.focus({ preventScroll: true });
  } else {
    $('#slots [data-toggle="' + id + '"]')?.focus({ preventScroll: true });
  }
});

$('#dismiss').onclick = () => drawer.close();
drawer.addEventListener('click', event => {
  if (event.target === drawer) drawer.close();
});
$('#download-btn').onclick = () => {
  const url = URL.createObjectURL(new Blob([exportText()], { type: 'text/plain;charset=utf-8' }));
  const link = document.createElement('a');
  link.href = url;
  link.download = 'Solaris-26-Itinerario.txt';
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 30000);
  notify('Descarga iniciada');
};
$('#copy-btn').onclick = async () => {
  const text = exportText();
  try {
    await navigator.clipboard.writeText(text);
  } catch {
    const field = $('#manual');
    field.value = text;
    field.hidden = false;
    field.focus();
    field.select();
    let copied = false;
    try { copied = document.execCommand('copy'); } catch { /* Manual selection remains available. */ }
    if (!copied) return notify('Copia el texto seleccionado en el itinerario.');
    field.hidden = true;
    $('#copy-btn').focus();
  }
  notify('Itinerario copiado');
};
refresh();

// Map telemetry uses the festival's local clock (UTC−3). Outside the event,
// replay opening night so the demo has a real second-by-second next-set clock.
const epoch = Date.parse('2026-11-14T00:00:00-03:00');
const visit = Date.now();
const startAt = set => epoch + (set.day * 1440 + set.start) * 60000;

function updateTelemetry() {
  const now = Date.now();
  const replay = now < epoch || now >= epoch + (3 * 24 + 6) * 3600000;
  const time = replay ? epoch + (21 * 60 + 12) * 60000 + (now - visit) % 21600000 : now;
  const next = schedule.find(set => set.stage === inspected && startAt(set) > time);
  const density = stages[inspected].density + Math.round(Math.sin(time / 24000) * 3);
  $('#percent').textContent = density + '%';
  $('#meter').value = density;
  $('#occupancy').textContent = 'Ocupación ' + (density >= 75 ? 'alta' : density >= 50 ? 'media' : 'baja');
  $('#simulation').textContent = replay ? 'Simulación de la noche del viernes 14' : 'Ocupación simulada · Hora local del festival';
  $('#next').textContent = next ? next.artist + ' en' : 'Sin más sets programados';
  const left = next ? Math.ceil((startAt(next) - time) / 1000) : 0;
  $('#clock').textContent = [Math.floor(left / 3600), Math.floor(left / 60) % 60, left % 60]
    .map(unit => String(unit).padStart(2, '0')).join(':');
}

function inspectStage(index) {
  inspected = index;
  all('.structure').forEach(node => node.setAttribute('aria-pressed', +node.dataset.stage === index));
  all('.route').forEach(route => route.classList.toggle('connected', route.dataset.route.includes(String(index))));
  $('.inspector').dataset.color = index;
  $('#stage-name').innerHTML = dot(index) + stages[index].name;
  $('#rig').textContent = stages[index].rig;
  $('#walks').innerHTML = stages.map((stage, i) => i === index ? '' :
    `<div><span class="stage">${dot(i)}${stage.name}</span><span>${walking[index][i]} min a pie</span></div>`).join('');
  updateTelemetry();
}

all('.structure').forEach(node => {
  node.onclick = () => inspectStage(+node.dataset.stage);
  node.addEventListener('keydown', event => {
    if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      node.onclick();
    }
  });
});
$('#stage-link').onclick = () => {
  filter = inspected;
  query.value = '';
  renderLineup();
};
inspectStage(0);
setInterval(updateTelemetry, 1000);

// Local reservation preview. Prices are in USD.
const tiers = [
  ['Pase 1 Día', 'Una noche a elección en los tres escenarios.', 85],
  ['Abono 3 Días', 'Acceso a los tres escenarios durante todo el festival.', 210],
  ['Solaris Backstage', 'Tres noches con acceso a backstage y terraza panorámica.', 360]
];
const form = $('#booking');
const dayPicker = $('#pass-day select');
let quantity = 1;
const tierIndex = () => Number(form.elements.tier.value);
const usd = amount => 'USD ' + amount;

$('#tiers').insertAdjacentHTML('beforeend', tiers.map(([name, description, price], i) => `
  <label class="tier">
    <input type="radio" name="tier" value="${i}" ${i === 1 ? 'checked' : ''} required>
    <span><strong>${name}</strong>${description}</span><b>${usd(price)}</b>
  </label>`).join(''));
dayPicker.innerHTML = days.map((day, i) => `<option value="${i}">${day}</option>`).join('');

function updateBooking() {
  const index = tierIndex();
  const [name, , price] = tiers[index];
  $('#choice').textContent = name;
  $('#pass-day').hidden = dayPicker.disabled = index !== 0;
  dayPicker.required = index === 0;
  $('#quantity').value = quantity;
  $('#price').value = usd(quantity * price);
  $('[data-step="-1"]').disabled = quantity <= 1;
  $('[data-step="1"]').disabled = quantity >= 6;
}
form.onchange = updateBooking;
all('[data-step]').forEach(button => {
  button.onclick = () => {
    quantity = Math.min(6, Math.max(1, quantity + Number(button.dataset.step)));
    updateBooking();
  };
});

form.onsubmit = event => {
  event.preventDefault();
  const index = tierIndex();
  if (!form.reportValidity() || !tiers[index] || quantity < 1 || quantity > 6) return;
  const access = index === 0 ? days[dayPicker.value] : '14–16 Noviembre';
  $('#summary').textContent = `${quantity} × ${tiers[index][0]} · ${access} · ${usd(tiers[index][2] * quantity)}`;
  $('#code').textContent = 'SOL26-' + crypto.getRandomValues(new Uint32Array(1))[0].toString(16).padStart(8, '0').toUpperCase();
  form.hidden = true;
  $('#receipt').hidden = false;
  $('#receipt').focus();
};
$('#restart').onclick = () => {
  form.reset();
  quantity = 1;
  updateBooking();
  form.hidden = false;
  $('#receipt').hidden = true;
  $('input[name="tier"]:checked').focus();
};
updateBooking();

const menu = $('.menu');
function menuState(open) {
  if ((menu.getAttribute('aria-expanded') === 'true') === open) return;
  menu.setAttribute('aria-expanded', open);
  $('#navigation').classList.toggle('open', open);
  $('.menu use').setAttribute('href', open ? '#close' : '#menu');
  if (open) $('#navigation a').focus({ preventScroll: true });
}
document.addEventListener('click', event => {
  menuState(menu.contains(event.target) && menu.getAttribute('aria-expanded') !== 'true');
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') {
    menuState(false);
    menu.focus();
  }
});
document.addEventListener('focusin', event => {
  if (!$('#topbar').contains(event.target)) menuState(false);
});
function updateHeader() {
  $('#topbar').classList.toggle('solid', window.scrollY > 30);
}
window.addEventListener('scroll', updateHeader, { passive: true });
updateHeader();

// Draw in the photograph's coordinate system, including its object-fit crop.
function setupScene() {
  const hero = $('.hero');
  const canvas = $('canvas');
  const ctx = canvas.getContext('2d');
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let visible = false;
  let frame = 0;
  let width, height, ratio, scale, progress;

  function resize() {
    width = hero.clientWidth;
    height = hero.clientHeight;
    ratio = Math.min(2, devicePixelRatio || 1);
    scale = Math.max(width / 1344, height / 756);
    canvas.width = Math.round(width * ratio);
    canvas.height = Math.round(height * ratio);
    progress = undefined;
  }

  const amber = getComputedStyle(hero).getPropertyValue('--solar-amber').trim();
  const blue = getComputedStyle(hero).getPropertyValue('--ultramarine').trim();
  const beams = [
    [262, 334, 98, -50, 66, blue], [238, 349, -32, 86, 51, amber],
    [560, 311, 882, -74, 78, amber], [616, 320, 1158, -25, 82, blue],
    [534, 382, 794, 678, 68, amber], [760, 575, 1190, 154, 76, blue],
    [956, 425, 1388, 184, 66, amber]
  ];
  function beam([x, y, targetX, targetY, radius, color], index, time) {
    const length = Math.hypot(targetX - x, targetY - y);
    const drift = Math.sin(time * .00045 + index * 1.7) * .034;
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(Math.atan2(targetY - y, targetX - x) + drift + progress * (index % 2 ? .18 : -.18));
    const light = ctx.createLinearGradient(0, 0, length, 0);
    light.addColorStop(0, color + '69');
    light.addColorStop(.45, color + '26');
    light.addColorStop(1, color + '00');
    ctx.fillStyle = light;
    // Overlapping tapered shafts feather the edges without full-canvas blur.
    ctx.globalAlpha = .14;
    for (let n = 1; n <= 6; n++) {
      const spread = radius * n / 6;
      ctx.beginPath();
      ctx.moveTo(0, -1);
      ctx.lineTo(length, -spread);
      ctx.lineTo(length, spread);
      ctx.lineTo(0, 1);
      ctx.fill();
    }
    ctx.restore();
  }

  function paint(time) {
    const offset = Math.min(height, Math.max(0, -hero.getBoundingClientRect().top));
    if (progress !== offset / height) {
      progress = offset / height;
      hero.style.setProperty('--parallax-bg', offset * .26 + 'px');
      hero.style.setProperty('--zoom', 1.08 + progress * .08);
      hero.style.setProperty('--rise', -offset * .12 + 'px');
      hero.style.setProperty('--shift', progress * 32 + 'px');
    }
    if (ctx) {
      ctx.resetTransform();
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.scale(ratio, ratio);
      ctx.translate((width - 1344 * scale) * .5, (height - 756 * scale) * .35);
      ctx.scale(scale, scale);
      beams.forEach((data, i) => beam(data, i, time));
    }
    frame = requestAnimationFrame(paint);
  }
  function sync() {
    cancelAnimationFrame(frame);
    if (motion.matches) {
      ctx?.clearRect(0, 0, canvas.width, canvas.height);
      return;
    }
    if (visible && !document.hidden) frame = requestAnimationFrame(paint);
  }
  resize();
  new ResizeObserver(resize).observe(hero);
  new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    sync();
  }).observe(hero);
  motion.addEventListener('change', sync);
  document.addEventListener('visibilitychange', sync);
  window.addEventListener('resize', resize);
}
setupScene();
