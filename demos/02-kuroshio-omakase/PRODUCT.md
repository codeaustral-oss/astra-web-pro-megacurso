# KUROSHIO — Product brief

**Surface:** One-page site for a (fictional) Michelin-starred neo-Kyoto omakase counter with 8 seats in Santiago de Chile.
**Mode:** Experience + Persuade (impeccable).
**Language:** Neutral Spanish. Restrained, sensory, precise.

## Visitor
A diner planning a special night, usually on a phone in the evening. Before giving up one of only eight seats, they want to feel the room (charcoal, hinoki, smoke) and know exactly what they will eat and drink.

## Job to be done
1. Feel the night: the hero otoro nigiri, rising binchotan embers and smoke.
2. Read the kitchen's philosophy in short chapters: rice, fire, catch.
3. Inspect the 9-course winter menu: origin, ageing days, sake pairing, flavour profile.
4. Book exact seats at the curved counter in under a minute.

## Required features (all shipped)
| Requirement | Where |
|---|---|
| Scroll-driven chapter parallax on `hero-omakase.jpg` and `dish-kaiseki.jpg` | `#otoro`, `.chapter-image` + `animate()` |
| Rising ember and smoke Canvas particles (paused off-screen, DPR-aware, 60 fps cap) | `#embers`, `paintEmbers()` |
| Interactive 9-course timeline: origin prefecture, ageing days, sake (prefecture, style, °C), animated 5-axis flavour radar | `#courses` (`data-course`), `#course`, `#radar` |
| Real 8-seat counter booking engine: 14-day date strip (closed Mon/Tue), 19:00 / 21:30 shift, deterministic occupancy per date+shift, max 4 seats, allergy chips, sake pairing, live CLP total, confirmation code `KRS-XXXX`, localStorage persistence | `#reservar` form, `data-seat` buttons |

## Business rules
- Omakase costs CLP 185.000 per person. Classic sake pairing adds CLP 75.000 and reserve pairing adds CLP 120.000.
- Shifts that have already started (Santiago time) are disabled.
- "Sin alcohol" disables both pairings.
- Booked seats become "Tuyo" for that date and shift, persist across reloads, and sync across tabs (`storage` event).

## Constraints
- Zero dependencies, zero build. Relative `./assets/` paths. Only Google Fonts load from the network.
- Booking is simulated in the browser. Nothing is sent anywhere.
- Keyboard-complete, 44 px touch targets at 390 px, `prefers-reduced-motion` support.
