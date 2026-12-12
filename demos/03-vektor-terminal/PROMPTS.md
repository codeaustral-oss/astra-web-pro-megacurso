# PROMPTS · VEKTOR TERMINAL

Prompts exactos usados con **GPT-6.3 Astra High** para construir esta demo · Prompts exatos usados com **GPT-6.3 Astra High** para construir esta demo.

## Cómo ejecutarlos · Como executar

```bash
cd demos/03-vektor-terminal
# Guarda el bloque del Prompt 1 en /tmp/p1.md · salve o bloco do Prompt 1 em /tmp/p1.md
../../scripts/run-astra-high workspace-write < /tmp/p1.md
# Después del QA, igual con el Prompt 2 · depois do QA, o mesmo com o Prompt 2
../../scripts/run-astra-high workspace-write < /tmp/p2.md
```

`run-astra-high` llama a `codex exec --model gpt-6.3-astra -c model_reasoning_effort="high" --sandbox workspace-write` con la sesión de ChatGPT (sin API keys) · usa a sessão do ChatGPT (sem API keys).

Flujo del curso · Fluxo do curso:

1. **Prompt 1** construye el producto completo (Astra High lee `skills/impeccable` y escribe `index.html`, `styles.css`, `app.js`).
2. **QA visual real**: Playwright + Chrome (`channel="chrome"`, `chromium_sandbox=True`) a 1440×900 y 390×844, interacciones reales, consola, overflow.
3. **Prompt 2** corrige solo los hallazgos concretos de esa auditoría (nunca "hazlo más bonito").
4. **Pulido humano final** de cada píxel contra `DESIGN.md` (ver la sección *Pulido final* de `DESIGN.md`).

---

## Prompt 1 · Construcción — Español (usado tal cual en la sesión)

````text
Actúa como Principal Frontend Engineer de un producto fintech institucional. Construye en ESTE directorio (03-vektor-terminal) una app web estática de producción, cero dependencias, sin build: `index.html`, `styles.css`, `app.js` (vanilla JS, ES2020, sin librerías, sin CDNs, sin fuentes remotas). Todo en español neutro. Antes de escribir, lee `../../skills/impeccable/SKILL.md`, `../../skills/impeccable/reference/craft-floor.md` y `../../skills/impeccable/reference/mode-operate.md` y cúmplelos.

PRODUCTO: VEKTOR TERMINAL — consola institucional multi-activo de trading y riesgo para el desk "Macro Fund I". Modo impeccable: OPERATE. Debe leerse, con el nombre tapado, como un producto real de su categoría (Bloomberg con la limpieza de Linear), no como un disfraz de terminal.

FUENTES (ya descargadas, autoalojadas): copia TAL CUAL el contenido de `./assets/fonts/fonts-snippet.css` al inicio de `styles.css` (rutas `./assets/fonts/...`). Familias: `IBM Plex Sans` (UI, 400/500/600) y `JetBrains Mono` (solo números, precios, tickers, horas). Todo número usa `font-variant-numeric: tabular-nums` y alineación a la derecha en tablas.

TOKENS (CSS custom properties en `:root[data-theme="dark"]` y `:root[data-theme="light"]`):
- Oscuro: --bg #0A0D12; --panel #0E1219; --panel-2 #121823; --line #1C2330; --line-strong #263042; --text #E6EAF0; --text-2 #9AA4B2; --text-3 #6B7686; --up #10B981; --down #EF4444; --accent #10B981; --warn #F59E0B; --focus #3B82F6.
- Claro ("daylight trading"): --bg #F6F7F9; --panel #FFFFFF; --panel-2 #F0F2F5; --line #E1E5EB; --line-strong #CBD2DC; --text #0D1117; --text-2 #4B5563; --text-3 #6B7280; --up #059669; --down #DC2626; --warn #B45309; --focus #2563EB.
- Radios: 4px controles, 6px paneles. Sin sombras decorativas; la estructura se dibuja con hairlines de 1px. Escala tipográfica: 11 / 12 / 13 (base UI) / 15 / 20 / 28px; line-height 1.35 en UI. Espaciado en múltiplos de 4 (4, 8, 12, 16, 24).
- Tema: botón real en la barra superior (iconos SVG sol/luna autorados, stroke 1.5), `aria-pressed`, persiste en localStorage, valor inicial desde `prefers-color-scheme`. Al cambiar tema, TODOS los canvas se redibujan leyendo las variables CSS (getComputedStyle). Transición de color 160ms.
- Tematiza también selección (`::selection`), caret, scrollbars finos, anillos de foco (2px --focus, offset 2px).

LAYOUT DESKTOP (1440×900), alto mínimo 100vh, el primer viewport ya muestra gráfico + libro + ticket:
1. Barra superior 48px, hairline inferior: logotipo SVG (marca geométrica de vector + "VEKTOR" 600, letter-spacing 0.08em), navegación de áreas como enlaces ancla (Mercados · Cartera · Riesgo · Blotter) con estado activo según scroll (IntersectionObserver), a la derecha: estado de mercado (punto verde + "Mercados abiertos"), reloj UTC en vivo hh:mm:ss en mono, nombre del desk "Macro Fund I", botón de tema.
2. Cinta de cotizaciones 32px bajo la barra: los 4 instrumentos con último precio y % de cambio coloreado; clic selecciona el instrumento. Sin animación de marquesina.
3. Banda de KPIs del fondo (fila, no tarjetas): NAV, P&L del día (con signo y color), Exposición bruta, Exposición neta, VaR 95% 1D, Margen usado. Cada valor en mono 20px, etiqueta 11px --text-3. Se actualizan en vivo.
4. Rejilla principal `grid-template-columns: minmax(0,1fr) 360px`, paneles separados por hairlines:
   - Izquierda: PANEL GRÁFICO. Cabecera: pestañas de instrumento (BTC-USD / NVDA / ETH-USD / XAU-USD) como tablist accesible con flechas; precio último grande 28px mono + cambio absoluto y % + O/H/L del día; control segmentado de temporalidad (15M / 1H / 4H / 1D); leyenda MA20 (color --warn) y MA50 (color #8B5CF6 oscuro / #7C3AED claro). Canvas de 440px de alto.
   - Derecha: LIBRO DE ÓRDENES (12 asks arriba en rojo, spread + precio medio al centro, 12 bids abajo en verde; columnas Precio / Tamaño / Total acumulado; barras de profundidad horizontales proporcionales al acumulado con 14% de opacidad, ancladas a la derecha). Se actualiza con cada tick. Clic en un nivel → rellena el precio límite del ticket. Debajo, el TICKET DE ORDEN.
5. Debajo del gráfico: TABLA DE POSICIONES (Instrumento, Lado, Cantidad, Precio medio, Último, Valor de mercado, P&L no realizado $ y %, Peso %, botón "Cerrar"), cabeceras ordenables por clic con aria-sort, fila de totales. Luego pestaña/secciones "Órdenes vivas" (límites pendientes con botón Cancelar) y BLOTTER de ejecuciones (hora, instrumento, lado, cantidad, precio, estado).
6. Sección RIESGO a ancho completo: SIMULADOR DE ESTRÉS. Izquierda (360px): sliders reales `<input type=range>` estilizados: "Shock de volatilidad" 0%…+200% (paso 5) y "Desplazamiento de tasas" −150…+300 pb (paso 5), valores en mono en vivo, 3 escenarios predefinidos como botones (GFC 2008: vol +180%, tasas −100 pb · Covid 2020: vol +140%, tasas −150 pb · Shock de tasas 2022: vol +45%, tasas +275 pb) y "Restablecer". Métricas en vivo: VaR 95% 1D estresado, Expected Shortfall 97.5%, P&L estresado del escenario, Drawdown P5 a 60 días, con delta vs base. Tabla compacta de contribución al riesgo por activo con barra horizontal fina. Derecha: CANVAS "abanico de equity" 320px de alto: 40 días de NAV histórico (línea sólida) + 60 días proyectados con bandas de percentiles P5–P95 (relleno 10%) y P25–P75 (relleno 22%) y mediana punteada, eje Y en $M, línea vertical "Hoy". Se redibuja instantáneamente en cada `input` del slider con una transición suave (interpola valores 180ms con easing exponencial).

GRÁFICO DE VELAS (firma técnica, 60fps):
- Datos: PRNG determinista (mulberry32 con semilla por instrumento+temporalidad), random walk log-normal con volatilidad realista por activo. 180 velas por temporalidad. Precios base: BTC-USD 97 420, NVDA 142.80, ETH-USD 3 640, XAU-USD 2 655.40. Decimales: BTC/ETH 2, NVDA 2, XAU 2. Volumen plausible por activo.
- Render: canvas HiDPI (devicePixelRatio, ResizeObserver), un único bucle requestAnimationFrame que solo redibuja cuando hay cambios (dirty flag). Velas con cuerpo y mecha en --up/--down (cuerpo hueco no; relleno sólido), volumen en el 20% inferior con 35% opacidad, MA20 y MA50, rejilla horizontal hairline, eje de precios a la derecha (6 marcas "bonitas"), eje temporal abajo con formato según temporalidad, etiqueta del último precio en el eje derecho con fondo del color de la última vela y línea punteada horizontal.
- Interacción: crosshair suave con líneas punteadas, etiqueta de precio en el eje Y y de fecha/hora en el eje X, tooltip flotante (O, H, L, C, Vol, cambio %) que se reubica para no salirse del canvas; arrastrar para desplazar, rueda/pinch para zoom (40–180 velas visibles), doble clic para resetear; teclado: flechas mueven el cursor de vela con foco en el canvas (tabindex=0, aria-label descriptivo actualizado).
- Feed en vivo: cada 450ms un tick (random walk con micro-volatilidad) actualiza la última vela (close/high/low/vol), el libro, la cinta, el ticket, las posiciones, KPIs y VaR. Cada 24 ticks se abre una vela nueva. El precio parpadea brevemente en verde/rojo (fondo 12% opacidad, 400ms) al subir/bajar. Pausar el feed cuando `document.hidden`.

TICKET DE ORDEN (funcional de verdad):
- Control segmentado Comprar/Vender (verde/rojo cuando está activo), segmentado Mercado/Límite, campo Cantidad (number, step según activo: BTC 0.01, ETH 0.1, NVDA 1, XAU 1 oz), campo Precio límite (deshabilitado en Mercado, mostrando "Mejor ask/bid"), botones rápidos de tamaño (25% / 50% / 100% del poder de compra), resumen: Nocional estimado, Comisión (2 pb), Impacto en VaR (+/−), Poder de compra restante. Botón primario "Comprar BTC-USD" / "Vender BTC-USD" con el color del lado.
- Validación: cantidad > 0; nocional ≤ poder de compra (efectivo 4 850 000 USD inicial + margen 2x); mensajes de error inline que nombran problema y solución ("Supera el poder de compra en $X. Reduce la cantidad a ≤ Y.").
- Mercado: ejecuta inmediatamente al mejor ask (compra) / mejor bid (venta), con slippage de 1 nivel si la cantidad supera el tamaño del primer nivel. Límite: queda en "Órdenes vivas" y se ejecuta automáticamente cuando el precio cruza; Cancelar funciona.
- Toda ejecución actualiza la posición (precio medio ponderado, cierres parciales con P&L realizado acumulado en KPIs, inversión de lado), el blotter, el efectivo, KPIs, VaR y el simulador de estrés. Toast discreto abajo a la derecha (aria-live="polite") "Ejecutado · Compra 0.50 BTC-USD @ 97 431.20". "Cerrar" en la tabla envía una orden de mercado opuesta.

CARTERA INICIAL: BTC-USD largo 4.20 @ 91 850; NVDA largo 6 500 @ 128.40; ETH-USD corto 120 @ 3 812; XAU-USD largo 900 oz @ 2 588. Efectivo 4 850 000.

MODELO DE RIESGO (documenta las fórmulas en comentarios):
- Volatilidades anuales base: BTC 55%, ETH 70%, NVDA 48%, XAU 15%. Correlaciones: BTC-ETH 0.85, BTC-NVDA 0.35, ETH-NVDA 0.32, XAU con todos 0.05.
- VaR paramétrico 95% 1D = 1.645 · sqrt(wᵀΣw) / sqrt(252) sobre valores de mercado con signo. ES 97.5% ≈ 2.338/1.645 · VaR-ish (usa factor normal 2.338 σ).
- Estrés: vols × (1 + shock); correlaciones de cripto/equity suben hacia 0.9 con el shock (interpola). Sensibilidad por +100 pb: NVDA −7%, BTC −9%, ETH −11%, XAU −3%; y por cada +100% de shock de vol: BTC −12%, ETH −15%, NVDA −8%, XAU +4%. P&L estresado = Σ valor · sensibilidades.
- Abanico: proyección log-normal de NAV con σ de cartera estresada y deriva 6% anual; percentiles por fórmula cerrada (z = ±1.645, ±0.674), no Monte Carlo.

RESPONSIVE 390×844: una sola columna; KPIs en rejilla de 2 columnas; cinta con scroll horizontal propio; nav superior colapsa a logotipo + tema + reloj; gráfico 300px; libro de órdenes con 8 niveles por lado; tablas dentro de contenedor `overflow-x:auto` propio con la primera columna sticky. CERO desbordamiento horizontal de la página (`html,body{overflow-x:clip}` solo como red, el layout debe caber de verdad con `min-width:0`).

PROHIBIDO (impeccable): eyebrows/kickers sobre títulos, rejillas de tarjetas icono+título+texto, texto con gradiente, emojis o glifos Unicode como iconos (solo SVG inline autorados, stroke 1.5 consistente), glassmorphism, sombras de halo, barras de color en un solo lado de cajas redondeadas, números de sección 01/02, sparklines decorativos. Los títulos de panel son etiquetas de 12px 600 --text-2 dentro de la cabecera del panel (son nombres de panel, no eyebrows sobre otro título).

CALIDAD: cero errores de consola, accesibilidad (landmarks, labels en todos los inputs, tablist con aria, foco visible, `prefers-reduced-motion` desactiva parpadeos/transiciones del abanico), `<meta name=viewport>`, `<title>`, favicon SVG inline como data URI, meta description. Código organizado en módulos dentro de `app.js` (estado, datos, chart, book, ticket, portfolio, risk, theme) con un solo store y funciones `render*`. Al terminar, verifica con `node --check app.js` y revisa que no haya rutas absolutas.
Expón `window.VEKTOR = { state, placeOrder, setInstrument, setTimeframe, setStress }` para QA automatizado.
````

## Prompt 1 · Construção — Português (versão equivalente para a turma BR)

````text
Atue como Principal Frontend Engineer de um produto fintech institucional. Construa NESTE diretório (03-vektor-terminal) um app web estático de produção, zero dependências, sem build: `index.html`, `styles.css`, `app.js` (JS vanilla, ES2020, sem bibliotecas, sem CDNs, sem fontes remotas). Interface em espanhol neutro (para a versão brasileira, troque toda a copy para português). Antes de escrever, leia `../../skills/impeccable/SKILL.md`, `../../skills/impeccable/reference/craft-floor.md` e `../../skills/impeccable/reference/mode-operate.md` e cumpra-os.

PRODUTO: VEKTOR TERMINAL — console institucional multiativo de trading e risco para o desk "Macro Fund I". Modo impeccable: OPERATE. Com o nome coberto, deve parecer um produto real da categoria (Bloomberg com a limpeza do Linear), não uma fantasia de terminal.

FONTES (já baixadas, auto-hospedadas): copie EXATAMENTE o conteúdo de `./assets/fonts/fonts-snippet.css` no início de `styles.css` (caminhos `./assets/fonts/...`). Famílias: `IBM Plex Sans` (UI, 400/500/600) e `JetBrains Mono` (apenas números, preços, tickers, horários). Todo número usa `font-variant-numeric: tabular-nums` e alinhamento à direita nas tabelas.

TOKENS (CSS custom properties em `:root[data-theme="dark"]` e `:root[data-theme="light"]`):
- Escuro: --bg #0A0D12; --panel #0E1219; --panel-2 #121823; --line #1C2330; --line-strong #263042; --text #E6EAF0; --text-2 #9AA4B2; --text-3 #6B7686; --up #10B981; --down #EF4444; --accent #10B981; --warn #F59E0B; --focus #3B82F6.
- Claro ("daylight trading"): --bg #F6F7F9; --panel #FFFFFF; --panel-2 #F0F2F5; --line #E1E5EB; --line-strong #CBD2DC; --text #0D1117; --text-2 #4B5563; --text-3 #6B7280; --up #059669; --down #DC2626; --warn #B45309; --focus #2563EB.
- Raios: 4px controles, 6px painéis. Sem sombras decorativas; a estrutura é desenhada com hairlines de 1px. Escala tipográfica: 11 / 12 / 13 (base UI) / 15 / 20 / 28px; line-height 1.35 na UI. Espaçamento em múltiplos de 4.
- Tema: botão real na barra superior (ícones SVG sol/lua autorais, stroke 1.5), `aria-pressed`, persiste em localStorage, valor inicial por `prefers-color-scheme`. Ao trocar o tema, TODOS os canvas são redesenhados lendo as variáveis CSS. Transição de cor 160ms.
- Tematize também seleção, caret, scrollbars finos e anéis de foco (2px --focus, offset 2px).

LAYOUT DESKTOP (1440×900), o primeiro viewport já mostra gráfico + book + boleta:
1. Barra superior 48px: logotipo SVG (marca geométrica de vetor + "VEKTOR"), navegação por âncoras (Mercados · Carteira · Risco · Blotter) com estado ativo por scroll (IntersectionObserver), à direita: status de mercado, relógio UTC ao vivo em mono, nome do desk, botão de tema.
2. Faixa de cotações 32px: os 4 instrumentos com último preço e variação % colorida; clique seleciona o instrumento. Sem marquee.
3. Faixa de KPIs do fundo (linha, não cards): NAV, P&L do dia, Exposição bruta, Exposição líquida, VaR 95% 1D, Margem usada. Valores em mono 20px, rótulo 11px. Atualizam ao vivo.
4. Grade principal `grid-template-columns: minmax(0,1fr) 360px`, painéis separados por hairlines:
   - Esquerda: PAINEL GRÁFICO. Cabeçalho: abas de instrumento (BTC-USD / NVDA / ETH-USD / XAU-USD) como tablist acessível com setas; último preço 28px mono + variação absoluta e % + O/H/L do dia; controle segmentado de timeframe (15M / 1H / 4H / 1D); legenda MA20 e MA50. Canvas de 440px de altura.
   - Direita: BOOK DE OFERTAS (12 asks em vermelho, spread + preço médio no centro, 12 bids em verde; colunas Preço / Tamanho / Total acumulado; barras de profundidade proporcionais ao acumulado com 14% de opacidade, ancoradas à direita). Atualiza a cada tick. Clique em um nível → preenche o preço limite da boleta. Abaixo, a BOLETA DE ORDEM.
5. Abaixo do gráfico: TABELA DE POSIÇÕES (Instrumento, Lado, Quantidade, Preço médio, Último, Valor de mercado, P&L não realizado $ e %, Peso %, botão "Fechar"), cabeçalhos ordenáveis com aria-sort, linha de totais. Depois "Ordens vivas" (limites pendentes com Cancelar) e BLOTTER de execuções.
6. Seção RISCO em largura total: SIMULADOR DE ESTRESSE. Esquerda (360px): sliders reais `<input type=range>` estilizados: "Choque de volatilidade" 0%…+200% e "Deslocamento de juros" −150…+300 bp, valores ao vivo em mono, 3 cenários pré-definidos (GFC 2008: vol +180%, juros −100 bp · Covid 2020: vol +140%, juros −150 bp · Choque de juros 2022: vol +45%, juros +275 bp) e "Restaurar". Métricas ao vivo: VaR 95% 1D estressado, Expected Shortfall 97.5%, P&L estressado, Drawdown P5 em 60 dias, com delta vs base. Tabela de contribuição ao risco por ativo. Direita: CANVAS "leque de equity" de 320px: 40 dias de NAV histórico + 60 dias projetados com bandas de percentis P5–P95 e P25–P75 e mediana tracejada, eixo Y em $M, linha "Hoje". Redesenha instantaneamente a cada `input` do slider com transição suave de 180ms (easing exponencial).

GRÁFICO DE CANDLES (assinatura técnica, 60fps): PRNG determinístico (mulberry32 por instrumento+timeframe), random walk log-normal com volatilidade realista; 180 candles por timeframe. Preços base: BTC-USD 97 420, NVDA 142.80, ETH-USD 3 640, XAU-USD 2 655.40. Canvas HiDPI (devicePixelRatio, ResizeObserver), um único loop requestAnimationFrame com dirty flag. Candles em --up/--down, volume nos 20% inferiores, MA20 e MA50, grade hairline, eixo de preços à direita, eixo de tempo embaixo, etiqueta do último preço no eixo com linha tracejada. Crosshair suave com etiquetas nos eixos e tooltip (O, H, L, C, Vol, %) que nunca sai do canvas; arrastar para deslocar, roda/pinça para zoom (40–180 candles), duplo clique para resetar; setas do teclado movem o cursor com foco no canvas. Feed ao vivo: tick a cada 450ms atualiza o último candle, book, faixa, boleta, posições, KPIs e VaR; a cada 24 ticks abre um candle novo; o preço pisca verde/vermelho 400ms. Pausar com `document.hidden`.

BOLETA (funcional de verdade): segmentado Comprar/Vender, segmentado Mercado/Limite, Quantidade (step por ativo), Preço limite, botões 25% / 50% / 100% do poder de compra, resumo (Nocional, Comissão 2 bp, Impacto no VaR, Poder de compra restante), botão primário "Comprar BTC-USD" / "Vender BTC-USD". Validação inline que nomeia problema e solução. Mercado executa no melhor ask/bid com slippage de 1 nível se exceder o primeiro nível; Limite fica em "Ordens vivas" e executa quando o preço cruza; Cancelar funciona. Toda execução atualiza posição (preço médio ponderado, fechamentos parciais com P&L realizado, inversão de lado), blotter, caixa, KPIs, VaR e simulador. Toast discreto (aria-live). "Fechar" envia ordem a mercado oposta.

CARTEIRA INICIAL: BTC-USD comprado 4.20 @ 91 850; NVDA comprado 6 500 @ 128.40; ETH-USD vendido 120 @ 3 812; XAU-USD comprado 900 oz @ 2 588. Caixa 4 850 000.

MODELO DE RISCO (documente as fórmulas): vols anuais BTC 55%, ETH 70%, NVDA 48%, XAU 15%; correlações BTC-ETH 0.85, BTC-NVDA 0.35, ETH-NVDA 0.32, XAU 0.05. VaR paramétrico 95% 1D = 1.645 · sqrt(wᵀΣw) / sqrt(252); ES 97.5% com fator 2.338σ. Estresse: vols × (1 + choque), correlações cripto/equity sobem para 0.9 com o choque; sensibilidades por +100 bp: NVDA −7%, BTC −9%, ETH −11%, XAU −3%; por +100% de choque de vol: BTC −12%, ETH −15%, NVDA −8%, XAU +4%. Leque: projeção log-normal com σ estressado e drift 6% a.a., percentis em forma fechada.

RESPONSIVO 390×844: uma coluna; KPIs em 2 colunas; faixa com scroll horizontal próprio; gráfico 300px; book com 8 níveis por lado; tabelas em contêiner `overflow-x:auto` próprio com primeira coluna sticky. ZERO overflow horizontal da página.

PROIBIDO (impeccable): eyebrows/kickers acima de títulos, grades de cards ícone+título+texto, texto com gradiente, emojis ou glifos Unicode como ícones (apenas SVG inline autorais), glassmorphism, halos, barras coloridas em um só lado de caixas arredondadas, números de seção 01/02, sparklines decorativos.

QUALIDADE: zero erros de console, acessibilidade (landmarks, labels, tablist com aria, foco visível, `prefers-reduced-motion`), meta viewport, title, favicon SVG data URI, meta description. Código em módulos dentro de `app.js` (estado, dados, chart, book, boleta, carteira, risco, tema) com um único store. Exponha `window.VEKTOR = { state, placeOrder, setInstrument, setTimeframe, setStress }` para QA. Ao terminar, rode `node --check app.js` e confirme que não há caminhos absolutos.
````

---

## Prompt 2 · Refinamiento tras QA — Español (versión equivalente)

````text
Iteración 2 (refinamiento tras QA visual con Playwright a 1440×900 y 390×844). Antes de editar, vuelve a leer `../../skills/impeccable/reference/craft-floor.md`. Edita solo `index.html`, `styles.css` y `app.js` de este directorio; conserva toda la funcionalidad, el copy en español y la API `window.VEKTOR`.

Hallazgos de la auditoría a corregir:
1. Identidad: el mundo del producto es obsidiana (#0A0D12). El tema inicial debe ser SIEMPRE oscuro, salvo que exista una preferencia guardada en localStorage (el claro "daylight" sigue a un clic). Elimina la dependencia de `prefers-color-scheme` para el valor inicial.
2. Alineación tipográfica de tablas: en las celdas con texto en IBM Plex Sans (Lado: "Largo/Corto", "Compra", "Ejecutada", botones "Cerrar") la línea base queda ~2px por debajo de las celdas en JetBrains Mono. Alinea ópticamente todas las celdas (`vertical-align: middle`, `line-height` fijo de 16px y `text-box: trim-both cap alphabetic` como mejora progresiva) para que todas las filas compartan la misma altura de versal.
3. Columna derecha: bajo el ticket queda un vacío mientras la columna izquierda muestra Posiciones/Órdenes vivas/Blotter. Haz el ticket `position: sticky; top: 12px` en desktop (≥1101px) para que acompañe al operador al recorrer las tablas. Para que el sticky no invada el simulador de estrés, cierra el contenedor `.workspace` antes de la sección `#riesgo` y dale al panel de riesgo sus propios márgenes (`margin: 0 var(--pad) 12px`). En móvil, sin sticky.
4. Cabecera: haz la barra superior (48px) `position: sticky; top: 0; z-index: 20` con fondo sólido `var(--bg)` y hairline, para que navegación, reloj y botón de tema estén siempre a mano; ajusta el sticky del ticket a `top: 60px`. Da al botón de tema un área táctil de 32×32px con borde hairline y hover.
5. Libro de órdenes: las barras de profundidad en el tema claro pesan demasiado y compiten con los precios. Usa 10% de opacidad en claro y 16% en oscuro, y garantiza contraste ≥4.5:1 del precio sobre la barra.
6. Toast: abajo a la derecha con margen de 16px, ancho máx. 360px; en móvil a ancho completo con margen de 12px, sin tapar nunca el botón de enviar orden.
Al terminar: `node --check app.js` y confirma que no hay desbordamiento horizontal a 390px (layout real con `min-width: 0`).
````

## Prompt 2 · Refinamento após QA — Português (usado tal cual na sessão)

````text
Iteração 2 (refinamento após QA visual com Playwright a 1440×900 e 390×844). Antes de editar, releia `../../skills/impeccable/reference/craft-floor.md`. Edite apenas `index.html`, `styles.css` e `app.js` deste diretório; preserve toda a funcionalidade, a copy em espanhol e a API `window.VEKTOR`.

Achados da auditoria a corrigir:
1. Identidade: o mundo do produto é obsidiana (#0A0D12). O tema inicial deve ser SEMPRE escuro, a menos que exista preferência salva em localStorage (o claro "daylight" continua a um clique). Remova a dependência de `prefers-color-scheme` para o valor inicial.
2. Alinhamento tipográfico das tabelas: nas células com texto em IBM Plex Sans (Lado: "Largo/Corto", "Compra", "Ejecutada", botões "Cerrar") a linha de base fica ~2px abaixo das células em JetBrains Mono. Alinhe ópticamente todas as células (`vertical-align: middle`, `line-height` fixo de 16px e `text-box: trim-both cap alphabetic` como melhoria progressiva) para que todas as linhas compartilhem a mesma altura de versalete.
3. Coluna direita: abaixo da boleta sobra um vazio enquanto a coluna esquerda mostra Posições/Ordens vivas/Blotter. Torne a boleta `position: sticky; top: 12px` no desktop (≥1101px) para que acompanhe o operador ao rolar pelas tabelas. Para que o sticky não invada o simulador de estresse, feche o contêiner `.workspace` antes da seção `#riesgo` e dê ao painel de risco suas próprias margens (`margin: 0 var(--pad) 12px`). No mobile, sem sticky.
4. Cabeçalho: torne a barra superior (48px) `position: sticky; top: 0; z-index: 20` com fundo sólido `var(--bg)` e hairline, para que navegação, relógio e o botão de tema fiquem sempre acessíveis; ajuste o sticky da boleta para `top: 60px`. Dê ao botão de tema uma área de toque de 32×32px com borda hairline e hover.
5. Livro de ofertas: as barras de profundidade no tema claro estão pesadas demais e competem com os preços. Use 10% de opacidade no claro e 16% no escuro, e garanta que o texto de preço tenha contraste ≥4.5:1 sobre a barra.
6. Toast: posicione-o no canto inferior direito com margem de 16px, largura máx. 360px, e no mobile em largura total com margem de 12px; que nunca cubra o botão de enviar ordem (desloque-o acima da área do botão no mobile se necessário).
Ao terminar: `node --check app.js` e confirme que não há overflow horizontal a 390px (layout real com `min-width: 0`).
````

---

## Prompt 3 · Crítica impeccable (ES / PT)

````text
Lee ../../skills/impeccable/SKILL.md y reference/critique.md. Haz una crítica impeccable de esta demo con capturas reales a 1440×900 y 390×844: puntúa jerarquía, ritmo, contraste, estados, coherencia del mundo visual y cobertura del brief. Lista solo hallazgos accionables con selector CSS y valor exacto propuesto; no edites archivos.
````

````text
Leia ../../skills/impeccable/SKILL.md e reference/critique.md. Faça uma crítica impeccable desta demo com capturas reais em 1440×900 e 390×844: pontue hierarquia, ritmo, contraste, estados, coerência do mundo visual e cobertura do brief. Liste apenas achados acionáveis com seletor CSS e valor exato proposto; não edite arquivos.
````
