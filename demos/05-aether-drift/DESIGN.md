# AETHER DRIFT — Design

## World
Monumental twilight desert canyon under a striped solar disc — Alto's Odyssey stillness crossed with Wipeout velocity. Painted entirely in Canvas 2D; no bitmaps.

## Tokens
| Token | Value | Role |
|---|---|---|
| `--indigo` | `#0B1020` | Night sky, page ground, overlays |
| `--vermilion` | `#FF5A36` | Brand mark, `DRIFT`, primary action |
| `--gold` | `#F5B73B` | Rings, shards, combo, leaderboard leader |
| `--teal` | `#2DD4BF` | Boost trail, energy meter, autopilot, focus rings |
| `--ink` | `#F4EFE6` | Text |

## Type
- **Unbounded 800**, skewed −11°: logotype and overlay titles (max `min(8.4vw, 14vh)`, tracking −0.04em).
- **Manrope 500–700**: UI and body.
- **JetBrains Mono**: only numbers — score, distance, shards, costs, ranking (tabular numerals).

## Depth stack (back → front)
1. Sky gradient plate + twinkling stars + striped sun with radial haze (static, distance ∞).
2. Violet peak ranges — `depth 0.016`.
3. Mesas with fog band — `depth 0.053`.
4. Floating monoliths with bobbing + ground shadows — `0.095`.
5. Near canyon buttes on a 1.5-viewport repeating plate — `0.12`.
6. Dunes — `0.21`; salt flat with perspective speed streaks (`0.05 → 1.0` by row).
7. Foreground canyon lips framing the play field.

## Motion & juice
- `requestAnimationFrame` with clamped delta; pooled particles (240), trail ring buffer.
- Craft banks with vertical velocity; gold trail normally, teal when boosting; speed lines on boost.
- Subtle screen shake + flash on hits and high combos; disabled under `prefers-reduced-motion` (fewer stars/particles too).
- Hangar is a right-side `<dialog>` drawer sliding in with exponential ease-out.

## Layout
- Desktop: logotype bottom-left over the canyon, launch row beneath, controls hint rail at the foot, Hangar/mute/fullscreen top-right.
- Portrait (390px): logotype centred top, launch stack at 71%, touch hint replaces keyboard hint, HUD compresses.

## Anti-slop guardrails
No eyebrows, no icon-card grids, no gradient text, no emoji — all icons are authored inline SVG symbols with one stroke weight.
