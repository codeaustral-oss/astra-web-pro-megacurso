---
name: astra-web-craft
description: "Pro creative engineering and visual craft workflow for building interactive, zero-slop web products with GPT-6.3 Astra High + impeccable: multi-layer scroll parallax, 60fps DPR-aware Canvas/WebAudio, interactive state systems, and Playwright visual QA iteration."
version: 1.0.0
license: MIT
---

# Astra Web Craft (`astra-web-craft`)

This skill pairs **GPT-6.3 Astra High** with the **`impeccable`** design system craft floor to build extraordinary, interactive, zero-dependency web applications and landing pages—moving far beyond static templates into tactile, memorable digital products.

## 1. Visual World & Spec Before Code

Never prompt a model with vague adjectives like *"modern, sleek, futuristic dark SaaS"*. Before generating code, lock two short files in the project directory:

1. **`PRODUCT.md`** — Surface mode (`Persuade`, `Operate`, `Read`, or `Experience`), target user, real domain data, and the 2–3 signature interactive mechanics that make the page worth touching.
2. **`DESIGN.md`** — Physical reference world, exact hex palette tokens (with >= 4.5:1 body contrast and >= 3:1 display contrast), 2–3 named Google Fonts (`Display` + `Body` + optional `Mono` strictly for telemetry/code/time), spatial rhythm, and explicit anti-slop prohibitions.

### Non-Negotiable Anti-Slop Floor
- **Zero eyebrows/kickers** above headings (`h1`, `h2`, `h3`). Place metadata inline, below, or inside structural bars.
- **Zero generic icon+heading+text card grids** and zero nested cards.
- **Zero gradient text** (`background-clip: text`). Use weight, scale, contrast, or spacing instead.
- **Zero emojis or unicode symbols** standing in for UI icons. Author clean inline SVGs in one consistent stroke weight.
- **Zero one-sided accent bars** (`border-left: 3px solid ...`) on rounded boxes.
- **Always theme browser surfaces:** `::selection`, `caret-color`, scrollbars, `:focus-visible` rings, `text-underline-offset`, and `font-variant-numeric: tabular-nums` on numbers, prices, and clocks.

---

## 2. Multi-Layer Scroll Parallax & Scroll Choreography

Build parallax with GPU-composited transforms and clamped progress so scroll stays locked at 60fps with zero layout thrash:

```js
const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
let ticking = false;

function updateParallax() {
  ticking = false;
  if (prefersReduced) return;
  const hero = document.querySelector('.hero');
  if (!hero) return;
  const rect = hero.getBoundingClientRect();
  const progress = Math.min(Math.max(-rect.top / Math.max(rect.height, 1), 0), 1);

  hero.style.setProperty('--p-bg', `${(progress * 90).toFixed(2)}px`);
  hero.style.setProperty('--p-fg', `${(-progress * 36).toFixed(2)}px`);
  hero.style.setProperty('--p-scale', (1.06 + progress * 0.06).toFixed(4));
}

window.addEventListener('scroll', () => {
  if (!ticking) {
    ticking = true;
    requestAnimationFrame(updateParallax);
  }
}, { passive: true });
```

Rules for scroll choreography:
- Animate `transform` (`translate3d`, `scale`) and `opacity` only—never `top`, `margin`, or `height`.
- Over-scale background photography slightly (`scale(1.06)`) inside an `overflow: hidden` hero frame so edges never expose blank gaps during translation.
- Pair photography with a bottom- or side-weighted atmospheric scrim so foreground display type guarantees >= 10:1 readability without washing out the focal subject.
- Honor `prefers-reduced-motion: reduce` by freezing parallax offsets at `0`.

---

## 3. 60fps DPR-Aware Canvas & WebAudio Engineering

### Canvas Discipline
Every interactive Canvas (ambient meshes, volumetric light beams, kinetic typography grids, financial charts, arcade engines) MUST:
1. Scale the backing store by `Math.min(window.devicePixelRatio || 1, 2)` via `ResizeObserver`.
2. Pause its `requestAnimationFrame` loop automatically when offscreen (`IntersectionObserver`) or when `document.hidden` is `true`—zero wasted battery or CPU.
3. Track pointer coordinates smoothly with linear interpolation (`lerp`) rather than jerky raw mouse snaps.
4. Provide live user parameters (sliders, mode switches, editable text, or direct click interaction) so the Canvas is an instrument, not wallpaper.

### WebAudio Discipline
When adding tactile soundscapes, synth instruments, or game SFX:
- **Never autoplay audio on page load.** Create or resume `AudioContext` strictly inside a user gesture (`click` or `keydown`).
- Ramp gain cleanly with `linearRampToValueAtTime` / `exponentialRampToValueAtTime` (`>= 40ms`) to eliminate clicks and pops.
- Always expose a clear, accessible Mute/Audio toggle with `aria-pressed`.

---

## 4. Interactive State Architecture (Zero Dependencies)

For stateful widgets (draggable OS windows, `Cmd+K` command palettes, conflict-aware schedule builders, interactive SVG maps, live carts):
- Keep a single canonical `state` object in `app.js` and render/update DOM cleanly from state transitions.
- Use **Pointer Events** (`pointerdown`, `pointermove`, `pointerup`, `setPointerCapture`) for dragging and resizing so mouse, trackpad, and stylus behave identically, clamping positions inside the live viewport.
- Support full keyboard navigation on overlays and palettes (`ArrowUp`, `ArrowDown`, `Enter`, `Escape`) and restore focus when closing drawers or modals.
- For time-based schedules spanning midnight (`00:00`–`05:59`), normalize timestamps to continuous festival minutes (`hour < 6 ? (hour + 24) * 60 + min : hour * 60 + min`) before running interval overlap checks (`startA < endB && startB < endA`).

---

## 5. Design Iteration Loop with GPT-6.3 Astra High + Playwright QA

Run a strict 3-pass craft loop on every build:

### Pass 1 — Spec-Driven Build (`GPT-6.3 Astra High`)
Feed `PRODUCT.md`, `DESIGN.md`, and `impeccable/reference/craft-floor.md` into `GPT-6.3 Astra High` (`model_reasoning_effort="high"`) to generate the full HTML/CSS/JS architecture.

### Pass 2 — Automated Visual & Runtime Audit (Playwright + Sandboxed Chrome)
Serve the static directory over local HTTP (never `file://`), then inspect BOTH **Desktop (`1440×900`)** and **Mobile (`390×844`)** viewports:
- Capture full-page screenshots after fonts finish loading (`document.fonts.ready`).
- Assert `consoleErrors.length === 0` and `pageErrors.length === 0`.
- Assert every `<img>` has `complete && naturalWidth > 0`.
- Assert `document.documentElement.scrollWidth <= window.innerWidth + 1` on desktop and mobile.
- Exercise real user interactions (filters, drawers, drag/resize, `Cmd+K`, forms, SVG map nodes) and verify state updates cleanly.

### Pass 3 — Visual Critique & Pixel Polish
Open every desktop and mobile screenshot directly and critique with `impeccable` eyes:
- Is the focal visual unobstructed and high contrast above the fold?
- Does spacing group related elements tightly while separating sections generously?
- Are all mobile controls >= 44px touch targets with zero clipped text?
- Fix every flaw in one batched pass, re-capture, and re-verify before shipping.
