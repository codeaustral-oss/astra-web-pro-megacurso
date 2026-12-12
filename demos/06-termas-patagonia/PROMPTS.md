# PROMPTS — GPT-6.3 Astra High

Comando ejecutado (ES) / Comando executado (PT), con el prompt de abajo guardado como `prompt.txt`:

```bash
cd demos/06-termas-patagonia
../../scripts/run-astra-high workspace-write < prompt.txt
```

## ES — Prompt exacto usado

```text
Actúa como Principal Creative Technologist y director de arte web de lujo. Construye en ESTE directorio (y solo aquí) "TERMAS DEL SUR · PATAGONIA SANCTUARY": sitio de un eco-lodge termal de ultra-lujo en la Patagonia. Modo impeccable: Persuade + Experience.

ENTREGABLES (cero dependencias, sin build, sin npm):
- index.html, styles.css, app.js con rutas relativas. Fotografía ya disponible: ./assets/hero-patagonia.jpg (piscina termal infinita de basalto con vapor, Fitz Roy al fondo, río turquesa, luz de amanecer) y ./assets/cabin-interior.jpg (suite con chimenea suspendida negra, ventanales del piso al techo, Torres del Paine al anochecer, madera cálida). Usa ambas con width/height y alt descriptivos en español.
- Fuentes vía Google Fonts <link> con preconnect: Instrument Serif (display, incluida itálica), Plus Jakarta Sans (texto 300-700), JetBrains Mono (solo telemetría: temperatura, altitud, horas, precios).
- Idioma: español. Precios en USD.

MUNDO VISUAL:
- Tokens: --basalt #111518 (fondo base oscuro), --alabaster #F2EFE9 (tinta / secciones claras), --slate-teal #2E5B62, --copper #B46A3C (acento cálido, CTA), más tintes derivados. Prohibido el beige-terracota SaaS genérico: esto es basalto glacial, niebla y cobre de hogar.
- Titulares en Instrument Serif enormes y sobrios (máx 6rem, tracking ≥ -0.04em), cuerpo 65-75ch.

FIRMAS PRO:
1. Hero cinematográfico full-bleed con parallax multicapa al hacer scroll: la foto hero-patagonia.jpg escala/desplaza lento; encima un <canvas> de niebla atmosférica animada (bandas de vapor procedurales con ruido, deriva lenta, más densa abajo sobre el agua); tipografía de encuadre que se desplaza a distinta profundidad ("Termas del Sur" gigante y una línea de valor serena). Navegación mínima. Luego una sección "arquitectónica" con cabin-interior.jpg en un spread editorial con parallax (imagen que se desplaza dentro de su marco con clip/overflow) y texto de la suite.
2. Selector de luz atmosférica / hora del día — botones con data-time="amanecer|dorada|noche" y etiquetas "Amanecer Glacial", "Hora Dorada", "Noche Austral" (role="radiogroup", accesible por teclado), visible en el hero y fijo/accesible al recorrer la página. Cambia con transiciones suaves de ~1.2s: grading de color del hero (filtros CSS + overlays de color), resplandor ambiental, tinte de la niebla, una capa de estrellas y aurora austral (canvas, solo visible de noche), variables CSS de toda la página (fondos, acentos), y la telemetría térmica en vivo (temperatura del agua ~38-41°C oscilando suavemente, aire exterior, viento, hora local de El Chaltén) que cambia por modo. Persistir modo elegido en localStorage.
3. Configurador interactivo de Suite y Experiencia Termal: elegir entre 3 suites arquitectónicas — Refugio Glaciar (USD 1.280/noche, 2 huéspedes máx), Domo Basalto (USD 1.640/noche, 3 máx), Pabellón Fitz Roy (USD 2.450/noche, 4 máx) — cada una con plano/silueta SVG autoral, m², vista y capacidad; slider de noches (2-10), contador de huéspedes respetando capacidad, extras opcionales: Traslado en helicóptero desde El Calafate (USD 1.900 por trayecto, ida y vuelta), Baño termal privado al amanecer (USD 320 por noche), Trekking guiado sobre hielo (USD 450 por huésped). Desglose de precios itemizado en vivo (subtotal, extras, tasa ecológica 3%, total) con números tabulares animados. Formulario de reserva (nombre, email, fecha de llegada) con validación clara y confirmación de reserva con código (ej. TDS-XXXXXX) y resumen. Sin modales innecesarios: la confirmación se muestra en línea.
4. Secciones adicionales sobrias: el ritual termal (las piscinas, el agua mineral a 40°C, origen geotérmico) narrado editorialmente, ubicación/coordenadas y footer. Nada de grids de tarjetas icono+título+texto idénticas, nada de eyebrows/kickers sobre títulos, nada de numeración 01/02/03, nada de texto degradado, nada de emojis: solo SVG propios con trazo consistente.

REGLAS:
- Scroll parallax con requestAnimationFrame y transform, pasivo, respetando prefers-reduced-motion. Canvas con devicePixelRatio (tope 2), pausar fuera de pantalla/pestaña oculta.
- Cero errores de consola, cero imágenes rotas, cero overflow horizontal a 1440px y 390px. Mobile 390px impecable (configurador apilado, selector de hora accesible).
- Estados hover/focus-visible/disabled, ::selection, caret y scrollbar tematizados, contraste AA.

Escribe código completo de producción, sin TODOs. Al terminar, lista los archivos creados.
```

## PT — Prompt equivalente em português

```text
Atue como Principal Creative Technologist e diretor de arte web de luxo. Construa NESTE diretório (e somente aqui) "TERMAS DEL SUR · PATAGONIA SANCTUARY": site de um eco-lodge termal de ultraluxo na Patagônia. Modo impeccable: Persuade + Experience.

ENTREGÁVEIS (zero dependências, sem build, sem npm):
- index.html, styles.css, app.js com caminhos relativos. Fotografia já disponível: ./assets/hero-patagonia.jpg (piscina termal infinita de basalto com vapor, Fitz Roy ao fundo, rio turquesa, luz do amanhecer) e ./assets/cabin-interior.jpg (suíte com lareira suspensa preta, janelas do piso ao teto, Torres del Paine ao anoitecer, madeira quente). Use ambas com width/height e alt descritivos em espanhol.
- Fontes via Google Fonts <link> com preconnect: Instrument Serif (display, incluindo itálico), Plus Jakarta Sans (texto 300-700), JetBrains Mono (apenas telemetria: temperatura, altitude, horários, preços).
- Idioma: espanhol. Preços em USD.

MUNDO VISUAL:
- Tokens: --basalt #111518 (fundo base escuro), --alabaster #F2EFE9 (tinta / seções claras), --slate-teal #2E5B62, --copper #B46A3C (acento quente, CTA), mais tons derivados. Proibido o bege-terracota SaaS genérico: isto é basalto glacial, névoa e cobre de lareira.
- Títulos em Instrument Serif enormes e sóbrios (máx 6rem, tracking ≥ -0.04em), corpo 65-75ch.

ASSINATURAS PRO:
1. Hero cinematográfico full-bleed com parallax multicamada no scroll: a foto hero-patagonia.jpg escala/desloca devagar; por cima um <canvas> de névoa atmosférica animada (faixas de vapor procedurais com ruído, deriva lenta, mais densa embaixo sobre a água); tipografia de enquadramento que se desloca em profundidades diferentes ("Termas del Sur" gigante e uma linha de valor serena). Navegação mínima. Depois uma seção "arquitetônica" com cabin-interior.jpg em um spread editorial com parallax (imagem que se desloca dentro de sua moldura com clip/overflow) e texto da suíte.
2. Seletor de luz atmosférica / hora do dia — botões com data-time="amanecer|dorada|noche" e rótulos "Amanecer Glacial", "Hora Dorada", "Noche Austral" (role="radiogroup", acessível por teclado), visível no hero e fixo/acessível ao percorrer a página. Muda com transições suaves de ~1.2s: color grading do hero (filtros CSS + overlays de cor), brilho ambiente, tom da névoa, uma camada de estrelas e aurora austral (canvas, visível só à noite), variáveis CSS de toda a página (fundos, acentos) e a telemetria térmica ao vivo (temperatura da água ~38-41°C oscilando suavemente, ar externo, vento, hora local de El Chaltén) que muda por modo. Persistir o modo escolhido em localStorage.
3. Configurador interativo de Suíte e Experiência Termal: escolher entre 3 suítes arquitetônicas — Refugio Glaciar (USD 1.280/noite, máx. 2 hóspedes), Domo Basalto (USD 1.640/noite, máx. 3), Pabellón Fitz Roy (USD 2.450/noite, máx. 4) — cada uma com planta/silhueta SVG autoral, m², vista e capacidade; slider de noites (2-10), contador de hóspedes respeitando a capacidade, extras opcionais: Traslado de helicóptero desde El Calafate (USD 1.900 por trecho, ida e volta), Banho termal privado ao amanhecer (USD 320 por noite), Trekking guiado sobre gelo (USD 450 por hóspede). Detalhamento de preços itemizado ao vivo (subtotal, extras, taxa ecológica 3%, total) com números tabulares animados. Formulário de reserva (nome, email, data de chegada) com validação clara e confirmação de reserva com código (ex. TDS-XXXXXX) e resumo. Sem modais desnecessários: a confirmação aparece em linha.
4. Seções adicionais sóbrias: o ritual termal (as piscinas, a água mineral a 40°C, origem geotérmica) narrado editorialmente, localização/coordenadas e footer. Nada de grids de cards ícone+título+texto idênticos, nada de eyebrows/kickers sobre títulos, nada de numeração 01/02/03, nada de texto em degradê, nada de emojis: apenas SVG próprios com traço consistente.

REGRAS:
- Scroll parallax com requestAnimationFrame e transform, passivo, respeitando prefers-reduced-motion. Canvas com devicePixelRatio (teto 2), pausar fora da tela/aba oculta.
- Zero erros de console, zero imagens quebradas, zero overflow horizontal em 1440px e 390px. Mobile 390px impecável (configurador empilhado, seletor de hora acessível).
- Estados hover/focus-visible/disabled, ::selection, caret e scrollbar tematizados, contraste AA.

Escreva código completo de produção, sem TODOs. Ao terminar, liste os arquivos criados.
```

## Elevación manual tras Astra / Elevação manual após Astra

- **ES:** Rieles tipográficos de coordenadas a una tercera profundidad de scroll (−0,32×) y fundido del título; spread arquitectónico sangrado al borde izquierdo con viñeta; la Hora Dorada conserva el agua slate-teal (evita el fallback beige-terracota); el selector acoplado pasa a una píldora vertical en el margen izquierdo en escritorio y se retira en móvil mientras el formulario ocupa la pantalla.
- **PT:** Trilhos tipográficos de coordenadas em uma terceira profundidade de scroll (−0,32×) e fade do título; spread arquitetônico sangrando até a borda esquerda com vinheta; a Hora Dourada mantém a água slate-teal (evita o fallback bege-terracota); o seletor acoplado vira uma pílula vertical na margem esquerda no desktop e se recolhe no mobile enquanto o formulário ocupa a tela.
