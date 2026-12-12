# AETHER DRIFT — Product

**Mode (impeccable):** Experience. The game is the work; chrome recedes.
**Surface:** Full-viewport playable arcade web game, zero dependencies (`index.html`, `styles.css`, `app.js`).
**Language:** Spanish UI.

## Who and where
Course students and showcase visitors opening a link on desktop (keyboard/mouse) or phone (touch), usually for 1–5 minutes. They should feel "this is a real game" within 3 seconds: the title screen already flies itself.

## Core loop
1. Glide a solar craft through a twilight canyon (gravity + lift, `W/S` or `↑/↓`, `A/D` or `←/→` fine-tune thrust).
2. Thread the centre of **Aether Rings** to build the multiplier `×2 → ×4 → ×6 → ×8`; missing a ring resets it.
3. Dodge faceted **crystal spires** (floor and ceiling); a hit costs a shield or ends the flight.
4. Collect **solar shards** and spend them in the **Hangar**: Propulsor (boost), Imán (magnet), Escudo (shield), 3 levels each.
5. Save initials to the persistent **Top 5** (`localStorage`, key `aether-drift:v1`).

## Systems
- `Space` / tap = boost (energy meter recharges when released).
- Mouse/touch drag steers toward the pointer; quick tap boosts.
- Procedural WebAudio engine: velocity-tracked synth hum, ring chime arpeggios that grow with combo, filtered-noise whoosh on boost, low hit; mute persisted.
- Demo **Piloto automático** toggle: look-ahead AI that centres rings and avoids spires.
- Pause (`P`/`Esc`), game over with retry/Hangar, editorial Top 5 + controls section below the fold.
- QA hook: `window.__aether = { state, startGame(), setAutopilot(bool), getScore() }`.

## Non-goals
No accounts, no network leaderboard, no paid assets: every pixel and sound is code.
