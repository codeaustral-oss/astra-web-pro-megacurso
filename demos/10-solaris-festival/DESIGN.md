# SOLARIS FESTIVAL — Design System (`DESIGN.md`)

## Visual World
**Monumental Twilight Architecture & Light Art.** Rooted directly in `./assets/hero-stage.jpg`: raw brutalist concrete shadow depths (`#070913` twilight indigo), blazing solar amber spotlights (`#FF9E1B`), electric ultramarine laser haze (`#2B59FF`), and crisp alabaster typography (`#F5F3EE`). Feels like a physical exhibition catalog fused with a precision festival command system—never a generic neon purple SaaS template.

## Color Tokens
- `--bg-void: #070913` (deep twilight indigo canvas)
- `--bg-stage: #0D1122` (elevated architectural panel surface)
- `--bg-stage-alt: #131830` (interactive rows, hovered timeline slots, drawer surface)
- `--ink-primary: #F5F3EE` (crisp alabaster ink, contrast > 16:1 on `--bg-void`)
- `--ink-secondary: #C4C7D4` (cool twilight silver-alabaster, contrast > 10:1)
- `--ink-muted: #8C92AC` (technical metadata, contrast > 5.4:1)
- `--solar-amber: #FF9E1B` (primary action, active day, Monolith Main beacon, solar beam)
- `--solar-amber-ink: #070913` (ink on solar amber, contrast > 9.5:1)
- `--ultramarine: #2B59FF` (secondary beacon, Aurora Dome, interactive map links, active filters)
- `--sub-cyan: #38D4C2` (Subterranean Lab stage identifier)
- `--conflict-red: #FF5A5F` (schedule overlap warning badge & border)
- `--border-line: rgba(245, 243, 238, 0.13)`
- `--border-strong: rgba(245, 243, 238, 0.24)`

## Typography
- **Monumental Display:** `Unbounded` (weights 500, 700, 800; tight geometric display tracking `-0.03em`; max `6rem` via `clamp(2.8rem, 7vw, 5.75rem)`)
- **Editorial & UI Body:** `Plus Jakarta Sans` (weights 400, 500, 600, 700; readable `65–75ch` measure)
- **Timetable, Telemetry & Countdowns:** `JetBrains Mono` (weights 400, 500, 600; strictly for set hours, walking minutes, crowd density percentages, countdown clocks, and pass prices with `font-variant-numeric: tabular-nums`)

## Spatial Rhythm & Sections
1. **Top Navigation Bar:** Sticky architectural hairline bar with `SOLARIS` wordmark, clean anchor links (`Cartel`, `Mapa`, `Pases`), and a live **"Mi Itinerario (N)"** drawer trigger button showing conflict dot if any overlap exists.
2. **Full-Bleed Parallax Hero (`100svh`):**
   - Layer 0: `./assets/hero-stage.jpg` (`object-fit: cover; object-position: center 35%`), scaled `1.08` and translated on scroll (`transform: translate3d(0, var(--parallax-bg), 0)`).
   - Layer 1: Subtle volumetric Canvas light beams angled from upper-left and center-stage matching the photo's amber & ultramarine rays, responsive to scroll & subtle oscillation.
   - Layer 2: Bottom-weighted atmospheric gradient veil (for >= 10:1 text legibility) + kinetic `Unbounded` display title `SOLARIS 26`, festival dates/location inline bar, and direct CTAs (`Armar Mi Itinerario` + `Ver Pases`). Zero eyebrows above the `h1`.
3. **3-Day Lineup & Schedule Builder (`#lineup`):**
   - Full-width horizontal schedule console: Day switcher (`Viernes 14` / `Sábado 15` / `Domingo 16`), Stage filter pills (`Todos`, `Monolith Main`, `Aurora Dome`, `Subterranean Lab`), and conflict status banner when overlapping sets are saved.
   - Structured timetable rows (NOT generic icon cards!) with time column (`JetBrains Mono`), artist name & audiovisual format, stage tag with distinct hue dot, duration, and `+ Mi Itinerario` / `En Itinerario` toggle button.
4. **Interactive Venue Stage Map (`#mapa`):**
   - Asymmetric 2-column architectural split (`1.25fr / 0.9fr` on desktop, stacked on mobile): left holds the custom clickable SVG grounds plan with glowing stage nodes, walkable connector paths with walking-time callouts, and pulsing active node; right holds the live Stage Telemetry Panel (crowd density bar, live ticking next-set countdown, walking distances to sibling stages, sound/visual rig specs).
5. **Pass Tier Selector (`#pases`):**
   - Editorial 3-tier asymmetric pricing comparison with tactile selector, interactive pass quantity + day picker, live total checkout bar, and validated instant reservation preview (zero external payment call).
6. **Slide-Over Drawer ("Mi Itinerario"):**
   - Accessible dialog/drawer showing all saved sets chronologically by day, highlighting conflicts clearly with 1-click removal, plus **Copiar Itinerario** and **Descargar .TXT** buttons.
7. **Footer:** Architectural festival colophon with schedule summary, location coordinates, and link back to Megacurso Hub (`../index.html`).

## Motion Discipline
- Scroll parallax driven cleanly via `requestAnimationFrame` + clamped scroll progress (disabled cleanly under `prefers-reduced-motion: reduce`).
- Exponential ease-out transitions (`cubic-bezier(0.16, 1, 0.3, 1)`).
- No repetitive card fade-in cascades; the parallax hero + volumetric beams + interactive map pulse carry the authored motion.
