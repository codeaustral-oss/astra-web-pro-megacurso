# SOLARIS FESTIVAL — Product Brief

## Identity
- **Product:** SOLARIS 2026 — Monumental Electronic Music & Visual Arts Festival (14–16 Noviembre 2026 · Parque Industrial del Sur, Buenos Aires / Valparaíso architectural megastructure).
- **Surface Mode:** `Persuade + Experience` (high-impact monumental atmosphere that converts festivalgoers into pass holders while giving them an indispensable interactive schedule builder and live venue map).
- **Bespoke Photography:** `./assets/hero-stage.jpg` — brutalist concrete monolithic festival stage pierced by solar amber and electric ultramarine light beams over a dusk crowd.

## Core Capabilities
1. **Full-Bleed Multi-Layer Scroll Parallax Hero:**
   - Uses `./assets/hero-stage.jpg` at full viewport impact (`100svh`), layered with scroll-driven kinetic display typography (`SOLARIS`), subtle volumetric Canvas light beams matching the photograph's amber (`#FF9E1B`) and ultramarine (`#2B59FF`) rays, and an immediate conversion CTA plus quick jump to the lineup & schedule builder.
2. **Interactive 3-Day Lineup & Personal Schedule Builder:**
   - Day tabs: `Viernes 14`, `Sábado 15`, `Domingo 16` with rich, realistic curated electronic & audiovisual artists (24 sets across 3 days, 3 stages).
   - Stage filters: `Todos los Escenarios`, `Monolith Main`, `Aurora Dome`, `Subterranean Lab`, plus instant search/genre feel.
   - One-click **Añadir / Quitar de "Mi Itinerario"** on every artist slot.
   - **Automatic Conflict Detection:** When a visitor adds two overlapping sets on the same day, both sets clearly flag the overlap with exact conflict details and a quick-resolve option ("Mantener este" / "Ver conflicto").
   - **Live Exportable Schedule Summary Drawer ("Mi Itinerario"):** Slide-over drawer triggered from the sticky top bar or floating schedule pill showing saved sets grouped by day, total set count, active conflict count, copy-as-text summary, downloadable `.txt` / `.ics`-style itinerary export, and clear action.
3. **Interactive Clickable Venue Stage Map (SVG):**
   - Authored architectural isometric/plan-view SVG map of the Solaris festival grounds featuring the 3 stages (`Monolith Main`, `Aurora Dome`, `Subterranean Lab`), acoustic corridors, and entry plaza.
   - Clicking any stage updates a live telemetry inspector displaying: live crowd density meter (`%` + status), walking times between the selected stage and the other two stages (e.g. `4 min a pie`), active audio/visual spec, and a **live ticking countdown** to the next scheduled set on that stage.
4. **Pass Tier Selector & Instant Reservation Summary:**
   - Three distinct festival pass tiers (`Pase 1 Día`, `Abono 3 Días`, `Solaris Backstage & Terrace`) with interactive quantity controls, day selection (for 1-day pass), live total calculation in USD, and direct interactive reservation confirmation state.

## Anti-Slop Guarantees
- Zero eyebrow/kicker labels above headings.
- Zero generic icon+heading+text feature grids.
- Zero gradient text (`background-clip: text`).
- Zero emojis as icons (only crisp authored inline SVGs).
- Zero broken images, zero console errors, zero horizontal overflow at `1440×900` and `390×844`.
