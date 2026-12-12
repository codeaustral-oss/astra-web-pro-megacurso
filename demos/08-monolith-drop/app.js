'use strict';

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
const icon = name => `<svg aria-hidden="true"><use href="#${name}"/></svg>`;
const money = value => '€' + (Number.isInteger(value) ? value : value.toFixed(2));
const reducedMotion = matchMedia('(prefers-reduced-motion: reduce)');
const storageKey = 'monolith_drop04_cart_v1';

const products = {
  runner: {
    name: 'MØ-04 Runner', image: './assets/hero-sneaker.jpg',
    sizes: ['39', '40', '41', '42', '43', '44', '45'],
    us: ['6.5', '7.5', '8.5', '9', '10', '11', '12'],
    colors: [
      {
        name: 'Chalk Bone', sku: 'MØ04-CB-01', price: 340, swatch: '#EAE7DF',
        note: 'Warm off-white knit with a satin alloy heel.',
        stock: [5, 7, 4, 2, 6, 3, 0]
      },
      {
        name: 'Volcanic Carbon', sku: 'MØ04-VC-02', price: 360, swatch: '#1D1E21',
        note: 'Deep carbon mesh with a smoke-toned cage.',
        grade: 'brightness(0.62) contrast(1.24) saturate(0.45)',
        stock: [0, 3, 2, 5, 4, 1, 3]
      },
      {
        name: 'Raw Titanium', sku: 'MØ04-RT-03', price: 350, swatch: '#8E949B',
        note: 'Cool steel knit with a brushed titanium finish.',
        grade: 'brightness(0.92) contrast(1.16) saturate(0.22) hue-rotate(195deg)',
        stock: [2, 4, 0, 3, 1, 5, 2]
      }
    ]
  },
  parka: {
    name: 'S-09 Shell Parka', image: './assets/lookbook-jacket.jpg',
    sizes: ['S', 'M', 'L', 'XL'],
    colors: [
      { name: 'Slate Concrete', price: 680, swatch: '#4A4C4F', stock: [5, 3, 4, 1] },
      { name: 'Pitch Carbon', price: 680, swatch: '#0D0D0D', stock: [2, 5, 2, 0],
        grade: 'brightness(0.65) contrast(1.22) saturate(0.15)' }
    ]
  },
  sling: {
    name: 'T-02 Dyneema Sling', sizes: ['OS'],
    colors: [{ name: 'Carbon', price: 220, stock: [4] }]
  }
};

// The canonical size is an index into the EU or garment size list.
// Changing the display system never creates a second inventory pool.
function defaults() {
  return {
    runner: { color: 0, size: 3, system: 'EU' },
    parka: { color: 0, size: 1 },
    sling: { color: 0, size: 0 }
  };
}

let selection = defaults();
let bag = new Map();
let promo = false;
const variants = new Map();
for (const [id, product] of Object.entries(products)) {
  product.colors.forEach((color, index) => {
    product.sizes.forEach((size, i) => {
      const key = [id, index, i].join('-');
      variants.set(key, {
        ...color, id, product, size: product.us ? 'EU ' + size : size,
        limit: color.stock[i]
      });
    });
  });
}

function restoreBag() {
  bag = new Map();
  promo = false;
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey));
    if (!Array.isArray(saved?.items)) return;
    for (const item of saved.items) {
      if (!variants.has(item?.key) || !Number.isInteger(item.qty)) continue;
      const qty = Math.min(item.qty, variants.get(item.key).limit);
      if (qty > 0) bag.set(item.key, qty);
    }
    promo = bag.size > 0 && saved.promo === true;
  } catch {
    // Storage may be unavailable in private browsing. Keep the session usable.
  }
}

function saveBag() {
  if (!bag.size) promo = false;
  try {
    const items = [...bag].map(([key, qty]) => ({ key, qty }));
    if (items.length) localStorage.setItem(storageKey, JSON.stringify({ items, promo }));
    else localStorage.removeItem(storageKey);
  } catch {
    // The in-memory bag is still authoritative for this tab.
  }
  updateStore();
}

function keyFor(id, size = selection[id].size) {
  return [id, selection[id].color, size].join('-');
}

function remaining(key) {
  return variants.get(key).limit - (bag.get(key) || 0);
}

function sizeLabel(id, index) {
  const product = products[id];
  return selection[id].system === 'US' ? product.us[index] : product.sizes[index];
}

function stockText(id) {
  const state = selection[id];
  const count = remaining(keyFor(id));
  const size = [state.system, sizeLabel(id, state.size)].filter(Boolean).join(' ');
  if (!count) return bag.has(keyFor(id)) ? 'All available units in your bag' : 'Sold out';
  if (id === 'sling') return `${count} left in batch`;
  const alert = count <= 2 ? ' — Low Allocation' : '';
  return `${count} left in ${size}${alert}`;
}

function renderProduct(node) {
  const { product: id, mode } = node.dataset;
  const product = products[id];
  const state = selection[id];
  const edition = product.colors[state.color];
  const hero = mode === 'hero';
  const look = mode === 'look';
  const available = remaining(keyFor(id));
  const buttonText = look ? 'ADD S-09 PARKA' : 'ADD TO BAG';
  const swatches = product.colors.map(({ name, swatch }, i) => `
    <button data-color="${i}" aria-label="${name}" title="${name}" aria-pressed="${i === state.color}"
      style="--swatch:${swatch}">${icon('check')}</button>`).join('');
  const sizes = product.sizes.map((_, i) => {
    const left = remaining(keyFor(id, i));
    const label = sizeLabel(id, i);
    return `<button data-size="${i}" aria-pressed="${state.size === i}" ${left ? '' : 'disabled'}>
      ${label}${left ? '' : '<small>SOLD OUT</small>'}</button>`;
  }).join('');
  const units = ['EU', 'US'].map(unit => `
    <button data-system="${unit}" aria-pressed="${state.system === unit}">${unit}</button>`).join('');

  node.innerHTML = `
    <div>
      <div class="pair"><h3>${hero ? edition.name : product.name}</h3>
        <span class="price">${money(edition.price)}</span>
      </div>
      ${hero ? `<p class="sku">SKU · ${edition.sku}</p>` : ''}
      ${id === 'sling' ? `
        <p class="note">A 6.5L modular sling in ultra-high-molecular-weight Dyneema®. A waterproof zip opens to a padded compartment.</p>
        <p class="one-size">One Size (6.5L)</p>` : `
        ${!hero ? `<p class="color-name">${edition.name}</p>` : ''}
        ${look ? '' : `<div class="swatches" role="group" aria-label="Colorway">${swatches}</div>`}
        ${hero ? `<p class="note">${edition.note}</p>` : ''}
      `}
    </div>
    <div>
      ${id === 'sling' ? '' : `
        <div class="chooser">
          <div class="pair">Select size
            ${product.us ? `<div class="segmented" role="group" aria-label="Size system">${units}</div>` : ''}
          </div>
          <div class="sizes" role="group" aria-label="${state.system || 'Parka'} sizes">${sizes}</div>
        </div>`}
      <p class="stock ${available ? '' : 'empty'}" role="status">${stockText(id)}</p>
    </div>
    <button class="action" data-add ${available ? '' : 'disabled'}>${available ? buttonText : 'SOLD OUT'} — ${money(edition.price)}${icon('arrow')}</button>`;
}

function updateStore(productId) {
  for (const node of $$('.purchase')) {
    if (!productId || productId === node.dataset.product) renderProduct(node);
  }
  for (const photo of $$('[data-photo]')) {
    const id = photo.dataset.photo;
    const color = products[id].colors[selection[id].color];
    photo.style.setProperty('--grade', color.grade || 'none');
    $('img', photo).alt = `${products[id].name} in ${color.name}`;
  }
  $('#count').textContent = [...bag.values()].reduce((sum, qty) => sum + qty, 0);
}

for (const panel of $$('.purchase')) {
  panel.addEventListener('click', event => {
    const button = event.target.closest('button');
    if (!button || button.disabled) return;
    const id = panel.dataset.product;
    const state = selection[id];
    const [field, value] = Object.entries(button.dataset)[0];
    if (field === 'add') {
      const key = keyFor(id);
      if (!remaining(key)) return;
      bag.set(key, (bag.get(key) || 0) + 1);
      saveBag();
      openBag(panel);
      return;
    }
    state[field] = field === 'system' ? value : Number(value);
    if (field === 'color' && !remaining(keyFor(id))) {
      const first = products[id].sizes.findIndex((_, i) => remaining(keyFor(id, i)));
      if (first >= 0) state.size = first;
    }
    updateStore(id);
    $(`[data-${field}="${value}"]`, panel).focus({ preventScroll: true });
  });
}

// Optical coordinates are normalized to the full 4:3 photograph, including
// the portion underneath the instrument strip. The second image uses the
// same inherited grade and a translation relative to the lens's inner radius.
const inspection = $('.inspection');
const lens = $('.lens');
const lensPhoto = $('img', lens);
const loupe = $('#loupe');
let point = { x: .52, y: .48 };
let enabled = true;
let pendingLens = 0;

function materialAt(x, y) {
  if (y > .75 || (y > .64 && (x < .20 || x > .82))) return 'CAST CONCRETE PLINTH';
  if (y > .56 + .08 * Math.min(1, (x - .29) / .29)) return 'NITROGEN HOLLOW PEBAX SOLE';
  if (x < .335 && y > .42) return 'ANODIZED ALLOY HEEL';
  if (x >= .30 && x < .60 && y > .40 &&
      (x < .395 || (y < .47 && x < .49) || y > .54 || (x > .53 && y < .53))) {
    return 'TPU CARBON EXOSKELETON';
  }
  return 'ENGINEERED 3D-KNIT UPPER';
}

function drawLens() {
  pendingLens = 0;
  const { width, height } = inspection.getBoundingClientRect();
  const x = point.x * width;
  const y = point.y * height;
  const radius = lens.offsetWidth / 2;
  const center = lens.clientWidth / 2;
  lens.style.transform = `translate3d(${x - radius}px,${y - radius}px,0)`;
  lensPhoto.style.width = width * 2.2 + 'px';
  lensPhoto.style.height = height * 2.2 + 'px';
  lensPhoto.style.transform = `translate3d(${center - x * 2.2}px,${center - y * 2.2}px,0)`;
  $('#position').textContent = `X: ${Math.round(point.x * 100)}% Y: ${Math.round(point.y * 100)}%`;
  $('#material').textContent = materialAt(point.x, point.y);
  if (enabled) inspection.classList.add('inspecting');
}

function inspect(x, y) {
  if (!enabled) return;
  point = { x: Math.max(0, Math.min(x, 1)), y: Math.max(0, Math.min(y, 1)) };
  if (!pendingLens) pendingLens = requestAnimationFrame(drawLens);
}

function hideLens() {
  cancelAnimationFrame(pendingLens);
  pendingLens = 0;
  inspection.classList.remove('inspecting');
}

function track(event) {
  if (!enabled || !event.isPrimary) return;
  const rect = inspection.getBoundingClientRect();
  inspect((event.clientX - rect.left) / rect.width, (event.clientY - rect.top) / rect.height);
}

inspection.addEventListener('pointerdown', event => {
  if (enabled && event.pointerType === 'touch') inspection.setPointerCapture(event.pointerId);
  track(event);
});
inspection.addEventListener('pointermove', track);
inspection.addEventListener('pointerleave', event => {
  if (event.pointerType !== 'touch') hideLens();
});
inspection.addEventListener('pointercancel', hideLens);
inspection.addEventListener('blur', hideLens);
document.addEventListener('pointerdown', event => {
  if (!inspection.contains(event.target)) hideLens();
});
inspection.addEventListener('keydown', event => {
  if (event.key === 'Escape') return hideLens();
  const movement = { ArrowLeft: [-1, 0], ArrowRight: [1, 0], ArrowUp: [0, -1], ArrowDown: [0, 1], Enter: [0, 0] };
  const step = movement[event.key];
  if (!enabled || !Array.isArray(step)) return;
  event.preventDefault();
  inspect(point.x + step[0] * .025, point.y + step[1] * .025);
});
loupe.addEventListener('click', () => {
  enabled = !enabled;
  loupe.setAttribute('aria-pressed', String(enabled));
  $('span', loupe).textContent = enabled ? 'ON' : 'OFF';
  inspection.classList.toggle('off', !enabled);
  inspection.tabIndex = enabled ? 0 : -1;
  hideLens();
});

// Keep scroll work to one animation frame, even during inertial scrolling.
const lookbook = $('#lookbook');
const navigation = $('#navigation');
const menu = $('#menu');
let pendingScroll = false;
function updateScroll() {
  pendingScroll = false;
  const rect = lookbook.getBoundingClientRect();
  const progress = (innerHeight - rect.top) / (innerHeight + rect.height);
  const shift = reducedMotion.matches ? 0 : Math.max(-28, Math.min(28, progress * 56 - 28));
  lookbook.style.setProperty('--parallax-y', shift + 'px');
  const current = $('#capsule').getBoundingClientRect().top <= 90 ? '#capsule'
    : rect.top <= 90 ? '#lookbook' : '#drop-04';
  for (const link of $$('a', navigation)) {
    if (link.getAttribute('href') === current) link.setAttribute('aria-current', 'location');
    else link.removeAttribute('aria-current');
  }
}
function queueScroll() {
  if (!pendingScroll) requestAnimationFrame(updateScroll);
  pendingScroll = true;
}
window.addEventListener('scroll', queueScroll, { passive: true });
window.addEventListener('resize', () => { hideLens(); queueScroll(); });
reducedMotion.addEventListener('change', queueScroll);
function setMenu(open) {
  navigation.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
}
menu.addEventListener('click', event => {
  const opening = !navigation.classList.contains('open');
  setMenu(opening);
  if (opening && event.detail === 0) $('a', navigation).focus();
});
document.addEventListener('focusin', event => {
  if (!event.target.closest('.header')) setMenu(false);
});
document.addEventListener('click', event => {
  if (!menu.contains(event.target)) setMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && navigation.classList.contains('open')) {
    setMenu(false);
    menu.focus();
  }
});

const blueprint = $('.blueprint');
const viewButtons = $$('button', blueprint);
viewButtons.forEach((button, index) => button.addEventListener('click', () => {
  blueprint.classList.toggle('xray', index === 1);
  viewButtons.forEach(item => item.setAttribute('aria-pressed', String(button === item)));
  $('svg', blueprint).setAttribute('aria-label', 'Sling, 340mm by 175mm, ' +
    (index ? 'internal padded compartment' : 'waterproof zip track and Fidlock V-Buckle'));
}));

// The free courier threshold uses the merchandise subtotal before the promo.
function totals() {
  const subtotal = [...bag].reduce((sum, [key, qty]) => sum + variants.get(key).price * qty, 0);
  const discount = promo ? Math.round(subtotal * 15) / 100 : 0;
  const shipping = subtotal >= 500 || !subtotal ? 0 : 18;
  return { subtotal, discount, shipping, total: subtotal - discount + shipping };
}

function row(label, amount, css = '') {
  return `<div class="pair ${css}"><span>${label}</span><span class="money">${amount}</span></div>`;
}

function summary(receipt = false) {
  const { subtotal, discount, shipping, total } = totals();
  return `<div class="summary" aria-live="polite">
    ${row('Subtotal', money(subtotal))}
    ${promo ? row('Promo Discount', '−' + money(discount)) : ''}
    ${row('Express Courier Shipping', shipping ? money(shipping) : 'FREE')}
    ${shipping && !receipt ? `<p class="shipping">Add ${money(500 - subtotal)} more for complimentary express courier</p>` : ''}
    ${row('Total', money(total), 'total')}
  </div>`;
}

const drawer = $('#cart-drawer');
const content = $('#drawer-content');
const openButton = $('#cart-open-btn');
const drawerTitle = $('#drawer-title');
let sourcePanel = null;


function openBag(panel = null) {
  sourcePanel = panel;
  hideLens();
  renderBag();
  content.scrollTop = 0;
  drawer.showModal();
}

function closeBag() {
  if (!drawer.open || drawer.classList.contains('closing')) return;
  const finish = () => {
    drawer.close();
    drawer.classList.remove('closing');
    const target = sourcePanel && $('[data-add]:not(:disabled)', sourcePanel);
    (target || openButton).focus({ preventScroll: true });
    sourcePanel = null;
  };
  if (reducedMotion.matches) return finish();
  drawer.classList.add('closing');
  setTimeout(finish, 200);
}

openButton.addEventListener('click', () => openBag());
$('#cart-close').addEventListener('click', closeBag);
drawer.addEventListener('cancel', event => { event.preventDefault(); closeBag(); });
drawer.addEventListener('click', event => {
  if (event.target === drawer && event.clientX < drawer.getBoundingClientRect().left) closeBag();
});

function renderLine([key, qty]) {
  const { product, name, size, grade, price, limit } = variants.get(key);
  const image = product.image ? `<img src="${product.image}" alt="">` : icon('sling');
  return `<div class="line" data-key="${key}">
    <div class="thumb" style="--grade:${grade || 'none'}">${image}</div>
    <div>
      ${row(product.name, money(price * qty))}
      <p>${name} · ${size}</p>
      <div class="line-actions">
        <div class="quantity" role="group" aria-label="${product.name} ${size} quantity">
          <button data-command="minus" aria-label="Decrease quantity">−</button>
          <span>${qty}</span>
          <button data-command="plus" aria-label="Increase quantity" ${qty >= limit ? 'disabled' : ''}>+</button>
        </div>
        <button class="text-link" data-command="remove">Remove</button>
      </div>
    </div>
  </div>`;
}

function renderBag() {
  drawerTitle.textContent = `BAG [${$('#count').textContent}]`;
  if (!bag.size) {
    content.innerHTML = `<div class="panel empty-bag">
      <h3>Your allocation bag is empty</h3>
      <button class="action" data-command="inspect">Inspect Drop 04${icon('arrow')}</button>
    </div>`;
    return;
  }
  const code = promo ? `<div class="pair applied" role="status">
      <span>ASTRA15 APPLIED · −15%</span>
      <button data-command="clear" class="text-link" aria-label="Remove promo">Remove</button>
    </div>` : `
    <form id="promo-form">
      <div class="promo">
        <input id="promo-input" aria-label="Promo code" aria-describedby="promo-error" placeholder="Enter code (e.g. ASTRA15)" autocomplete="off">
        <button>APPLY</button>
      </div>
      <p id="promo-error" class="error" role="alert"></p>
    </form>`;
  content.innerHTML = `<div class="panel">${[...bag].map(renderLine).join('')}
    ${code}${summary()}
    <button class="action" data-command="checkout">PROCEED TO CHECKOUT${icon('arrow')}</button>
  </div>`;
}

function checkout() {
  drawerTitle.textContent = 'CHECKOUT';
  content.innerHTML = `<form id="checkout-form" class="panel enter" novalidate>
    <button type="button" class="text-link back" data-command="back">Back to bag</button>
    <h3>Allocation details</h3>
    <label for="name">Name</label>
    <input id="name" name="name" required maxlength="100" autocomplete="name" aria-describedby="name-error">
    <p id="name-error" role="alert" class="error"></p>
    <label for="email">Email</label>
    <input id="email" name="email" type="email" required maxlength="254" autocomplete="email" aria-describedby="email-error">
    <p id="email-error" role="alert" class="error"></p>
    <p class="note">This is a preview allocation. No payment is taken and no order is sent.</p>
    ${summary()}
    <button class="action">CONFIRM ALLOCATION${icon('arrow')}</button>
  </form>`;
  content.scrollTop = 0;
  $('#name').focus({ preventScroll: true });
}

function validate(input) {
  const value = input.value.trim();
  const valid = input.id === 'name' ? /\p{L}/u.test(value)
    : input.validity.valid && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
  input.setAttribute('aria-invalid', String(!valid));
  $('#' + input.id + '-error').textContent = valid ? '' : input.id === 'name'
    ? 'Please enter your name.' : 'Enter a valid email address.';
  return valid;
}

function confirmAllocation() {
  const orderId = 'MØ-04-' + (1000 + Math.floor(Math.random() * 9000));
  const lines = [...bag].map(([key, qty]) => {
    const { product, name, size, price } = variants.get(key);
    return row(`${qty} × ${product.name}<br><small>${name} · ${size}</small>`, money(qty * price));
  });
  drawerTitle.textContent = 'DROP 04';
  content.innerHTML = `<div class="panel receipt enter" role="status">
    <h3>ALLOCATION CONFIRMED</h3>
    <span class="order-id">ORDER ${orderId}</span>
    ${lines.join('')}${summary(true)}
    <p class="shipping">Express courier · Preview only. No items will be shipped.</p>
    <button class="action" data-command="reset">Start New Session${icon('arrow')}</button>
  </div>`;
  content.scrollTop = 0;
  $('#cart-close').focus();
  bag.clear();
  saveBag();
}

content.addEventListener('focusout', event => {
  if (event.target.matches('#checkout-form input') && event.target.value) validate(event.target);
});
content.addEventListener('input', event => {
  const input = event.target;
  if (input.id === 'promo-input') {
    $('#promo-error').textContent = '';
    input.removeAttribute('aria-invalid');
  } else if (input.getAttribute('aria-invalid') === 'true') validate(input);
});
content.addEventListener('submit', event => {
  event.preventDefault();
  if (event.target.id === 'promo-form') {
    const input = $('#promo-input');
    if (input.value.trim().toUpperCase() !== 'ASTRA15') {
      $('#promo-error').textContent = 'Invalid code. Use ASTRA15 for 15% Drop 04 access.';
      input.setAttribute('aria-invalid', 'true');
      input.focus();
      return;
    }
    promo = true;
    saveBag();
    renderBag();
    $('[data-command="clear"]').focus({ preventScroll: true });
  } else if (event.target.id === 'checkout-form' && bag.size) {
    const errors = $$('input', event.target).filter(input => !validate(input));
    if (errors.length) errors[0].focus();
    else confirmAllocation();
  }
});

content.addEventListener('click', event => {
  const button = event.target.closest('[data-command]');
  if (!button || button.disabled) return;
  const command = button.dataset.command;
  if (command === 'checkout') return checkout();
  if (command === 'back') {
    renderBag();
    $('[data-command="checkout"]').focus();
    return;
  }
  if (command === 'inspect' || command === 'reset') {
    if (command === 'reset') {
      selection = defaults();
      point = { x: .52, y: .48 };
      $('#position').textContent = 'X: 52% Y: 48%';
      $('#material').textContent = materialAt(point.x, point.y);
      updateStore();
      if (!enabled) loupe.click();
      viewButtons[0].click();
      sourcePanel = null;
    }
    closeBag();
    location.hash = '#drop-04';
    $('#drop-04').scrollIntoView();
    return;
  }
  const key = button.closest('.line')?.dataset.key;
  if (command === 'clear') promo = false;
  else if (key && bag.has(key)) {
    const next = command === 'remove' ? 0 : bag.get(key) + (command === 'plus' ? 1 : -1);
    if (next > variants.get(key).limit) return;
    if (next < 1) bag.delete(key);
    else bag.set(key, next);
  }
  saveBag();
  renderBag();
  const focus = command === 'clear' ? $('#promo-input')
    : $(`[data-key="${key}"] [data-command="${command}"]:not(:disabled)`)
      || $(`[data-key="${key}"] button`) || $('button', content);
  focus?.focus({ preventScroll: true });
});

window.addEventListener('storage', event => {
  if (event.key !== null && event.key !== storageKey) return;
  restoreBag();
  updateStore();
  if (drawer.open && !$('.receipt', content)) renderBag();
});

restoreBag();
updateStore();
updateScroll();
