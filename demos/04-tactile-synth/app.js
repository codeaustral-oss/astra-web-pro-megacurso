'use strict';

(() => {
  const $ = selector => document.querySelector(selector);
  const all = selector => [...document.querySelectorAll(selector)];
  const clamp = (x, min = 0, max = 1) => Math.min(max, Math.max(min, x));
  const lerp = (a, b, p) => a + (b - a) * p;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const waves = ['Sierra', 'Cuadrada', 'Triángulo', 'Seno'];
  const notes = ['Do', 'Do#', 'Re', 'Re#', 'Mi', 'Fa', 'Fa#', 'Sol', 'Sol#', 'La', 'La#', 'Si'];
  const nameOf = midi => notes[midi % 12] + (Math.floor(midi / 12) - 1);
  const frequency = midi => 440 * 2 ** ((midi - 69) / 12);
  const header = $('#header');
  const menu = $('#menu-toggle');

  function setMenu(open) {
    header.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', open);
  }
  menu.onclick = e => {
    const opening = !header.classList.contains('open');
    setMenu(opening);
    if (opening && !e.detail) $('#menu a').focus();
  };
  document.addEventListener('click', e => {
    if (!menu.contains(e.target)) setMenu(false);
  });
  header.addEventListener('focusout', e => {
    if (!header.contains(e.relatedTarget)) setMenu(false);
  });

  // Guías. Los puntos están en el espacio de la foto original, sin recortar.
  function createCallouts() {
    const layer = $('.callouts');
    const svg = $('.callouts svg');
    const photoWidth = 1344, photoHeight = 756;
    const points = [[395, 330], [825, 165], [735, 395], [400, 595]];
    const labels = all('.callouts span').map((label, i) => {
      const path = document.createElementNS(svg.namespaceURI, 'path');
      const ring = document.createElementNS(svg.namespaceURI, 'circle');
      path.setAttribute('pathLength', 1);
      ring.setAttribute('r', 5);
      svg.append(path, ring);
      return {label, path, ring, x:points[i][0], y:points[i][1]};
    });

    return (p, stage, photo, compact) => {
      const still = reduced.matches;
      layer.style.visibility = p < .3 && !still ? 'hidden' : 'visible';
      if (p < .3 && !still) return;
      const {width:w, height:h} = stage;
      // El rectángulo ya incluye la transformación. El recorte de cover se reparte según object-position.
      const rect = photo.getBoundingClientRect();
      const [px, py] = getComputedStyle(photo).objectPosition.split(' ').map(parseFloat);
      const ratio = Math.max(rect.width / photoWidth, rect.height / photoHeight);
      const originX = rect.left - stage.left + (rect.width - photoWidth * ratio) * px / 100;
      const originY = rect.top - stage.top + (rect.height - photoHeight * ratio) * py / 100;
      const cy = originY + photoHeight * ratio / 2;
      const short = still && (h < 700 || (compact && h < 780));
      labels.forEach(({label, path, ring, x, y}, i) => {
        const top = i < 2;
        const left = i === 0 || i === 3;
        const visible = still ? 1 : clamp((p - .3 - i * .12) / .108);
        const hide = short && (compact ? !top : left);
        label.hidden = hide;
        path.style.display = ring.style.display = hide ? 'none' : '';
        if (hide) return;
        const tx = originX + x * ratio;
        const ty = originY + y * ratio;
        const lw = label.offsetWidth, lh = label.offsetHeight;
        const inset = w * (compact ? .045 : .068);
        const lx = left ? inset : w - inset - lw;
        let ly = top ? Math.max(80, h * (left ? .22 : .135)) : h * (left ? .92 : .82) - lh;
        if (compact) {
          ly = top ? cy - ratio * 310 - lh - 18 : cy + ratio * 310 + 18;
          if (short) ly = cy + ratio * 245;
        } else if (still) {
          if (i === 0) ly = h * .63;
          if (i === 1) ly = h * .12;
          if (i === 2) ly = h * .91 - lh;
        }
        const drift = still ? 0 : (.83 - p) * [34, -22, 28, -32][i];
        ly = clamp(ly + drift, 70, h - lh - (still ? 60 : 14));
        const sx = clamp(tx, lx + 16, lx + lw - 16);
        const sy = ly + lh / 2;
        label.style.transform = 'translate(' + lx + 'px,' + ly + 'px)';
        label.style.opacity = clamp(visible * 3);
        path.setAttribute('d', 'M' + sx + ' ' + sy + ' V' + lerp(sy, ty, .47) + ' L' + tx + ' ' + ty);
        path.style.strokeDashoffset = 1 - visible;
        ring.setAttribute('cx', tx);
        ring.setAttribute('cy', ty);
        ring.style.opacity = clamp(visible * 5 - 4);
      });
    };
  }

  function scrollScene() {
    const hero = $('#inicio'), stage = $('.stage'), photo = $('.photo');
    const guides = createCallouts();
    const intro = $('.intro'), foot = $('.stage-foot');
    let frame, progress = 0, lastY = 0;
    function update() {
      frame = 0;
      const rect = stage.getBoundingClientRect();
      const {width:w, height:h} = rect;
      const distance = hero.offsetHeight - h;
      const still = reduced.matches;
      const y = scrollY;
      const target = still ? 0 : clamp(y / distance);
      header.classList.toggle('solid', y >= hero.offsetHeight - 64);
      progress = still ? 0 : lerp(progress, target, .12);
      if (Math.abs(target - progress) < .0004) progress = target;
      else request();
      lastY = y;
      const p = progress, t = clamp(p / .35);
      const compact = (w <= 760 && h >= w / 1.1) || h > w * 1.1;
      const scale = 1.18 - .18 * t;
      const introWidth = compact ? Math.min(w * 1.21, h * .81) : Math.min(w * .84, h * 1.52);
      // En vertical se conserva todo el chasis y se prolonga la pizarra hasta los bordes.
      const endWidth = Math.min(w, h * 2.02);
      const width = lerp(introWidth / 1.18, endWidth, t);
      const height = lerp(introWidth / 1.18 * 9 / 16, Math.min(h, w * .675), t);
      const center = compact ? .5 : .656;
      const initialY = compact ? (still ? .637 : .625) : (still ? .51 : .55);
      const x = w * lerp(center, .5, t);
      const dy = (1 - t) * .1 * h;
      const cy = h * lerp(initialY, .5, t) + dy * .4;
      photo.style.width = width + 'px';
      photo.style.height = height + 'px';
      photo.style.transform = 'translate3d(' + (x - width / 2) + 'px,' + (cy - height / 2) + 'px,0) scale(' + scale + ')';
      stage.style.setProperty('--p', p);
      stage.style.setProperty('--edge', 1 - t);
      stage.style.setProperty('--rise', (-.1 * h + dy) * 1.6 + 'px');
      stage.style.setProperty('--fade', clamp((p - .12) / .195));
      stage.style.setProperty('--shade', .3 * clamp((p - .85) / .15));
      for (const part of [intro, foot]) {
        part.style.visibility = p >= .315 ? 'hidden' : 'visible';
      }
      guides(p, rect, photo, compact);
    }
    function request() {
      if (!frame) frame = requestAnimationFrame(update);
    }
    $('#explore').onclick = () => scrollTo({top:(hero.offsetHeight - stage.offsetHeight) * .84});
    addEventListener('scroll', () => { if (scrollY !== lastY) request(); }, {passive:true});
    addEventListener('resize', request);
    reduced.addEventListener('change', request);
    document.fonts.ready.then(request);
    update();
  }

  // Web Audio. El reloj y todas las envolventes usan segundos del contexto.
  function audioEngine() {
    const params = {wave:0, cutoff:3200, q:1.5, delay:21, reverb:16, bpm:118};
    const types = ['sawtooth', 'square', 'triangle', 'sine'];
    const voices = new Set(), drums = new Set();
    let ctx, filter, echo, room, delayMix, reverbMix, dry, bus, analyser, noise;
    const gain = value => {
      const node = ctx.createGain();
      node.gain.value = value;
      return node;
    };
    function noiseBuffer(seconds, channels, decay) {
      const buffer = ctx.createBuffer(channels, Math.ceil(ctx.sampleRate * seconds), ctx.sampleRate);
      for (let c = 0; c < channels; c++) {
        const data = buffer.getChannelData(c);
        for (let i = 0; i < data.length; i++) {
          data[i] = (Math.random() * 2 - 1) * Math.exp(-decay * i / data.length);
        }
      }
      return buffer;
    }
    function set(key, value) {
      params[key] = value;
      if (key === 'wave') {
        $('#wave').textContent = waves[value];
        for (const voice of voices) voice.oscs.forEach(o => { o.type = types[value]; });
      }
      if (!ctx) return;
      const smooth = (param, n) => param.setTargetAtTime(n, ctx.currentTime, .02);
      if (key === 'cutoff') smooth(filter.frequency, value);
      if (key === 'q') smooth(filter.Q, value);
      if (key === 'bpm') smooth(echo.delayTime, 60 / value * 3 / 16);
      if (key === 'delay' || key === 'reverb') {
        smooth(delayMix.gain, params.delay / 100);
        smooth(reverbMix.gain, params.reverb / 100);
        smooth(dry.gain, 1 - Math.max(params.delay, params.reverb) / 100);
      }
    }
    function connect() {
      filter = ctx.createBiquadFilter();
      filter.type = 'lowpass';
      filter.frequency.value = params.cutoff;
      filter.Q.value = params.q;
      dry = gain(1 - Math.max(params.delay, params.reverb) / 100);
      delayMix = gain(params.delay / 100);
      reverbMix = gain(params.reverb / 100);
      echo = ctx.createDelay(1);
      echo.delayTime.value = 60 / params.bpm * 3 / 16;
      const damping = ctx.createBiquadFilter();
      damping.frequency.value = 3600;
      echo.connect(damping).connect(gain(.38)).connect(echo);
      room = ctx.createConvolver();
      room.buffer = noiseBuffer(2.4, 2, 7.5);
      noise = noiseBuffer(.15, 1, 0);
      bus = ctx.createDynamicsCompressor();
      bus.threshold.value = -15;
      bus.knee.value = 15;
      bus.ratio.value = 4;
      bus.attack.value = .004;
      bus.release.value = .19;
      filter.connect(dry).connect(bus);
      filter.connect(echo).connect(delayMix).connect(bus);
      filter.connect(room).connect(reverbMix).connect(bus);
      analyser = ctx.createAnalyser();
      analyser.fftSize = 2048;
      bus.connect(gain(.8)).connect(analyser).connect(ctx.destination);
    }
    function start() {
      const status = $('#power');
      const unavailable = () => {
        status.hidden = false;
        status.textContent = 'Activa el audio del navegador y vuelve a tocar.';
      };
      try {
        if (!ctx) {
          ctx = new (window.AudioContext || window.webkitAudioContext)({latencyHint:'interactive'});
          connect();
        }
        if (ctx.state !== 'running') ctx.resume().catch(unavailable);
        status.hidden = true;
        return true;
      } catch {
        unavailable();
        return false;
      }
    }
    // Al robar una voz, una rampa de 10 ms evita un corte brusco.
    function hold(param, time) {
      if (param.cancelAndHoldAtTime) param.cancelAndHoldAtTime(time);
      else {
        const level = param.value;
        param.cancelScheduledValues(time);
        param.setValueAtTime(level, time);
      }
    }
    function release(voice, t = ctx.currentTime, fast = false) {
      if (!voice || voice.end <= t) return;
      const duration = fast ? .01 : .28;
      const env = voice.amp.gain;
      if (fast || !voice.auto) hold(env, t);
      env.setTargetAtTime(0, t, duration / 5);
      voice.end = t + duration;
      voice.oscs.forEach(o => o.stop(voice.end));
      if (fast) voices.delete(voice);
    }
    function noteOn(midi, t = ctx.currentTime, velocity = 1, length = 0, from = null) {
      for (const old of voices) if (old.end <= t) voices.delete(old);
      if (voices.size >= 8) release(voices.values().next().value, t, true);
      const amp = gain(0);
      const peak = .097 * velocity;
      amp.gain.setValueAtTime(0, t);
      amp.gain.linearRampToValueAtTime(peak, t + .005);
      amp.gain.setTargetAtTime(peak * .6, t + .005, .18 / 5);
      amp.connect(filter);
      const oscs = [0, 7].map(cents => {
        const osc = ctx.createOscillator();
        osc.type = types[params.wave];
        osc.detune.value = cents;
        osc.frequency.setValueAtTime(frequency(from ?? midi), t);
        if (from !== null) osc.frequency.exponentialRampToValueAtTime(frequency(midi), t + .075);
        osc.connect(amp);
        osc.start(t);
        return osc;
      });
      const voice = {amp, oscs, midi, auto:length > 0, end:Infinity};
      voices.add(voice);
      oscs[0].onended = () => {
        voices.delete(voice);
        oscs.forEach(o => o.disconnect());
        amp.disconnect();
      };
      if (length) release(voice, t + length);
      return voice;
    }
    function drum(kick, time, level) {
      const source = kick ? ctx.createOscillator() : ctx.createBufferSource();
      const amp = gain(0);
      const hp = kick ? null : ctx.createBiquadFilter();
      if (kick) {
        source.frequency.setValueAtTime(150, time);
        source.frequency.exponentialRampToValueAtTime(45, time + .085);
        source.connect(amp);
      } else {
        source.buffer = noise;
        hp.type = 'highpass';
        hp.frequency.value = 7000;
        source.connect(hp).connect(amp);
      }
      const end = time + (kick ? .38 : .09);
      amp.gain.setValueAtTime(0, time);
      amp.gain.linearRampToValueAtTime((kick ? .56 : .14) * level, time + .002);
      amp.gain.exponentialRampToValueAtTime(.0001, end);
      amp.connect(bus);
      const hit = {source, amp};
      drums.add(hit);
      source.onended = () => {
        drums.delete(hit);
        source.disconnect();
        hp?.disconnect();
        amp.disconnect();
      };
      source.start(time);
      source.stop(end);
    }
    function cancelPattern() {
      if (!ctx) return;
      const time = ctx.currentTime;
      for (const voice of voices) if (voice.auto) release(voice, time, true);
      for (const {amp, source} of drums) {
        hold(amp.gain, time);
        amp.gain.setTargetAtTime(0, time, .002);
        source.stop(time + .012);
      }
    }
    return {params, start, set, noteOn, release, drum, cancelPattern, voices,
      get context() { return ctx; }, get analyser() { return analyser; }};
  }

  function knobs(engine) {
    const definitions = [
      ['wave', 'Forma', 'Forma de onda', 0, 3, n => waves[n]],
      ['cutoff', 'Corte', 'Corte de filtro', 40, 12000, n => n >= 1000 ? +(n / 1000).toFixed(2) + ' kHz' : n + ' Hz'],
      ['q', 'Resonancia', 'Resonancia', .1, 18, n => 'Q ' + n.toFixed(1)],
      ['delay', 'Delay', 'Delay', 0, 80, n => n + '%'],
      ['reverb', 'Reverb', 'Reverb', 0, 80, n => n + '%']
    ];
    for (const [key, short, name, min, max, format] of definitions) {
      const control = document.createElement('div');
      control.className = 'knob';
      control.tabIndex = 0;
      control.setAttribute('role', 'slider');
      control.setAttribute('aria-label', name);
      control.setAttribute('aria-valuemin', min);
      control.setAttribute('aria-valuemax', max);
      control.title = name + ' · Arrastra para ajustar. Mayús para precisión. Doble clic para restablecer.';
      control.innerHTML = '<div class="dial"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M18.18 81.82A45 45 0 1 1 81.82 81.82"/><path class="arc" pathLength="1" d="M18.18 81.82A45 45 0 1 1 81.82 81.82"/></svg><div class="cap"><i></i></div></div><b></b><output></output>';
      control.querySelector('b').textContent = short;
      $('#knobs').append(control);
      const home = engine.params[key];
      const stepped = key === 'wave';
      const log = key === 'cutoff';
      const normalize = n => log ? Math.log(n / min) / Math.log(max / min) : (n - min) / (max - min);
      let position, drag;
      function move(amount) {
        position = clamp(amount);
        let n = log ? min * (max / min) ** position : lerp(min, max, position);
        n = key === 'q' ? +n.toFixed(1) : Math.round(n);
        engine.set(key, n);
        const value = format(n);
        const fraction = normalize(n);
        control.setAttribute('aria-valuenow', n);
        control.setAttribute('aria-valuetext', value);
        control.style.setProperty('--angle', (-135 + 270 * fraction) + 'deg');
        control.querySelector('.arc').style.strokeDashoffset = 1 - fraction;
        control.querySelector('output').textContent = value;
      }
      function adjust(sign, fine, big = false) {
        const step = stepped ? 1 / 3 : big ? .1 : fine ? (log ? .002 : (key === 'q' ? .1 : 1) / (max - min)) : .025;
        move(normalize(engine.params[key]) + sign * step);
      }
      control.onpointerdown = e => {
        if (drag || e.button !== 0) return;
        control.setPointerCapture(e.pointerId);
        control.focus({preventScroll:true});
        drag = {id:e.pointerId, x:e.clientX, y:e.clientY, moved:false};
      };
      control.onpointermove = e => {
        if (drag?.id !== e.pointerId) return;
        const dx = e.clientX - drag.x, dy = drag.y - e.clientY;
        if (!drag.moved && Math.hypot(dx, dy) < 3) return;
        drag.moved = true;
        move(position + (Math.abs(dx) > Math.abs(dy) ? dx : dy) / (e.shiftKey ? 900 : 160));
        drag.x = e.clientX;
        drag.y = e.clientY;
      };
      control.onpointerup = e => {
        if (drag?.id !== e.pointerId) return;
        if (!drag.moved && stepped) move((engine.params.wave + 1) % 4 / 3);
        drag = null;
      };
      control.onpointercancel = control.onlostpointercapture = e => {
        if (drag?.id === e.pointerId) drag = null;
      };
      control.ondblclick = () => move(normalize(home));
      control.addEventListener('wheel', e => {
        e.preventDefault();
        adjust(-Math.sign(e.deltaY || e.deltaX), e.shiftKey);
      }, {passive:false});
      control.onkeydown = e => {
        const sign = {ArrowUp:1, ArrowRight:1, ArrowDown:-1, ArrowLeft:-1, PageUp:1, PageDown:-1}[e.key];
        if (e.key === 'Home') move(0);
        else if (e.key === 'End') move(1);
        else if (sign) adjust(sign, e.shiftKey, e.key.startsWith('Page'));
        else return;
        e.preventDefault();
      };
      move(normalize(home));
    }
  }

  function keyboard(engine) {
    const board = $('.keyboard');
    const map = 'awsedftgyhujkolp';
    const held = new Map();
    let octave = 4, lastNote = 60;
    const keys = Array.from(map, (letter, i) => {
      const key = document.createElement('button');
      key.className = 'key' + (notes[i % 12].includes('#') ? ' sharp' : '');
      key.dataset.key = letter;
      key.dataset.index = i;
      key.innerHTML = '<b></b><span>' + letter.toUpperCase() + '</span>';
      key.setAttribute('aria-keyshortcuts', letter);
      key.onclick = e => {
        if (e.detail || !engine.start()) return;
        press('virtual', key);
        setTimeout(() => { if (held.get('virtual')?.key === key) lift('virtual'); }, 260);
      };
      board.append(key);
      return key;
    });
    function changeOctave(delta) {
      octave = clamp(octave + delta, 1, 7);
      $('#octave').value = 'Octava ' + octave;
      $('#lower').disabled = octave === 1;
      $('#higher').disabled = octave === 7;
      keys.forEach((key, i) => {
        const name = nameOf((octave + 1) * 12 + i);
        key.dataset.note = name;
        key.querySelector('b').textContent = name;
        key.setAttribute('aria-label', name.replace('#', ' sostenido ') + ', ' + map[i].toUpperCase());
      });
    }
    function lift(id) {
      const item = held.get(id);
      if (!item) return;
      held.delete(id);
      engine.release(item.voice);
      if (![...held.values()].some(v => v.key === item.key)) item.key.classList.remove('down');
    }
    function press(id, key) {
      if (held.get(id)?.key === key) return;
      lift(id);
      if (!key) return;
      lastNote = (octave + 1) * 12 + Number(key.dataset.index);
      held.set(id, {key, voice:engine.noteOn(lastNote)});
      key.classList.add('down');
    }
    board.onpointerdown = e => {
      const key = e.target.closest('.key');
      if (!key || e.button !== 0 || !engine.start()) return;
      board.setPointerCapture(e.pointerId);
      press(e.pointerId, key);
    };
    board.onpointermove = e => {
      if (!board.hasPointerCapture(e.pointerId)) return;
      const key = document.elementFromPoint(e.clientX, e.clientY)?.closest('.key');
      press(e.pointerId, key);
    };
    board.onpointerup = board.onpointercancel = board.onlostpointercapture = board.onpointerleave = e => lift(e.pointerId);
    board.oncontextmenu = e => e.preventDefault();
    $('#lower').onclick = () => changeOctave(-1);
    $('#higher').onclick = () => changeOctave(1);
    changeOctave(0);
    addEventListener('keydown', e => {
      if (e.key === 'Escape') {
        if (header.classList.contains('open')) menu.focus();
        setMenu(false);
      }
      if (e.altKey || e.metaKey || e.ctrlKey || e.target.closest('input,textarea,select,[contenteditable]')) return;
      const letter = e.key.toLowerCase();
      if (e.code === 'Space') {
        if (e.target.closest('button') && e.target.matches(':focus-visible')) return;
        e.preventDefault();
        if (!e.repeat) sequencer.toggle();
      } else if (!e.repeat && (letter === 'z' || letter === 'x')) {
        changeOctave(letter === 'z' ? -1 : 1);
      } else if (!e.repeat && map.includes(letter) && letter.length === 1 && engine.start()) {
        press(e.code || letter, keys[map.indexOf(letter)]);
      }
    });
    addEventListener('keyup', e => lift(e.code || e.key.toLowerCase()));
    addEventListener('blur', () => { for (const id of held.keys()) lift(id); });
    return {
      get lastNote() { return lastNote; },
      get active() { return [...held.values()].pop()?.voice.midi; }
    };
  }

  function createSequencer(engine, keys) {
    // Los índices de los golpes empiezan en cero. La tercera pista usa notas MIDI.
    const grooves = [
      {bpm:118, kick:[0,4,8,12], hat:[0,2,4,6,8,10,12,14],
        line:[45,0,57,45,0,52,0,55,45,0,60,0,52,0,55,52]},
      {bpm:126, kick:[0,4,8,12], hat:[2,3,6,9,10,14,15], accents:[0,3,6,10,13], slides:[3,7,10,14],
        line:[45,45,48,57,45,52,43,55,45,48,60,52,45,43,52,48]},
      {bpm:84, kick:[0,3,7,10,14], hat:[0,2,5,6,8,11,13,14],
        line:[[48,52,55,59],0,0,0,0,0,0,0,[45,48,52,55],0,0,0,0,0,0,0]}
    ];
    const labels = ['Bombo','Hi-hat','Synth'];
    const presets = all('[data-preset]');
    const play = $('#play'), listen = $('#listen'), bpm = $('#bpm');
    const queue = [];
    const columns = Array.from({length:16}, () => []);
    let tracks, groove, timer, nextNoteTime, step, current = -1, displayedNote = '';
    let playing = false;
    for (let lane = -1; lane < 3; lane++) {
      const label = document.createElement('span');
      label.className = 'track-label';
      label.textContent = labels[lane] || '';
      $('#steps').append(label);
      for (let group = 0; group < 4; group++) {
        const block = document.createElement('div');
        block.className = 'step-group';
        for (let j = 0; j < 4; j++) {
          const i = group * 4 + j;
          const el = document.createElement(lane === -1 ? 'span' : 'button');
          if (lane === -1) {
            el.className = 'step-num';
            el.textContent = i + 1;
          } else {
            el.className = 'step';
            el.onclick = () => {
              tracks[lane][i] = tracks[lane][i] ? 0 : lane === 2 ? keys.lastNote : 1;
              render(-1);
            };
          }
          columns[i].push(el);
          block.append(el);
        }
        $('#steps').append(block);
      }
    }
    function render(index) {
      presets.forEach((btn, i) => btn.setAttribute('aria-pressed', index === i));
      tracks.forEach((track, lane) => track.forEach((value, i) => {
        const el = columns[i][lane+1];
        const chord = Array.isArray(value);
        const note = lane === 2 && value ? nameOf(chord ? value[0] : value) : '';
        el.textContent = note;
        el.setAttribute('aria-pressed', Boolean(value));
        el.setAttribute('aria-label', labels[lane] + ', paso ' + (i + 1) + (note ? ', ' + (chord ? value.map(nameOf).join(' ') : note) : ''));
      }));
    }
    function tempo(value) {
      engine.set('bpm', clamp(Math.round(value), 70, 160));
      bpm.value = engine.params.bpm;
      $('.speed output').value = $('#tempo').textContent = bpm.value + ' BPM';
    }
    function load(index) {
      groove = grooves[index];
      tracks = [groove.kick, groove.hat].map(hits => columns.map((_, i) => +hits.includes(i)));
      tracks.push([...groove.line]);
      tempo(groove.bpm);
      render(index);
    }
    function schedule() {
      const now = engine.context.currentTime;
      const duration = 60 / engine.params.bpm / 4;
      // Si el navegador congela temporizadores, saltar el tiempo perdido sin ráfagas.
      if (nextNoteTime < now) {
        const skipped = Math.ceil((now - nextNoteTime) / duration);
        nextNoteTime += skipped * duration;
        step = (step + skipped) % 16;
      }
      while (nextNoteTime < now + .12) {
        if (tracks[0][step]) engine.drum(true, nextNoteTime, 1);
        if (tracks[1][step]) engine.drum(false, nextNoteTime, step % 4 === 2 ? 1 : .61);
        const value = tracks[2][step];
        const chord = Array.isArray(value);
        const accent = groove.accents?.includes(step);
        const prev = tracks[2][(step + 15) % 16];
        const glide = groove.slides?.includes(step) && prev ? prev : null;
        const time = nextNoteTime;
        if (value) {
          for (const n of chord ? value : [value]) {
            engine.noteOn(n, time, chord ? .56 : accent ? 1.35 : .85, duration * (chord ? 5.6 : .69), glide);
          }
        }
        queue.push({time, step, note:value ? nameOf(chord ? value[0] : value) : ''});
        step = (step + 1) % 16;
        nextNoteTime += duration;
      }
    }
    function show(i, note) {
      if (current !== -1) columns[current].forEach(el => el.classList.remove('current'));
      if (i !== -1) columns[i].forEach(el => el.classList.add('current'));
      displayedNote = note;
      current = i;
    }
    function sync() {
      while (queue.length && queue[0].time <= engine.context.currentTime) {
        const {step, note} = queue.shift();
        show(step, note);
      }
      return displayedNote;
    }
    function playbackState() {
      for (const button of [play, listen]) {
        button.setAttribute('aria-pressed', playing);
        button.querySelector('use').setAttribute('href', playing ? '#stop-icon' : '#play-icon');
      }
      play.setAttribute('aria-label', playing ? 'Detener secuencia' : 'Reproducir secuencia');
      play.querySelector('span').textContent = playing ? 'Stop' : 'Play';
      listen.querySelector('span').textContent = playing ? 'Detener' : 'Escuchar demo';
    }
    function start() {
      if (playing || !engine.start()) return;
      playing = true;
      step = 0;
      nextNoteTime = engine.context.currentTime + .035;
      schedule();
      timer = setInterval(schedule, 25);
      playbackState();
    }
    function stop() {
      playing = false;
      clearInterval(timer);
      queue.length = 0;
      engine.cancelPattern();
      show(-1, '');
      playbackState();
    }
    function toggle() { if (playing) stop(); else start(); }
    play.onclick = toggle;
    listen.onclick = () => {
      if (playing) return stop();
      start();
      $('#synth').scrollIntoView({behavior:reduced.matches ? 'instant' : 'smooth', block:'start'});
    };
    bpm.oninput = () => tempo(+bpm.value);
    presets.forEach((btn, i) => { btn.onclick = () => load(i); });
    $('#clear').onclick = () => {
      tracks.forEach(track => track.fill(0));
      engine.cancelPattern();
      render(-1);
    };
    document.addEventListener('visibilitychange', () => {
      if (!document.hidden && engine.context) {
        if (playing) {
          engine.start();
          schedule();
        }
        sync();
      }
    });
    load(0);
    return {start, stop, toggle, sync, load, setBpm:tempo, get playing() { return playing; },
      get bpm() { return engine.params.bpm; }, get currentStep() { return current; },
      get tracks() { return tracks; }};
  }

  function scope(engine, keys, sequencer) {
    const canvas = $('canvas'), g = canvas.getContext('2d'), note = $('#note');
    const buffer = new Float32Array(2048);
    let width, height, visible = true, last = 0;
    new ResizeObserver(() => {
      const dpr = devicePixelRatio || 1;
      width = canvas.clientWidth;
      height = canvas.clientHeight;
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(height * dpr);
      g.setTransform(dpr, 0, 0, dpr, 0, 0);
    }).observe(canvas);
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; }).observe(canvas);
    function draw(ms) {
      requestAnimationFrame(draw);
      const stepNote = sequencer.sync();
      if (!visible || !width || ms - last < 15.5) return;
      last = ms;
      const label = keys.active ? nameOf(keys.active) : stepNote;
      if (label !== note.textContent) note.textContent = label;
      g.clearRect(0, 0, width, height);
      g.beginPath();
      for (let x = 1; x < 8; x++) {
        g.moveTo(x * width / 8, 0);
        g.lineTo(x * width / 8, height);
      }
      for (let y = 1; y < 4; y++) {
        g.moveTo(0, y * height / 4);
        g.lineTo(width, y * height / 4);
      }
      g.strokeStyle = '#eceae415';
      g.lineWidth = 1;
      g.stroke();
      engine.analyser?.getFloatTimeDomainData(buffer);
      let start = 0, peak = 0;
      for (let i = 1; i < 1024; i++) {
        peak = Math.max(peak, Math.abs(buffer[i]));
        if (!start && buffer[i-1] <= 0 && buffer[i] > 0) start = i;
      }
      g.beginPath();
      const mid = height / 2;
      if (peak < .0005) {
        const y = mid + (reduced.matches ? 0 : Math.sin(ms * .002) * .75);
        g.moveTo(0, y);
        g.lineTo(width, y);
      } else {
        const scale = height * Math.min(2.2, .34 / peak);
        for (let i = 0; i < 1024; i++) g.lineTo(i * width / 1023, mid - buffer[start + i] * scale);
      }
      g.strokeStyle = '#FF4D00';
      g.globalAlpha = .18;
      g.lineWidth = 6;
      g.stroke();
      g.globalAlpha = 1;
      g.lineWidth = 1.5;
      g.stroke();
    }
    requestAnimationFrame(draw);
  }

  function reserve() {
    const form = $('form'), email = $('#email'), confirmation = $('.success');
    const submit = $('button[type=submit]'), original = submit.textContent;
    let quantity = 1;
    function count(delta) {
      quantity = clamp(quantity + delta, 1, 3);
      $('#count').value = quantity;
      $('#total').textContent = quantity * 349 + ' USD';
      $('#less').disabled = quantity === 1;
      $('#more').disabled = quantity === 3;
    }
    $('#less').onclick = () => count(-1);
    $('#more').onclick = () => count(1);
    email.oninput = () => {
      email.removeAttribute('aria-invalid');
      $('#error').textContent = '';
    };
    form.onsubmit = event => {
      event.preventDefault();
      if (submit.disabled) return;
      email.value = email.value.trim();
      if (!email.validity.valid || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email.value)) {
        $('#error').textContent = email.value ? 'El formato del correo es incorrecto. Usa nombre@ejemplo.com.' : 'Falta tu correo. Escribe una dirección como nombre@ejemplo.com.';
        email.setAttribute('aria-invalid', 'true');
        email.focus();
        return;
      }
      const finish = form.elements.finish.value;
      submit.textContent = 'Reservando…';
      form.setAttribute('aria-busy', 'true');
      form.inert = true;
      submit.disabled = true;
      setTimeout(() => {
        $('#code').textContent = 'SY01-' + Math.floor(1000 + Math.random() * 9000);
        $('#summary').textContent = quantity + ' × SYNTH-01 · ' + finish;
        email.value = '';
        form.hidden = true;
        form.inert = false;
        form.removeAttribute('aria-busy');
        submit.disabled = false;
        submit.textContent = original;
        confirmation.hidden = false;
        confirmation.focus({preventScroll:true});
      }, 700);
    };
    $('#again').onclick = () => {
      confirmation.hidden = true;
      form.hidden = false;
      email.focus();
    };
  }

  scrollScene();
  const engine = audioEngine();
  // Desbloquear el contexto en el gesto original, también si se edita el patrón primero.
  for (const event of ['pointerdown', 'keydown']) {
    $('#synth').addEventListener(event, () => engine.start(), {once:true, capture:true});
  }
  knobs(engine);
  const keys = keyboard(engine);
  const sequencer = createSequencer(engine, keys);
  scope(engine, keys, sequencer);
  reserve();
  window.SYNTH = {engine, sequencer};
})();
