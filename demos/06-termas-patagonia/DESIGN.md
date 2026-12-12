# TERMAS DEL SUR — Design

## World
Glacial basalt, drifting vapour, hearth copper. Quiet, expensive, nocturnal-leaning. Explicitly not the beige-terracotta SaaS default: the light surface is mist alabaster set against basalt and slate-teal water.

## Tokens
| Token | Value | Role |
|---|---|---|
| `--basalt` | `#111518` | Base ground, summary panel |
| `--alabaster` | `#F2EFE9` | Ink on dark, configurator surface |
| `--slate-teal` | `#2E5B62` | Ritual section, geothermal water |
| `--copper` | `#B46A3C` | CTAs (darkened via `color-mix` for AA), hearth accent |

Lighting modes rewrite `--rock`, `--paper`, `--ink`, `--lagoon`, `--accent`, `--action`, `--vapor` on `:root[data-light]` with a 1.2 s eased transition:
- **Amanecer Glacial** — cool, neutral photo grade, pale vapour.
- **Hora Dorada** — sepia/saturation lift + warm radial sun glow; water stays a warmed teal (`#2F4F4C`).
- **Noche Austral** — photo at 42 % brightness, star field + two-layer aurora canvas clipped to the actual ridge line of the photo, teal CTA.

## Type
- **Instrument Serif** (incl. italic) for display, max 6rem, tracking −0.027 to −0.035em, balanced.
- **Plus Jakarta Sans 300–700** for body at 65–75ch.
- **JetBrains Mono** only for measurements: temperatures, wind, times, prices, coordinates.

## Signature motion
One authored moment: the hero. Photo translates at 0.27× scroll and slowly scales, mist canvas at 0.16×, the title counter-moves at −0.09× — three depths. The cabin image then parallaxes inside a left-bleeding frame. Light switching is the second, user-driven moment. Everything respects `prefers-reduced-motion`.

## Components
- Time switcher: `role="radiogroup"` pill, arrow-key navigable, docks to a compact icon pill bottom-left once scrolled past.
- Suites: rows (not cards) with authored SVG elevation drawings, custom radio, tabular rate.
- Summary: basalt panel with itemised bill, animated tabular totals, inline confirmation.

## Anti-slop guardrails
No eyebrows, no numbered sections, no icon-card grids, no gradient text, no emoji. All icons are one-stroke authored SVG symbols.
