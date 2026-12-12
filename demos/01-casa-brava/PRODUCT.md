# CASA BRAVA — Product brief

**Surface:** One-page studio site for a (fictional) brutalist residential architecture studio on the Valparaíso coast, Chile.
**Mode:** Persuade + Experience (impeccable).
**Language:** Neutral Spanish, quiet editorial voice. No marketing superlatives.

## Visitor
A private, high-net-worth client deciding whether to commission a house. They read slowly, on a large screen at night or on a phone between meetings. They need to feel how rigorous the studio is before they write to it.

## Job to be done
1. Feel the work immediately (full-bleed cliff house at dusk, measured telemetry).
2. Check the rigour: real plans with dimensions, sun exposure and materials per room.
3. Understand the commission process (4 phases).
4. Write privately to the studio without leaving the page.

## Required features (all shipped)
| Requirement | Where |
|---|---|
| Multi-layer scroll parallax (photo, grid lines, elevation telemetry) | `.hero` + `drawHero()` in `app.js` |
| Telemetry values that change with scroll (elevation, cantilever, azimuth, compass needle) | `#elevation`, `#span-value`, `#azimuth`, `#needle` |
| Courtyard curtain reveal on scroll (clip-path opens from the centre, one-way) | `.curtain` + `drawPatio()` |
| Interactive blueprint switcher: Planta Baja / Nivel Acantilado / Corte Solar | `[role=tablist]` with `data-floor`, 14 `data-room` zones |
| Room card: dimensions, m², estimated sun hours, aspect, materials | `.room-info` (`aria-live`) |
| Solar section with winter solstice / equinox / summer solstice sun ray | `.seasons` + `.sunray` |
| Private commission drawer with validation, loading and confirmation | `<dialog id="drawer">` |

## Constraints
- Zero dependencies, zero build. `index.html` + `styles.css` + `app.js`, relative `./assets/` paths.
- Only Google Fonts load from the network.
- Simulated submission. No data leaves the device.
- Works with keyboard only, at 390 px, and with `prefers-reduced-motion: reduce` (static final states).

## Out of scope
Real backend, CMS, multi-project portfolio, i18n switcher.
