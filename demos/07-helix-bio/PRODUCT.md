# HelixBio — Clinical Genomics Workbench (`07-helix-bio`)

## Product Overview
HelixBio is a clinical-grade genomic variant interpretation and pharmacogenomics workbench engineered for molecular pathologists, clinical geneticists, and precision oncology teams. It unifies interactive 3D locus exploration, ACMG/AMP variant classification, cohort survival stratification, and CPIC-guided therapeutic dosing in one deterministic daytime laboratory interface.

## Target Users & Physical Use Scene
- **Primary users:** Molecular geneticists, clinical bioinformaticians, oncology tumor boards, and hospital pharmacogenomics specialists.
- **Environment:** Brightly lit diagnostic laboratories and clinical workstations on calibrated high-DPI monitors and clinical tablets. High-contrast medical daylight clarity takes precedence over dark theatrical aesthetics.

## Surface Mode
- **Primary Mode:** `Operate` (working clinical workbench with immediate filtering, sorting, inspection, and dosage simulation).
- **Secondary Mode:** `Persuade` (clear clinical accuracy proof, validation benchmarks, and institutional report export).

## Core Capabilities
1. **Interactive 60fps 3D-Projected Canvas Double-Helix Visualizer:**
   - Real-time depth-sorted helical strands with mouse-tilt 3D parallax, drag-to-orbit inspection, and pause/play transport.
   - Clickable clinical loci directly mapped on the strand (`BRCA1`, `APOE`, `CYP2C19`, `LDLR`) with synchronized selection state across the entire workbench.
2. **Live Variant Cohort & Pathogenicity Workbench:**
   - Real-time filtering by ACMG classification (`All`, `Pathogenic`, `VUS`, `Benign`), clinical panel (`Oncology`, `Neurology`, `Pharmacogenomics`, `Cardiology`), and instant search across gene symbol, HGVS notation, and rsID.
   - Sortable clinical cohort table displaying 12 realistic variants with gnomAD allele frequencies, CADD Phred scores, read depth (`DP`), variant allele fraction (`VAF`), and clinical actionability.
3. **Clinical Evidence Inspector & Interactive SVG Kaplan-Meier / Biomarker Response Curve:**
   - Selecting any variant populates a sticky evidence dossier with ACMG evidence codes (`PVS1`, `PS4`, `PM2`, `PP5`), ClinVar review status, and molecular interpretation.
   - Dynamic SVG Kaplan-Meier / biomarker response curves comparing standard care vs. genotype-guided protocols vs. wild-type reference cohorts with interactive crosshair tooltips (`Survival %`, `95% CI`, `HR`, `p-value`).
4. **Interactive CPIC / NCCN Dosage Protocol Simulator:**
   - Live clinical dosing calculator adjusting recommended regimen, daily dose (`mg`), predicted therapeutic response/AUC shift, and safety contraindications as patient age, body weight, renal function (`eGFR`), and carrier diplotype change.
5. **Deterministic Clinical Report Export:**
   - Instant export of the active patient case and active variant interpretation as a structured JSON clinical summary.
