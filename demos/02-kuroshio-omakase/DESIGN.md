# KUROSHIO — Design system

## Visual world
A night counter in charred cedar. The light comes from one place: the binchotan glow. Pale hinoki is both the wood and the type, and amber is the ember. The page should feel like sitting in the dark while the itamae works under one warm source.

## Palette
| Token | Hex | Use |
|---|---|---|
| `--ink` | `#0B0B0D` | Sugi-ban charred ink. Background |
| `--coal` | `#16151A` | Raised dark surfaces, occupied seats |
| `--wood` | `#D8C3A5` | Pale hinoki. Primary text, primary buttons, counter wood |
| `--muted` | `#A8998A` | Secondary text (7.6:1 on ink) |
| `--ember` | `#C9823E` | Binchotan amber. Active course, selected seat, focus ring, data accents, embers |
| `--line` | `#2A2620` | Hairline rules |
| `--edge` | `#514638` | Control borders |

## Typography
- **Display:** Shippori Mincho 500/700. Max 6rem, tracking −0.04em, balanced. The amber full stops in the hero carry the accent.
- **UI / body:** Plus Jakarta Sans 400/500/600, body ≤ 68ch.
- **Data:** IBM Plex Mono, used only for times, prices, ageing days, temperatures, seat numbers and codes. Tabular numerals throughout.

## Signature components
- **Hero:** the otoro photo is masked into the ink from the left, with an ink veil for AA contrast. Ember and smoke particles rise on a Canvas. 黒潮 is set vertically as a signature.
- **Chapters:** three articles in a staggered column with a sticky dish photograph. The photograph opens with `clip-path` and drifts at a different speed from the text. Each chapter ends with one measured fact in Plex Mono.
- **9-course rail:** numbered nodes (the sequence is the information) on one hairline. The detail panel shows a kanji moon disc, or the photograph for courses 4 and 6, plus a ruled facts list and a 5-axis radar that morphs with an ease-out cubic over 525 ms. An amber progress line shows how far into the night the course falls.
- **Hinoki counter:** a true circular arc (centre 180,−57, r 161–187) drawn in SVG, with a wood gradient, concentric grain, a soft offset shadow and front/back edge lines. The itamae's binchotan grill glows inside the curve. Eight round stools sit on a radius of 210, and each has a place setting (tray + chopsticks) on the wood that turns amber when selected.

## Motion
One shared `requestAnimationFrame` clock drives parallax, embers and the radar morph. It uses exponential lerp, animates only transform, opacity and clip-path, and runs at most 60 fps. Under `prefers-reduced-motion` there is no parallax, no particles and no coal flicker, and transitions are effectively instant.

## Iconography
Authored inline SVG: the wave mon, arrows, clock, Michelin flower, check and grill. No emoji and no Unicode glyph icons.

## Browser surfaces
Themed selection (wood on ink), amber caret, thin edge-coloured scrollbar, and an amber `:focus-visible` ring offset 4 px.
