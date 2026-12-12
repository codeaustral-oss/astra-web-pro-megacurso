# CASA BRAVA — Prompts para GPT-6.3 Astra High

Modelo: **GPT-6.3 Astra** · razonamiento **high** · sandbox `workspace-write`, ejecutado dentro de este directorio:

```bash
cd demos/01-casa-brava
../../scripts/run-astra-high workspace-write < prompt.txt
```

Flujo: 1) prompt de generación (abajo) → 2) Astra entrega `index.html`, `styles.css`, `app.js` → 3) QA visual con Playwright (Chrome con sandbox, 1440×900 y 390×844, full-page) → 4) prompts de iteración basados en lo que muestran las capturas → 5) re-QA.

## 1. Prompt de generación — Español (ES)

```text
Actúa como director de diseño y creative technologist premiado (nivel Awwwards SOTD). Construye en ESTE directorio una web estática de producción, sin dependencias ni build: `index.html`, `styles.css`, `app.js` (JS vanilla, ES2020, sin frameworks ni CDNs de JS). Usa solo rutas relativas `./assets/hero-arch.jpg` y `./assets/courtyard.jpg` (ya existen: hero = casa brutalista de hormigón en voladizo sobre un acantilado al atardecer azul; courtyard = patio de hormigón visto y travertino con un olivo y un estanque negro). No crees ni modifiques nada fuera de este directorio.

PRODUCTO: CASA BRAVA — estudio de arquitectura brutalista (ficticio) en la costa de Valparaíso, Chile. Modo: Persuadir + Experiencia. El visitante es un cliente privado de alto patrimonio que evalúa encargar una casa. Idioma de la web: español neutro, tono sobrio, editorial, preciso (nada de marketing genérico).

MUNDO VISUAL (obligatorio):
- Travertino cálido `#EAE6DF` (fondo principal), hormigón crudo `#161614` (tinta y secciones oscuras), bronce en hilos finos `#8C6D46` (acentos 1px, nunca bloques). Derivados permitidos: travertino oscuro `#D9D3C8`, hormigón medio `#2A2926`, texto secundario `#5E5A52` sobre claro y `#B9B2A6` sobre oscuro (contraste ≥4.5:1).
- Tipografía (Google Fonts con preconnect + display=swap): `Cormorant Garamond` (display, 300/500, itálica para énfasis), `Space Grotesk` (UI y texto), `JetBrains Mono` SOLO para coordenadas, cotas, elevaciones, medidas y datos.
- Escala display máx. 6rem, tracking ≥ -0.04em, `text-wrap: balance` en títulos, cuerpo 65–75ch. Esquinas rectas (radio 0–2px). Rejilla de 12 columnas visible como líneas de 1px.

SECCIONES:
1. Header fijo minimal: logotipo tipográfico "CASA BRAVA" + navegación (Obra, Planos, Patio, Encargo) + botón "Solicitar encargo" que abre el cajón. Se compacta con fondo travertino translúcido al hacer scroll.
2. HERO a sangre completa (100svh) con PARALLAX MULTICAPA real: capa 1 la foto hero (translateY y scale sutil, más lenta), capa 2 líneas de rejilla arquitectónica SVG/CSS que se mueven a otra velocidad, capa 3 "telemetría de elevación" flotante en JetBrains Mono (ej. `33°02′47″S 71°37′11″W`, `ELEV. +42.80 m`, `VOLADIZO 9.60 m`, `AZIMUT 284°`) que deriva a otra velocidad y cuyos valores numéricos cambian suavemente según el progreso del scroll. Titular grande en Cormorant: "Hormigón que escucha al Pacífico." + una línea de apoyo + CTA primario "Solicitar encargo" y secundario "Ver planos". Un velo oscuro en degradado bajo el texto para contraste AA.
3. Manifiesto/obra: texto editorial asimétrico con 3–4 datos de proyecto en una ficha técnica tipo tabla (no tarjetas con iconos): Superficie 412 m², Voladizo 9,60 m, Hormigón visto encofrado de pino, Año 2026, etc.
4. INTERRUPTOR INTERACTIVO DE PLANOS (pieza estrella): tabs accesibles (`role="tablist"`, flechas de teclado) con `data-floor="planta-baja" | "nivel-acantilado" | "corte-solar"`: "Planta Baja", "Nivel Acantilado", "Corte Solar". Cada uno renderiza un SVG arquitectónico dibujado a mano en código (líneas de muro gruesas, cotas, norte, escala gráfica, trama de hormigón) con habitaciones como `<g>`/`<path>` interactivos (`data-room`, tabindex=0, role="button"). Al pasar o hacer clic/Enter en una habitación: se resalta en bronce y un panel lateral muestra nombre, dimensiones (ej. `7.20 × 5.40 m · 38.9 m²`), exposición solar (horas de sol + orientación, con una barra de luz mínima), y materiales. El "Corte Solar" es una sección vertical con el ángulo del sol de solsticio de invierno/verano dibujado, y un control para alternar Solsticio Invierno / Equinoccio / Solsticio Verano que mueve el rayo de sol. Transición entre planos con trazado SVG (stroke-dashoffset) y fundido.
5. PATIO con REVELADO DE CORTINA AL SCROLL: la foto `courtyard.jpg` se revela con `clip-path: inset()` que se abre desde el centro (como dos paneles de hormigón que se separan) ligado al progreso del scroll, con parallax interno de la imagen y una cita en Cormorant superpuesta.
6. Proceso de encargo en una línea de tiempo horizontal sobria (Lectura del sitio → Anteproyecto → Proyecto ejecutivo → Obra), no tarjetas iguales con iconos.
7. CAJÓN DE ENCARGO PRIVADO: panel lateral derecho (`<dialog>` o `aside` con focus trap, Escape cierra, overlay) con formulario: nombre, correo, ubicación del terreno, superficie aprox. (select), presupuesto (select en USD), plazo, mensaje. Validación inline con mensajes que nombran el problema y la solución, estado de envío ("Enviando…") y confirmación con número de expediente `CB-2026-XXXX`. Sin backend: simula.
8. Footer en hormigón oscuro con coordenadas y contacto.

CRAFT OBLIGATORIO:
- Parallax con UN solo bucle requestAnimationFrame, lectura de scroll pasiva, lerp para suavidad, solo transform/opacity/clip-path, `will-change` acotado. Sin jank.
- `prefers-reduced-motion: reduce`: desactiva parallax, deriva y cortina (estado final estático) y transiciones largas.
- PROHIBIDO: eyebrows/kickers (etiquetas pequeñas sobre títulos), numeración de secciones 01/02/03, rejillas de 3 tarjetas con iconos, texto con degradado, emojis o glifos Unicode como iconos (solo SVG inline de trazo consistente 1.25px), sombras duras, glassmorphism decorativo, barras de color en un solo lado de cajas.
- Cero errores de consola, cero imágenes rotas, cero overflow horizontal a 1440px y 390px. Responsive real a 390px (planos legibles: el panel de info pasa debajo del SVG; nav se vuelve botón de menú).
- Estados: hover, focus-visible (anillo bronce), disabled, loading, error. Tematiza `::selection`, `caret-color`, scrollbar, `font-variant-numeric: tabular-nums` en datos.
- HTML semántico, `alt` descriptivos, `lang="es"`, meta description, favicon SVG inline.

Al terminar, revisa tu propio código buscando errores de JS y overflow, y resume lo construido.
```

## 1. Prompt de geração — Português (PT)

```text
Atue como diretor de design e creative technologist premiado (nível Awwwards SOTD). Construa NESTE diretório um site estático de produção, sem dependências nem build: `index.html`, `styles.css`, `app.js` (JS vanilla ES2020, sem frameworks nem CDNs de JS). Use apenas caminhos relativos `./assets/hero-arch.jpg` e `./assets/courtyard.jpg` (já existem: hero = casa brutalista de concreto em balanço sobre um penhasco no entardecer azul; courtyard = pátio de concreto aparente e travertino com uma oliveira e um espelho d'água negro). Não crie nem modifique nada fora deste diretório.

PRODUTO: CASA BRAVA — estúdio de arquitetura brutalista (fictício) no litoral de Valparaíso, Chile. Modo: Persuadir + Experiência. O visitante é um cliente privado de alto patrimônio avaliando encomendar uma casa. Idioma do site: espanhol neutro, tom sóbrio, editorial, preciso (nada de marketing genérico).

MUNDO VISUAL (obrigatório):
- Travertino quente `#EAE6DF` (fundo principal), concreto cru `#161614` (tinta e seções escuras), bronze em filetes finos `#8C6D46` (acentos de 1px, nunca blocos). Derivados permitidos: travertino escuro `#D9D3C8`, concreto médio `#2A2926`, texto secundário `#5E5A52` sobre claro e `#B9B2A6` sobre escuro (contraste ≥4.5:1).
- Tipografia (Google Fonts com preconnect + display=swap): `Cormorant Garamond` (display, 300/500, itálico para ênfase), `Space Grotesk` (UI e texto), `JetBrains Mono` SOMENTE para coordenadas, cotas, elevações, medidas e dados.
- Escala display máx. 6rem, tracking ≥ -0.04em, `text-wrap: balance` nos títulos, corpo 65–75ch. Cantos retos (raio 0–2px). Grade de 12 colunas visível como linhas de 1px.

SEÇÕES:
1. Header fixo minimalista: logotipo tipográfico "CASA BRAVA" + navegação (Obra, Planos, Patio, Encargo) + botão "Solicitar encargo" que abre a gaveta. Compacta-se com fundo travertino translúcido ao rolar.
2. HERO em sangria total (100svh) com PARALLAX MULTICAMADA real: camada 1 a foto hero (translateY e scale sutil, mais lenta), camada 2 linhas de grade arquitetônica SVG/CSS em outra velocidade, camada 3 "telemetria de elevação" flutuante em JetBrains Mono (ex. `33°02′47″S 71°37′11″W`, `ELEV. +42.80 m`, `VOLADIZO 9.60 m`, `AZIMUT 284°`) que deriva em outra velocidade e cujos valores mudam suavemente com o progresso do scroll. Título grande em Cormorant: "Hormigón que escucha al Pacífico." + linha de apoio + CTA primário "Solicitar encargo" e secundário "Ver planos". Véu escuro em degradê sob o texto para contraste AA.
3. Manifesto/obra: texto editorial assimétrico com 3–4 dados do projeto em ficha técnica tipo tabela (não cards com ícones): Superfície 412 m², Balanço 9,60 m, Concreto aparente com fôrma de pinho, Ano 2026 etc.
4. SELETOR INTERATIVO DE PLANTAS (peça principal): abas acessíveis (`role="tablist"`, setas do teclado) com `data-floor="planta-baja" | "nivel-acantilado" | "corte-solar"`: "Planta Baja", "Nivel Acantilado", "Corte Solar". Cada uma renderiza um SVG arquitetônico desenhado em código (paredes grossas, cotas, norte, escala gráfica, hachura de concreto) com cômodos como `<g>`/`<path>` interativos (`data-room`, tabindex=0, role="button"). Ao passar ou clicar/Enter num cômodo: destaca em bronze e um painel lateral mostra nome, dimensões (ex. `7.20 × 5.40 m · 38.9 m²`), exposição solar (horas de sol + orientação, com uma barra de luz mínima) e materiais. O "Corte Solar" é uma seção vertical com o ângulo do sol nos solstícios desenhado, e um controle Solsticio Invierno / Equinoccio / Solsticio Verano que move o raio de sol. Transição entre plantas com traçado SVG (stroke-dashoffset) e fade.
5. PÁTIO com REVELAÇÃO DE CORTINA NO SCROLL: a foto `courtyard.jpg` se revela com `clip-path: inset()` abrindo do centro (como dois painéis de concreto se separando) ligada ao progresso do scroll, com parallax interno da imagem e uma citação em Cormorant sobreposta.
6. Processo de encomenda numa linha do tempo horizontal sóbria (Leitura do terreno → Anteprojeto → Projeto executivo → Obra), não cards iguais com ícones.
7. GAVETA DE ENCOMENDA PRIVADA: painel lateral direito (`<dialog>` ou `aside` com focus trap, Escape fecha, overlay) com formulário: nome, e-mail, localização do terreno, área aprox. (select), orçamento (select em USD), prazo, mensagem. Validação inline com mensagens que nomeiam o problema e a solução, estado de envio ("Enviando…") e confirmação com número de processo `CB-2026-XXXX`. Sem backend: simule.
8. Footer em concreto escuro com coordenadas e contato.

CRAFT OBRIGATÓRIO:
- Parallax com UM único loop requestAnimationFrame, leitura de scroll passiva, lerp para suavidade, apenas transform/opacity/clip-path, `will-change` restrito. Sem jank.
- `prefers-reduced-motion: reduce`: desativa parallax, deriva e cortina (estado final estático) e transições longas.
- PROIBIDO: eyebrows/kickers (rótulos pequenos sobre títulos), numeração de seções 01/02/03, grades de 3 cards com ícones, texto com degradê, emojis ou glifos Unicode como ícones (só SVG inline com traço consistente de 1.25px), sombras duras, glassmorphism decorativo, barras coloridas em um só lado de caixas.
- Zero erros de console, zero imagens quebradas, zero overflow horizontal em 1440px e 390px. Responsivo real em 390px (plantas legíveis: o painel de info vai para baixo do SVG; a nav vira botão de menu).
- Estados: hover, focus-visible (anel bronze), disabled, loading, error. Tematize `::selection`, `caret-color`, scrollbar, `font-variant-numeric: tabular-nums` nos dados.
- HTML semântico, `alt` descritivos, `lang="es"`, meta description, favicon SVG inline.

Ao terminar, revise seu próprio código procurando erros de JS e overflow, e resuma o que foi construído.
```

## 2. Prompts de iteración / iteração (tras la auditoría visual con `impeccable`)

Cada prompt nace de un defecto visto en una captura, no de una intuición.

### 2.1 Cortina del patio

**ES:**

```text
La cortina del patio se cierra al volver arriba y deja el patio en blanco en capturas full-page. Haz que la apertura sea de un solo sentido (latch al máximo alcanzado), manteniendo el parallax interno de la imagen.
```

**PT:**

```text
A cortina do pátio fecha ao voltar para cima e deixa o pátio em branco nas capturas full-page. Faça a abertura em um único sentido (latch no máximo alcançado), mantendo o parallax interno da imagem.
```

### 2.2 Etiqueta solar

**ES:**

```text
En el Corte Solar, la etiqueta del ángulo se duplica con las etiquetas estáticas 33.5°/80.4° y se superpone a la línea punteada. Elimina las estáticas y haz que la etiqueta dinámica acompañe al sol (radio 260 desde el origen 421,286) con la misma transición de 0.8s.
```

**PT:**

```text
No Corte Solar, a etiqueta do ângulo se duplica com as etiquetas estáticas 33.5°/80.4° e se sobrepõe à linha tracejada. Remova as estáticas e faça a etiqueta dinâmica acompanhar o sol (raio 260 a partir da origem 421,286) com a mesma transição de 0.8s.
```

### 2.3 Telemetría

**ES:**

```text
El halo radial oscuro detrás de 'VOLADIZO' se lee como una mancha en el cielo. Bájalo al 30% y acórtalo.
```

**PT:**

```text
O halo radial escuro atrás de 'VOLADIZO' parece uma mancha no céu. Reduza para 30% e encurte-o.
```

## 3. Lecciones para el curso / Lições para o curso

- **ES:** Fija el mundo visual con tokens exactos (hex, fuentes y pesos) y prohíbe explícitamente los patrones genéricos (eyebrows, rejillas de 3 tarjetas, texto con degradado, emojis). Astra High respeta las prohibiciones mejor que los adjetivos.

- **ES:** Nombra los hooks de datos (`data-floor`, `data-room`, `data-course`, `data-seat`). Hacen la pieza testeable y grabable.

- **ES:** El modelo no puede ver su propio render dentro del sandbox. La verificación con capturas reales es tuya y define la iteración.

- **PT:** Fixe o mundo visual com tokens exatos e proíba explicitamente os padrões genéricos. O Astra High respeita proibições melhor do que adjetivos.

- **PT:** Nomeie os hooks de dados. Isso torna a peça testável e gravável.

- **PT:** O modelo não vê o próprio render dentro do sandbox. A verificação com capturas reais é sua e define a iteração.
