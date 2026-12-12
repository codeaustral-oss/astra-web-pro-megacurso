# CASA BRAVA — Design system

## Visual world
Warm travertine under raw board-formed concrete, with bronze hairlines. It should read like a drawing set on a light table: 12-column construction lines, survey marks and measured data, set against one big dusk photograph.

## Palette
| Token | Hex | Use |
|---|---|---|
| `--paper` | `#EAE6DF` | Travertine. Main background, text on dark |
| `--sand` | `#D9D3C8` | Darker travertine. Hover fills, scrollbar track, plan hatching |
| `--ink` | `#161614` | Raw concrete. Text, dark sections (plans, footer) |
| `--slate` | `#2A2926` | Mid concrete. Courtyard backdrop, dark hover |
| `--bronze` | `#8C6D46` | 1 px accents only: rules, active tab underline, selected room, focus ring, sun ray |
| `--muted` | `#5E5A52` | Secondary text on paper (7.4:1) |
| `--ash` | `#B9B2A6` | Secondary text on concrete (9:1) |

Bronze is never a fill. It only appears as a line or as hatching.

## Typography
- **Display:** Cormorant Garamond 300/500. Italic carries emphasis ("al *Pacífico*"). Max 6rem, tracking −0.038em, `text-wrap: balance`.
- **UI / body:** Space Grotesk 400/500/600, line length ≤ 70ch.
- **Data:** JetBrains Mono, used only for coordinates, elevations, dimensions, areas, sun hours and file numbers. Always `tabular-nums`.

## Layout
- Gutter `max(5.55vw, (100vw − 1640px)/2)`. The 12-column grid is visible as 5% ink hairlines on paper sections.
- Square corners (radius 0). No cards. Data goes in ruled tables (`dl.schedule`, `.room-info`) and the process uses a ruled horizontal timeline.

## Motion (one authored moment)
- One `requestAnimationFrame` loop with exponential lerp (`1 − e^(−dt/75)`). It only animates `transform`, `opacity` and `clip-path`. `will-change` is switched on only while layers move.
- Hero depth: photo at 0.32× with a 4.5% scale, grid at 0.16×, telemetry at 0.23× plus a fade. Telemetry numbers follow the scroll.
- Courtyard: `clip-path: inset(0 X%)` opens from the centre like two concrete leaves sliding apart, and stays open. The image inside has its own counter-parallax.
- Plans: walls redraw with `stroke-dashoffset` when the tab changes. The sun ray rotates around the section origin.
- `prefers-reduced-motion`: every layer shows its final static state, and animations and transitions are disabled.

## Iconography
Authored inline SVG symbols with a 1.25 px stroke: brand mark, diagonal arrow, crosshair, plan, close. No emoji and no Unicode glyph icons.

## Browser surfaces
Themed `::selection`, `caret-color` (bronze), scrollbar (muted on sand), and a bronze `:focus-visible` ring offset 5 px.
