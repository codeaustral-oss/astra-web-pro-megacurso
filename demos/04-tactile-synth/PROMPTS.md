# PROMPTS · TACTILE LABS · SYNTH-01

Prompts exactos usados con **GPT-6.3 Astra High** para construir esta demo · Prompts exatos usados com **GPT-6.3 Astra High** para construir esta demo.

## Cómo ejecutarlos · Como executar

```bash
cd demos/04-tactile-synth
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
Actúa como Principal Creative Technologist (audio web + diseño industrial). Construye en ESTE directorio (04-tactile-synth) una landing de lanzamiento estática de producción, cero dependencias, sin build: `index.html`, `styles.css`, `app.js` (vanilla JS, ES2020, sin librerías, sin CDNs, sin fuentes remotas). Copy en español neutro, tono de fabricante de hardware: preciso, breve, con datos. Antes de escribir, lee `../../skills/impeccable/SKILL.md`, `../../skills/impeccable/reference/craft-floor.md` y `../../skills/impeccable/reference/mode-persuade.md` y cúmplelos.

PRODUCTO: TACTILE LABS · SYNTH-01 — sintetizador polifónico de bolsillo en aluminio mecanizado (espíritu Teenage Engineering / Dieter Rams). Precio de reserva 349 USD, envíos marzo 2027. Modo impeccable: PERSUADE + EXPERIENCE: el primer viewport hace la oferta comprensible y deseable con acción visible, y la prueba que solo este producto puede dar es: el visitante TOCA el sintetizador real en la página.

FUENTES (autoalojadas, ya descargadas): copia TAL CUAL `./assets/fonts/fonts-snippet.css` al inicio de `styles.css`. `Syne` (display 700/800, tracking −0.03em máximo −0.04em, display máx 6rem), `DM Sans` (texto 400/500, cuerpo 17px/1.55, medida 60–70ch), `JetBrains Mono` (solo valores, medidas, etiquetas de controles, notas, BPM).

TOKENS:
--alu #ECEAE4 (fondo estudio aluminio anodizado cálido) · --alu-2 #E2DFD7 (superficies secundarias) · --alu-line #CFCBC1 (hairlines) · --ink #141517 (panel negro mate / texto) · --ink-2 #1E2023 · --ink-3 #2A2C30 · --ink-text-2 #9C9A93 (texto secundario sobre negro, ≥4.5:1) · --text-2 #55534D (secundario sobre aluminio, ≥4.5:1) · --orange #FF4D00 (International Orange: acción primaria, LEDs, trazo OLED) · --cobalt #1D56E0 (cobalto anodizado: estados seleccionados, segundo acento) · --oled #0A0B0C. Radios: 2px controles, 10px chasis del panel, 50% knobs. Sombras solo físicas: offset vertical y blur suave (ej. `0 1px 0 rgba(255,255,255,.06) inset, 0 18px 40px -18px rgba(0,0,0,.45)`). Escala tipográfica: 12 / 14 / 17 / 22 / 34 / 56 / 96px. Espaciado base 8.

ESTRUCTURA:
1. NAV fija 64px sobre el hero (fondo transparente → --alu con hairline al pasar el hero): logotipo SVG autorado "TACTILE LABS" (marca: cuadrado con un knob circular), enlaces Tocar · Especificaciones · Reservar, y botón primario naranja "Reservar · 349 USD".
2. HERO CON SCROLL-SCRUB Y PARALLAX (la escena firma): sección de 300vh con escenario `position: sticky; top:0; height:100vh` sobre fondo --ink. La foto `./assets/hero-synth.jpg` (1344×756, aparato de aluminio sobre pizarra oscura) ocupa el escenario a sangre (object-fit: cover, object-position centrado en el aparato). Progreso p (0→1) calculado en un solo rAF con scroll pasivo y lerp suave (factor 0.12), escribiendo CSS custom properties `--p`:
   - p 0→0.35: la foto pasa de scale 1.18 y translateY 4% a scale 1.0; titular enorme "SYNTH-01" (Syne 800, clamp(64px, 11vw, 168px)… pero respeta display máx 6rem en mobile) y bajada "Polifonía de 8 voces en 412 gramos de aluminio." con precio y dos acciones: "Reservar · 349 USD" (naranja) y "Tócalo aquí" (secundario, borde). El texto se desplaza a distinta velocidad que la foto (parallax de profundidad: texto 1.6×, foto 0.4×) y se desvanece con blur(0→6px) al final de su tramo.
   - p 0.30→0.85: aparecen secuencialmente 4 callouts de especificación mecanizados (etiqueta en mono 12px sobre placa --ink-2 con hairline, línea guía SVG de 1px que se dibuja con stroke-dashoffset hacia un punto exacto del aparato con un pequeño anillo naranja): "OLED 2.4″ · 128×64 · osciloscopio en vivo" (apunta a la pantalla, ≈ x 29% y 42% de la imagen), "4 encoders de aluminio · 24 detents" (knobs ≈ x 63% y 28%), "16 teclas mecánicas · aftertouch" (teclado ≈ x 55% y 55%), "Chasis unibody 6061 · 18 mm" (borde ≈ x 30% y 74%). Las coordenadas se calculan en JS respecto al rect real de la imagen con object-fit cover, para que sigan apuntando correctamente en cualquier viewport. Cada callout tiene un pequeño desplazamiento parallax propio.
   - p 0.85→1: la foto se oscurece levemente y aparece una línea de transición hacia la sección de aluminio.
   - `prefers-reduced-motion`: sin scrub; hero estático de 100vh con callouts visibles.
   - Mobile 390: escenario 100svh, foto con object-position que centre el aparato, callouts reducidos a 2–4 compactos sin solaparse, nada desborda.
3. SECCIÓN "TÓCALO" sobre --alu: título Syne 56px "Tócalo antes de que exista." + una línea de copy. Debajo, EL INSTRUMENTO: un panel de hardware negro mate (--ink, radio 10px, tornillos SVG en las 4 esquinas, sombra física) con este layout desktop (max-width 1120px):
   - Fila superior: PANTALLA OLED (canvas, 2.4:1, fondo --oled, marco interior 1px #000, retícula tenue 8×4, trazo naranja con resplandor fósforo suave usando 2 pasadas: una ancha 6px a 18% alfa y otra 1.5px sólida) que muestra la forma de onda REAL de un `AnalyserNode` (getFloatTimeDomainData, fftSize 2048, con disparo por cruce por cero para que la onda quede estable) a 60fps; en reposo dibuja una línea plana respirando muy levemente. En la esquina de la OLED en mono: forma de onda actual, nota tocada, BPM. A la derecha de la OLED: 5 KNOBS rotatorios.
   - KNOBS (componentes reales): Forma de onda (4 posiciones con detents: Sierra / Cuadrada / Triángulo / Seno; clic avanza al siguiente), Corte de filtro (40 Hz–12 kHz, escala logarítmica), Resonancia (Q 0.1–18), Delay (mezcla 0–80%), Reverb (mezcla 0–80%). Dibujados en SVG/CSS: tapa de aluminio estriada con marca indicadora, arco de valor alrededor (naranja; el de Forma de onda en cobalto), etiqueta debajo en mono 11px y valor en vivo. Interacción: arrastre vertical u horizontal con pointer capture (Shift = ajuste fino), rueda, teclado (flechas, PageUp/Down, Home/End), doble clic restablece. `role="slider"` con aria-valuemin/max/now/valuetext. Rango de giro −135°…+135°.
   - Fila media: SECUENCIADOR de 16 pasos: 3 carriles (Bombo, Hi-hat, Synth) × 16 botones cuadrados tipo tecla (aria-pressed), agrupados de 4 en 4 con separación mayor; el paso activo de reproducción se ilumina (LED naranja) sincronizado al reloj de audio. Controles: botón Play/Stop (icono SVG, barra espaciadora también, salvo cuando el foco está en un input), slider BPM 70–160 con valor mono, 3 PRESETS de grooves como botones segmentados: "Motorik 118" (bombo en negras, hat en corcheas, línea de synth pulsante en La menor), "Acid 126" (línea de synth 16avos con acentos y slides simulados por glide de frecuencia), "Lo-fi 84" (bombo sincopado, hat suelto, acordes de séptima en pasos 1 y 9), y "Vaciar". En el carril Synth, cada paso guarda una nota (se muestra el nombre en mono diminuto); al activar un paso usa la última nota tocada en el teclado.
   - Fila inferior: TECLADO de 16 teclas tipo tecla mecánica cuadrada (como la foto): Do4 a Re#5. Naturales: tapa clara #D9D6CE con hendidura; sostenidos: tapa #2A2C30. Cada tecla muestra la nota y la tecla de computadora en mono. Mapeo de teclado: A=Do, W=Do#, S=Re, E=Re#, D=Mi, F=Fa, T=Fa#, G=Sol, Y=Sol#, H=La, U=La#, J=Si, K=Do5, O=Do#5, L=Re5, P=Re#5; Z/X bajan/suben octava (mostrar octava actual). Tocable con mouse/touch (pointerdown, arrastre glissando entre teclas, pointerup/leave suelta), con teclado (sin auto-repeat), estado presionado visual (translateY 2px, sombra reducida, LED). Multitouch real.
   - Mobile 390: panel a una columna: OLED arriba a ancho completo, knobs en fila con scroll propio o rejilla 3+2, secuenciador con scroll horizontal propio dentro del panel (no la página), teclado en 2 filas de 8.
4. MOTOR WEBAUDIO (real, de calidad):
   - `AudioContext` se crea/reanuda en el primer gesto del usuario (pointerdown/keydown/Play). Mostrar un estado sutil "Toca una tecla para encender el audio" en la OLED hasta entonces.
   - Polifonía 8 voces con robo de voz (la más antigua). Cada voz: 2 osciladores (forma elegida, segundo desafinado +7 cents) → ganancia con envolvente ADSR (A 5ms, D 180ms, S 0.6, R 280ms, usando setTargetAtTime para evitar clics).
   - Bus: voces → BiquadFilter lowpass (cutoff/Q de los knobs, con suavizado setTargetAtTime 0.02) → mezcla seca + DelayNode (tiempo = 3/16 de negra según BPM, feedback 0.38, filtro en el loop) + ConvolverNode (impulso estéreo generado por código: ruido con decaimiento exponencial 2.4s) → DynamicsCompressor suave → master gain 0.8 → AnalyserNode → destination.
   - Batería sintetizada: bombo (oscilador seno con barrido 150→45 Hz y envolvente), hi-hat (ruido blanco en buffer → highpass 7 kHz → envolvente corta). El bombo/hat entran al bus después del filtro (para que el filtro no los apague) pero pasan por el analyser.
   - Scheduler con lookahead (setInterval 25ms, scheduleAheadTime 0.12s, nextNoteTime por audio clock); la UI del paso actual se sincroniza en rAF con una cola de pasos programados.
   - Cambiar de pestaña no rompe el audio; limpia nodos al terminar cada voz.
5. ESPECIFICACIONES sobre --alu: una hoja técnica en tabla real de dos columnas con hairlines (no tarjetas): Motor de voz, Polifonía, Osciladores, Filtro, Efectos, Secuenciador, Pantalla, Teclas, Conectividad (USB-C audio/MIDI, salida 3.5 mm, MIDI TRS), Batería (14 h, carga USB-C), Dimensiones (186 × 112 × 18 mm), Peso (412 g), Materiales (aluminio 6061 anodizado, encoders mecanizados). A su lado, un dibujo técnico SVG autorado de vista superior del aparato con cotas en mono (líneas de cota de 1px, flechas).
6. RESERVA (acción en su forma real): bloque en panel --ink: selector de acabado con dos swatches reales (Aluminio natural / Negro anodizado; radios con aria), selector de cantidad (1–3), resumen (349 USD c/u, envío marzo 2027, depósito 49 USD reembolsable), campo email con validación y mensaje de error que nombra problema y solución, botón naranja "Reservar con 49 USD de depósito". Al enviar: estado de carga 700ms y luego confirmación inline con número de reserva "SY01-XXXX" (sin backend; dejar claro que es demo en un texto pequeño).
7. FOOTER mínimo con hairline: logotipo, "Diseñado y mecanizado en Valparaíso.", enlaces.

PROHIBIDO (impeccable): eyebrows/kickers sobre títulos, rejillas de tarjetas icono+título+texto, texto con gradiente, emojis o glifos Unicode como iconos (solo SVG inline autorados, stroke consistente), glassmorphism decorativo, halos de color sin offset, barra de color en un solo lado de cajas, números de sección 01/02/03, mono como disfraz (mono solo para valores, notas y medidas).

CALIDAD: cero errores de consola (también sin audio iniciado), imagen con width/height y alt descriptivo, `loading="eager"` + `fetchpriority="high"` en la del hero, landmarks, foco visible (2px cobalto), `prefers-reduced-motion`, `<meta name=viewport>`, `<title>`, meta description, favicon SVG data URI. CERO desbordamiento horizontal a 1440 y 390 (el layout debe caber de verdad; `overflow-x: clip` en body solo como red). Organiza `app.js` en módulos (scroll scene, callouts, audio engine, knobs, keyboard, sequencer, scope, reserve). Expón `window.SYNTH = { engine, sequencer }` para QA. Al terminar, verifica con `node --check app.js` y que no haya rutas absolutas.
````

## Prompt 1 · Construção — Português (versão equivalente para a turma BR)

````text
Atue como Principal Creative Technologist (áudio web + design industrial). Construa NESTE diretório (04-tactile-synth) uma landing de lançamento estática de produção, zero dependências, sem build: `index.html`, `styles.css`, `app.js` (JS vanilla, ES2020, sem bibliotecas, sem CDNs, sem fontes remotas). Copy em espanhol neutro (na versão brasileira, em português), tom de fabricante de hardware: preciso, breve, com dados. Antes de escrever, leia `../../skills/impeccable/SKILL.md`, `../../skills/impeccable/reference/craft-floor.md` e `../../skills/impeccable/reference/mode-persuade.md` e cumpra-os.

PRODUTO: TACTILE LABS · SYNTH-01 — sintetizador polifônico de bolso em alumínio usinado (espírito Teenage Engineering / Dieter Rams). Reserva 349 USD, envios em março de 2027. Modo impeccable: PERSUADE + EXPERIENCE: o primeiro viewport torna a oferta compreensível e desejável com ação visível, e a prova que só este produto pode dar é: o visitante TOCA o sintetizador real na página.

FONTES (auto-hospedadas, já baixadas): copie EXATAMENTE `./assets/fonts/fonts-snippet.css` no início de `styles.css`. `Syne` (display 700/800, tracking até −0.04em, display máx 6rem), `DM Sans` (texto 400/500, corpo 17px/1.55, medida 60–70ch), `JetBrains Mono` (apenas valores, medidas, rótulos de controles, notas, BPM).

TOKENS: --alu #ECEAE4 (estúdio de alumínio anodizado quente) · --alu-2 #E2DFD7 · --alu-line #CFCBC1 · --ink #141517 (painel preto fosco / texto) · --ink-2 #1E2023 · --ink-3 #2A2C30 · --ink-text-2 #9C9A93 · --text-2 #55534D · --orange #FF4D00 (International Orange: ação primária, LEDs, traço OLED) · --cobalt #1D56E0 (cobalto anodizado: estados selecionados) · --oled #0A0B0C. Raios: 2px controles, 10px chassi, 50% knobs. Sombras apenas físicas (offset vertical e blur suave). Escala: 12 / 14 / 17 / 22 / 34 / 56 / 96px. Espaçamento base 8.

ESTRUTURA:
1. NAV fixa 64px sobre o hero (transparente → --alu com hairline após o hero): logotipo SVG autoral "TACTILE LABS", links Tocar · Especificações · Reservar, botão laranja "Reservar · 349 USD".
2. HERO COM SCROLL-SCRUB E PARALLAX (a cena assinatura): seção de 300vh com palco `position: sticky; top:0; height:100vh` sobre --ink. A foto `./assets/hero-synth.jpg` (1344×756) ocupa o palco sangrado (object-fit: cover). Progresso p (0→1) em um único rAF com scroll passivo e lerp (0.12), escrevendo `--p`:
   - p 0→0.35: a foto vai de scale 1.18 / translateY 4% para scale 1.0; título enorme "SYNTH-01" (Syne 800) e subtítulo "Polifonia de 8 vozes em 412 gramas de alumínio." com preço e duas ações: "Reservar · 349 USD" (laranja) e "Toque aqui" (secundário). O texto se move em velocidade diferente da foto (parallax de profundidade: texto 1.6×, foto 0.4×) e some com blur(0→6px).
   - p 0.30→0.85: surgem em sequência 4 callouts de especificação usinados (rótulo mono 12px sobre placa --ink-2 com hairline, linha guia SVG de 1px desenhada com stroke-dashoffset até um ponto exato do aparelho com anel laranja): "OLED 2.4″ · 128×64 · osciloscópio ao vivo" (tela ≈ x 29% y 42%), "4 encoders de alumínio · 24 detents" (knobs ≈ x 63% y 28%), "16 teclas mecânicas · aftertouch" (teclado ≈ x 55% y 55%), "Chassi unibody 6061 · 18 mm" (borda ≈ x 30% y 74%). Coordenadas calculadas em JS sobre o rect real da imagem com object-fit cover. Cada callout tem parallax próprio.
   - p 0.85→1: a foto escurece levemente e entra a transição para a seção de alumínio.
   - `prefers-reduced-motion`: sem scrub; hero estático com callouts visíveis. Mobile 390: palco 100svh, callouts compactos sem sobreposição.
3. SEÇÃO "TOQUE" sobre --alu: título Syne 56px "Toque antes que ele exista." + uma linha de copy. Abaixo, O INSTRUMENTO: painel de hardware preto fosco (--ink, raio 10px, parafusos SVG nos 4 cantos, sombra física), max-width 1120px:
   - Linha superior: TELA OLED (canvas 2.4:1, fundo --oled, retícula tênue 8×4, traço laranja com brilho de fósforo em 2 passadas) mostrando a forma de onda REAL de um `AnalyserNode` (getFloatTimeDomainData, fftSize 2048, trigger por cruzamento de zero) a 60fps; em repouso uma linha plana respirando. No canto: forma de onda, nota, BPM. À direita: 5 KNOBS rotativos.
   - KNOBS reais: Forma de onda (4 detents: Serra / Quadrada / Triângulo / Senoide; clique avança), Corte do filtro (40 Hz–12 kHz, log), Ressonância (Q 0.1–18), Delay (0–80%), Reverb (0–80%). Tampa de alumínio estriada com marcador, arco de valor (laranja; o de Forma de onda em cobalto), rótulo e valor em mono. Arraste vertical/horizontal com pointer capture (Shift = fino), roda, teclado (setas, PageUp/Down, Home/End), duplo clique restaura. `role="slider"` com aria completo. Giro −135°…+135°.
   - Linha do meio: SEQUENCIADOR de 16 passos: 3 trilhas (Bumbo, Hi-hat, Synth) × 16 botões quadrados (aria-pressed), agrupados de 4 em 4; passo ativo acende (LED laranja) sincronizado ao relógio de áudio. Play/Stop (ícone SVG, barra de espaço também), slider BPM 70–160, 3 PRESETS: "Motorik 118", "Acid 126" (linha em semicolcheias com acentos e glide), "Lo-fi 84" (acordes de sétima nos passos 1 e 9), e "Limpar". Na trilha Synth cada passo guarda uma nota (nome em mono minúsculo).
   - Linha inferior: TECLADO de 16 teclas mecânicas quadradas (como a foto): Dó4 a Ré#5; naturais #D9D6CE, sustenidos #2A2C30; cada tecla mostra a nota e a tecla do computador. Mapeamento: A=Dó, W=Dó#, S=Ré, E=Ré#, D=Mi, F=Fá, T=Fá#, G=Sol, Y=Sol#, H=Lá, U=Lá#, J=Si, K=Dó5, O=Dó#5, L=Ré5, P=Ré#5; Z/X mudam a oitava. Mouse/touch com glissando, teclado sem auto-repeat, estado pressionado visual, multitouch real.
   - Mobile 390: OLED em largura total, knobs em grade 3+2, sequenciador com scroll horizontal próprio, teclado em 2 linhas de 8.
4. MOTOR WEBAUDIO real: `AudioContext` criado/retomado no primeiro gesto (aviso sutil na OLED até lá). Polifonia de 8 vozes com roubo da mais antiga; cada voz: 2 osciladores (+7 cents) → ADSR (A 5ms, D 180ms, S 0.6, R 280ms via setTargetAtTime). Bus: vozes → BiquadFilter lowpass (suavizado) → seco + DelayNode (3/16 sincronizado ao BPM, feedback 0.38, filtro no loop) + ConvolverNode (impulso estéreo gerado: ruído com decaimento 2.4s) → DynamicsCompressor → master 0.8 → AnalyserNode → destination. Bateria sintetizada: bumbo (seno 150→45 Hz), hi-hat (ruído → highpass 7 kHz); entram após o filtro mas passam pelo analyser. Scheduler com lookahead (25ms, 0.12s) no relógio de áudio; UI do passo sincronizada em rAF por fila.
5. ESPECIFICAÇÕES sobre --alu: ficha técnica em tabela real com hairlines (não cards): Motor, Polifonia, Osciladores, Filtro, Efeitos, Sequenciador, Tela, Teclas, Conectividade, Bateria (14 h), Dimensões (186 × 112 × 18 mm), Peso (412 g), Materiais. Ao lado, desenho técnico SVG autoral em vista superior com cotas em mono.
6. RESERVA (ação na forma real): bloco em --ink com seletor de acabamento (Alumínio natural / Preto anodizado; radios), quantidade (1–3), resumo (349 USD cada, envio março 2027, depósito reembolsável 49 USD), email com validação e erro que nomeia problema e solução, botão laranja "Reservar com 49 USD de depósito". Ao enviar: carregando 700ms e confirmação inline "SY01-XXXX" (sem backend; indicar que é demo).
7. FOOTER mínimo: logotipo, "Projetado e usinado em Valparaíso.", links.

PROIBIDO (impeccable): eyebrows/kickers, grades de cards ícone+título+texto, texto com gradiente, emojis ou glifos Unicode como ícones (apenas SVG autoral), glassmorphism decorativo, halos sem offset, barra colorida em um só lado, números de seção 01/02/03, mono como fantasia.

QUALIDADE: zero erros de console, imagem com width/height e alt, `fetchpriority="high"` no hero, landmarks, foco visível (2px cobalto), `prefers-reduced-motion`, meta viewport, title, meta description, favicon SVG data URI. ZERO overflow horizontal em 1440 e 390. Organize `app.js` em módulos (cena de scroll, callouts, motor de áudio, knobs, teclado, sequenciador, osciloscópio, reserva). Exponha `window.SYNTH = { engine, sequencer }` para QA. Ao terminar, rode `node --check app.js` e confirme que não há caminhos absolutos.
````

---

## Prompt 2 · Refinamiento tras QA — Español (versión equivalente)

````text
Iteración 2 (refinamiento tras QA visual con Playwright a 1440×900 y 390×844). Antes de editar, vuelve a leer `../../skills/impeccable/reference/craft-floor.md`. Edita solo `index.html`, `styles.css` y `app.js` de este directorio; conserva toda la funcionalidad, el copy en español y la API `window.SYNTH`.

Hallazgos de la auditoría a corregir:
1. Tipografía display: el `h1` "SYNTH-01" supera el techo del craft floor (display máx. 6rem). Usa `font-size: clamp(56px, 6.6vw, 96px)` en desktop y mantén el móvil ≤ 96px sin partir línea ni desbordar.
2. Callout "16 teclas mecánicas · aftertouch": durante la entrada, la línea guía apunta al borde frontal del chasis, debajo de las teclas. El punto objetivo debe caer sobre las teclas en todo el recorrido: calcula el objetivo desde el rectángulo transformado REAL de la foto (getBoundingClientRect de la imagen tras scale/translate, con object-fit: cover y object-position) en cada frame, no desde el rectángulo sin transformar. Revisa los 4 objetivos sobre la foto 1344×756: OLED (395, 330), 3.er knob (825, 165), centro del teclado (735, 395), tornillo frontal izquierdo del chasis (400, 595).
3. Panel del instrumento en desktop: confirma que OLED + 5 knobs + secuenciador + teclado caben juntos en un viewport de 900px de alto cuando el visitante pulsa "Tócalo aquí" (scroll al panel con offset de la nav de 64px). Si no caben, reduce alturas internas (OLED alto máx. 168px en desktop, pasos del secuenciador 40px) sin perder el área táctil mínima de 36px.
4. Knobs: además del arrastre vertical, acepta arrastre horizontal y maneja `pointercancel`; añade `touch-action: none` solo en el knob. El arco de valor con transición suave de 90ms (desactivada con reduced-motion).
5. El botón Play/Stop debe mantener un `aria-label` estable ("Reproducir secuencia" / "Detener secuencia") además del texto visible, y el botón "Escuchar demo" del hero debe desplazarse suavemente al instrumento y arrancar el groove (en la primera interacción también crea el AudioContext).
6. Gran vacío entre el panel del instrumento y "Especificaciones" en desktop: redúcelo a un ritmo de sección consistente (≈ 96–128px) y elimina la hairline suelta si no separa nada.
Al terminar: `node --check app.js` y confirma que no hay desbordamiento horizontal a 390px.
````

## Prompt 2 · Refinamento após QA — Português (usado tal cual na sessão)

````text
Iteração 2 (refinamento após QA visual com Playwright a 1440×900 e 390×844). Antes de editar, releia `../../skills/impeccable/reference/craft-floor.md`. Edite apenas `index.html`, `styles.css` e `app.js` deste diretório; preserve toda a funcionalidade, a copy em espanhol e a API `window.SYNTH`.

Achados da auditoria a corrigir:
1. Tipografia display: o `h1` "SYNTH-01" ultrapassa o teto do craft floor (display máx. 6rem). Use `font-size: clamp(56px, 6.6vw, 96px)` no desktop e mantenha o mobile ≤ 96px sem quebrar linha nem estourar a largura.
2. Callout "16 teclas mecánicas · aftertouch": durante a entrada a linha guia aponta para a borda frontal do chassi, abaixo das teclas. O ponto-alvo deve cair sobre as teclas em todo o trajeto da animação: calcule o alvo a partir do retângulo transformado REAL da foto (getBoundingClientRect da imagem após scale/translate, considerando object-fit: cover e object-position) em cada frame, não do retângulo sem transformação. Revise os 4 alvos com base na foto 1344×756: OLED (395, 330), knob laranja/azul… use o 3º knob (825, 165), centro do teclado (735, 395), parafuso frontal esquerdo do chassi (400, 595).
3. Painel do instrumento no desktop: confirme que OLED + 5 knobs + sequenciador + teclado cabem juntos em um viewport de 900px de altura quando o visitante clica em "Tócalo aquí" (scroll até o painel com offset da nav de 64px). Se não couberem, reduza alturas internas (OLED com altura máx. 168px no desktop, passos do sequenciador 40px) sem perder a área de toque mínima de 36px.
4. Knobs: além do arrasto vertical, aceite arrasto horizontal e trate `pointercancel`; adicione `touch-action: none` apenas no knob. O arco de valor deve ter transição suave de 90ms (desativada com reduced-motion).
5. O botão Play/Stop deve manter `aria-label` estável ("Reproducir secuencia" / "Detener secuencia") além do texto visível, e o botão "Escuchar demo" do hero deve rolar suavemente até o instrumento e começar o groove (na primeira interação também cria o AudioContext).
6. Grande vazio entre o painel do instrumento e "Especificaciones" no desktop: reduza para um ritmo de seção consistente (≈ 96–128px) e remova a hairline solta se não separar nada.
Ao terminar: `node --check app.js` e confirme que não há overflow horizontal a 390px.
````

---

## Prompt 3 · Crítica impeccable (ES / PT)

````text
Lee ../../skills/impeccable/SKILL.md y reference/critique.md. Haz una crítica impeccable de esta demo con capturas reales a 1440×900 y 390×844: puntúa jerarquía, ritmo, contraste, estados, coherencia del mundo visual y cobertura del brief. Lista solo hallazgos accionables con selector CSS y valor exacto propuesto; no edites archivos.
````

````text
Leia ../../skills/impeccable/SKILL.md e reference/critique.md. Faça uma crítica impeccable desta demo com capturas reais em 1440×900 e 390×844: pontue hierarquia, ritmo, contraste, estados, coerência do mundo visual e cobertura do brief. Liste apenas achados acionáveis com seletor CSS e valor exato proposto; não edite arquivos.
````
