# PROMPTS — HelixBio Clinical Genomics Workbench (`07-helix-bio`)

Prompts utilizados con **GPT-6.3 Astra High** (`run-astra-high workspace-write`) + el skill **`impeccable`** para diseñar, construir y auditar este producto clínico de genómica.

---

## Prompt Principal (Español — ES)

```text
Actúa como Principal Product Designer y Staff Frontend Engineer aplicando el skill `impeccable` (modo Operate + Persuade).
Construye una aplicación web estática de producción sin dependencias externas (`index.html`, `styles.css`, `app.js`) para **HelixBio — Clinical Genomics Workbench**, una plataforma de genómica clínica con estética de laboratorio suizo diurno de máxima precisión.

Dirección visual obligatoria:
- Mundo visual: claridad clínica suiza en luz diurna médica — fondo porcelana `#F8F9FB`, superficies `#FFFFFF`, tinta grafito quirúrgico `#0F172A`, azul cobalto de precisión `#1D4ED8`, esmeralda clínico `#059669`, líneas divisorias `1px` `#E2E8F0`. Cero estética oscura sci-fi.
- Tipografía: `Bricolage Grotesque` (titulares), `IBM Plex Sans` (UI y texto clínico), `IBM Plex Mono` (coordenadas genómicas, HGVS, frecuencias alélicas, dosis y métricas con `tabular-nums`).
- Reglas estrictas anti-slop: CERO eyebrows/kickers sobre titulares, CERO cuadrículas genéricas de tarjetas con íconos, CERO texto con degradado, CERO emojis (solo SVGs inline propios de trazo `1.5px`), CERO barras laterales de color en cajas o filas, contraste WCAG AA verificado y CERO overflow horizontal en `1440px` y `390px`.

Ingeniería e interactividad requerida:
1. Visualizador 3D proyectado en `<canvas>` a 60fps de una doble hélice de ADN con paralaje interactivo al movimiento del cursor, arrastre para rotar y loci clínicos clickeables directamente sobre la hélice (`BRCA1`, `APOE`, `CYP2C19`, `LDLR`) que sincronizan con toda la mesa de trabajo.
2. Dashboard en vivo de variantes genómicas (12 variantes clínicas reales con notación HGVS, rsID, AF gnomAD, CADD, DP y VAF) con filtrado en tiempo real por patogenicidad (`All`, `Pathogenic`, `VUS`, `Benign`), filtro por panel clínico, búsqueda instantánea por gen/HGVS y ordenamiento de columnas.
3. Panel lateral sticky de evidencia clínica al seleccionar cualquier variante: criterios ACMG, ClinVar, interpretación molecular, curva interactiva SVG de Kaplan-Meier / respuesta de biomarcador (protocolo estándar vs. guiado por genotipo vs. cohorte de referencia) con tooltip interactivo por mes, y simulador en vivo de protocolo de dosificación (edad, peso, eGFR, diplotipo) que recalcula dosis diaria, reducción de riesgo y alertas clínicas.
4. Acción real de exportación de reporte clínico JSON y banda suiza de validación analítica sin tarjetas genéricas.
```

---

## Prompt Principal (Português — PT)

```text
Atue como Principal Product Designer e Staff Frontend Engineer aplicando o skill `impeccable` (modo Operate + Persuade).
Construa uma aplicação web estática de produção sem dependências externas (`index.html`, `styles.css`, `app.js`) para o **HelixBio — Clinical Genomics Workbench**, uma plataforma de genômica clínica com estética de laboratório suíço diurno de altíssima precisão.

Direção visual obrigatória:
- Mundo visual: clareza clínica suíça em luz diurna médica — fundo porcelana `#F8F9FB`, superfícies `#FFFFFF`, tinta grafite cirúrgica `#0F172A`, azul cobalto de precisão `#1D4ED8`, esmeralda clínico `#059669`, linhas divisórias `1px` `#E2E8F0`. Zero estética escura sci-fi.
- Tipografia: `Bricolage Grotesque` (títulos), `IBM Plex Sans` (UI e texto clínico), `IBM Plex Mono` (coordenadas genômicas, HGVS, frequências alélicas, doses e métricas com `tabular-nums`).
- Regras estritas anti-slop: ZERO eyebrows/kickers acima de títulos, ZERO grades genéricas de cards com ícones, ZERO texto com gradiente, ZERO emojis (apenas SVGs inline autorais com traço `1.5px`), ZERO barras laterais coloridas em caixas ou linhas, contraste WCAG AA validado e ZERO overflow horizontal em `1440px` e `390px`.

Engenharia e interatividade obrigatória:
1. Visualizador 3D projetado em `<canvas>` a 60fps de dupla hélice de DNA com paralaxe ao movimento do mouse, arraste para rotacionar e loci clínicos clicáveis diretamente na hélice (`BRCA1`, `APOE`, `CYP2C19`, `LDLR`) sincronizados com todo o workbench.
2. Painel ao vivo de variantes genômicas (12 variantes clínicas reais com notação HGVS, rsID, AF gnomAD, CADD, DP e VAF) com filtro em tempo real por patogenicidade (`All`, `Pathogenic`, `VUS`, `Benign`), filtro por painel clínico, busca instantânea por gene/HGVS e ordenação de colunas.
3. Painel lateral sticky de evidência clínica ao clicar em qualquer variante: critérios ACMG, ClinVar, interpretação molecular, curva SVG interativa de Kaplan-Meier / resposta de biomarcador (protocolo padrão vs. guiado por genótipo vs. coorte de referência) com tooltip interativo por mês, e simulador ao vivo de protocolo de dosagem (idade, peso, eGFR, diplótipo) recalculando dose diária, redução de risco e alertas clínicos.
4. Ação real de exportação de relatório clínico JSON e faixa suíça de validação analítica sem cards genéricos.
```
