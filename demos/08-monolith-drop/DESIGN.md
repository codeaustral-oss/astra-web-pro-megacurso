# Design System — MØNØLITH STUDIO · DROP 04

## Visual World
Brutalist European fashion gallery and industrial material archive. Raw cast-concrete restraint paired with sharp carbon architectural lines and a surgical acid-lime live-drop signal.

## Color Tokens
- **Concrete Chalk (Primary Ground):** `#EFEFED`
- **Gallery Stone (Elevated Surface):** `#E6E6E2`
- **Stark Carbon Black (Ink & Dark Gallery Contrast):** `#0D0D0D`
- **Metallic Graphite (Secondary Ink on Chalk, WCAG ≥ 6.8:1):** `#4A4C4F`
- **Muted Technical Graphite (Secondary on Carbon):** `#A3A6AB`
- **Architectural Hairline:** `#C9C9C4` / `rgba(13, 13, 13, 0.16)`
- **Electric Acid-Lime (Drop Indicator & Active Dark CTA):** `#B8FF2C` (strictly paired with `#0D0D0D` ink or `#0D0D0D` surface; never lime text on light chalk)
- **Inventory Alert Crimson:** `#B91C1C` (low-stock warning on light ground)

## Typography
- **Monumental Display:** `Syne` (700–800 weight, architectural uppercase/mixed scale up to `5.5rem`, tight tracking `-0.035em`).
- **Editorial & UI Copy:** `Inter` (400–600 weight, crisp neutral hierarchy).
- **Archive & Commerce Data:** `JetBrains Mono` (400–600 weight, `tabular-nums` for SKUs, EU/US sizes, stock counters, loupe coordinates, and pricing).

## Layout & Motion Choreography
- **Sticky Architectural Header (`64px`):** Stark ruled gallery bar with `MØNØLITH STUDIO` wordmark, anchor navigation, live `DROP 04 · LIVE` acid-lime status badge on carbon, and `BAG [N]` drawer trigger.
- **Monumental Drop Hero:** Asymmetrical split combining the interactive 2.2× macro-loupe studio stage (`./assets/hero-sneaker.jpg`) with immediate colorway switching, EU/US size stock selector, and primary `Add to Bag` conversion console.
- **Kinetic Parallax Editorial Lookbook:** Full-width brutalist composition featuring `./assets/lookbook-jacket.jpg`, oversized `Syne` typography, scroll-coupled vertical parallax (`prefers-reduced-motion` safe), and direct parka size + bag action.
- **Capsule Archive Ledger:** Asymmetric 3-piece technical showcase (*MØ-04 Runner*, *S-09 Shell Parka*, *T-02 Dyneema Sling* with interactive Front/X-Ray CAD SVG) without generic equal-size icon cards.
- **Slide-Over Bag Drawer:** Right-anchored architectural cart panel with smooth cubic-bezier slide transition, keyboard Escape handling, promo code validation (`ASTRA15`), live subtotal/shipping math, and allocation confirmation screen.

## Craft & Anti-Slop Constraints
- Zero eyebrows/kickers above headings.
- Zero gradient text, zero emojis, zero decorative glass blurs, zero one-sided accent borders.
- Bespoke Nano Banana 3 studio photography loaded via relative paths (`./assets/hero-sneaker.jpg`, `./assets/lookbook-jacket.jpg`).
- Zero console errors, zero broken images, and zero horizontal overflow at `1440px` and `390px`.
