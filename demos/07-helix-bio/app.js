"use strict";

// Case fixtures. Classifications, evidence, frequencies, outcomes and review
// statuses are synthetic. No clinical database or patient record is queried.
const caseId = "HX-2026-0418";
const assembly = "GRCh38.p14";
const classes = ["All", "Pathogenic", "VUS", "Benign"];
const months = [0, 12, 24, 36, 48, 60];
const variants = [
  {
    gene: "BRCA1", locus: "17q21.31", coordinate: "chr17:43,057,065", hgvs: "c.5266dupC", protein: "p.Gln1756Profs*74", rs: "rs80357906",
    type: "Pathogenic", panel: "Oncology", condition: "Hereditary breast and ovarian cancer",
    af: "0.00018", cadd: 35.0, vaf: 48.6, dp: 142, review: "Reviewed by expert panel", codes: ["PVS1", "PS4", "PM2", "PP5"],
    interpretation: "The duplication shifts the reading frame and introduces a premature stop. This case models impaired DNA repair in hereditary breast and ovarian cancer.",
    guided: [100, 97.2, 93.5, 89.4, 85.8, 81.3], standard: [100, 91.2, 81.4, 71.2, 63.5, 56.3],
    reference: [100, 94.1, 87.2, 81.3, 74.2, 67.8], hr: "0.44", p: "0.0018", ci: [0.29, 0.68]
  },
  {
    gene: "APOE", locus: "19q13.32", coordinate: "chr19:44,908,684", hgvs: "c.388T>C", protein: "p.Cys130Arg", rs: "rs429358",
    type: "Pathogenic", panel: "Neurology", condition: "Alzheimer disease, ε4 risk",
    af: "0.1462", cadd: 24.7, vaf: 51.2, dp: 125, review: "Multiple submitters", codes: ["PS4", "PP3"],
    interpretation: "The ε4 scenario models susceptibility to Alzheimer disease. This single site cannot confirm the full APOE haplotype or diagnose disease.",
    guided: [100, 95.6, 88.8, 82.1, 76.3, 69.8], standard: [100, 92.4, 82.2, 73.1, 65.8, 58.5],
    reference: [100, 97.5, 93.2, 88.1, 81.3, 76.9], hr: "0.72", p: "0.0210", ci: [0.54, 0.95]
  },
  {
    gene: "CYP2C19", locus: "10q23.33", coordinate: "chr10:94,781,859", hgvs: "c.681G>A", protein: "p.Pro227=", rs: "rs4244285",
    type: "Pathogenic", panel: "Pharmacogenomics", condition: "Clopidogrel response, *2 LoF",
    af: "0.1523", cadd: 16.1, vaf: 49.3, dp: 138, review: "Practice guideline", codes: ["PVS1", "PS3"],
    interpretation: "The *2 loss-of-function scenario models reduced activation of clopidogrel. The simulator compares antiplatelet therapy after coronary intervention.",
    guided: [100, 98.1, 96.1, 93.7, 90.6, 88.9], standard: [100, 95.1, 90.2, 84.3, 79.6, 75.6],
    reference: [100, 98.5, 96.9, 94.8, 92.3, 90.6], hr: "0.53", p: "0.0042", ci: [0.34, 0.82]
  },
  {
    gene: "LDLR", locus: "19p13.2", coordinate: "chr19:11,116,928", hgvs: "c.1775G>A", protein: "p.Gly592Glu", rs: "rs137929307",
    type: "Pathogenic", panel: "Cardiology", condition: "Familial hypercholesterolemia",
    af: "0.00004", cadd: 32.0, vaf: 47.8, dp: 157, review: "Reviewed by expert panel", codes: ["PS3", "PS4", "PM2"],
    interpretation: "This substitution is modeled as reducing LDL receptor function. The case tracks cardiovascular events in familial hypercholesterolemia.",
    guided: [100, 98.5, 96.9, 94.2, 92.1, 89.3], standard: [100, 94.6, 90.5, 85.9, 80.1, 74.8],
    reference: [100, 99.1, 97.2, 95.3, 93.9, 92.1], hr: "0.49", p: "0.0031", ci: [0.31, 0.79]
  },
  {
    gene: "BRCA2", locus: "13q13.1", hgvs: "c.5946delT", protein: "p.Ser1982Argfs*22", rs: "rs80359550",
    type: "Pathogenic", panel: "Oncology", condition: "Hereditary breast and ovarian cancer",
    af: "0.00025", cadd: 34.0, vaf: 50.4, dp: 129, review: "Reviewed by expert panel", codes: ["PVS1", "PS4", "PM2"],
    interpretation: "The deletion shifts the reading frame. The simulated tumor has impaired repair of double-strand DNA breaks and a different response to maintenance therapy.",
    guided: [100, 96.4, 91.3, 86.5, 82.9, 78.9], standard: [100, 90.7, 80.6, 69.8, 60.7, 51.3],
    reference: [100, 93.5, 85.9, 78.6, 71.8, 65.1], hr: "0.47", p: "0.0025", ci: [0.29, 0.76]
  },
  {
    gene: "TP53", locus: "17p13.1", hgvs: "c.743G>A", protein: "p.Arg248Gln", rs: "rs11540652",
    type: "VUS", panel: "Oncology", condition: "Li-Fraumeni syndrome",
    af: "0.00001", cadd: 29.6, vaf: 32.1, dp: 168, review: "Conflicting submissions", codes: ["PM1", "PP3"],
    interpretation: "The change lies in the DNA-binding region of p53. This exercise leaves its significance unresolved and models supportive care independently of the variant.",
    guided: [100, 91.4, 79.2, 68.7, 58.4, 49.8], standard: [100, 89.9, 76.4, 64.3, 53.8, 44.1],
    reference: [100, 94.6, 86.3, 76.4, 68.7, 61.8], hr: "0.87", p: "0.2470", ci: [0.69, 1.1]
  },
  {
    gene: "SLCO1B1", locus: "12p12.1", hgvs: "c.521T>C", protein: "p.Val174Ala", rs: "rs4149056",
    type: "VUS", panel: "Pharmacogenomics", condition: "Statin-associated myopathy, *5",
    af: "0.1295", cadd: 22.4, vaf: 51.7, dp: 116, review: "Multiple submitters", codes: ["PS3", "PP3"],
    interpretation: "This *5 scenario explores hepatic drug transport and statin exposure. Muscle symptoms and interacting medications are outside the model.",
    guided: [100, 97.4, 94.3, 90.5, 86.4, 82.2], standard: [100, 95.2, 90.4, 86.7, 81.3, 77.2],
    reference: [100, 98.2, 95.5, 92.3, 89.2, 85.1], hr: "0.78", p: "0.0840", ci: [0.59, 1.04]
  },
  {
    gene: "PCSK9", locus: "1p32.3", hgvs: "c.1120G>T", protein: "p.Asp374Tyr", rs: "rs137852912",
    type: "VUS", panel: "Cardiology", condition: "Familial hypercholesterolemia",
    af: "0.00002", cadd: 28.4, vaf: 46.4, dp: 140, review: "Conflicting submissions", codes: ["PM2", "PP3"],
    interpretation: "The case explores LDL receptor turnover and elevated LDL cholesterol. The simulated lipid protocol assumes a separate clinical indication.",
    guided: [100, 97.9, 94.2, 90.8, 86.8, 82.1], standard: [100, 94.7, 88.3, 82.5, 76.4, 70.3],
    reference: [100, 98.8, 96.4, 94.1, 91.8, 89.2], hr: "0.65", p: "0.0371", ci: [0.43, 0.98]
  },
  {
    gene: "PALB2", locus: "16p12.2", hgvs: "c.2962C>T", protein: "p.Gln988*", rs: "rs180177129",
    type: "VUS", panel: "Oncology", condition: "Hereditary breast cancer",
    af: "0.00003", cadd: 37.0, vaf: 49.8, dp: 131, review: "Single submitter", codes: ["PM2", "PP3"],
    interpretation: "The notation indicates an early stop. This example retains an uncertain case classification and uses a separate supportive care protocol.",
    guided: [100, 95.3, 88.1, 79.2, 71.6, 65.8], standard: [100, 92.2, 82.8, 73.1, 65.9, 58.2],
    reference: [100, 96.2, 90.2, 83.1, 76.4, 70.5], hr: "0.79", p: "0.1220", ci: [0.59, 1.07]
  },
  {
    gene: "DPYD", locus: "1p21.3", hgvs: "c.1627A>G", protein: "p.Ile543Val", rs: "rs1801159",
    type: "Benign", panel: "Pharmacogenomics", condition: "Fluoropyrimidine toxicity, *5",
    af: "0.1984", cadd: 7.6, vaf: 99.1, dp: 112, review: "Multiple submitters", codes: ["BA1", "BP4"],
    interpretation: "This case treats *5 as a benign finding. The single result does not establish total DPD activity or rule out fluoropyrimidine toxicity.",
    guided: [100, 93.4, 86.3, 78.6, 72.4, 66.3], standard: [100, 92.6, 85.4, 77.8, 71.5, 65.6],
    reference: [100, 94.1, 87.2, 79.7, 73.2, 67.1], hr: "0.97", p: "0.8420", ci: [0.72, 1.31]
  },
  {
    gene: "VKORC1", locus: "16p11.2", hgvs: "c.-1639G>A", protein: "regulatory", rs: "rs9923231",
    type: "Benign", panel: "Pharmacogenomics", condition: "Warfarin sensitivity",
    af: "0.4051", cadd: 12.3, vaf: 52.7, dp: 146, review: "Practice guideline", codes: ["BA1", "BP7"],
    interpretation: "The regulatory variant illustrates the distinction between disease classification and drug response. Warfarin requirements depend on additional genes and clinical factors.",
    guided: [100, 98.3, 95.8, 93.1, 89.6, 86.2], standard: [100, 97.2, 94.5, 91.2, 87.9, 84.6],
    reference: [100, 98.6, 96.2, 93.8, 90.7, 87.5], hr: "0.91", p: "0.5320", ci: [0.68, 1.22]
  },
  {
    gene: "MTHFR", locus: "1p36.22", hgvs: "c.665C>T", protein: "p.Ala222Val", rs: "rs1801133",
    type: "Benign", panel: "Cardiology", condition: "Hyperhomocysteinemia",
    af: "0.3246", cadd: 18.9, vaf: 48.1, dp: 154, review: "Multiple submitters", codes: ["BA1", "BS2"],
    interpretation: "This common variant is incidental in the case. The lipid management scenario assumes coexisting hyperlipidemia and makes no genotype-based adjustment.",
    guided: [100, 98.4, 96.2, 93.5, 90.2, 87.4], standard: [100, 98.2, 95.7, 93.2, 89.7, 87.1],
    reference: [100, 98.6, 96.4, 93.9, 90.7, 87.8], hr: "0.98", p: "0.9100", ci: [0.69, 1.39]
  }
];

const byId = id => document.getElementById(id);
const write = (id, value) => { byId(id).textContent = value; };
const clamp = (n, min, max) => Math.max(min, Math.min(n, max));
const glyph = id => `<svg viewBox="0 0 24 24" aria-hidden="true"><use href="#${id}"/></svg>`;
const badge = type => `<span class="badge ${type}">${type}</span>`;
const loci = variants.slice(0, 4);
const search = byId("variant-search");
const panel = byId("panel-filter");
const rows = byId("rows");
const state = { selected: variants[0], category: "All", sort: "", direction: 1, time: 3, zygosity: "Heterozygous" };

// Cohort controls stay mounted to preserve keyboard focus.
const columns = { gene: "Gene / Locus", hgvs: "HGVS & rsID", type: "Class", af: "gnomAD AF", cadd: "CADD", vaf: "VAF / DP" };
byId("columns").innerHTML = Object.entries(columns).map(([key, label]) =>
  `<th scope="col"><button data-key="${key}">${label}${glyph("sort")}</button></th>`).join("");
byId("classes").innerHTML = classes.map(type =>
  `<button data-class="${type}">${type} <span class="mono"></span></button>`).join("");
byId("loci").innerHTML = loci.map(v =>
  `<button data-gene="${v.gene}">${glyph("target")}${v.gene} <span>· ${v.locus}</span></button>`).join("");

function filterTable() {
  const term = search.value.trim().toLowerCase();
  const subset = variants.filter(v =>
    (!panel.selectedIndex || panel.value === v.panel) &&
    [v.gene, v.hgvs, v.rs, v.protein, v.condition, v.locus].some(field => field.toLowerCase().includes(term)));
  for (const button of byId("classes").children) {
    const type = button.dataset.class;
    const count = type === "All" ? subset.length : subset.filter(v => v.type === type).length;
    button.firstElementChild.textContent = `(${count})`;
    button.setAttribute("aria-pressed", state.category === type);
  }
  const matches = subset.filter(v => state.category === "All" || v.type === state.category);
  const key = state.sort;
  if (key) matches.sort((a, b) => {
    const comparison = ["af", "cadd", "vaf"].includes(key) ? a[key] - b[key]
      : a[key].localeCompare(b[key], "en", { numeric: true });
    return state.direction * comparison;
  });
  for (const button of byId("columns").querySelectorAll("button")) {
    const active = button.dataset.key === key;
    if (active) button.parentElement.setAttribute("aria-sort", state.direction === 1 ? "ascending" : "descending");
    else button.parentElement.removeAttribute("aria-sort");
    button.querySelector("svg").innerHTML = active
      ? `<path d="${state.direction === 1 ? "M6 15l6-6 6 6" : "M6 9l6 6 6-6"}"/>`
      : '<use href="#sort"/>';
  }
  write("results", `${matches.length} variant${matches.length === 1 ? "" : "s"}`);
  byId("empty").hidden = matches.length > 0;
  rows.innerHTML = matches.map(v => `<tr data-gene="${v.gene}">
    <td><button aria-label="Inspect ${v.gene}">${v.gene}</button><small>${v.locus}</small></td>
    <td>${v.hgvs}<small>${v.rs}</small></td><td>${badge(v.type)}</td>
    <td>${v.af}</td><td>${v.cadd.toFixed(1)}</td><td>${v.vaf.toFixed(1)}%<small>${v.dp}×</small></td>
  </tr>`).join("");
  markSelection();
}

function markSelection() {
  byId("outside-filter").hidden = Boolean(rows.querySelector(`[data-gene="${state.selected.gene}"]`));
  for (const item of rows.children) {
    const selected = item.dataset.gene === state.selected.gene;
    item.classList.toggle("selected", selected);
    item.querySelector("button").setAttribute("aria-pressed", selected);
  }
  for (const button of byId("loci").children) {
    button.setAttribute("aria-pressed", button.dataset.gene === state.selected.gene);
  }
}

function resetFilters() {
  search.value = "";
  panel.selectedIndex = 0;
  state.category = "All";
  filterTable();
}

function inspect(v, fromLocus = false) {
  state.selected = v;
  byId("inspector").scrollTop = 0;
  if (fromLocus && !rows.querySelector(`[data-gene="${v.gene}"]`)) resetFilters();
  markSelection();
  if (fromLocus) {
    const scroller = rows.closest(".table-scroll");
    const row = rows.querySelector(".selected");
    scroller.scrollTop = row.getBoundingClientRect().top - rows.getBoundingClientRect().top;
    scroller.scrollLeft = 0;
  }
  byId("coordinates").innerHTML = `<b>${v.gene}</b> · ${v.coordinate || v.locus} · ${assembly}`;
  write("specialty", v.panel);
  write("gene", v.gene);
  write("dose-gene", v.gene);
  write("hgvs", v.hgvs);
  byId("badge").innerHTML = badge(v.type);
  write("locus-detail", `${v.locus} · ${v.protein} · ${v.rs}`);
  write("review", v.review);
  byId("codes").innerHTML = v.codes.map(code => `<span>${code}</span>`).join("");
  byId("fraction").value = v.vaf;
  byId("depth").value = v.dp;
  write("vaf", v.vaf.toFixed(1) + "%");
  write("dp", v.dp + "×");
  write("interpretation", v.interpretation);
  renderCurve();
  updateDose();
  invalidateHelix();
}

search.addEventListener("input", filterTable);
panel.addEventListener("change", filterTable);
byId("clear").onclick = () => { resetFilters(); search.focus(); };
byId("classes").onclick = event => {
  const button = event.target.closest("button");
  if (!button) return;
  state.category = button.dataset.class;
  filterTable();
};
byId("columns").onclick = event => {
  const key = event.target.closest("button")?.dataset.key;
  if (!key) return;
  state.direction = state.sort === key ? -state.direction : 1;
  state.sort = key;
  filterTable();
};
byId("loci").onclick = event => {
  const button = event.target.closest("button");
  if (button) inspect(loci.find(v => v.gene === button.dataset.gene), true);
};
rows.onclick = event => {
  const row = event.target.closest("tr");
  if (!row) return;
  inspect(variants.find(v => v.gene === row.dataset.gene));
  const evidence = byId("evidence");
  const box = evidence.getBoundingClientRect();
  if (matchMedia("(max-width: 980px)").matches || box.top < 55) {
    evidence.focus({ preventScroll: true });
    evidence.scrollIntoView({ block: "start" });
  }
};

// Each step persists until the next observation. The HR interval describes
// the entire synthetic cohort and does not change with the crosshair.
const chart = byId("curve");
const series = [
  ["guided", "#059669", ""],
  ["standard", "#1D4ED8", "7 4"],
  ["reference", "#64748B", "1 4"]
];
const xAt = index => 56 + 77 * index;
const yAt = value => 176 - value * 1.6;

function renderCurve() {
  let svg = "";
  for (let tick = 0; tick <= 100; tick += 20) {
    const y = yAt(tick);
    svg += `<path d="M56 ${y}H441" stroke="#E2E8F0"/><text x="47" y="${y + 4}" text-anchor="end">${tick}</text>`;
  }
  months.forEach((month, index) => {
    const x = xAt(index);
    svg += `<path d="M${x} 16V176" stroke="#E2E8F0"/><text x="${x}" y="193" text-anchor="middle">${month}</text>`;
  });
  svg += '<text transform="translate(13 96) rotate(-90)" text-anchor="middle">Event-Free Survival (%)</text><text x="248" y="213" text-anchor="middle">Months</text>';
  for (const [key, color, dash] of [...series].reverse()) {
    const path = state.selected[key].map((v,i) => i ? `H${xAt(i)}V${yAt(v)}` : `M56 ${yAt(v)}`).join("");
    svg += `<path d="${path}" fill="none" stroke="${color}" stroke-width="2.4" stroke-dasharray="${dash || "none"}"/>`;
  }
  chart.innerHTML = svg + '<g id="crosshair"></g>';
  readMonth(state.time);
}

function readMonth(index) {
  state.time = clamp(index, 0, months.length - 1);
  const i = state.time;
  const x = xAt(i);
  const v = state.selected;
  byId("crosshair").innerHTML = `<path d="M${x} 7V176" stroke="#475569" stroke-dasharray="3 3"/>` +
    series.map(([key, color]) => `<circle cx="${x}" cy="${yAt(v[key][i])}" r="4.4" fill="${color}" stroke="#FFFFFF" stroke-width="1.5"/>`).join("");
  const values = [`Month ${months[i]}`, `Guided: ${v.guided[i].toFixed(1)}%`, `Standard: ${v.standard[i].toFixed(1)}%`,
    `HR ${v.hr}`, `p = ${v.p}`, `Wild-type: ${v.reference[i].toFixed(1)}%`, `95% CI (HR) ${v.ci.join("–")}`];
  byId("readout").innerHTML = values.map(s => `<span>${s}</span>`).join(" · ");
  chart.setAttribute("aria-valuenow", months[i]);
  chart.setAttribute("aria-valuetext", values.join(", "));
}

function pointToMonth(event) {
  const bounds = chart.getBoundingClientRect();
  const index = Math.round(((event.clientX - bounds.left) * 460 / bounds.width - 56) / 77);
  if (index !== state.time) readMonth(index);
}
chart.onpointermove = chart.onpointerdown = pointToMonth;
chart.onkeydown = event => {
  const i = state.time;
  const next = { ArrowLeft: i - 1, ArrowDown: i - 1, ArrowRight: i + 1, ArrowUp: i + 1, Home: 0, End: 5 }[event.key];
  if (next === undefined) return;
  event.preventDefault();
  readMonth(next);
};

// DailyMed references describe the example drugs, not the synthetic model.
const labels = {
  Olaparib: "741ff3e3-dc1a-45a6-84e5-2481b27131aa",
  Lecanemab: "9d1ff786-e577-410a-a273-c4d7d0e4e975",
  Clopidogrel: "de8b0b67-eb25-4684-83b5-7ad785314227",
  Ticagrelor: "f7b3f443-e83d-4bf2-0e96-023448fed9a8",
  Evolocumab: "cd61e902-166d-4aa6-9f3c-a18c1008d07e",
  Rosuvastatin: "cc9c9664-2601-4dff-843b-1e96f6c8a70a",
  Ezetimibe: "174e45e0-45bb-48b7-9e60-8f6cfc1d22bb",
  Warfarin: "1244c338-9140-425a-bf2a-9da6b4ac0287",
  Ondansetron: "9558d296-8edd-4aa1-875a-6247f9a8374d"
};

function simulate(gene, { age, weight, egfr, zygosity }) {
  const wild = zygosity === "Wild-Type";
  const homo = zygosity === "Homozygous";
  const warnings = [];
  let drug, dose, reason;
  switch (gene) {
    case "BRCA1":
    case "BRCA2":
      drug = "Olaparib";
      if (wild || egfr <= 30) {
        dose = "Withheld";
        reason = wild ? "The modeled BRCA indication is absent in this scenario." : "The renal input falls below the modeled dosing range.";
      } else {
        const reduced = egfr <= 50;
        dose = reduced ? "400 mg/day" : "600 mg/day";
        reason = reduced ? "Renal scenario cap at eGFR 31–50. The model uses 200 mg twice daily instead of 300 mg twice daily."
          : "Maintenance scenario at eGFR above 50. Two 300 mg doses per day.";
      }
      warnings.push("Olaparib dosing requires creatinine clearance. The eGFR slider cannot establish the correct dose.");
      break;
    case "APOE":
      drug = "Lecanemab";
      dose = `${weight * 10} mg/2wk`;
      reason = `Initial infusion model at 10 mg/kg × ${weight} kg every two weeks. The APOE scenario changes risk assessment only.`;
      warnings.push(homo ? "The assumed ε4/ε4 scenario carries greater risk of amyloid-related imaging abnormalities (ARIA)." :
        "ARIA risk requires clinical and MRI assessment. This model assumes confirmed amyloid pathology.");
      break;
    case "CYP2C19":
      drug = wild ? "Clopidogrel" : "Ticagrelor";
      dose = wild ? "75 mg/day" : "180 mg/day";
      reason = wild ? "The post-PCI example assumes normal metabolism and a 75 mg maintenance dose once daily."
        : `${homo ? "*2/*2 poor" : "*1/*2 intermediate"} metabolism scenario. Ticagrelor replaces clopidogrel at 90 mg twice daily during the first year after acute coronary syndrome.`;
      if (homo) warnings.push("Clopidogrel boxed warning for poor metabolizers with two loss-of-function alleles.");
      warnings.push("Bleeding risk, interactions and contraindications require separate assessment.");
      break;
    case "LDLR":
    case "PCSK9":
      if (!wild) {
        drug = "Evolocumab";
        dose = homo && gene === "LDLR" ? "Withheld" : "140 mg/2wk";
        reason = dose === "Withheld" ? "The homozygous familial hypercholesterolemia scenario requires a separate protocol."
          : "The hyperlipidemia scenario uses a fixed injection every two weeks, independent of weight.";
        warnings.push("Confirm the lipid phenotype and prior therapy before assessing eligibility.");
        break;
      }
      // The wild-type comparison uses the same lipid control as MTHFR.
      // fall through
    case "MTHFR":
    case "SLCO1B1": {
      const alternative = gene === "SLCO1B1" && homo;
      drug = alternative ? "Ezetimibe" : "Rosuvastatin";
      dose = alternative || egfr >= 30 ? "10 mg/day" : "5 mg/day";
      reason = alternative ? "The statin intolerance scenario switches to a fixed 10 mg daily comparator."
        : egfr < 30 ? "The severe renal impairment scenario halves the 10 mg starting example to 5 mg daily."
          : "The hyperlipidemia comparator uses 10 mg once daily. The case classification alone does not set the dose.";
      warnings.push("Review renal function, drug interactions and prior muscle symptoms.");
      break;
    }
    case "VKORC1":
      drug = "Warfarin";
      dose = "Withheld";
      reason = "The model lacks a CYP2C9 result, an INR target and serial INR measurements.";
      warnings.push("VKORC1 alone cannot determine a safe anticoagulant dose.");
      break;
    case "TP53":
    case "PALB2":
    case "DPYD":
      drug = "Ondansetron";
      dose = "16 mg/day";
      reason = "Supportive care example after moderately emetogenic chemotherapy. Two 8 mg doses on day two, independent of genotype.";
      warnings.push(gene === "DPYD" ? "This example cannot determine a fluoropyrimidine dose." : "An uncertain variant cannot direct cancer treatment.");
      break;
  }
  if (egfr < 45) warnings.push("Low eGFR below 45 triggers renal review.");
  if (age >= 75 || weight < 60) warnings.push("Age or low body weight triggers an additional safety review.");
  const auc = dose === "Withheld" ? null :
    Math.round(100 + (age - 52) * 0.25 + (72 - weight) * 0.35 + (90 - egfr) * 0.4 + (homo ? 5 : wild ? -5 : 0));
  return { drug, dose, reason, aucPercentOfTarget: auc, warnings,
    reference: "https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=" + labels[drug] };
}

const units = { age: "yrs", weight: "kg", egfr: "mL/min" };
function updateDose() {
  const inputs = { zygosity: state.zygosity };
  for (const [key, unit] of Object.entries(units)) {
    const input = byId(key);
    inputs[key] = input.valueAsNumber;
    const value = input.value + " " + unit;
    write(key + "-value", value);
    input.setAttribute("aria-valuetext", value);
  }
  const result = simulate(state.selected.gene, inputs);
  state.simulation = { inputs, units, result };
  const auc = result.aucPercentOfTarget;
  write("drug", result.drug);
  write("dose", result.dose);
  write("reason", result.reason);
  write("auc", auc === null ? "Unavailable" : auc + "%");
  byId("auc").classList.toggle("caution", auc === null || auc < 80 || auc > 120);
  write("warning", result.warnings.join(" "));
  byId("source").href = result.reference;
}
for (const key of Object.keys(units)) byId(key).oninput = updateDose;
byId("zygosity").onclick = event => {
  const choice = event.target.closest("button");
  if (!choice) return;
  state.zygosity = choice.textContent;
  for (const button of byId("zygosity").children) button.setAttribute("aria-pressed", button === choice);
  updateDose();
};

function report() {
  return {
    notice: "Synthetic training case. Not validated for diagnosis or prescribing. Review status, classifications, outcomes and exposure estimates are illustrative.",
    caseId, assembly, sequencing: { meanDepth: 30.4, q30Percent: 99.82, flaggedLoci: variants.length, turnaroundHours: 72 },
    variant: state.selected, curveMonths: months, inspectedMonth: months[state.time],
    simulation: state.simulation
  };
}

let toastTimer;
byId("export").onclick = () => {
  const blob = new Blob([JSON.stringify(report(), null, 2) + "\n"], { type: "application/json" });
  const link = document.createElement("a");
  link.href = URL.createObjectURL(blob);
  link.download = `HelixBio-${caseId}-${state.selected.gene}.json`;
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
  clearTimeout(toastTimer);
  write("toast", `${state.selected.gene} · JSON report download started`);
  toastTimer = setTimeout(() => write("toast", ""), 3200);
};

const nav = byId("nav");
const menu = byId("menu");
const inspector = byId("inspector");
function toggleNav(open) {
  nav.classList.toggle("open", open);
  menu.setAttribute("aria-expanded", open);
  if (open) nav.firstElementChild.focus();
}
menu.onclick = () => toggleNav(!nav.classList.contains("open"));
nav.addEventListener("focusout", event => {
  if (event.relatedTarget && !nav.contains(event.relatedTarget) && event.relatedTarget !== menu) toggleNav(false);
});
document.addEventListener("click", e => { if (!menu.contains(e.target)) toggleNav(false); });
document.addEventListener("keydown", e => {
  if (e.key === "Escape" && nav.classList.contains("open")) {
    toggleNav(false);
    menu.focus();
  }
});
const anchors = [...nav.children].map(a => [a, document.querySelector(a.hash)]);
nav.addEventListener("click", event => {
  if (event.target.closest("a")?.hash === "#variant-cohort") inspector.scrollTop = 0;
});
function currentSection() {
  const atEnd = window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2;
  // With a tall viewport, the bottom of the inspector can be reached before
  // the simulator heading reaches the top of the page.
  const atDose = inspector.scrollTop > 0 && inspector.getBoundingClientRect().top <= 110 &&
    inspector.scrollTop + inspector.clientHeight >= inspector.scrollHeight - 1;
  let active = anchors.filter(([, el]) => el.getBoundingClientRect().top <= 110).pop() || anchors[0];
  if (atDose) active = anchors[2];
  if (atEnd) active = anchors.at(-1);
  for (const [link] of anchors) {
    if (link === active[0]) link.setAttribute("aria-current", "location");
    else link.removeAttribute("aria-current");
  }
}
window.addEventListener("scroll", currentSection, { passive: true });
window.addEventListener("resize", currentSection);
inspector.addEventListener("scroll", currentSection, { passive: true });

// Project a helical ladder into CSS pixels. The backing store uses device
// pixels, but labels, pointer coordinates and hit areas share one coordinate space.
const canvas = byId("helix");
const ctx = canvas.getContext("2d");
const grid = document.createElement("canvas");
const reduced = matchMedia("(prefers-reduced-motion: reduce)");
const colors = { blue: "#1D4ED8", ink: "#0F172A", green: "#059669", silver: "#CBD5E1",
  slate: "#64748B", white: "#FFFFFF", rule: "#E2E8F0", tint: "#F1F5F9" };
const tau = Math.PI * 2;
let width = 0, height = 0, ratio = 1;
let phase = 0, pitch = 0, yaw = 0, orbit = 0;
let desiredPitch = 0, desiredYaw = 0;
let playing = !reduced.matches, visible = true, frame = 0, previous = 0;
let targets = [], hover = null, drag = null;

function stroke(context, a, b, color, size) {
  context.strokeStyle = color;
  context.lineWidth = size;
  context.beginPath();
  context.moveTo(a.x, a.y);
  context.lineTo(b.x, b.y);
  context.stroke();
}

function circle(point, radius, color, ring = 0) {
  ctx.beginPath();
  ctx.arc(point.x, point.y, radius, 0, tau);
  if (ring) {
    ctx.strokeStyle = color;
    ctx.lineWidth = ring;
    ctx.stroke();
  } else {
    ctx.fillStyle = color;
    ctx.fill();
  }
}

function resizeHelix() {
  const rect = canvas.getBoundingClientRect();
  width = rect.width;
  height = rect.height;
  ratio = window.devicePixelRatio || 1;
  grid.width = canvas.width = Math.round(width * ratio);
  grid.height = canvas.height = Math.round(height * ratio);
  ctx.setTransform(ratio, 0, 0, ratio, 0, 0);
  ctx.lineCap = "round";
  const g = grid.getContext("2d");
  g.scale(ratio, ratio);
  const spacing = width < 480 ? 24 : 32;
  for (let x = width / 2 % spacing; x < width; x += spacing) {
    stroke(g, {x, y: 0}, {x, y: height}, colors.tint, 1);
  }
  for (let y = height / 2 % spacing; y < height; y += spacing) {
    stroke(g, {x: 0, y}, {x: width, y}, colors.tint, 1);
  }
  for (let x = width / 2 % (spacing * 3); x < width; x += spacing * 3) {
    for (let y = height / 2 % (spacing * 3); y < height; y += spacing * 3) {
      stroke(g, {x: x - 3, y}, {x: x + 3, y}, colors.rule, 1);
      stroke(g, {x, y: y - 3}, {x, y: y + 3}, colors.rule, 1);
    }
  }
  // Edge ticks and fixed registration marks stay still while the specimen moves.
  for (let i = 0; i < width; i += 10) {
    const len = i % 50 ? 3 : 7;
    stroke(g, {x: i, y: 0}, {x: i, y: len}, colors.rule, 1);
    stroke(g, {x: i, y: height}, {x: i, y: height - len}, colors.rule, 1);
  }
  invalidateHelix();
}

function drawHelix() {
  if (!width || !height) return;
  ctx.clearRect(0, 0, width, height);
  ctx.drawImage(grid, 0, 0, width, height);
  const small = width < 480;
  const radius = Math.min(height * .245, width * .127);
  const scale = clamp(width / 715, .56, 1.15);
  const twist = 3.15 * tau;
  const lean = -.135 + pitch;
  const azimuth = clamp(.24 + yaw + orbit, -.48, .48);
  const sinA = Math.sin(azimuth), cosA = Math.cos(azimuth);
  const sinL = Math.sin(lean), cosL = Math.cos(lean);
  const span = width * .92;
  const count = small ? 40 : 56;
  const shapes = [];
  const backbone = [colors.blue, colors.ink];

  function project(t, strand) {
    const theta = t * twist + phase + strand * Math.PI - .97;
    const axial = (t - .5) * span;
    const y = Math.cos(theta) * radius;
    const z = Math.sin(theta) * radius;
    const x = axial * cosA + z * sinA;
    const depth = z * cosA - axial * sinA;
    const perspective = width * 2.6 / (width * 2.6 - depth);
    return {
      x: width / 2 + (x * cosL - y * sinL) * perspective,
      y: height / 2 + (x * sinL + y * cosL) * perspective,
      depth, light: (z / radius + 1) / 2
    };
  }
  function segment(a, b, color, size, alpha) {
    shapes.push({ a, b, depth: (a.depth + b.depth) / 2, color, size, alpha });
  }
  function bead(a, color, size) {
    shapes.push({ a, depth: a.depth + 1, color, size, alpha: .55 + .45 * a.light });
  }
  function mix(a, b, t) {
    return { x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t,
      depth: a.depth + (b.depth - a.depth) * t, light: a.light + (b.light - a.light) * t };
  }

  // Quarter intervals keep the phosphate tracks smooth. Split each rung
  // around its hydrogen bonds so its far side can pass behind another turn.
  let last;
  for (let i = 0; i <= count * 4; i++) {
    const t = i / (count * 4);
    const pair = [project(t, 0), project(t, 1)];
    pair.forEach((point, side) => {
      const size = (3.7 + point.light * 2.6) * scale;
      if (last) segment(last[side], point, backbone[side], size, .46 + .54 * point.light);
      if (i % 4 === 0) bead(point, backbone[side], size * 1.13);
    });
    if (i % 4 === 0) {
      const [a,b] = pair;
      const left = mix(a,b,.46), right = mix(a,b,.54);
      const tone = [colors.green, colors.blue, colors.silver, colors.blue, colors.green][i / 4 % 5];
      const flip = i % 8 === 0;
      segment(a, left, flip ? tone : colors.silver, 3.4 * scale, .86);
      segment(right, b, flip ? colors.silver : tone, 3.4 * scale, .86);
      segment(left, right, colors.silver, 1.5 * scale, .95);
      bead(left, flip ? tone : colors.silver, 2.45 * scale);
      bead(right, flip ? colors.silver : tone, 2.45 * scale);
    }
    last = pair;
  }
  shapes.sort((a,b) => a.depth - b.depth);
  for (const shape of shapes) {
    const { a, b, color, size, alpha } = shape;
    ctx.globalAlpha = alpha;
    if (b) stroke(ctx, a, b, color, size);
    else {
      circle(a, size, color);
      if (size > 2.8) {
        ctx.globalAlpha = alpha * .55;
        circle({x: a.x - size * .28, y: a.y - size * .33}, size * .25, colors.white);
      }
    }
  }
  ctx.globalAlpha = 1;
  // Each label has its own horizontal slot and alternates above/below
  // the molecule. Pick the same base across all orientations.
  ctx.font = `600 ${small ? 11 : 13}px "IBM Plex Mono", monospace`;
  ctx.textAlign = "center";
  ctx.textBaseline = "middle";
  targets = loci.map((v,i) => {
    const t = [.143, .375, .625, .857][i];
    const point = project(Math.round(count * t) / count, i % 2);
    const w = Math.min(ctx.measureText(v.gene).width + (small ? 18 : 28), width * .42);
    const h = small ? 25 : 29;
    const x = clamp(width * t, w / 2 + 5, width - w / 2 - 5);
    const offset = small ? 26 : 34;
    const y = i % 2 ? height - offset : offset;
    return { v, point, x, y, w, h };
  });
  for (const {v, point, x, y} of targets) {
    ctx.setLineDash([3, 3]);
    stroke(ctx, {x,y}, point, v === state.selected ? colors.blue : colors.slate, 1.2);
  }
  ctx.setLineDash([]);
  for (const {v, point, x, y, w, h} of targets) {
    const active = v === state.selected;
    const accent = active || hover === v ? colors.blue : colors.ink;
    const r = (small ? 9 : 12) + (active ? 2 : 0);
    circle(point, r, colors.white);
    circle(point, r, accent, 1.5);
    circle(point, r * .51, accent);
    for (const side of [-1, 1]) {
      stroke(ctx, {x: point.x + side * (r - 2), y: point.y}, {x: point.x + side * (r + 4), y: point.y}, accent, 1.5);
      stroke(ctx, {x: point.x, y: point.y + side * (r - 2)}, {x: point.x, y: point.y + side * (r + 4)}, accent, 1.5);
    }
    ctx.beginPath();
    ctx.roundRect(x - w/2, y - h/2, w, h, h/2);
    ctx.fillStyle = active ? colors.blue : colors.white;
    ctx.fill();
    ctx.strokeStyle = active || hover === v ? colors.blue : colors.silver;
    ctx.lineWidth = 1.5;
    ctx.stroke();
    ctx.fillStyle = active ? colors.white : accent;
    ctx.fillText(v.gene, x, y + .5);
  }
}

function animate(now) {
  frame = 0;
  if (!visible || document.hidden) return;
  const dt = previous ? Math.min(50, now - previous) : 16;
  previous = now;
  const ease = reduced.matches ? 1 : 1 - Math.exp(-dt / 100);
  pitch += (desiredPitch - pitch) * ease;
  yaw += (desiredYaw - yaw) * ease;
  const rotating = playing && !drag && !hover;
  if (rotating) phase = (phase + dt * .00028) % tau;
  drawHelix();
  if (rotating || Math.abs(desiredPitch - pitch) + Math.abs(desiredYaw - yaw) > .0001) invalidateHelix();
  else previous = 0;
}
function invalidateHelix() {
  if (!frame && visible && !document.hidden) frame = requestAnimationFrame(animate);
}
function setMotion(value) {
  playing = value;
  byId("motion").innerHTML = glyph(playing ? "pause" : "play") + (playing ? "Pause" : "Play");
  invalidateHelix();
}
function hit(x, y) {
  const label = targets.find(t => Math.abs(x - t.x) <= t.w / 2 + 4 && Math.abs(y - t.y) <= t.h / 2 + 6);
  if (label) return label.v;
  let nearest, distance = 22;
  for (const target of targets) {
    const d = Math.hypot(x - target.point.x, y - target.point.y);
    if (d < distance) {
      nearest = target.v;
      distance = d;
    }
  }
  return nearest;
}
function clearPointer() {
  drag = hover = null;
  desiredPitch = desiredYaw = 0;
  canvas.style.cursor = "grab";
  invalidateHelix();
}
canvas.onpointerdown = e => {
  if (!e.isPrimary || e.button !== 0) return;
  canvas.setPointerCapture(e.pointerId);
  drag = { x: e.offsetX, y: e.offsetY, phase, orbit, v: hit(e.offsetX, e.offsetY), moved: false };
};
canvas.onpointermove = e => {
  if (!e.isPrimary) return;
  const x = e.offsetX, y = e.offsetY;
  if (drag) {
    const dx = x - drag.x, dy = y - drag.y;
    if (Math.hypot(dx, dy) > 4) drag.moved = true;
    if (drag.moved) {
      orbit = clamp(drag.orbit + dx / width * 1.15, -.75, .38);
      phase = drag.phase + dy / height * tau + dx / width * Math.PI;
      hover = null;
      canvas.style.cursor = "grabbing";
    }
  } else {
    hover = hit(x, y);
    canvas.style.cursor = hover ? "pointer" : "grab";
    if (!hover && e.pointerType === "mouse") {
      desiredPitch = (y / height - .5) * .14;
      desiredYaw = (x / width - .5) * .32;
    }
  }
  invalidateHelix();
};
canvas.onpointerup = e => {
  if (!drag || !e.isPrimary) return;
  const chosen = drag.moved ? null : drag.v;
  clearPointer();
  if (chosen) inspect(chosen, true);
};
canvas.onpointercancel = clearPointer;
canvas.onpointerleave = () => { if (!drag) clearPointer(); };
canvas.onkeydown = event => {
  switch (event.key) {
    case "ArrowLeft": orbit = clamp(orbit - .08, -.75, .38); break;
    case "ArrowRight": orbit = clamp(orbit + .08, -.75, .38); break;
    case "ArrowDown": phase += .2; break;
    case "ArrowUp": phase -= .2; break;
    case " ": setMotion(!playing); break;
    default: return;
  }
  event.preventDefault();
  invalidateHelix();
};
byId("motion").onclick = () => setMotion(!playing);
byId("reset-view").onclick = () => {
  phase = pitch = yaw = orbit = 0;
  clearPointer();
};
reduced.addEventListener("change", () => setMotion(!reduced.matches));
document.addEventListener("visibilitychange", invalidateHelix);
new ResizeObserver(resizeHelix).observe(canvas);
window.addEventListener("resize", () => { if (ratio !== devicePixelRatio) resizeHelix(); });
new IntersectionObserver(([entry]) => {
  visible = entry.isIntersecting;
  if (visible) invalidateHelix();
}).observe(canvas);
document.fonts.ready.then(invalidateHelix);

filterTable();
inspect(state.selected);
currentSection();
setMotion(playing);
