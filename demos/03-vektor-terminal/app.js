(() => {
  'use strict';

  // Estado y convenciones. Cantidades y valores de mercado negativos indican cortos.
  const $ = id => document.getElementById(id);
  const children = id => Array.from($(id).children);
  const setText = (el, value) => { if (el.textContent !== String(value)) el.textContent = value; };
  const put = (id, value) => setText($(id), value);
  const clamp = (x, lo, hi) => Math.max(lo, Math.min(hi, x));
  const round = (x, digits = 2) => Number(x.toFixed(digits));
  const sum = values => values.reduce((a, b) => a + b, 0);
  const num = (x, digits = 2) => Math.abs(x).toFixed(digits).replace(/\B(?=(\d{3})+(?!\d))/g, ' ');
  const sign = (n, plus = true) => n < 0 ? '−' : n > 0 && plus ? '+' : '';
  const money = (n, plus = false, digits = 0) => sign(Math.round(n * 10 ** digits), plus) + '$' + num(n, digits);
  const pct = (x, plus = false) => sign(round(x), plus) + num(x) + '%';
  const tone = x => x > 0 ? 'up' : x < 0 ? 'down' : '';
  function paint(el, value, direction) {
    setText(el, value);
    el.classList.toggle('up', direction > 0);
    el.classList.toggle('down', direction < 0);
  }
  const utc = () => new Date().toISOString().slice(11, 19);
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const small = matchMedia('(max-width: 740px)');
  const compact = matchMedia('(max-width: 940px)');
  const feeRate = .0002;
  const frames = { '15M': 15, '1H': 60, '4H': 240, '1D': 1440 };
  const assets = {
    'BTC-USD': { base: 97420, qty: 4.2, avg: 91850, decimals: 2, unit: 'BTC', vol: .55, rate: -.09, shock: -.12, day: .0238, tick: 1.2, size: 1.6, volume: 840, seed: 774 },
    NVDA: { base: 142.8, qty: 6500, avg: 128.4, decimals: 0, unit: 'acc.', vol: .48, rate: -.07, shock: -.08, day: -.0116, tick: .01, size: 1350, volume: 8300000, seed: 115 },
    'ETH-USD': { base: 3640, qty: -120, avg: 3812, decimals: 1, unit: 'ETH', vol: .7, rate: -.11, shock: -.15, day: .0162, tick: .08, size: 26, volume: 13100, seed: 221 },
    'XAU-USD': { base: 2655.4, qty: 900, avg: 2588, decimals: 0, unit: 'oz', vol: .15, rate: -.03, shock: .04, day: .0074, tick: .05, size: 96, volume: 32000, seed: 307 }
  };
  const symbols = Object.keys(assets);
  const mapSymbols = fn => Object.fromEntries(symbols.map(s => [s, fn(assets[s], s)]));
  const state = {
    instrument: symbols[0], timeframe: '1H', theme: 'dark', ticks: 0, cash: 4850000, realized: 0,
    positions: mapSymbols(({ qty, avg }) => ({ qty, avg })), markets: {}, orders: [], blotter: [], nextId: 1,
    side: 'buy', type: 'market', fraction: 0, stress: { vol: 0, rates: 0 }, sort: { key: '', direction: 1 },
    view: { count: 100, start: 80, cursor: null }, portfolio: {}, risk: {}
  };
  const market = () => state.markets[state.instrument];
  const candles = () => market().series[state.timeframe];
  const sizeText = (s, qty) => num(qty, assets[s].decimals);
  const step = s => 10 ** -assets[s].decimals;
  const action = side => side === 'buy' ? 'Compra' : 'Venta';
  const direction = side => side === 'buy' ? 1 : -1;
  const arrow = up => '<svg aria-hidden="true" viewBox="0 0 16 16"><path d="' +
    (up ? 'M3 13 13 3M4 3h9v9' : 'M3 3l10 10M4 13h9V4') + '"/></svg>';

  // Datos. Cada serie se normaliza al precio de referencia sin cambiar sus retornos.
  function mulberry32(seed) {
    return () => {
      let t = seed += 0x6D2B79F5;
      t = Math.imul(t ^ t >>> 15, t | 1);
      t ^= t + Math.imul(t ^ t >>> 7, t | 61);
      return ((t ^ t >>> 14) >>> 0) / 4294967296;
    };
  }
  const normal = rng => Math.sqrt(-2 * Math.log(1 - rng())) * Math.cos(2 * Math.PI * rng());
  const epoch = Date.now();
  function makeSeries(a, minutes) {
    const rng = mulberry32(a.seed + minutes);
    const sigma = a.vol * Math.sqrt(minutes / (365 * 1440));
    const period = minutes * 60000;
    let price = a.base;
    const series = Array.from({ length: 180 }, (_, i) => {
      const open = price;
      const move = normal(rng);
      const close = price *= Math.exp(sigma * move - sigma ** 2 / 2);
      const high = Math.max(open, close) * (1 + sigma * (.08 + rng() * .75));
      const low = Math.min(open, close) * (1 - sigma * (.08 + rng() * .75));
      const volume = a.volume * minutes / 60 * (.15 + rng() ** 3 + Math.abs(move) * .38);
      return { open, close, high, low, volume, time: (Math.floor(epoch / period) + i - 179) * period };
    });
    for (const c of series) {
      for (const k of ['open', 'close', 'high', 'low']) c[k] = round(c[k] * a.base / price);
    }
    return series;
  }
  function makeMarket(a) {
    const series = Object.fromEntries(Object.entries(frames).map(([tf, min]) => [tf, makeSeries(a, min)]));
    const open = round(a.base / (1 + a.day));
    const daily = series['1D'][179];
    // Ajuste de la serie diaria previa para que cierre en la apertura de hoy.
    const ratio = open / series['1D'][178].close;
    for (const candle of series['1D'].slice(0,179)) {
      for (const key of ['open','high','low','close']) candle[key] = round(candle[key] * ratio);
    }
    daily.open = open;
    daily.high = Math.max(daily.high, round(open * 1.003));
    daily.low = Math.min(daily.low, round(open * .997));
    return { price: a.base, open, high: daily.high, low: daily.low, series,
      move: daily.close - daily.open, rng: mulberry32(a.seed + 9100), asks: [], bids: [] };
  }
  state.markets = mapSymbols(makeMarket);

  // Libro. Los dos lados se almacenan del mejor precio al más lejano.
  function updateBook(s) {
    const m = state.markets[s], a = assets[s];
    for (const key of ['asks', 'bids']) {
      let total = 0;
      m[key] = Array.from({ length: 12 }, (_, i) => {
        const price = round(m.price + (key === 'asks' ? 1 : -1) * (i + 1) * a.tick);
        const prior = m[key][i]?.size;
        const sample = (.15 + m.rng() ** 2 * 2.4) * a.size;
        const size = round(prior ? .82 * prior + .18 * sample : sample, a.decimals);
        total = round(total + size, a.decimals);
        return { price, size, total };
      });
    }
  }
  function initBook() {
    for (const side of ['asks', 'bids']) {
      $(side).innerHTML = '<button class="level"><span></span><span></span><span></span></button>'.repeat(12);
      children(side).forEach((el, i) => {
        el.onclick = () => {
          setType('limit', market()[side][side === 'asks' ? 11 - i : i].price);
          $('qty').focus({ preventScroll: true });
          if (compact.matches) $('ticket').scrollIntoView({ block: 'nearest' });
        };
      });
    }
  }
  function renderBook() {
    const m = market(), s = state.instrument;
    const last = compact.matches ? 7 : 11;
    const max = Math.max(m.asks[last].total, m.bids[last].total);
    for (const side of ['asks', 'bids']) {
      children(side).forEach((el, i) => {
        const { price, size, total } = m[side][side === 'asks' ? 11 - i : i];
        el.style.setProperty('--depth', Math.min(100, 100 * total / max) + '%');
        el.setAttribute('aria-label', 'Fijar límite en ' + num(price) + ' USD, tamaño ' + sizeText(s, size));
        [num(price), sizeText(s, size), sizeText(s, total)].forEach((v, j) => setText(el.children[j], v));
      });
    }
    put('pair', s);
    put('sizeHeading', 'Tamaño (' + assets[s].unit + ')');
    $('midpoint').className = tone(m.move);
    $('midpoint').innerHTML = arrow(m.move >= 0) + num((m.asks[0].price + m.bids[0].price) / 2);
    put('spread', num(m.asks[0].price - m.bids[0].price));
  }

  // Cartera. NAV = efectivo + valor neto. El NAV de apertura ancla el P&L diario,
  // incluidas las ganancias realizadas, el deslizamiento y las comisiones.
  const values = () => symbols.map(s => state.positions[s].qty * state.markets[s].price);
  const initialGross = sum(values().map(Math.abs));
  const initialNav = state.cash + sum(values());
  const openingNav = state.cash + sum(symbols.map(s => state.positions[s].qty * state.markets[s].open));
  const capacity = 2 * state.cash;
  function updatePortfolio() {
    const exposure = values(), net = sum(exposure), gross = sum(exposure.map(Math.abs));
    const nav = state.cash + net;
    const reserved = sum(state.orders.map(o => o.qty * o.price));
    // El saldo inicial ya es libre de la cartera heredada. Cada dólar adicional de
    // exposición consume un dólar de capacidad. Cerrar libera margen, incluso en cortos.
    const buyingPower = Math.max(0, capacity + 2 * (nav - initialNav) - (gross - initialGross) - reserved);
    const base = riskModel(exposure);
    state.portfolio = { nav, net, gross, reserved, buyingPower, exposure, pnl: nav - openingNav,
      margin: (gross + reserved) / (2 * nav), var95: base.var95 };
    state.risk.base = base;
  }
  function renderKpis() {
    const p = state.portfolio;
    put('nav', money(p.nav));
    paint($('pnl'), money(p.pnl, true), p.pnl);
    put('gross', money(p.gross));
    put('net', money(p.net));
    put('var', money(p.var95));
    put('margin', pct(p.margin * 100));
    put('cash', money(state.cash, false, 2));
    paint($('realized'), money(state.realized, true, 2), state.realized);
  }
  const marks = {
    'BTC-USD': '<circle cx="10" cy="10" r="10" fill="#F7931A"/><path transform="rotate(13 10 10)" fill="none" stroke="white" stroke-width="1.5" d="M6 5.8h5.5c3.4 0 3.4 4.1 0 4.1H8h3.8c3.8 0 3.8 4.3 0 4.3H6M8 6v8m1-10V6m3-2V6M9 14v2m3-2v2"/>',
    NVDA: '<path fill="#76B900" d="M8 3h12v14H8v-2c-3.7-.6-6.5-3.3-8-6 2.4-2.4 5-3.7 8-4zm0 4C6 7.2 4 8 2.5 9.5 4 11.6 6 13 8 13.4V12c-1.1-.4-2-1.3-2.7-2.4A5 5 0 0 1 8 8.4zm0-2v2q5-1 8 2.6l-1.5 1.5Q11 8 8 8.4V12l2 1.1 1.8-1.7 1.4 1.2q-2 1.8-5.2.8V15c4 1 7.4-.8 10-3.4l-1.3-1.1 1.7-1.6Q14 4.2 8 5" fill-rule="evenodd"/>',
    'ETH-USD': '<path fill="#A6B3FA" d="M10 0 3.5 10.2 10 14zM3.5 11.6 10 20v-4.6z"/><path fill="#687CE7" d="m10 0 6.5 10.2L10 14zm6.5 11.6L10 20v-4.6z"/>',
    'XAU-USD': '<path fill="#E9AA34" d="M7 3h6l1.7 6H5.3zM2 10h6l1.5 6h-9zm10 0h6l1.5 6h-9z"/><path fill="#FFD77D" d="M7 3h6l.5 2h-7zM2 10h6l.5 2h-7zm10 0h6l.5 2h-7z"/>'
  };
  const assetLabel = s => '<svg viewBox="0 0 20 20" aria-hidden="true">' + marks[s] + '</svg>' + s;
  const columns = [
    ['symbol', 'Instrumento'], ['side', 'Lado'], ['qty', 'Cantidad'], ['avg', 'Precio medio'],
    ['price', 'Último'], ['value', 'Valor de mercado'], ['pnl', 'P&L no real. $'], ['ret', 'P&L %'], ['weight', 'Peso %']
  ];
  function initPositions() {
    $('headers').innerHTML = columns.map(([,label]) => '<th aria-sort="none"><button>' + label +
      '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m4 10 4-4 4 4"/></svg></button></th>').join('') + '<th>Acción</th>';
    columns.forEach(([key], i) => {
      const th = $('headers').children[i];
      th.firstChild.onclick = () => {
        const sort = state.sort;
        sort.direction = sort.key === key ? -sort.direction : 1;
        sort.key = key;
        columns.forEach((_, j) => $('headers').children[j].setAttribute('aria-sort',
          i === j ? (sort.direction === 1 ? 'ascending' : 'descending') : 'none'));
        renderPositions();
      };
    });
  }
  function renderPositions() {
    const p = state.portfolio;
    const rows = symbols.filter(s => state.positions[s].qty).map(symbol => {
      const { qty, avg } = state.positions[symbol], price = state.markets[symbol].price;
      const value = qty * price, pnl = qty * (price - avg), cost = Math.abs(qty) * avg;
      return { symbol, side: qty > 0 ? 'Largo' : 'Corto', qty: Math.abs(qty), avg, price, value,
        pnl, cost, ret: 100 * pnl / cost, weight: 100 * value / p.nav };
    });
    const { key, direction } = state.sort;
    if (key) rows.sort((a,b) => direction * (typeof a[key] === 'string' ? a[key].localeCompare(b[key]) : a[key] - b[key]));
    const body = $('holdings');
    const order = rows.map(r => r.symbol).join();
    if (body.dataset.order !== order) {
      body.dataset.order = order;
      body.innerHTML = rows.map(r => '<tr><td><span class="asset">' + assetLabel(r.symbol) + '</span></td>' +
        '<td></td>'.repeat(8) + '<td><button aria-label="Cerrar ' + r.symbol + '">Cerrar</button></td></tr>').join('') ||
        '<tr><td class="empty" colspan="10">Sin posiciones abiertas. Opera desde el ticket.</td></tr>';
      rows.forEach(({ symbol }, i) => {
        body.children[i].lastChild.firstChild.onclick = () => {
          const q = state.positions[symbol].qty;
          placeOrder({ symbol, qty: Math.abs(q), side: q > 0 ? 'sell' : 'buy', type: 'market' });
        };
      });
    }
    rows.forEach((r,i) => {
      const cells = body.children[i].children;
      paint(cells[1], r.side, r.value);
      cells[1].classList.add('word');
      setText(cells[2], sizeText(r.symbol, r.qty));
      setText(cells[3], num(r.avg));
      setText(cells[4], num(r.price));
      setText(cells[5], money(r.value));
      paint(cells[6], money(r.pnl,true), r.pnl);
      paint(cells[7], pct(r.ret,true), r.pnl);
      setText(cells[8], pct(r.weight));
    });
    const total = sum(rows.map(r => r.pnl)), cost = sum(rows.map(r => r.cost));
    put('count', rows.length);
    put('totalValue', money(p.net));
    paint($('totalPnl'), money(total,true), total);
    paint($('totalReturn'), pct(cost ? 100 * total / cost : 0,true),total);
    put('totalWeight', pct(100 * p.net / p.nav));
  }

  // Ticket. Las operaciones a mercado consultan los mismos niveles visibles del libro.
  function executionPrice(s, side, qty) {
    const levels = state.markets[s][side === 'buy' ? 'asks' : 'bids'];
    return levels[qty > levels[0].size ? 1 : 0].price;
  }
  function maxSize(s, side, type, price, power) {
    const floor = x => round(Math.floor((x + 1e-10) / step(s)) * step(s), assets[s].decimals);
    if (type === 'limit') return price > 0 ? floor(power / price) : 0;
    const levels = state.markets[s][side === 'buy' ? 'asks' : 'bids'];
    const first = floor(power / levels[0].price);
    return first <= levels[0].size ? first : Math.max(levels[0].size, floor(power / levels[1].price));
  }
  function validate(o) {
    const { symbol: s, qty, side, price, type } = o;
    if (!symbols.includes(s) || !['buy','sell'].includes(side) || !['market','limit'].includes(type))
      return 'Orden desconocida. Revisa el instrumento, el lado y el tipo.';
    if (!(qty > 0) || !Number.isFinite(qty) || qty !== round(qty, assets[s].decimals))
      return 'Cantidad inválida. Usa un múltiplo positivo de ' + step(s) + ' ' + assets[s].unit + '.';
    if (!(price > 0) || !Number.isFinite(price) || round(price) !== price)
      return 'Precio límite inválido. Ingresa un precio positivo con hasta dos decimales.';
    const power = state.portfolio.buyingPower;
    const position = state.positions[s].qty;
    const reducing = position * direction(side) < 0 && qty <= Math.abs(position);
    if (qty * price > power + 1e-7 && !(reducing && type === 'market')) {
      const max = maxSize(s,side,type,price,power);
      return 'Supera el poder de compra en ' + money(qty * price - power,false,2) +
        (max ? '. Reduce la cantidad a ≤ ' + sizeText(s,max) + '.' : '. Libera margen o cancela órdenes vivas.');
    }
    return '';
  }
  let toastTimer;
  function positionToast() {
    const toast = $('toast');
    if (!toast.textContent) return;
    const button = $('submit').getBoundingClientRect();
    const inset = parseFloat(getComputedStyle(toast).right);
    const overlaps = button.top < innerHeight - inset &&
      button.bottom > innerHeight - inset - toast.offsetHeight;
    toast.style.bottom = overlaps ? (innerHeight - button.top + 12) + 'px' : '';
  }
  function notify(message) {
    clearTimeout(toastTimer);
    put('toast', message);
    positionToast();
    toastTimer = setTimeout(() => put('toast',''), 3200);
  }
  function execute(o, price) {
    const { symbol: s, qty, side } = o, pos = state.positions[s];
    const signed = direction(side) * qty, old = pos.qty;
    const next = round(old + signed, assets[s].decimals);
    const fee = qty * price * feeRate;
    if (old * signed >= 0) {
      pos.avg = (old * pos.avg + signed * price) / next;
    } else {
      state.realized += Math.sign(old) * Math.min(Math.abs(old), qty) * (price - pos.avg);
      if (next === 0) pos.avg = 0;
      else if (next * old < 0) pos.avg = price;
    }
    pos.qty = next;
    state.realized -= fee;
    state.cash -= signed * price + fee;
    state.blotter.unshift({ ...o, time: utc(), price, fee, status: 'Ejecutada' });
    notify('Ejecutado · ' + action(side) + ' ' + sizeText(s,qty) + ' ' + s + ' @ ' + num(price));
  }
  // API de QA: placeOrder({ symbol, side: 'buy'|'sell', type: 'market'|'limit', qty, price }).
  function placeOrder(input = {}) {
    const symbol = input.symbol ?? input.instrument ?? state.instrument;
    const side = input.side ?? state.side, type = input.type ?? state.type;
    const qty = Number(input.qty ?? input.quantity ?? $('qty').value);
    const price = type === 'market' && symbols.includes(symbol) ? executionPrice(symbol,side,qty)
      : Number(input.price ?? input.limitPrice ?? $('limit').value);
    const order = { symbol, side, type, qty, price };
    const error = validate(order);
    if (error) {
      showError(error);
      return { ok: false, error };
    }
    state.fraction = 0;
    order.id = state.nextId++;
    order.time = utc();
    if (type === 'market') execute(order,price);
    else {
      state.orders.unshift(order);
      notify('Límite pendiente · ' + action(side) + ' ' + sizeText(symbol,qty) + ' ' + symbol);
    }
    renderLedger();
    renderAccount();
    return { ok: true, id: order.id };
  }
  function matchLimits() {
    let changed = false;
    for (let i = state.orders.length - 1; i >= 0; i--) {
      const o = state.orders[i], m = state.markets[o.symbol];
      const buy = o.side === 'buy';
      if (buy ? m.asks[0].price <= o.price : m.bids[0].price >= o.price) {
        const fill = executionPrice(o.symbol, o.side, o.qty);
        execute(o, buy ? Math.min(fill, o.price) : Math.max(fill, o.price));
        state.orders.splice(i,1);
        changed = true;
      }
    }
    if (changed) renderLedger();
  }
  function renderLedger() {
    put('openCount', state.orders.length);
    const sideCell = o => '<td class="word ' + tone(direction(o.side)) + '">' + action(o.side) + '</td>';
    $('orders').innerHTML = state.orders.map(o => '<tr><td>' + o.symbol + '</td><td>' + o.time + '</td>' +
      sideCell(o) + '<td>' + sizeText(o.symbol,o.qty) + '</td><td>' + num(o.price) + '</td><td>' +
      money(o.price * o.qty,false,2) + '</td><td><button>Cancelar</button></td></tr>').join('') ||
      '<tr><td colspan="7" class="empty">Sin órdenes vivas. Envía una orden límite desde el ticket.</td></tr>';
    state.orders.forEach((o, i) => {
      $('orders').children[i].lastChild.firstChild.onclick = () => {
        state.orders = state.orders.filter(order => order.id !== o.id);
        renderLedger();
        renderAccount();
        notify('Orden cancelada · ' + o.symbol);
      };
    });
    $('fills').innerHTML = state.blotter.map(o => '<tr><td>' + o.time + '</td><td>' + o.symbol + '</td>' +
      sideCell(o) + '<td>' + sizeText(o.symbol,o.qty) + '</td><td>' + num(o.price) +
      '</td><td class="word up">Ejecutada</td></tr>').join('') ||
      '<tr><td class="empty" colspan="6">Las ejecuciones de esta sesión aparecerán aquí.</td></tr>';
  }
  function showError(error) {
    put('error',error);
    $('qty').setAttribute('aria-invalid', String(!!error && !error.startsWith('Precio')));
    $('limit').setAttribute('aria-invalid', String(error.startsWith('Precio')));
  }
  function setType(type, price) {
    state.type = type;
    state.fraction = 0;
    $('limit').disabled = type === 'market';
    $('limit').value = type === 'market' ? '' : (price ?? market().price).toFixed(2);
    renderTicket();
  }
  function renderTicket() {
    const { instrument: s, side, type, portfolio: p } = state;
    // Mantener el porcentaje elegido aunque cambie el mejor precio entre clics.
    if (state.fraction) {
      $('qty').value = maxSize(s,side,type,Number($('limit').value),p.buyingPower * state.fraction);
    }
    for (const btn of children('quick')) {
      btn.setAttribute('aria-pressed',String(parseInt(btn.textContent,10)/100 === state.fraction));
    }
    const qty = Number($('qty').value);
    const price = type === 'market' ? executionPrice(s,side,qty) : Number($('limit').value);
    const error = validate({ symbol: s, side, type, qty, price });
    showError(error);
    const notional = Math.max(0,qty) * Math.max(0,price);
    const exposure = p.exposure.slice();
    exposure[symbols.indexOf(s)] += direction(side) * qty * market().price;
    const impact = riskModel(exposure).var95 - p.var95;
    put('notional', money(notional,false,2));
    put('fee', money(notional * feeRate,false,2));
    paint($('impact'), error ? '—' : money(impact,true,2), error ? 0 : -impact);
    paint($('power'),money(p.buyingPower - notional,false,2), Math.min(0,p.buyingPower - notional));
    for (const btn of children('sides')) btn.setAttribute('aria-pressed', String(btn.dataset.side === side));
    for (const btn of children('types')) btn.setAttribute('aria-pressed', String(btn.dataset.type === type));
    $('limit').placeholder = type === 'limit' ? '0.00' : side === 'buy' ? 'Mejor ask' : 'Mejor bid';
    $('submit').dataset.side = side;
    put('submit',(side === 'buy' ? 'Comprar ' : 'Vender ') + s);
  }
  function initTicket() {
    for (const btn of children('sides')) btn.onclick = () => { state.side = btn.dataset.side; renderTicket(); };
    for (const btn of children('types')) btn.onclick = () => setType(btn.dataset.type);
    for (const btn of children('quick')) btn.onclick = () => {
      state.fraction = parseInt(btn.textContent,10) / 100;
      renderTicket();
    };
    $('ticket').oninput = () => { state.fraction = 0; renderTicket(); };
    $('ticket').onsubmit = e => { e.preventDefault(); placeOrder(); };
    window.addEventListener('scroll', positionToast, { passive: true });
    window.addEventListener('resize', positionToast);
    const observer = new ResizeObserver(positionToast);
    observer.observe($('ticket'));
    observer.observe($('toast'));
  }

  // Riesgo. El orden de la matriz coincide con symbols (BTC, NVDA, ETH, XAU).
  const correlation = [
    [1,.35,.85,.05], [.35,1,.32,.05], [.85,.32,1,.05], [.05,.05,.05,1]
  ];
  const scenarios = [[180,-100],[140,-150],[45,275]];
  const zScores = [-1.645,-.674,0,.674,1.645];
  // Cuantil log-normal a t años con deriva anual 6% y volatilidad relativa sigma.
  const quantile = (nav,sigma,t,z) => nav * Math.exp((.06 - .5 * sigma ** 2) * t + z * sigma * Math.sqrt(t));
  function riskModel(w, vol = 0, rates = 0) {
    const shock = vol / 100;
    const scaled = symbols.map((s,i) => w[i] * assets[s].vol * (1 + shock));
    // Σij = σi σj ρij. Se interpola hasta 0.90 al agotar el rango de shock.
    // Cada término de Euler w_i (Σw)_i conserva el signo de las coberturas.
    const parts = scaled.map((v,i) => v * sum(scaled.map((u,j) => {
      const rho = correlation[i][j];
      return u * (i === j || i === 3 || j === 3 ? rho : rho + (.9 - rho) * shock / 2);
    })));
    const variance = Math.max(0,sum(parts)); // wᵀΣw en USD² anuales
    const sigma = Math.sqrt(variance), daily = sigma / Math.sqrt(252);
    const pnl = sum(symbols.map((s,i) => w[i] * (assets[s].rate * rates / 100 + assets[s].shock * shock)));
    const nav = state.cash + sum(w);
    const start = Math.max(1,nav + pnl);
    const relative = sigma / start;
    const drawdown = Math.min(0, 100 * (quantile(start,relative,60/252,-1.645) / nav - 1));
    return { var95: 1.645 * daily, es: 2.338 * daily, pnl, drawdown, sigma, relative, start,
      contributions: parts.map(x => variance ? 100 * x / variance : 0) };
  }
  const history = (() => {
    const rng = mulberry32(318);
    const path = [initialNav];
    for (let i = 1; i < 40; i++) path.unshift(path[0] * Math.exp(.0038 * normal(rng) - .00048));
    return path;
  })();
  let fanTarget, fanFrom, fanShown, transitionStart, axisFrom, axisShown;
  function renderRisk(animate = false) {
    const { vol,rates } = state.stress;
    const base = state.risk.base, r = riskModel(state.portfolio.exposure,vol,rates);
    state.risk.stressed = r;
    const metrics = [['VaR 95% 1D','var95'],['Expected Shortfall 97.5%','es'],['P&L estresado','pnl'],['Drawdown P5 a 60 días','drawdown']];
    $('metrics').innerHTML = metrics.map(([label,k]) => {
      const diff = r[k] - base[k], isLoss = k === 'var95' || k === 'es';
      const value = k === 'drawdown' ? pct(r[k]) : money(r[k],k === 'pnl');
      const delta = k === 'drawdown' ? sign(round(diff)) + num(diff) + ' pp' : money(diff,true);
      return '<tr><th>' + label + '</th><td>' + value + '</td><td class="' +
        tone(isLoss ? -diff : diff) + '">' + delta + '</td></tr>';
    }).join('');
    const max = Math.max(1,...r.contributions.map(Math.abs));
    $('contributions').innerHTML = symbols.map((s,i) => {
      const part = r.contributions[i];
      return '<tr><td>' + s + '</td><td><i class="' + tone(part) + '" style="width:' +
        Math.abs(part) * 100 / max + '%"></i></td><td>' + pct(part) + '</td></tr>';
    }).join('');
    if (animate && fanShown && !reduced.matches) {
      fanFrom = fanShown;
      axisFrom = axisShown;
      transitionStart = performance.now();
    }
    fanTarget = zScores.map(z => Array.from({ length: 61 }, (_,d) =>
      d ? quantile(r.start,r.relative,d/252,z) : state.portfolio.nav));
    const end = fanTarget.map(line => line[60]);
    put('p5',money(end[0]));
    put('p50',money(end[2]));
    put('p95',money(end[4]));
    $('fan').setAttribute('aria-label','NAV histórico y proyección a 60 días. Mediana ' +
      money(end[2]) + ', percentil 5 ' + money(end[0]) + ', percentil 95 ' + money(end[4]) + '.');
    schedule('fan');
  }
  function setStress(vol,rates) {
    if (vol && typeof vol === 'object') ({ vol, rates } = vol);
    const adjust = (x,prev,lo,hi) => Number.isFinite(Number(x)) ? clamp(5 * Math.round(x / 5),lo,hi) : prev;
    vol = adjust(vol,state.stress.vol,0,200);
    rates = adjust(rates,state.stress.rates,-150,300);
    state.stress = { vol,rates };
    for (const [id,n,unit] of [['vol',vol,'%'],['rates',rates,' pb']]) {
      const el = $(id);
      el.value = n;
      el.style.setProperty('--fill',100 * (n - el.min) / (el.max - el.min) + '%');
      const value = sign(n) + Math.abs(n) + unit;
      put(id + 'Out',value);
      el.setAttribute('aria-valuetext',value);
    }
    children('presets').forEach((el,i) => el.setAttribute('aria-pressed',String(
      scenarios[i][0] === vol && scenarios[i][1] === rates)));
    renderRisk(true);
  }

  // Tema y lienzos. Un solo ciclo de dibujo bajo demanda para ambas vistas.
  const dirty = new Set();
  let pending = false, colors = {};
  function schedule(id) {
    dirty.add(id);
    if (!pending) {
      pending = true;
      requestAnimationFrame(renderFrame);
    }
  }
  function renderFrame(now) {
    pending = false;
    if (dirty.delete('candles')) renderChart();
    if (dirty.delete('fan')) renderFan(now);
  }
  function setTheme(theme) {
    state.theme = theme;
    document.documentElement.dataset.theme = theme;
    $('theme').setAttribute('aria-pressed',String(theme === 'light'));
    $('theme').title = theme === 'dark' ? 'Usar tema claro' : 'Usar tema oscuro';
    const style = getComputedStyle(document.documentElement);
    for (const k of ['panel','panel-2','line','line-strong','text','text-2','text-3','up','down','accent','on-up','on-down','warn','ma']) {
      colors[k] = style.getPropertyValue('--' + k).trim();
    }
    schedule('candles');
    schedule('fan');
  }
  function initTheme() {
    let saved;
    try { saved = localStorage.getItem('vektor-theme'); } catch { /* almacenamiento desactivado */ }
    setTheme(saved === 'light' ? 'light' : 'dark');
    $('theme').onclick = () => {
      setTheme(state.theme === 'light' ? 'dark' : 'light');
      try { localStorage.setItem('vektor-theme',state.theme); } catch { /* solo en esta sesión */ }
    };
  }
  function surface(id) {
    const el = $(id), dpr = window.devicePixelRatio || 1;
    const { width:w, height:h } = el.getBoundingClientRect();
    const width = Math.round(w * dpr), height = Math.round(h * dpr);
    if (el.width !== width || el.height !== height) {
      el.width = width;
      el.height = height;
    }
    const ctx = el.getContext('2d');
    ctx.setTransform(dpr,0,0,dpr,0,0);
    ctx.clearRect(0,0,w,h);
    ctx.font = '400 11px "JetBrains Mono", monospace';
    ctx.textBaseline = 'middle';
    return { ctx,w,h };
  }
  function line(ctx,x1,y1,x2,y2,color,dash = []) {
    ctx.strokeStyle = color;
    ctx.lineWidth = 1;
    ctx.setLineDash(dash);
    ctx.beginPath();
    ctx.moveTo(x1,y1);
    ctx.lineTo(x2,y2);
    ctx.stroke();
    ctx.setLineDash([]);
  }
  function label(ctx,text,x,y,color = colors['text-2'],align = 'left') {
    ctx.textAlign = align;
    ctx.fillStyle = color;
    ctx.fillText(text,x,y);
  }
  function path(ctx,data,x,y) {
    data.forEach((v,i) => { if (v !== null) ctx.lineTo(x(i),y(v)); });
  }
  function curve(ctx,data,x,y,color,dash = []) {
    ctx.beginPath();
    path(ctx,data,x,y);
    ctx.lineWidth = 1.6;
    ctx.strokeStyle = color;
    ctx.setLineDash(dash);
    ctx.stroke();
    ctx.setLineDash([]);
  }
  // Selecciona seis marcas redondas que encierran todos los datos.
  function scale(lo,hi,top,bottom) {
    const span = Math.max(.01, hi - lo);
    const magnitude = 10 ** Math.floor(Math.log10(span / 5));
    const step = [1,1.2,1.5,2,2.5,3,4,5,6,7.5,8,10,12,15].map(x => x * magnitude)
      .find(x => (Math.floor(lo / x) + 5) * x >= hi);
    const min = Math.floor(lo / step) * step;
    const marks = Array.from({length:6},(_,i) => min + i * step);
    return { marks, y: v => bottom - (v - min) * (bottom - top) / (5 * step) };
  }
  function renderFan(now) {
    if (!fanTarget) return;
    const t = fanFrom && !reduced.matches ? clamp((now - transitionStart) / 180,0,1) : 1;
    const progress = t >= 1 ? 1 : 1 - 2 ** (-10 * t);
    fanShown = t === 1 ? fanTarget : fanTarget.map((arr,i) =>
      arr.map((v,j) => fanFrom[i][j] + (v - fanFrom[i][j]) * progress));
    if (t < 1) schedule('fan');
    else fanFrom = null;
    const { ctx,w,h } = surface('fan');
    const right = w - 68, bottom = h - 32;
    const x = day => 16 + (day + 39) / 99 * (right - 16);
    const hist = history.slice();
    hist[39] = state.portfolio.nav;
    const all = hist.concat(fanTarget[0],fanTarget[4]);
    const target = scale(Math.min(...all),Math.max(...all),32,bottom).marks;
    // Interpolar también el dominio evita saltos al cambiar el intervalo del eje.
    axisShown = t === 1 ? target : target.map((v,i) => axisFrom[i] + progress * (v-axisFrom[i]));
    const y = v => bottom - (v-axisShown[0]) * (bottom-32) / (axisShown[5]-axisShown[0]);
    for (const m of axisShown) {
      const py = Math.round(y(m)) + .5;
      line(ctx,16,py,right,py,colors.line);
      label(ctx,'$' + (m / 1e6).toFixed(2) + 'M',w-12,py,colors['text-2'],'right');
    }
    for (const day of [-30,-15,15,30,45,60]) {
      if (w < 540 && day % 30) continue;
      label(ctx,sign(day) + Math.abs(day) + ' d',x(day),h-14,colors['text-2'],'center');
    }
    for (const [i,alpha] of [[0,.1],[1,.22]]) {
      ctx.beginPath();
      path(ctx,fanShown[i],x,y);
      path(ctx,fanShown[4-i].slice().reverse(),j => x(60-j),y);
      ctx.closePath();
      ctx.fillStyle = colors.accent;
      ctx.globalAlpha = alpha;
      ctx.fill();
      ctx.globalAlpha = 1;
    }
    line(ctx,x(0),24,x(0),bottom,colors['text-3'],[3,4]);
    label(ctx,'Hoy',x(0),14,colors.text,'center');
    curve(ctx,hist,i => x(i-39),y,colors.accent);
    curve(ctx,fanShown[2],x,y,colors.accent,[4,4]);
  }

  // Gráfico de velas. El cursor apunta al índice real dentro de la ventana visible.
  const months = ['ene','feb','mar','abr','may','jun','jul','ago','sep','oct','nov','dic'];
  function dateLabel(time,full = false) {
    const d = new Date(time), date = d.getUTCDate() + ' ' + months[d.getUTCMonth()];
    const hm = d.toISOString().slice(11,16);
    if (full) return date + ' ' + d.getUTCFullYear() + ' ' + hm;
    if (state.timeframe === '1D' || state.timeframe === '4H') return date;
    return hm === '00:00' ? date : hm;
  }
  function average(data,i,period) {
    if (i + 1 < period) return null;
    let total = 0;
    for (let j = i - period + 1; j <= i; j++) total += data[j].close;
    return total / period;
  }
  const geometry = width => ({ left: 12, right: width - 80, pitch: (width - 104) / state.view.count });
  function tag(ctx,text,x,y,w,bg,fg) {
    ctx.fillStyle = bg;
    ctx.fillRect(x,y-10,w,20);
    label(ctx,text,x+w/2,y,fg,'center');
  }
  function renderChart() {
    const { ctx,w,h } = surface('candles');
    if (w < 120) return;
    const { start,count,cursor } = state.view;
    const data = candles(), slice = data.slice(start,start+count);
    const { left,right,pitch } = geometry(w);
    const x = i => left + pitch * (i + .5);
    const ma20 = slice.map((_,i) => average(data,start+i,20));
    const ma50 = slice.map((_,i) => average(data,start+i,50));
    const avgs = ma20.concat(ma50).filter(v => v !== null);
    const low = Math.min(...slice.map(c => c.low),...avgs);
    const high = Math.max(...slice.map(c => c.high),...avgs);
    const bottom = h - 28, volumeHeight = h * .2;
    const { marks,y } = scale(low,high,20,bottom-volumeHeight-8);
    const maxVolume = Math.max(...slice.map(c => c.volume));
    const last = data[179], lastY = y(last.close);
    const inRange = lastY >= 10 && lastY <= bottom - volumeHeight;
    const endColor = last.close >= last.open ? 'up' : 'down';
    for (const m of marks) {
      const py = Math.round(y(m)) + .5;
      line(ctx,left,py,right,py,colors.line);
      if (!inRange || Math.abs(lastY-py) > 17) label(ctx,num(m),w-8,py,colors['text-2'],'right');
    }
    line(ctx,right+.5,8,right+.5,bottom,colors.line);
    line(ctx,left,bottom+.5,right,bottom+.5,colors.line);
    const maxLabels = Math.max(2,Math.floor((right-left)/84));
    const stride = [1,2,3,4,6,8,12,16,24,32,48,60,90].find(n => n >= count/maxLabels);
    const body = Math.max(1,Math.floor(.72 * pitch));
    slice.forEach((c,i) => {
      const px = Math.round(x(i)) + (body % 2 ? .5 : 0);
      const color = c.close >= c.open ? colors.up : colors.down;
      line(ctx,Math.floor(px)+.5,y(c.high),Math.floor(px)+.5,y(c.low),color);
      ctx.fillStyle = color;
      ctx.fillRect(px-body/2,Math.min(y(c.open),y(c.close)),body,Math.max(1,Math.abs(y(c.open)-y(c.close))));
      const vh = c.volume / maxVolume * volumeHeight;
      ctx.globalAlpha = .35;
      ctx.fillRect(px-body/2,bottom-vh,body,vh);
      ctx.globalAlpha = 1;
      if (Math.floor(c.time / (frames[state.timeframe] * 60000)) % stride === 0 && px > 24 && px < right-12) {
        label(ctx,dateLabel(c.time),px,h-13,colors['text-2'],'center');
      }
    });
    curve(ctx,ma20,x,y,colors.warn);
    curve(ctx,ma50,x,y,colors.ma);
    if (inRange) {
      line(ctx,left,lastY,right,lastY,colors[endColor],[4,4]);
      tag(ctx,num(last.close),right,lastY,w-right,colors[endColor],colors['on-' + endColor]);
    }
    const i = cursor ? clamp(cursor.index-start,0,count-1) : count-1;
    const c = slice[i];
    put('ma20',ma20[i] === null ? '—' : num(ma20[i]));
    put('ma50',ma50[i] === null ? '—' : num(ma50[i]));
    const change = 100 * (c.close/c.open-1);
    const fields = [['O',num(c.open)],['H',num(c.high)],['L',num(c.low)],['C',num(c.close)],
      ['Vol',num(c.volume,0)],['Cambio',pct(change,true)]];
    $('candles').setAttribute('aria-label',state.instrument + ', velas de ' + state.timeframe + ', ' +
      dateLabel(c.time,true) + ' UTC, ' + fields.map(pair => pair.join(' ')).join(', '));
    if (!cursor) return;
    const px = x(i), py = clamp(cursor.y ?? y(c.close),10,bottom-10);
    const crossPrice = marks[0] + (py - y(marks[0])) * (marks[5]-marks[0]) / (y(marks[5])-y(marks[0]));
    line(ctx,px,4,px,bottom,colors['text-2'],[3,3]);
    line(ctx,left,py,right,py,colors['text-2'],[3,3]);
    tag(ctx,num(crossPrice),right,py,w-right,colors.text,colors.panel);
    tag(ctx,dateLabel(c.time,true),clamp(px-68,0,w-136),h-13,136,colors.text,colors.panel);
    const tw = 148, tx = clamp(px+tw+12 < right ? px+12 : px-tw-12,4,w-tw-4);
    const ty = clamp(py-56,4,bottom-120);
    ctx.fillStyle = colors['panel-2'];
    ctx.fillRect(tx,ty,tw,116);
    ctx.strokeStyle = colors['line-strong'];
    ctx.lineWidth = 1;
    ctx.strokeRect(tx+.5,ty+.5,tw-1,115);
    fields.forEach(([key,val],j) => {
      label(ctx,key,tx+8,ty+13+j*18);
      label(ctx,val,tx+tw-8,ty+13+j*18,j === 5 ? colors[change >= 0 ? 'up' : 'down'] : colors.text,'right');
    });
  }
  function resetView() {
    const count = small.matches ? 48 : 100;
    state.view = { count,start: 180-count,cursor:null };
    schedule('candles');
  }
  function initChart() {
    const canvas = $('candles'), pointers = new Map();
    let drag;
    function point(e) {
      const box = canvas.getBoundingClientRect();
      return { x:e.clientX-box.left,y:e.clientY-box.top };
    }
    function hover(p) {
      const view = state.view, { left,pitch } = geometry(canvas.clientWidth);
      view.cursor = { index:view.start + clamp(Math.floor((p.x-left)/pitch),0,view.count-1),y:p.y };
      schedule('candles');
    }
    function zoom(count,x,origin) {
      const view = state.view;
      const fraction = clamp((x-12) / (canvas.clientWidth-104),0,1);
      view.count = clamp(Math.round(count),40,180);
      view.start = clamp(Math.round(origin.start + fraction * (origin.count-view.count)),0,180-view.count);
      view.cursor = null;
      schedule('candles');
    }
    function gesture() {
      const [a,b] = pointers.values();
      if (!a) return null;
      return { ...state.view,x:b ? (a.x+b.x)/2 : a.x,distance:b ? Math.max(1,Math.hypot(a.x-b.x,a.y-b.y)) : 0 };
    }
    canvas.onpointerdown = e => {
      if (e.button !== 0) return;
      canvas.setPointerCapture(e.pointerId);
      pointers.set(e.pointerId,point(e));
      drag = gesture();
      hover(point(e));
    };
    canvas.onpointermove = e => {
      const p = point(e);
      if (!pointers.has(e.pointerId)) return hover(p);
      pointers.set(e.pointerId,p);
      if (pointers.size >= 2) {
        zoom(drag.count * drag.distance / gesture().distance,drag.x,drag);
      } else {
        const delta = Math.round((drag.x-p.x) / geometry(canvas.clientWidth).pitch);
        state.view.start = clamp(drag.start + delta,0,180-state.view.count);
        hover(p);
      }
    };
    canvas.onpointerup = canvas.onpointercancel = e => {
      pointers.delete(e.pointerId);
      drag = gesture();
    };
    canvas.onpointerleave = () => {
      if (!pointers.size) { state.view.cursor = null; schedule('candles'); }
    };
    canvas.addEventListener('wheel', e => {
      e.preventDefault();
      zoom(state.view.count * Math.exp(clamp(e.deltaY * .002,-.4,.4)),point(e).x,{ ...state.view });
      hover(point(e));
    },{ passive:false });
    canvas.ondblclick = $('resetChart').onclick = resetView;
    canvas.onkeydown = e => {
      const v = state.view;
      if (e.key === 'Escape') { v.cursor = null; schedule('candles'); return; }
      if (!['ArrowLeft','ArrowRight','ArrowDown','ArrowUp'].includes(e.key)) return;
      e.preventDefault();
      const delta = ['ArrowLeft','ArrowDown'].includes(e.key) ? -1 : 1;
      const index = clamp((v.cursor?.index ?? v.start + v.count-1) + delta,0,179);
      v.start = clamp(v.start,index-v.count+1,index);
      v.cursor = { index };
      schedule('candles');
    };
    canvas.onblur = () => { state.view.cursor = null; schedule('candles'); };
    const resize = new ResizeObserver(entries => entries.forEach(e => schedule(e.target.id)));
    resize.observe(canvas);
    resize.observe($('fan'));
    small.addEventListener('change',resetView);
    compact.addEventListener('change',renderBook);
    const redraw = () => { schedule('candles'); schedule('fan'); };
    window.addEventListener('resize',redraw);
    document.fonts.ready.then(redraw);
  }

  // Cotizaciones y navegación.
  function renderQuote(flash = false) {
    const m = market(), change = m.price - m.open;
    put('last',num(m.price));
    $('change').className = tone(change);
    $('change').innerHTML = arrow(change >= 0) + sign(change) + num(change) + ' (' + pct(100*change/m.open,true) + ')';
    for (const k of ['open','high','low']) put(k,num(m[k]));
    if (flash && !reduced.matches && m.move && $('last').animate) {
      $('last').animate([{ backgroundColor: colors[tone(m.move)] + '1f' },{ backgroundColor:'transparent' }],400);
    }
    symbols.forEach((s,i) => {
      const el = $('tape').children[i], quote = state.markets[s];
      const delta = (quote.price/quote.open-1)*100;
      setText(el.children[1],num(quote.price));
      el.children[2].className = tone(delta);
      el.children[2].innerHTML = arrow(delta >= 0) + pct(delta,true);
    });
    renderBook();
    schedule('candles');
  }
  function renderAccount() {
    updatePortfolio();
    renderKpis();
    renderPositions();
    renderTicket();
    renderRisk();
  }
  function setInstrument(s) {
    if (!symbols.includes(s)) return false;
    state.instrument = s;
    children('tabs').forEach((el,i) => {
      const active = symbols[i] === s;
      el.setAttribute('aria-selected',String(active));
      el.tabIndex = active ? 0 : -1;
      if (active) $('market').setAttribute('aria-labelledby',el.id);
      $('tape').children[i].setAttribute('aria-pressed',String(active));
    });
    $('qty').step = $('qty').min = step(s);
    $('qty').value = ({'BTC-USD':'0.50',NVDA:'100','ETH-USD':'5.0','XAU-USD':'10'})[s];
    put('unit','(' + assets[s].unit + ')');
    setType(state.type);
    resetView();
    renderQuote();
    return true;
  }
  function setTimeframe(tf) {
    if (!Object.hasOwnProperty.call(frames,tf)) return false;
    state.timeframe = tf;
    children('frames').forEach(el => el.setAttribute('aria-pressed',String(el.textContent === tf)));
    resetView();
    return true;
  }
  function initNavigation() {
    $('tabs').innerHTML = symbols.map((s,i) => '<button class="asset" id="tab' + i +
      '" role="tab" aria-controls="market">' + assetLabel(s) + '</button>').join('');
    $('tape').innerHTML = symbols.map(s => '<button><b>' + s + '</b><b></b><span></span></button>').join('');
    symbols.forEach((s,i) => {
      const tab = $('tabs').children[i];
      tab.onclick = $('tape').children[i].onclick = () => setInstrument(s);
      tab.onkeydown = e => {
        const index = { ArrowLeft:(i+3)%4,ArrowRight:(i+1)%4,Home:0,End:3 }[e.key];
        if (index === undefined) return;
        e.preventDefault();
        setInstrument(symbols[index]);
        $('tabs').children[index].focus();
      };
    });
    children('frames').forEach(el => { el.onclick = () => setTimeframe(el.textContent); });
    const links = Array.from(document.querySelectorAll('nav a'));
    const areas = ['mercados','cartera','blotter','riesgo'].map($);
    // En pantallas altas, Blotter y Riesgo pueden compartir el final de scroll.
    let selected = location.hash;
    function active() {
      const nearBottom = window.scrollY + innerHeight >= document.documentElement.scrollHeight - 2;
      const target = areas.find(el => '#' + el.id === selected);
      let area = areas.filter(el => el.getBoundingClientRect().top <= 72).pop() || areas[0];
      if (nearBottom) area = target && target.getBoundingClientRect().top >= 48 ? target : $('riesgo');
      else if (target && target.getBoundingClientRect().top < 48) selected = '';
      links.forEach(a => {
        if (a.hash === '#' + area.id) a.setAttribute('aria-current','location');
        else a.removeAttribute('aria-current');
      });
    }
    links.forEach(a => { a.onclick = () => { selected = a.hash; active(); }; });
    window.addEventListener('hashchange',() => { selected = location.hash; active(); });
    const observer = new IntersectionObserver(active,{ rootMargin:'-60px 0px -50% 0px' });
    areas.forEach(el => observer.observe(el));
    window.addEventListener('scroll',active,{ passive:true });
  }
  function tick() {
    if (document.hidden) return;
    const roll = ++state.ticks % 24 === 0;
    for (const s of symbols) {
      const m = state.markets[s], a = assets[s], previous = m.price;
      m.price = round(previous * Math.exp(normal(m.rng) * a.vol * .00028));
      m.move = m.price - previous;
      m.high = Math.max(m.high,m.price);
      m.low = Math.min(m.low,m.price);
      for (const [tf,min] of Object.entries(frames)) {
        const series = m.series[tf];
        if (roll) {
          const time = series[179].time + min * 60000;
          series.shift();
          series.push({ time,open:previous,high:previous,low:previous,close:previous,volume:0 });
        }
        const c = series[179];
        c.high = Math.max(c.high,m.price);
        c.low = Math.min(c.low,m.price);
        c.close = m.price;
        c.volume += m.rng() * a.volume * (min/60) / 16;
      }
      updateBook(s);
    }
    if (roll) {
      const v = state.view;
      if (v.start + v.count < 180) v.start = Math.max(0,v.start-1);
      if (v.cursor && v.cursor.y === undefined) v.cursor.index = Math.max(v.start,v.cursor.index-1);
    }
    matchLimits();
    renderQuote(true);
    renderAccount();
  }
  function init() {
    initTheme();
    initNavigation();
    initChart();
    initBook();
    initTicket();
    initPositions();
    symbols.forEach(updateBook);
    updatePortfolio();
    setInstrument(state.instrument);
    setTimeframe(state.timeframe);
    renderLedger();
    renderAccount();
    $('vol').oninput = $('rates').oninput = () => setStress(+$('vol').value,+$('rates').value);
    children('presets').forEach((btn,i) => { btn.onclick = () => setStress(...scenarios[i]); });
    $('resetStress').onclick = () => setStress(0,0);
    setStress(0,0);
    put('clock',utc());
    setInterval(() => { if (!document.hidden) put('clock',utc()); },1000);
    setInterval(tick,450);
    window.VEKTOR = { state,placeOrder,setInstrument,setTimeframe,setStress };
  }
  init();
})();
