# KINETIK OS — Design System (`DESIGN.md`)

## Visual World
**Tactile Nordic Studio Workstation.** Inspired by Braun industrial instruments, Teenage Engineering hardware surfaces, and Scandinavian architectural drafting tables. Dark matte charcoal-slate desktop canvas (`#101216`) layered with subtle millimeter grid coordinates and an ultra-restrained reactive Canvas mesh field, paired with frosted warm-smoke editorial window chrome (`rgba(26, 28, 34, 0.86)` with `backdrop-filter: blur(22px)`) and crisp hairline borders (`rgba(241, 238, 232, 0.12)`).

## Color Tokens
- `--bg-desktop: #101216` (deep slate drafting surface)
- `--bg-surface: rgba(24, 26, 32, 0.88)` (frosted warm-smoke window body)
- `--bg-surface-elevated: rgba(33, 36, 44, 0.94)` (active panels, command palette)
- `--bg-chrome: rgba(29, 31, 38, 0.92)` (window titlebars, menubar, dock)
- `--ink-primary: #F2EFE9` (warm architectural alabaster, contrast > 14:1)
- `--ink-secondary: #B5B1A8` (warm neutral stone, contrast > 7.5:1)
- `--ink-muted: #84817A` (technical labels, contrast > 4.6:1)
- `--accent: #C9E265` (tactile amber-lime active indicator — active LEDs, focused controls, primary actions)
- `--accent-warm: #E8A849` (amber studio highlight for kinetic canvas and terminal signals)
- `--accent-ink: #101216` (dark ink on accent surfaces, contrast > 12:1)
- `--border-subtle: rgba(242, 239, 233, 0.11)`
- `--border-focus: rgba(201, 226, 101, 0.55)`

Alternate studio themes (switchable via Menubar, Terminal `theme`, or `Cmd+K`):
- `nordic-dark` (default): `#101216` + `#C9E265` amber-lime
- `warm-stone`: `#ECE7DE` + `#171614` ink + `#B85A1E` kiln amber (warm daylight drafting mode)
- `atelier-cobalt`: `#0C1322` + `#E8EEF7` ink + `#6DA6FF` precision drafting blue

## Typography
- **Display & UI Sans:** `Space Grotesk` (weights 400, 500, 600, 700; tight display tracking `-0.03em`)
- **Editorial Serif Accent:** `Instrument Serif` (regular & italic — used inside Case Studies headlines and Kinetic Lab specimen typography)
- **Technical Monospace:** `JetBrains Mono` (weights 400, 500 — strictly for CLI terminal, coordinates, timestamps, frame rates, and numeric specifications with `font-variant-numeric: tabular-nums`)

## Layout & Window Choreography
- **Top Menubar:** Fixed `40px` height across top edge, single clean row, `1px` bottom hairline.
- **Desktop Stage:** Full viewport minus menubar & dock clearance (`1440×900` initial layout arranges 3 signature windows in a balanced, curated editorial composition — *Casos de Estudio* left-dominant, *Laboratorio Cinético* upper-right live canvas, *Terminal del Estudio* lower-right — while *Brief y Reserva* sits ready in the Dock and `Cmd+K` so the desktop looks rich, intentional, and uncluttered on first paint!).
- **Window Chrome:** `38px` titlebar with traffic/instrument SVG controls (minimize, maximize, close), crisp window title, live status dot (`--accent` when focused), and bottom-right diagonal resize grip.
- **Shadow Hierarchy:** Focused windows carry offset elevation (`0 28px 70px rgba(0,0,0,0.52), 0 4px 16px rgba(0,0,0,0.32)`), unfocused windows recede subtly (`0 12px 32px rgba(0,0,0,0.34)`).
- **Dock:** Centered floating bar at bottom (`bottom: 14px`) with 4 app buttons + `Cmd+K` button, crisp inline SVG glyphs, active dot indicator, and hover tooltip.
- **Mobile (`<= 860px`):** Full-height responsive OS shell with sticky compact status bar, horizontally scrollable app-deck selector strip (zero page overflow), single focused full-width app card at a time so every interaction (Case Studies, Kinetic Canvas, Terminal, Booking) works effortlessly with touch.

## Motion & Micro-interactions
- Window focus/open/minimize transitions: `220ms cubic-bezier(0.16, 1, 0.3, 1)`.
- Pointer drag uses `transform: translate3d(x, y, 0)` (or clamped left/top with `will-change: transform`) with zero text selection lag and automatic viewport boundary clamping.
- Respects `prefers-reduced-motion: reduce`.
