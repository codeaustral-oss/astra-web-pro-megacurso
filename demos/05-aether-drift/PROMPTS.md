# PROMPTS — GPT-6.3 Astra High

Comando ejecutado (ES) / Comando executado (PT), con el prompt de abajo guardado como `prompt.txt`:

```bash
cd demos/05-aether-drift
../../scripts/run-astra-high workspace-write < prompt.txt
```

## ES — Prompt exacto usado

```text
Actúa como Principal Creative Technologist y Game Engineer. Construye en ESTE directorio (y solo aquí) "AETHER DRIFT": un juego arcade web completo, jugable a 60fps, estética Alto's Odyssey × Wipeout. Modo impeccable: Experience (el juego es la obra; la interfaz se retira).

ENTREGABLES (cero dependencias, sin build, sin npm, sin frameworks):
- index.html, styles.css, app.js (rutas relativas ./). Fuentes vía Google Fonts <link> con preconnect: Unbounded (display, 500-800), Manrope (texto 400-700), JetBrains Mono (solo números/telemetría).
- Idioma de la interfaz: español.

MUNDO VISUAL:
- Cañón desértico monumental al crepúsculo con horizonte solar. Tokens CSS: --indigo #0B1020 (fondo), --vermilion #FF5A36, --gold #F5B73B, --teal #2DD4BF (boost), tinta clara #F4EFE6. Nada de beige SaaS.
- Canvas 2D a pantalla completa (devicePixelRatio con tope 2), pintado 100% por código: cielo en degradado indigo→violeta→vermilion cerca del horizonte, sol enorme con bandas horizontales recortadas (synthwave sobrio), estrellas titilantes arriba, 5 capas de parallax (cordilleras lejanas violáceas, mesetas, monolitos flotantes con sombra, dunas cercanas, suelo con líneas de velocidad en perspectiva). Cada capa con velocidad proporcional a la profundidad y niebla atmosférica entre capas.
- Nave solar: silueta angular tipo planeador (path propio), inclinación según velocidad vertical, estela de partículas brillantes (teal al hacer boost, gold normal), speed lines al acelerar, screen-shake sutil al chocar o al encadenar combos, flash breve.

JUGABILIDAD (física nítida, scroll lateral):
- La nave planea con gravedad suave y sustentación; controles: W/S o ↑/↓ para subir/bajar, Espacio = boost (consume energía que se recarga), A/D o ←/→ ajustan levemente el empuje (no deben romper nada). Ratón/touch: arrastrar en vertical guía la nave hacia el puntero; tap/clic rápido = boost. preventDefault en Espacio y flechas mientras se juega (la página no debe hacer scroll).
- Anillos de Éter (elipses brillantes): pasar por el centro suma puntos y sube el multiplicador x2→x4→x6→x8 (fallar un anillo lo resetea). Chime arpegiado al encadenar.
- Espiras de cristal (obstáculos desde suelo y techo, facetadas): chocar = pierde escudo o termina la partida. Fragmentos solares (rombos dorados) = moneda.
- Dificultad progresiva por distancia. HUD mínimo en JetBrains Mono (puntaje, multiplicador, distancia, energía de boost, fragmentos) con tabular-nums.
- Estados: pantalla de título (logotipo AETHER DRIFT en Unbounded grande, botón #start-btn "Iniciar vuelo", instrucciones claras de teclado y táctil con iconos SVG propios), jugando, pausa (P/Esc), game over (puntaje, mejor puntaje, ingresar iniciales de 3 letras para el Top-5, botones "Volar de nuevo" y "Hangar").
- Leaderboard Top-5 persistente en localStorage (clave aether-drift:v1).

SISTEMAS PRO:
1. Motor de sonido WebAudio procedural (sin archivos): zumbido de sintetizador cuyo pitch/filtro sube con la velocidad, arpegio de campanas al pasar anillos (más notas con más combo), whoosh de ruido filtrado al boost, golpe grave al chocar, botón mute con icono SVG (persistir preferencia). El AudioContext se crea tras el primer gesto del usuario.
2. Hangar (drawer lateral, botón con data-upgrade y texto "Hangar"): gastar fragmentos en Propulsor (más boost), Imán (atrae fragmentos), Escudo (absorbe golpes). 3 niveles cada uno, costes crecientes, estado deshabilitado cuando no alcanza, persistencia localStorage.
3. Toggle de Auto-Piloto Demo (botón visible "Piloto automático"): una IA que evalúa los siguientes obstáculos/anillos y vuela limpiamente (busca centro de anillos, esquiva espiras). Al cargar la página el fondo del título ya muestra la escena animada en vuelo autopilotado.
4. Debajo del juego (scroll), una sección editorial breve con el Top-5 y la tabla de controles y explicación del sistema de combos — tipografía editorial, sin grids de tarjetas con icono, sin eyebrows/kickers encima de títulos, sin texto con degradado, sin emojis.

REGLAS:
- Loop con requestAnimationFrame y delta time (clamp), sin asignaciones por frame innecesarias (pool de partículas). Pausar al ocultar pestaña. Respetar prefers-reduced-motion (sin shake, menos partículas).
- Cero errores de consola, cero overflow horizontal a 1440px y 390px. En móvil (390×844) el juego ocupa el viewport y los controles táctiles funcionan; HUD legible y sin solaparse con botones.
- Focus visibles, botones con nombres accesibles, ::selection y scrollbar tematizados.
- Exponer window.__aether = { state, startGame(), setAutopilot(bool), getScore() } para QA automatizado.

Escribe código completo y de producción; no dejes TODOs. Al terminar, lista los archivos creados.
```

## PT — Prompt equivalente em português

```text
Atue como Principal Creative Technologist e Game Engineer. Construa NESTE diretório (e somente aqui) "AETHER DRIFT": um jogo arcade web completo, jogável a 60fps, estética Alto's Odyssey × Wipeout. Modo impeccable: Experience (o jogo é a obra; a interface se recolhe).

ENTREGÁVEIS (zero dependências, sem build, sem npm, sem frameworks):
- index.html, styles.css, app.js (caminhos relativos ./). Fontes via Google Fonts <link> com preconnect: Unbounded (display, 500-800), Manrope (texto 400-700), JetBrains Mono (apenas números/telemetria).
- Idioma da interface: espanhol.

MUNDO VISUAL:
- Cânion desértico monumental no crepúsculo com horizonte solar. Tokens CSS: --indigo #0B1020 (fundo), --vermilion #FF5A36, --gold #F5B73B, --teal #2DD4BF (boost), tinta clara #F4EFE6. Nada de bege SaaS.
- Canvas 2D em tela cheia (devicePixelRatio com teto 2), pintado 100% por código: céu em degradê índigo→violeta→vermelhão perto do horizonte, sol enorme com faixas horizontais recortadas (synthwave sóbrio), estrelas cintilantes no alto, 5 camadas de parallax (cordilheiras distantes violáceas, mesetas, monólitos flutuantes com sombra, dunas próximas, solo com linhas de velocidade em perspectiva). Cada camada com velocidade proporcional à profundidade e névoa atmosférica entre camadas.
- Nave solar: silhueta angular tipo planador (path próprio), inclinação conforme a velocidade vertical, rastro de partículas brilhantes (teal no boost, gold normal), speed lines ao acelerar, screen-shake sutil ao colidir ou encadear combos, flash breve.

JOGABILIDADE (física nítida, rolagem lateral):
- A nave plana com gravidade suave e sustentação; controles: W/S ou ↑/↓ para subir/descer, Espaço = boost (consome energia que recarrega), A/D ou ←/→ ajustam levemente o empuxo (não devem quebrar nada). Mouse/touch: arrastar na vertical guia a nave até o ponteiro; tap/clique rápido = boost. preventDefault em Espaço e setas durante o jogo (a página não deve rolar).
- Anéis de Éter (elipses brilhantes): passar pelo centro soma pontos e sobe o multiplicador x2→x4→x6→x8 (errar um anel o zera). Chime arpejado ao encadear.
- Espiras de cristal (obstáculos do chão e do teto, facetadas): colidir = perde escudo ou termina a partida. Fragmentos solares (losangos dourados) = moeda.
- Dificuldade progressiva por distância. HUD mínimo em JetBrains Mono (pontuação, multiplicador, distância, energia de boost, fragmentos) com tabular-nums.
- Estados: tela de título (logotipo AETHER DRIFT em Unbounded grande, botão #start-btn "Iniciar vuelo", instruções claras de teclado e toque com ícones SVG próprios), jogando, pausa (P/Esc), game over (pontuação, melhor pontuação, inserir iniciais de 3 letras para o Top-5, botões "Volar de nuevo" e "Hangar").
- Leaderboard Top-5 persistente em localStorage (chave aether-drift:v1).

SISTEMAS PRO:
1. Motor de som WebAudio procedural (sem arquivos): zumbido de sintetizador cujo pitch/filtro sobe com a velocidade, arpejo de sinos ao passar anéis (mais notas com mais combo), whoosh de ruído filtrado no boost, impacto grave na colisão, botão mute com ícone SVG (persistir preferência). O AudioContext é criado após o primeiro gesto do usuário.
2. Hangar (drawer lateral, botão com data-upgrade e texto "Hangar"): gastar fragmentos em Propulsor (mais boost), Ímã (atrai fragmentos), Escudo (absorve golpes). 3 níveis cada, custos crescentes, estado desabilitado quando não há saldo, persistência em localStorage.
3. Toggle de Piloto Automático Demo (botão visível "Piloto automático"): uma IA que avalia os próximos obstáculos/anéis e voa limpo (busca o centro dos anéis, desvia das espiras). Ao carregar a página, o fundo do título já mostra a cena animada em voo autopilotado.
4. Abaixo do jogo (scroll), uma seção editorial breve com o Top-5, a tabela de controles e a explicação do sistema de combos — tipografia editorial, sem grids de cards com ícone, sem eyebrows/kickers acima dos títulos, sem texto com degradê, sem emojis.

REGRAS:
- Loop com requestAnimationFrame e delta time (clamp), sem alocações por frame desnecessárias (pool de partículas). Pausar ao ocultar a aba. Respeitar prefers-reduced-motion (sem shake, menos partículas).
- Zero erros de console, zero overflow horizontal em 1440px e 390px. No celular (390×844) o jogo ocupa o viewport e os controles de toque funcionam; HUD legível e sem sobrepor botões.
- Focus visíveis, botões com nomes acessíveis, ::selection e scrollbar tematizados.
- Expor window.__aether = { state, startGame(), setAutopilot(bool), getScore() } para QA automatizado.

Escreva código completo e de produção; não deixe TODOs. Ao terminar, liste os arquivos criados.
```

## Elevación manual tras Astra / Elevação manual após Astra

- **ES:** La capa de cañones cercanos era un marco estático; se reconstruyó sobre una placa repetible de 1,5 viewports a `depth 0.12` para que las 5+ capas de parallax se desplacen de verdad, separando el halo solar en su propia placa fija. Se añadió acceso al Hangar desde la pausa.
- **PT:** A camada de cânions próximos era uma moldura estática; foi reconstruída sobre uma placa repetível de 1,5 viewports em `depth 0.12` para que as 5+ camadas de parallax se desloquem de verdade, separando o halo solar em sua própria placa fixa. Adicionado acesso ao Hangar a partir da pausa.
