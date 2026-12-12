# Design System — HelixBio Clinical Genomics Workbench

## Visual World
Swiss precision clinical laboratory clarity. Bright, calm, high-trust medical daylight inspired by Zurich diagnostic instrumentation and Swiss typographic grids. Zero dark sci-fi clichés, zero decorative glows, zero gradient text.

## Color Tokens
- **Porcelain Ground:** `#F8F9FB`
- **Clinical Surface (Panels / Table):** `#FFFFFF`
- **Recessed Instrument Tint:** `#F1F5F9`
- **Surgical Graphite Ink (Primary):** `#0F172A`
- **Clinical Slate Ink (Secondary):** `#475569` (≥7:1 on `#FFFFFF` and `#F8F9FB`)
- **Muted Technical Ink (Labels / Units):** `#64748B` (≥4.6:1 on `#FFFFFF`)
- **Surgical Hairlines:** `#E2E8F0` (1px crisp structural dividers)
- **Precision Cobalt (Primary Accent & Active Selection):** `#1D4ED8` (hover `#1E40AF`, subtle tint `#EFF6FF`)
- **Clinical Emerald (Benign / Concordance / Guided Protocol):** `#059669` (subtle tint `#ECFDF5`)
- **Pathogenic Crimson:** `#DC2626` (subtle tint `#FEF2F2`)
- **VUS Amber:** `#B45309` (subtle tint `#FFFBEB`)

## Typography
- **Display & Headings:** `Bricolage Grotesque` (600–700 weight, tight tracking `-0.03em` to `-0.02em`, balanced line wrapping).
- **UI & Clinical Prose:** `IBM Plex Sans` (400–600 weight, readable 65–72ch measure, crisp line height `1.5`).
- **Genomic Data & Measurements:** `IBM Plex Mono` (400–600 weight, `font-variant-numeric: tabular-nums` for coordinates, HGVS, allele frequencies, survival curves, and dosing readouts).

## Layout & Spatial Architecture
- **Shell Header (`56px`):** Compact clinical navigation bar with geometric HelixBio mark, active case identifier (`HX-2026-0418`), section jumps, and `Export Clinical Report` primary action.
- **Command Opening Band:** 12-column Swiss split grid pairing clear clinical value + interactive locus selector (`BRCA1`, `APOE`, `CYP2C19`, `LDLR`) + tabular sequencing run metrics on the left with the 60fps 3D-projected double-helix clinical viewport on the right.
- **Master-Detail Workbench:** Asymmetric 2-pane workspace (`1.3fr` filterable variant table + `1fr` sticky clinical evidence inspector with interactive Kaplan-Meier SVG and live dosage protocol simulator).
- **Analytical Validation Ledger:** Crisp ruled Swiss specification band documenting sensitivity, specificity, and institutional accreditation without generic icon-card grids.

## Craft & Anti-Slop Constraints
- Zero eyebrow/kicker labels above headings.
- Zero emojis; all icons are authored inline SVGs with uniform `1.5px` stroke weight.
- Zero one-sided colored accent bars on cards or rows; use full crisp borders, subtle surface tinting, or clean status badges.
- Full keyboard navigation, visible cobalt focus rings, themed selection highlights, and zero horizontal overflow at `1440px` and `390px`.
