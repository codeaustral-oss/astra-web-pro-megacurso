# KUROSHIO — Prompts para GPT-6.3 Astra High

Modelo: **GPT-6.3 Astra** · razonamiento **high** · sandbox `workspace-write`, ejecutado dentro de este directorio:

```bash
cd demos/02-kuroshio-omakase
../../scripts/run-astra-high workspace-write < prompt.txt
```

Flujo: 1) prompt de generación (abajo) → 2) Astra entrega `index.html`, `styles.css`, `app.js` → 3) QA visual con Playwright (Chrome con sandbox, 1440×900 y 390×844, full-page) → 4) prompts de iteración basados en lo que muestran las capturas → 5) re-QA.

## 1. Prompt de generación — Español (ES)

```text
Actúa como director de diseño y creative technologist premiado (nivel Awwwards SOTD). Construye en ESTE directorio una web estática de producción, sin dependencias ni build: `index.html`, `styles.css`, `app.js` (JS vanilla ES2020, sin frameworks ni CDNs de JS). Usa solo rutas relativas `./assets/hero-omakase.jpg` y `./assets/dish-kaiseki.jpg` (ya existen: hero = nigiri de otoro con corte en rejilla sobre plato de cerámica negra en una barra de hinoki clara, cocina oscura y humo detrás; dish = vieira sellada en espuma con aceite verde, vista cenital en cuenco de cerámica oscura sobre pizarra). No crees ni modifiques nada fuera de este directorio.

PRODUCTO: KUROSHIO — barra omakase neo-Kioto de 8 asientos (ficticia, con estrella Michelin) en Santiago de Chile, cocina de la corriente Kuroshio con pesca del Pacífico. Modo: Experiencia + Persuadir. El visitante quiere sentir la noche antes de reservar uno de los 8 asientos. Idioma: español neutro, voz contenida, sensorial y precisa.

MUNDO VISUAL (obligatorio):
- Tinta de sugi-ban carbonizado `#0B0B0D` (fondo), hinoki claro `#D8C3A5` (texto principal y madera), brillo ámbar de binchotan `#C9823E` (acento: estados activos, brasas, foco). Derivados: carbón `#16151A`, línea `#2A2620`, texto secundario `#A8998A` (contraste ≥4.5:1 sobre el fondo).
- Tipografía (Google Fonts con preconnect + display=swap): `Shippori Mincho` (display 500/700), `Plus Jakarta Sans` (texto/UI), `IBM Plex Mono` SOLO para datos (días de maduración, temperaturas, horarios, coordenadas, precios).
- Display máx. 6rem, tracking ≥ -0.04em, `text-wrap: balance`, cuerpo 65–75ch. Radios mínimos (0–4px) excepto la barra curva.

SECCIONES:
1. Header minimal fijo: logotipo "KUROSHIO" en Shippori + nav (Capítulos, Omakase, Barra, Reservar) + botón "Reservar asiento".
2. HERO capítulo de apertura (100svh) con PARALLAX por capítulos: `hero-omakase.jpg` con movimiento de profundidad (translate + scale suave ligado al scroll), velo de tinta, y un CANVAS de partículas de brasas/humo que ascienden (ámbar tenue, pocas, con deriva sinusoidal y fade; pausa cuando no es visible; respeta DPR; tope de 60fps). Titular: "Nueve tiempos. Ocho asientos. Una corriente." + línea de apoyo + CTA "Reservar asiento" y "Ver el omakase". Datos en IBM Plex Mono: `19:00 · 21:30`, `CLP 185.000`.
3. CAPÍTULOS narrativos ligados al scroll: 2–3 capítulos (El arroz, La brasa, La pesca) con texto editorial en columnas asimétricas; el capítulo de la brasa usa `dish-kaiseki.jpg` con parallax de profundidad (la imagen se desplaza a distinta velocidad que el texto y un leve revelado con clip-path). Una sola coreografía de movimiento coherente, no fundidos idénticos en cada sección.
4. LÍNEA DE TIEMPO INTERACTIVA DEL OMAKASE DE 9 TIEMPOS (pieza estrella): una línea horizontal (vertical/scroll-snap en móvil) con 9 nodos clicables (`data-course="1..9"`, botones accesibles, flechas de teclado). Tiempos de temporada de invierno austral, p.ej.: 1 Sakizuke (tomate de mar y yuzu), 2 Hassun, 3 Otsukuri de lenguado, 4 Vieira a la brasa (usa la foto dish), 5 Chawanmushi de erizo, 6 Nigiri de otoro (foto hero), 7 Kinmedai yakimono, 8 Shokuji (arroz con anguila), 9 Mizugashi (hojicha y caqui). Al seleccionar uno se muestra un panel con: nombre japonés + traducción, prefectura de origen del producto/técnica (ej. Ōma, Aomori; Hokkaidō), días de maduración (IBM Plex Mono, ej. `14 días`), maridaje de sake (nombre, prefectura, estilo junmai/ginjo, temperatura de servicio), y un RADAR DE SABOR en SVG de 5 ejes (Umami, Dulzor, Salinidad, Acidez, Ahumado) que se anima (interpolación de puntos) al cambiar de tiempo. Una barra de progreso de la noche marca el avance.
5. MOTOR REAL DE RESERVA DE LA BARRA DE HINOKI DE 8 ASIENTOS: 
   - Selector de fecha: tira de los próximos 14 días (cerrado lunes y martes, deshabilitados), 
   - Turno: 19:00 / 21:30 (radiogroup),
   - SVG de la barra de hinoki CURVA (arco de madera con veta sutil) con 8 asientos clicables (`data-seat="1..8"`, botones, aria-pressed) a lo largo del arco; algunos ya ocupados de forma determinista según fecha+turno (pseudoaleatorio con semilla), máx. 4 asientos por reserva, el chef dibujado como posición central detrás de la barra,
   - Opciones: restricciones/alergias (mariscos, gluten, lácteos, sin alcohol) como chips toggle y maridaje (Sin maridaje / Sake clásico CLP 75.000 / Sake de reserva CLP 120.000),
   - Resumen en vivo (fecha, turno, asientos, invitados, total en CLP con `tabular-nums`) y botón "Confirmar reserva" deshabilitado hasta que haya asientos; al confirmar, estado "Reservando…" y luego confirmación instantánea con código `KRS-XXXX`, asientos marcados como tuyos, y botón para nueva reserva. Persistencia en localStorage de las reservas hechas.
6. Footer: dirección, horarios, política de cancelación 48h.

CRAFT OBLIGATORIO:
- UN solo bucle requestAnimationFrame para parallax (lerp suave, solo transform/opacity/clip-path); canvas de partículas eficiente.
- `prefers-reduced-motion: reduce`: sin parallax, sin partículas (canvas oculto o estático), transiciones mínimas.
- PROHIBIDO: eyebrows/kickers sobre títulos, numeración de secciones 01/02/03 decorativa, rejillas de 3 tarjetas con iconos, texto con degradado, emojis o glifos Unicode como iconos (solo SVG inline de trazo consistente), sombras duras, glassmorphism decorativo, barras de color en un solo lado.
- Cero errores de consola, cero imágenes rotas, cero overflow horizontal a 1440px y 390px. Responsive real a 390px (la barra curva se adapta y los asientos tienen área táctil ≥44px).
- Estados completos: hover, focus-visible (anillo ámbar), disabled, ocupado, seleccionado, loading, error, éxito. Tematiza `::selection`, `caret-color`, scrollbar, `tabular-nums`.
- HTML semántico, `alt` descriptivos, `lang="es"`, meta description, favicon SVG inline, `aria-live` para el resumen de reserva.

Al terminar, revisa tu propio código buscando errores de JS y overflow, y resume lo construido.
```

## 1. Prompt de geração — Português (PT)

```text
Atue como diretor de design e creative technologist premiado (nível Awwwards SOTD). Construa NESTE diretório um site estático de produção, sem dependências nem build: `index.html`, `styles.css`, `app.js` (JS vanilla ES2020, sem frameworks nem CDNs de JS). Use apenas caminhos relativos `./assets/hero-omakase.jpg` e `./assets/dish-kaiseki.jpg` (já existem: hero = nigiri de otoro com corte em grade sobre prato de cerâmica negra num balcão de hinoki claro, cozinha escura e fumaça ao fundo; dish = vieira selada em espuma com azeite verde, vista zenital em tigela de cerâmica escura sobre ardósia). Não crie nem modifique nada fora deste diretório.

PRODUTO: KUROSHIO — balcão omakase neo-Kyoto de 8 lugares (fictício, com estrela Michelin) em Santiago do Chile, cozinha da corrente Kuroshio com pesca do Pacífico. Modo: Experiência + Persuadir. O visitante quer sentir a noite antes de reservar um dos 8 lugares. Idioma: espanhol neutro, voz contida, sensorial e precisa.

MUNDO VISUAL (obrigatório):
- Tinta de sugi-ban carbonizado `#0B0B0D` (fundo), hinoki claro `#D8C3A5` (texto principal e madeira), brilho âmbar de binchotan `#C9823E` (acento: estados ativos, brasas, foco). Derivados: carvão `#16151A`, linha `#2A2620`, texto secundário `#A8998A` (contraste ≥4.5:1 sobre o fundo).
- Tipografia (Google Fonts com preconnect + display=swap): `Shippori Mincho` (display 500/700), `Plus Jakarta Sans` (texto/UI), `IBM Plex Mono` SOMENTE para dados (dias de maturação, temperaturas, horários, coordenadas, preços).
- Display máx. 6rem, tracking ≥ -0.04em, `text-wrap: balance`, corpo 65–75ch. Raios mínimos (0–4px) exceto o balcão curvo.

SEÇÕES:
1. Header minimalista fixo: logotipo "KUROSHIO" em Shippori + nav (Capítulos, Omakase, Barra, Reservar) + botão "Reservar asiento".
2. HERO capítulo de abertura (100svh) com PARALLAX por capítulos: `hero-omakase.jpg` com movimento de profundidade (translate + scale suave ligado ao scroll), véu de tinta, e um CANVAS de partículas de brasas/fumaça subindo (âmbar tênue, poucas, com deriva senoidal e fade; pausa quando não visível; respeita DPR; teto de 60fps). Título: "Nueve tiempos. Ocho asientos. Una corriente." + linha de apoio + CTA "Reservar asiento" e "Ver el omakase". Dados em IBM Plex Mono: `19:00 · 21:30`, `CLP 185.000`.
3. CAPÍTULOS narrativos ligados ao scroll: 2–3 capítulos (El arroz, La brasa, La pesca) com texto editorial em colunas assimétricas; o capítulo da brasa usa `dish-kaiseki.jpg` com parallax de profundidade (a imagem se desloca em velocidade diferente do texto e uma leve revelação com clip-path). Uma única coreografia de movimento coerente, não fades idênticos em cada seção.
4. LINHA DO TEMPO INTERATIVA DO OMAKASE DE 9 TEMPOS (peça principal): uma linha horizontal (vertical/scroll-snap no mobile) com 9 nós clicáveis (`data-course="1..9"`, botões acessíveis, setas do teclado). Tempos da temporada de inverno austral, p.ex.: 1 Sakizuke (tomate do mar e yuzu), 2 Hassun, 3 Otsukuri de linguado, 4 Vieira na brasa (usa a foto dish), 5 Chawanmushi de ouriço, 6 Nigiri de otoro (foto hero), 7 Kinmedai yakimono, 8 Shokuji (arroz com enguia), 9 Mizugashi (hojicha e caqui). Ao selecionar um, mostra-se um painel com: nome japonês + tradução, prefeitura de origem do produto/técnica (ex. Ōma, Aomori; Hokkaidō), dias de maturação (IBM Plex Mono, ex. `14 días`), harmonização de saquê (nome, prefeitura, estilo junmai/ginjo, temperatura de serviço) e um RADAR DE SABOR em SVG de 5 eixos (Umami, Dulzor, Salinidad, Acidez, Ahumado) que se anima (interpolação de pontos) ao trocar de tempo. Uma barra de progresso da noite marca o avanço.
5. MOTOR REAL DE RESERVA DO BALCÃO DE HINOKI DE 8 LUGARES:
   - Seletor de data: faixa dos próximos 14 dias (fechado segunda e terça, desabilitados),
   - Turno: 19:00 / 21:30 (radiogroup),
   - SVG do balcão de hinoki CURVO (arco de madeira com veio sutil) com 8 lugares clicáveis (`data-seat="1..8"`, botões, aria-pressed) ao longo do arco; alguns já ocupados de forma determinística por data+turno (pseudoaleatório com semente), máx. 4 lugares por reserva, o chef desenhado como posição central atrás do balcão,
   - Opções: restrições/alergias (frutos do mar, glúten, laticínios, sem álcool) como chips toggle e harmonização (Sin maridaje / Sake clásico CLP 75.000 / Sake de reserva CLP 120.000),
   - Resumo ao vivo (data, turno, lugares, convidados, total em CLP com `tabular-nums`) e botão "Confirmar reserva" desabilitado até haver lugares; ao confirmar, estado "Reservando…" e depois confirmação instantânea com código `KRS-XXXX`, lugares marcados como seus, e botão para nova reserva. Persistência em localStorage das reservas feitas.
6. Footer: endereço, horários, política de cancelamento 48h.

CRAFT OBRIGATÓRIO:
- UM único loop requestAnimationFrame para o parallax (lerp suave, apenas transform/opacity/clip-path); canvas de partículas eficiente.
- `prefers-reduced-motion: reduce`: sem parallax, sem partículas (canvas oculto ou estático), transições mínimas.
- PROIBIDO: eyebrows/kickers sobre títulos, numeração de seções 01/02/03 decorativa, grades de 3 cards com ícones, texto com degradê, emojis ou glifos Unicode como ícones (só SVG inline de traço consistente), sombras duras, glassmorphism decorativo, barras coloridas em um só lado.
- Zero erros de console, zero imagens quebradas, zero overflow horizontal em 1440px e 390px. Responsivo real em 390px (o balcão curvo se adapta e os lugares têm área de toque ≥44px).
- Estados completos: hover, focus-visible (anel âmbar), disabled, ocupado, selecionado, loading, error, sucesso. Tematize `::selection`, `caret-color`, scrollbar, `tabular-nums`.
- HTML semântico, `alt` descritivos, `lang="es"`, meta description, favicon SVG inline, `aria-live` para o resumo da reserva.

Ao terminar, revise seu próprio código procurando erros de JS e overflow, e resuma o que foi construído.
```

## 2. Prompts de iteración / iteração (tras la auditoría visual con `impeccable`)

Cada prompt nace de un defecto visto en una captura, no de una intuición.

### 2.1 Barra de hinoki

**ES:**

```text
La barra en U se ve plana y caricaturesca, y el gorro de chef es un cliché. Redibuja la barra como un arco de círculo real (centro 180,−57; radios 161–187) con gradiente de hinoki, veta concéntrica, sombra suave desplazada y filos delantero/trasero; sustituye el gorro por la parrilla de binchotan con brasas que titilan; pon taburetes redondos en radio 210 y un servicio (bandeja + palillos) por asiento que se ilumina en ámbar al seleccionarlo.
```

**PT:**

```text
O balcão em U parece plano e caricato, e o chapéu de chef é um clichê. Redesenhe o balcão como um arco de círculo real (centro 180,−57; raios 161–187) com gradiente de hinoki, veio concêntrico, sombra suave deslocada e bordas frontal/traseira; troque o chapéu pela grelha de binchotan com brasas que piscam; coloque bancos redondos no raio 210 e um serviço (bandeja + hashis) por lugar que acende em âmbar ao ser selecionado.
```

### 2.2 Capítulos

**ES:**

```text
Solo hay dos capítulos y una foto fija. Añade 'La pesca', cierra cada capítulo con un dato medido en IBM Plex Mono, y haz que la foto sticky cambie por capítulo: arroz (zoom sobre el arroz del nigiri), brasa (vieira), pesca (otoro) con fundido, brillo y escala.
```

**PT:**

```text
Só há dois capítulos e uma foto fixa. Adicione 'La pesca', feche cada capítulo com um dado medido em IBM Plex Mono e faça a foto sticky trocar por capítulo: arroz (zoom no arroz do nigiri), brasa (vieira), pesca (otoro) com fade, brilho e escala.
```

### 2.3 Áreas táctiles

**ES:**

```text
En 390px los taburetes de 44px pisan los extremos de la barra. Calcula el radio de los asientos según el ancho real del contador para que nunca se solapen.
```

**PT:**

```text
Em 390px os bancos de 44px invadem as pontas do balcão. Calcule o raio dos lugares conforme a largura real do contador para que nunca se sobreponham.
```

## 3. Lecciones para el curso / Lições para o curso

- **ES:** Fija el mundo visual con tokens exactos (hex, fuentes y pesos) y prohíbe explícitamente los patrones genéricos (eyebrows, rejillas de 3 tarjetas, texto con degradado, emojis). Astra High respeta las prohibiciones mejor que los adjetivos.

- **ES:** Nombra los hooks de datos (`data-floor`, `data-room`, `data-course`, `data-seat`). Hacen la pieza testeable y grabable.

- **ES:** El modelo no puede ver su propio render dentro del sandbox. La verificación con capturas reales es tuya y define la iteración.

- **PT:** Fixe o mundo visual com tokens exatos e proíba explicitamente os padrões genéricos. O Astra High respeita proibições melhor do que adjetivos.

- **PT:** Nomeie os hooks de dados. Isso torna a peça testável e gravável.

- **PT:** O modelo não vê o próprio render dentro do sandbox. A verificação com capturas reais é sua e define a iteração.
