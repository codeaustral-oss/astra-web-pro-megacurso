"""Spanish Curriculum — Module 2 (Lessons 6 to 10) for Astra Web Pro Megacurso."""
from __future__ import annotations

BASE_DEMO_URL = "https://aulasdeia.com/demos/astra-web-pro"
BASE_REPO_URL = "https://github.com/codeaustral-oss/astra-web-pro-megacurso/tree/main/demos"
SKILL_URL = "https://github.com/codeaustral-oss/astra-web-pro-megacurso/tree/main/skills/impeccable"

LESSONS_ES_M2: dict[int, dict] = {
    6: {
        "num": 6,
        "id": "es-l06",
        "demo_slug": "06-termas-patagonia",
        "slug": "termas-patagonia-hospitalidad-parallax-clima",
        "title": "Termas Patagonia: Hospitalidad de lujo y clima dinámico",
        "intro_sub": "Clase 6 · Termas Patagonia: Parallax alpino y atmósfera viva",
        "next_title": "Helix Bio: Plataforma clínica de genómica y hélice DNA",
        "is_final": False,
        "prog_idx": 1,
        "seed": 306,
        "mode": "Persuade + Experience",
        "palette": [
            ("Pizarra Glaciar", "#101920"),
            ("Niebla de Nieve", "#EDF2F4"),
            ("Basalto Termal", "#253237"),
            ("Cobre Ocaso", "#D48252"),
            ("Pino Austral", "#4A7C6F"),
        ],
        "typography": {
            "display": "Fraunces",
            "body": "Plus Jakarta Sans",
            "mono": "IBM Plex Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/06-termas-patagonia/index.html",
        "repo_url": f"{BASE_REPO_URL}/06-termas-patagonia",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Actúa con skills/impeccable/SKILL.md en modo Persuade + Experience. Diseña 'Termas Patagonia' en "
            "demos/06-termas-patagonia/ (DESIGN.md, index.html, styles.css, app.js): un santuario termal de lujo en los Andes australes. "
            "Paleta pizarra glaciar (#101920), niebla de nieve (#EDF2F4), basalto termal (#253237), cobre ocaso (#D48252) y pino austral (#4A7C6F). "
            "Tipografía Fraunces editorial, Plus Jakarta Sans y IBM Plex Mono para altitudes, temperaturas de pozas y coordenadas. "
            "Construye un hero de cordillera en múltiples capas con parallax, circuito de pozas termales y suites panorámicas."
        ),
        "prompt_2": (
            "Agrega a demos/06-termas-patagonia/ un controlador atmosférico de clima y luz en vivo con 4 modos reales "
            "(Alba Glaciar, Sol Austral, Atardecer Cobre y Noche Nevada) que transforme los gradientes del cielo, "
            "las siluetas de cordillera en parallax, una capa sutil de partículas de nieve o vapor termal en Canvas "
            "y la telemetría ambiental en vivo (temperatura exterior, agua termal en °C y viento). "
            "Incluye además un configurador interactivo de estadía (noches, suite y ritual termal) con estimación inmediata."
        ),
        "prompt_3_critique": (
            "Ejecuta skills/impeccable/SKILL.md (critique + colorize + adapt) sobre demos/06-termas-patagonia/. "
            "Asegura legibilidad AA en los 4 modos atmosféricos —especialmente sobre el cielo claro de Sol Austral—, "
            "verifica que la capa Canvas de nieve y vapor use pointer-events: none y bajo costo de CPU, "
            "y valida la respuesta en móvil 390px sin saltos ni desbordamientos."
        ),
        "code_highlights": [
            {
                "file": "styles.css",
                "title": "Temas atmosféricos gobernados por data-atmosphere",
                "keywords": ["data-atmosphere", "data-weather", "data-mode", "--sky"],
                "takeaway": "Declarar los cuatro climas como juegos de tokens CSS permite transiciones cinematográficas de cielo, niebla y texto.",
            },
            {
                "file": "app.js",
                "title": "Capas de montaña en parallax y partículas de nieve/vapor",
                "keywords": ["requestAnimationFrame", "canvas", "parallax", "snow"],
                "takeaway": "Combinar siluetas vectoriales a distintas profundidades con partículas ligeras crea inmersión sin videos pesados.",
            },
            {
                "file": "app.js",
                "title": "Calculador de circuito termal y estadía de lujo",
                "keywords": ["nights", "suite", "total", "ritual"],
                "takeaway": "Actualizar el desglose de tarifa al instante reduce la fricción de reserva en hospitalidad de ticket alto.",
            },
        ],
        "critique_checklist": [
            "Contraste AA garantizado en los cuatro climas: Alba, Sol, Ocaso y Noche Nevada",
            "Partículas de nieve y vapor con pointer-events: none y respeto a reduced-motion",
            "Siluetas de cordillera y tarjetas de pozas fluidas sin desbordamiento en 390px",
            "Selector de clima accesible con estado activo inequívoco y telemetría sincronizada",
        ],
        "student_challenge": (
            "Agrega un quinto modo atmosférico 'Tormenta de Lluvia Austral' a Termas Patagonia con gotas diagonales "
            "en el Canvas y recomendación automática de las pozas techadas en el circuito."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Bienvenido al Módulo Dos del megacurso. En la clase seis viajamos a los Andes del sur para diseñar Termas Patagonia, un hotel y santuario termal de alta hospitalidad con parallax de cordillera y cambio dinámico de clima y luz. "
                    "En el sector de viajes de lujo, la mayoría de los sitios muestran las mismas galerías planas con un calendario aburrido incrustado en la cabecera. "
                    "Con la skill impeccable en modo Persuade más Experience buscamos algo muy superior: que el visitante sienta el contraste térmico entre el aire glaciar y el vapor de treinta y nueve grados centígrados desde el primer segundo. "
                    "Construimos un mundo visual propio en DESIGN punto md: pizarra glaciar y basalto termal como base mineral, niebla de nieve para la tipografía limpia, cobre ocaso para los reflejos cálidos y pino austral como acento orgánico. "
                    "Fraunces aporta personalidad editorial con curvas suaves, Plus Jakarta Sans ofrece lectura contemporánea y IBM Plex Mono registra altitudes y temperaturas."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "Lanzamos el primer prompt en GPT-6.3 Astra High solicitando la arquitectura completa de demos barra cero seis termas patagonia. "
                    "El núcleo escenográfico de esta página es un hero panorámico construido en múltiples planos de profundidad: cielo atmosférico, cumbres nevadas lejanas, ladera intermedia de bosques australes, vapor termal en primer plano y la tipografía editorial anclada con equilibrio visual. "
                    "A continuación organizamos la arquitectura de información en tres bloques de alta conversión pensados para huéspedes exigentes: el mapa sensorial del circuito de pozas termales con temperatura exacta y minerales de cada una, la colección de suites arquitectónicas con vista directa a la cordillera y un configurador transparente de estadía. "
                    "Al definir el diseño por capas semánticas y variables CSS desde el turno uno, preparamos el terreno para que el cambio de clima no sea un simple filtro oscuro, sino una transformación integral de luz, ambiente y contraste."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "En el segundo prompt dotamos a Termas Patagonia de su sello interactivo más memorable: un selector de atmósfera y clima en vivo con cuatro estados completos —Alba Glaciar, Sol Austral, Atardecer Cobre y Noche Nevada. "
                    "Al pulsar cualquiera de los cuatro modos, toda la página transiciona con suavidad: cambian los gradientes del cielo, la iluminación de las crestas montañosas, la paleta de acentos y el panel de telemetría ambiental con temperatura exterior, velocidad del viento y calor de la poza principal. "
                    "Simultáneamente, una capa Canvas ultraligera superpuesta dibuja partículas de vapor ascendente en los modos cálidos o copos de nieve cayendo con deriva de viento en Noche Nevada, mientras el scroll acciona el parallax profundo de toda la cordillera. "
                    "Para cerrar el viaje comercial, añadimos un estimador interactivo de estadía donde el huésped elige noches, tipo de suite y ritual termal viendo la inversión actualizada al instante."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Mira en pantalla el resultado real ejecutándose en Google Chrome. "
                    "Antes siquiera de hacer scroll, observa el selector atmosférico en la parte superior: al cambiar de Alba Glaciar a Sol Austral, Atardecer Cobre y finalmente Noche Nevada, el cielo, las montañas y la temperatura cromática de toda la interfaz evolucionan como un timelapse real en la Patagonia. "
                    "Fíjate en la sutil nevada y el vapor termal elevándose sin interferir jamás con la lectura de los titulares en Fraunces. "
                    "Ahora descendemos con el desplazamiento suave: las capas de la cordillera se separan con profundidad serena dando paso al circuito de pozas con sus temperaturas exactas y minerales destacados. "
                    "Más abajo interactuamos con las tarjetas de suites y el configurador de reserva: al mover el deslizador de noches y añadir un ritual nocturno bajo las estrellas, el resumen calcula tarifa, impuestos y experiencias incluidas en tiempo real."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Analicemos la ingeniería dentro de demos barra cero seis termas patagonia que hace que este efecto sea tan liviano y mantenible. "
                    "En styles punto css, todo el sistema climático se controla mediante un único atributo de datos en el elemento raíz, como data atmosphere o data mode. "
                    "Cada estado redefine tokens semánticos de cielo superior, horizonte, silueta lejana, superficie de tarjeta y color de texto con transiciones de seiscientos milisegundos, de modo que el JavaScript nunca manipula estilos en línea dispersos. "
                    "En app punto js, el motor de partículas en Canvas adapta tanto la velocidad vertical como la opacidad y dirección del viento según el clima activo: valores negativos suaves para el vapor termal que sube y vectores positivos con oscilación sinusoidal para los copos de nieve. "
                    "Todo se suspende automáticamente si el usuario tiene activado prefers reduced motion o cuando el hero sale fuera de la ventana visible."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "En el tercer prompt aplicamos critique, colorize y adapt de la skill impeccable para someter los cuatro modos climáticos a pruebas reales de legibilidad en escritorio y móvil. "
                    "Un error muy frecuente en sitios con cambio de tema o clima es que el modo nocturno se ve espectacular pero el modo luminoso rompe por completo el contraste de los textos blancos. "
                    "Durante nuestra auditoría ajustamos explícitamente la tinta principal, los bordes de tarjeta y los velos sutiles de lectura en Sol Austral para cumplir contraste doble A en cada botón, titular y cifra de telemetría ambiental. "
                    "También confirmamos que el Canvas atmosférico lleve pointer events none para nunca bloquear clics ni selección de texto, verificamos la suspensión limpia bajo prefers reduced motion y optimizamos la barra selectora de climas en móvil trescientos noventa píxeles como una fila compacta de cuatro chips táctiles que caben sin desbordamiento horizontal."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto",
                "text": (
                    "Nuestro gate automatizado de Playwright confirma el paso perfecto en escritorio y móvil: cero errores en consola, cero imágenes rotas, tipografía Fraunces, Plus Jakarta Sans e IBM Plex Mono cargada, respuesta verificada en cada modo climático y cero píxeles de scroll horizontal en trescientos noventa píxeles. "
                    "Puedes experimentar los cuatro climas ahora mismo en la demo en vivo en aulasdeia punto com barra demos barra astra web pro barra cero seis termas patagonia. "
                    "El código completo y la guía DESIGN punto md están listos para clonar en GitHub dentro de codeaustral oss barra astra web pro megacurso. "
                    "Tu reto práctico es añadir un quinto clima llamado Tormenta Austral con lluvia inclinada en Canvas y un aviso inteligente que destaque las pozas cubiertas. "
                    "En la clase siete entraremos al terreno de la ciencia y la salud con Helix Bio, una plataforma clínica de genómica con hélice de ADN interactiva."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Cuál es la mejor estrategia técnica para gobernar 4 modos de clima y luz sin ensuciar el JavaScript?",
                "Usar un único atributo de datos en `:root` o `body` que cambie tokens CSS semánticos (cielo, montañas, superficies y contraste de tinta).",
                [
                    "Alternar un atributo de datos en el documento que redefina un juego completo de variables CSS semánticas por clima.",
                    "Duplicar cuatro archivos HTML completos y recargar la página en cada clic.",
                    "Cambiar manualmente el estilo en línea de 80 elementos dentro de JavaScript.",
                    "Aplicar un filtro `invert(1)` sobre toda la página.",
                ],
            ),
            (
                "¿Qué problema crítico suele aparecer al pasar de un modo nocturno a un modo diurno luminoso y cómo lo corrige la auditoría impeccable?",
                "El texto claro pierde contraste sobre cielos luminosos; se corrige redefiniendo tokens de tinta y scrims sutiles para cumplir AA en los 4 modos.",
                [
                    "Pérdida de contraste en titulares y controles sobre fondo claro; se corrige ajustando tokens de texto y velos de legibilidad para cumplir AA en cada modo.",
                    "Las imágenes SVG desaparecen durante el día.",
                    "El navegador bloquea las fuentes de Google en temas claros.",
                    "El scroll horizontal se duplica automáticamente al cambiar de color.",
                ],
            ),
            (
                "¿Qué regla CSS debe llevar siempre una capa Canvas decorativa de nieve o vapor superpuesta al hero?",
                "`pointer-events: none` garantiza que todos los clics, hovers y selecciones atraviesen hacia los botones reales debajo.",
                [
                    "`pointer-events: none` para no bloquear jamás botones, enlaces ni controles subyacentes.",
                    "`z-index: -9999` para ocultarla detrás del color de fondo.",
                    "`display: inline-table` para centrar las partículas.",
                    "`overflow: scroll` para permitir arrastrar cada copo de nieve.",
                ],
            ),
        ],
    },
    7: {
        "num": 7,
        "id": "es-l07",
        "demo_slug": "07-helix-bio",
        "slug": "helix-bio-plataforma-genomica-dna-biomarcadores",
        "title": "Helix Bio: Plataforma clínica de genómica y hélice DNA",
        "intro_sub": "Clase 7 · Helix Bio: Hélice DNA 3D y panel de biomarcadores",
        "next_title": "Monolith Drop: E-commerce streetwear y carrito en vivo",
        "is_final": False,
        "prog_idx": 2,
        "seed": 307,
        "mode": "Operate + Read",
        "palette": [
            ("Porcelana Clínica", "#F7FAFC"),
            ("Tinta Diagnóstica", "#0C1B2A"),
            ("Cobalto Hélice", "#1D63ED"),
            ("Turquesa Ensayo", "#0FA3B1"),
            ("Coral Variante", "#E5484D"),
        ],
        "typography": {
            "display": "Plus Jakarta Sans",
            "body": "Inter",
            "mono": "JetBrains Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/07-helix-bio/index.html",
        "repo_url": f"{BASE_REPO_URL}/07-helix-bio",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Actúa con skills/impeccable/SKILL.md en modo Operate + Read. Crea 'Helix Bio' en demos/07-helix-bio/ "
            "(DESIGN.md, index.html, styles.css, app.js): una plataforma clínica de genómica y longevidad preventiva con máxima claridad científica. "
            "Paleta limpia sobre porcelana clínica (#F7FAFC), tinta diagnóstica (#0C1B2A), cobalto hélice (#1D63ED), "
            "turquesa ensayo (#0FA3B1) y coral reservado únicamente para alertas de variantes (#E5484D). "
            "Tipografía Plus Jakarta Sans, Inter y JetBrains Mono para secuencias de pares de bases y rangos de laboratorio."
        ),
        "prompt_2": (
            "Programa en demos/07-helix-bio/app.js una hélice de doble cadena DNA en proyección 3D interactiva sobre HTML5 Canvas "
            "que el usuario pueda rotar arrastrando el puntero y donde cada par de bases (A-T, C-G) se ilumina al inspeccionar un gen. "
            "Conecta un panel clínico de biomarcadores con filtros por categoría (Cardiometabólico, Longevidad, Farmacogenómica, Inflamación), "
            "buscador en tiempo real, barras de rango óptimo versus valor del paciente y ficha detallada de recomendación médica."
        ),
        "prompt_3_critique": (
            "Audita demos/07-helix-bio/ con skills/impeccable/SKILL.md (critique + clarify + harden + adapt). "
            "Asegura que los estados de biomarcadores (Óptimo, En observación, Atención) combinen icono, etiqueta clara y color AA, "
            "que la búsqueda maneje estado vacío elegante, que la hélice 3D escale con nitidez HiDPI y que móvil 390px "
            "organice filtros y tarjetas sin ningún desbordamiento."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Proyección 3D trigonométrica de doble hélice DNA en Canvas",
                "keywords": ["Math.sin", "Math.cos", "perspective", "base"],
                "takeaway": "Ordenar los pares de bases por profundidad Z antes de dibujarlos genera ilusión 3D realista sin dependencias pesadas.",
            },
            {
                "file": "app.js",
                "title": "Motor de filtrado clínico y sincronización con genes",
                "keywords": ["filter", "biomarker", "category", "gene"],
                "takeaway": "Al seleccionar una variante genética, la hélice resalta el locus correspondiente vinculando visualización y datos.",
            },
            {
                "file": "styles.css",
                "title": "Superficie clínica luminosa y barras de rango diagnóstico",
                "keywords": ["--clinical", "range", "badge", "tabular-nums"],
                "takeaway": "Un tema luminoso de alta precisión transmite rigor médico y facilita la comprensión de rangos de referencia.",
            },
        ],
        "critique_checklist": [
            "Tema clínico luminoso con contraste AA estricto en etiquetas diagnósticas y rangos",
            "Estado vacío claro si una búsqueda de gen o biomarcador no devuelve coincidencias",
            "Hélice DNA interactiva con rotación por arrastre y ordenación de profundidad Z",
            "Filtros de categoría y tabla de biomarcadores legibles sin scroll lateral en 390px",
        ],
        "student_challenge": (
            "Añade un botón de 'Comparar visita anterior' en Helix Bio que muestre sobre cada barra de biomarcador "
            "el delta histórico de los últimos seis meses con tendencia positiva o negativa."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "En la séptima clase exploramos uno de los dominios más exigentes del diseño de producto: la salud digital y la biotecnología con Helix Bio, una plataforma clínica de genómica y biomarcadores. "
                    "Aquí rompemos deliberadamente con los fondos negros neón que suelen usarse como cliché futurista cuando alguien pide ciencia con inteligencia artificial. "
                    "En la medicina real, tanto los clínicos como los pacientes necesitan confianza, calma cognitiva y legibilidad inmediata durante sesiones largas de análisis. "
                    "Usando la skill impeccable en modo Operate combinado con Read, construimos en DESIGN punto md una paleta luminosa de porcelana clínica y tinta azul marino profunda, con cobalto científico para la cadena principal de ADN, turquesa de ensayo para rangos óptimos y coral reservado estrictamente a variantes que requieren atención médica. "
                    "Plus Jakarta Sans ordena la jerarquía, Inter sostiene las explicaciones clínicas y JetBrains Mono alinea loci genéticos, pares de bases y unidades de laboratorio."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "En el primer prompt le pedimos a GPT-6.3 Astra High diseñar demos barra cero siete helix bio como un espacio de trabajo diagnóstico de dos columnas equilibradas en escritorio. "
                    "A la izquierda, el módulo de visualización genómica alberga la hélice interactiva junto con la lectura de secuencia en tiempo real y los metadatos estructurados del panel del paciente. "
                    "A la derecha, el tablero clínico muestra métricas resumen de biomarcadores en rango óptimo, filtros por sistema biológico —cardiometabólico, longevidad, farmacogenómica e inflamación—, un buscador instantáneo por gen y las tarjetas detalladas con barra visual de referencia. "
                    "Fíjate en por qué especificar el modo Read junto con Operate resulta tan valioso: obliga a Astra a cuidar el ancho máximo de línea en las notas clínicas, evitar siglas crípticas sin contexto y traducir hallazgos complejos en lenguaje claro sin sacrificar rigor científico."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "Con el segundo prompt damos vida a la doble hélice de ADN y al panel de biomarcadores sincronizado. "
                    "En lugar de cargar un archivo tres D gigante de varios megabytes que retrasa el primer pintado, le pedimos a GPT-6.3 Astra High que programe una proyección tres D matemática limpia en HTML5 Canvas. "
                    "Cada escalón de la doble hélice calcula su posición angular mediante seno y coseno, aplica escala por perspectiva y ordena los nucleótidos por profundidad Z para que las hebras delanteras oculten naturalmente a las traseras al rotar. "
                    "El usuario puede arrastrar la hélice con el puntero o el dedo para inspeccionarla desde cualquier ángulo, o hacer clic en cualquier gen del panel clínico —como APOE, MTHFR o CYP2C19— para que la hélice resalte ese locus exacto y abra la ficha completa con rango de laboratorio, interpretación clínica y hábitos recomendados."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Observa Helix Bio corriendo en vivo en Google Chrome. "
                    "Lo primero que llama la atención es la claridad serena del lienzo porcelana clínica: la doble hélice en azul cobalto y turquesa gira suavemente con profundidad real y pares de bases adenina-timina y citosina-guanina diferenciados con nitidez. "
                    "Mira cuando arrastramos el ratón sobre el Canvas: respondemos al ángulo de rotación con inercia fluida y la etiqueta del locus activo se actualiza en tiempo real sin tirones. "
                    "Ahora pasamos al panel de biomarcadores y pulsamos los filtros de Cardiometabólico, Longevidad y Farmacogenómica: las tarjetas se filtran al instante mostrando la posición exacta del paciente dentro de la barra de referencia óptima, en observación o en alerta coral. "
                    "Al seleccionar una variante específica, el panel de detalle expone la secuencia de pares de bases, unidades en JetBrains Mono y recomendaciones accionables con orden editorial impecable."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Veamos el código real en demos barra cero siete helix bio barra app punto js. "
                    "La pieza más elegante es el algoritmo del pintor aplicado a la doble hélice: en cada cuadro generamos una lista de nodos y enlaces correspondientes a las dos cadenas de fosfato y sus puentes de hidrógeno, calculamos su coordenada Z proyectada y ordenamos el arreglo de atrás hacia adelante antes de dibujar. "
                    "Escalando el radio y la opacidad de cada esfera según su profundidad conseguimos una tridimensionalidad convincente a sesenta cuadros por segundo en apenas cien líneas de JavaScript puro y cero dependencias. "
                    "En paralelo, la barra de rango clínico calcula el porcentaje relativo del valor del paciente entre el mínimo y máximo de laboratorio mediante una función clamp pura, colocando el marcador exactamente sobre su posición y evitando que valores atípicos rompan el diseño o se salgan jamás del contenedor."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "En el tercer prompt lanzamos critique, clarify, harden y adapt de impeccable porque en interfaces médicas los casos límite importan el doble que en un sitio promocional. "
                    "Durante la revisión reforzamos tres detalles fundamentales de calidad clínica. "
                    "Primero, nunca dependemos solo del color para comunicar riesgo: cada indicador de biomarcador combina texto explícito —Óptimo, En observación o Atención—, símbolo geométrico y contraste doble A verificado sobre la porcelana clara. "
                    "Segundo, aplicando el comando harden añadimos un estado vacío limpio y orientativo cuando el usuario busca un gen inexistente, junto con un botón rápido para limpiar filtros y recuperar el panel completo en un clic. "
                    "Tercero, en móvil trescientos noventa píxeles ajustamos la altura proporcional del Canvas de la hélice y organizamos las pestañas de categorías en chips limpios, logrando cero desbordamiento horizontal y lectura cómoda con una mano."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto",
                "text": (
                    "Playwright valida toda la plataforma Helix Bio: cero errores de consola, fuentes Plus Jakarta Sans, Inter y JetBrains Mono activas, Canvas HiDPI funcionando con respuesta real al arrastre y los filtros de biomarcadores, y cero píxeles de desbordamiento en escritorio y móvil. "
                    "Puedes inspeccionar la hélice interactiva y explorar los biomarcadores en vivo en aulasdeia punto com barra demos barra astra web pro barra cero siete helix bio. "
                    "Todo el código fuente y DESIGN punto md están publicados en GitHub bajo codeaustral oss barra astra web pro megacurso. "
                    "Tu reto práctico de esta clase es añadir un modo de comparación histórica que dibuje el marcador de hace seis meses sobre cada barra clínica y muestre la mejora porcentual del paciente. "
                    "En la clase ocho cambiamos de ritmo por completo hacia el comercio electrónico de alto impacto con Monolith Drop, un lanzamiento de sneakers con lookbook parallax y carrito en vivo."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Por qué elegimos un tema luminoso ('porcelana clínica') en Helix Bio en lugar de un tema oscuro neón?",
                "En plataformas médicas y de lectura de datos clínicos, un fondo limpio de alto contraste transmite rigor científico y reduce la fatiga visual.",
                [
                    "Porque refuerza la confianza diagnóstica, mejora la lectura prolongada de rangos clínicos y reserva el color coral solo para alertas reales.",
                    "Porque Canvas no puede dibujar formas 3D sobre fondos oscuros.",
                    "Porque los temas claros no necesitan pruebas de contraste AA.",
                    "Para impedir que la página funcione en teléfonos móviles.",
                ],
            ),
            (
                "¿Cómo consigue la hélice DNA 3D en Canvas que las hebras frontales tapen correctamente a las traseras sin usar WebGL?",
                "Calculando la profundidad Z proyectada de cada nucleótido y ordenando los elementos de atrás hacia adelante (algoritmo del pintor) antes de dibujar.",
                [
                    "Ordenando los nodos y enlaces por su coordenada de profundidad Z antes de pintarlos, escalando tamaño y opacidad según la distancia.",
                    "Dibujando siempre la misma imagen PNG girada con CSS.",
                    "Ocultando la mitad de la hélice en cada fotograma.",
                    "Reduciendo la velocidad de la animación a 5 fps.",
                ],
            ),
            (
                "¿Qué aporta el comando `harden` de impeccable al buscador y panel de biomarcadores?",
                "Cubre casos borde reales como búsquedas sin resultados, valores fuera de rango y botones de restablecimiento claros.",
                [
                    "Maneja casos límite como búsquedas sin coincidencias con estado vacío útil y valores atípicos acotados dentro de la barra de rango.",
                    "Elimina el campo de búsqueda para evitar errores del usuario.",
                    "Desactiva todos los filtros en pantallas de escritorio.",
                    "Oculta los valores numéricos de laboratorio.",
                ],
            ),
        ],
    },
    8: {
        "num": 8,
        "id": "es-l08",
        "demo_slug": "08-monolith-drop",
        "slug": "monolith-drop-ecommerce-streetwear-carrito",
        "title": "Monolith Drop: E-commerce streetwear y carrito en vivo",
        "intro_sub": "Clase 8 · Monolith Drop: Lookbook parallax y carrito vivo",
        "next_title": "Kinetik OS: Portafolio tipo sistema operativo y Cmd+K",
        "is_final": False,
        "prog_idx": 3,
        "seed": 308,
        "mode": "Persuade + Operate",
        "palette": [
            ("Asfalto Puro", "#0A0A0A"),
            ("Concreto Urbano", "#1E1E1E"),
            ("Voltio Ácido", "#D4FF00"),
            ("Tiza Editorial", "#F5F5F3"),
            ("Titanio Neutro", "#8A8A85"),
        ],
        "typography": {
            "display": "Anton",
            "body": "Inter",
            "mono": "Space Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/08-monolith-drop/index.html",
        "repo_url": f"{BASE_REPO_URL}/08-monolith-drop",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Actúa con skills/impeccable/SKILL.md en modo Persuade + Operate. Crea 'Monolith Drop — Edition 04' en "
            "demos/08-monolith-drop/ (DESIGN.md, index.html, styles.css, app.js): una flagship de lanzamiento limitado de sneakers y streetwear. "
            "Paleta de alto impacto urbano: asfalto puro (#0A0A0A), concreto (#1E1E1E), tiza editorial (#F5F5F3) y acento voltio ácido (#D4FF00). "
            "Tipografía condensada Anton para titulares de drop, Inter para ficha técnica y Space Mono para tallas, SKU y contador regresivo. "
            "Incluye hero editorial con reloj de drop en vivo, lookbook con parallax asimétrico y ficha destacada del modelo Monolith 04."
        ),
        "prompt_2": (
            "Implementa en demos/08-monolith-drop/ un flujo completo de compra interactiva: selector de 3 colorways "
            "(Obsidian, Chalk Concrete, Volt Signal) que actualiza fotografía/galería, precio y SKU en vivo; selector de talla US/EU "
            "con disponibilidad real y aviso de últimas unidades; un cajón lateral de carrito deslizable con suma/resta de cantidades, "
            "eliminación de artículos, barra de envío gratuito, código promocional ('MONOLITH15') y persistencia en localStorage."
        ),
        "prompt_3_critique": (
            "Audita demos/08-monolith-drop/ con skills/impeccable/SKILL.md (critique + bolder + adapt). "
            "Verifica contraste del texto negro sobre voltio ácido (#D4FF00), asegura que el cajón de carrito atrape el foco "
            "y cierre con tecla Escape o clic en el backdrop, comprueba botones táctiles de talla en móvil 390px "
            "y elimina cualquier salto de layout cuando aparece el contador o el badge del carrito."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Estado persistente del carrito con códigos promocionales",
                "keywords": ["localStorage", "cart", "subtotal", "promo"],
                "takeaway": "Persistir el carrito por clave de SKU y talla permite añadir múltiples variantes del mismo sneaker sin sobrescribirlas.",
            },
            {
                "file": "styles.css",
                "title": "Lookbook editorial en parallax y cajón deslizable GPU",
                "keywords": ["translateX", "drawer", "--volt", "backdrop"],
                "takeaway": "Animar el cajón con transform translateX y transición cubic-bezier entrega apertura fluida a 60 fps.",
            },
            {
                "file": "index.html",
                "title": "Selector de tallas, swatches y diálogo de carrito accesible",
                "keywords": ["aria-modal", "data-size", "data-color"],
                "takeaway": "Separar variantes por atributos data limpia el código y garantiza compatibilidad con lectores de pantalla y teclado.",
            },
        ],
        "critique_checklist": [
            "Texto obsidiana (#0A0A0A) sobre acento voltio (#D4FF00) con contraste AAA (>15:1)",
            "Cajón de carrito accesible con cierre por Escape, backdrop y actualización de subtotal en vivo",
            "Variantes identificadas por combinación modelo + colorway + talla sin colisiones",
            "Cuadrícula de tallas y lookbook completamente responsivos en 390px sin overflow",
        ],
        "student_challenge": (
            "Añade un catálogo secundario de tres prendas cápsula (hoodie, gorra técnica y calcetines) en Monolith Drop "
            "que se puedan agregar con un clic directamente desde el lookbook al mismo carrito persistente."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "En la clase ocho nos metemos de lleno en el comercio electrónico de alto deseo con Monolith Drop, un lanzamiento limitado de sneakers y moda urbana que combina lookbook en parallax con un carrito de compra totalmente funcional. "
                    "Las tiendas genéricas suelen fallar porque tratan un lanzamiento exclusivo igual que un catálogo de ferretería: cuadrículas apretadas, fichas frías y cero tensión editorial. "
                    "Aquí activamos la skill impeccable combinando Persuade para el relato aspiracional del lookbook y Operate para que elegir talla, cambiar de color y pagar en el carrito sea rapidísimo y sin fricción. "
                    "Definimos un mundo visual contundente en DESIGN punto md: asfalto puro y concreto oscuro, tiza editorial de altísimo contraste y un único golpe de voltio ácido para llamadas a la acción clave. "
                    "La tipografía condensada Anton domina los titulares del drop, Inter aclara materiales y envíos, y Space Mono aporta códigos SKU, numeración de edición limitada y reloj regresivo."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "En el primer prompt le pedimos a GPT-6.3 Astra High estructurar demos barra cero ocho monolith drop con el ritmo visual de una flagship digital contemporánea. "
                    "La cabecera minimalista mantiene siempre visible el estado activo del lanzamiento y el botón del carrito con contador numérico actualizado en tiempo real. "
                    "El hero abre con tipografía condensada de gran escala, contador regresivo vivo y fotografía dramática del modelo Monolith cero cuatro. "
                    "Debajo diseñamos un lookbook editorial con composiciones asimétricas y parallax espacial que muestran textura, suela esculpida y proporciones reales antes de aterrizar en el configurador principal de producto. "
                    "Separar desde el principio el catálogo de variantes en un diccionario de datos limpio dentro de app punto js permite que cada colorway tenga su propio código SKU, inventario real por talla, descripción de materiales y acento visual sin duplicar bloques HTML ni perder consistencia."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "Con el segundo prompt construimos toda la lógica transaccional real de un comercio electrónico moderno en JavaScript nativo sin dependencias externas. "
                    "Primero, el selector de tres colorways —Obsidian, Chalk Concrete y Volt Signal— cambia al instante la galería visual, el código SKU, el precio y la disponibilidad exacta de tallas. "
                    "Segundo, la matriz de tallas valida stock real por variante, marca visualmente las tallas agotadas y orienta con una indicación clara si el comprador intenta añadir a la bolsa sin haber elegido talla previamente. "
                    "Tercero, al pulsar añadir se desliza suavemente el cajón lateral del carrito mostrando miniatura, colorway, talla, controles táctiles de más y menos cantidad, eliminación rápida, barra de progreso dinámica hacia envío exprés gratuito y un campo real de cupón promocional con el código MONOLITH quince que recalcula descuentos, subtotal y total guardando todo en localStorage."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Veamos Monolith Drop corriendo en directo en Google Chrome. "
                    "Observa el impacto inmediato del hero: la tipografía Anton a escala de póster junto al reloj de cuenta regresiva en Space Mono establece urgencia sin parecer publicidad invasiva. "
                    "Al deslizarnos por el lookbook, las imágenes editoriales y los bloques de texto técnico se mueven en capas de parallax suaves que realzan la silueta del calzado. "
                    "Llegamos al configurador: pulsamos las muestras de color para alternar entre Obsidian, Chalk Concrete y Volt Signal, elegimos una talla disponible y hacemos clic en añadir a la bolsa. "
                    "Inmediatamente se abre el cajón lateral deslizable desde la derecha: vemos el artículo agregado, subimos la cantidad, aplicamos el descuento y notamos cómo la barra de envío gratuito se completa y el subtotal se actualiza sin parpadeos. "
                    "Al pulsar Escape, el cajón cierra limpio devolviéndonos al lookbook."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Estudiemos tres detalles de código real en demos barra cero ocho monolith drop que separan una tienda profesional de un juguete académico. "
                    "Primero, la clave compuesta del carrito: cada línea se indexa por una combinación única de identificador de modelo, colorway y talla. "
                    "Así, si el cliente compra un par Obsidian en talla diez y otro Chalk en talla diez, conviven como artículos separados, mientras que añadir otro igual simplemente incrementa su cantidad. "
                    "Segundo, el cajón lateral utiliza transform translate X cien por ciento cuando está oculto y cero al abrirse, animado por GPU con una curva cubic bezier enérgica y un fondo backdrop con desenfoque ligero. "
                    "Tercero, la serialización defensiva en localStorage envuelve JSON punto parse en un bloque try catch, de modo que incluso si el navegador tiene datos corruptos o antiguos, la tienda se recupera con un carrito limpio sin romperse jamás."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "En el tercer prompt aplicamos critique, bolder y adapt de impeccable sobre las vistas de mil cuatrocientos cuarenta y trescientos noventa píxeles. "
                    "Un punto crítico en paletas con acento amarillo lima o voltio ácido es el contraste: jamás se debe poner texto blanco sobre voltio porque resulta ilegible en cualquier pantalla. "
                    "Nuestra auditoría verificó que todo botón, etiqueta o insignia en voltio lleve tinta asfalto negro puro, logrando un contraste superior a quince a uno, muy por encima del estándar triple A. "
                    "También pulimos la accesibilidad del cajón de carrito agregando atributo aria modal, retorno limpio del foco, cierre inmediato con tecla Escape y botón de cierre amplio en la esquina superior. "
                    "Por último, en móvil trescientos noventa píxeles adaptamos el cajón al cien por cien del ancho y dispusimos la grilla de tallas en columnas táctiles generosas para comprar cómodamente con el pulgar."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto",
                "text": (
                    "Nuestro sistema automatizado de Playwright confirma cero errores de consola, carga completa de fuentes Anton, Inter y Space Mono, cero imágenes rotas, respuesta real al selector de colorways, tallas y cajón de carrito, y cero desbordamiento horizontal en escritorio y móvil. "
                    "Prueba tú mismo el flujo de compra completo en aulasdeia punto com barra demos barra astra web pro barra cero ocho monolith drop, incluyendo el código promocional MONOLITH quince y recargando la página para ver la persistencia del carrito. "
                    "Tienes todo el repositorio disponible en GitHub en codeaustral oss barra astra web pro megacurso. "
                    "Tu reto práctico de esta clase es sumar tres prendas cápsula al lookbook —un hoodie, una gorra técnica y calcetines— con botón de compra rápida directo al carrito. "
                    "En la clase nueve vamos a construir una de las experiencias más creativas del curso: Kinetik OS, un portafolio interactivo tipo sistema operativo con ventanas arrastrables y paleta Comando K."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Por qué debemos indexar los ítems del carrito por clave compuesta (`modelo + colorway + talla`)?",
                "Permite distinguir variantes del mismo producto sin sobrescribirlas y agrupar cantidades solo cuando coinciden exactamente todas las variantes.",
                [
                    "Para que dos tallas o colores distintos del mismo sneaker se listen por separado mientras las copias idénticas suman cantidad.",
                    "Porque localStorage solo guarda strings de más de 50 caracteres.",
                    "Para impedir que el usuario compre más de un par.",
                    "Para desactivar los códigos promocionales en móvil.",
                ],
            ),
            (
                "¿Qué regla de contraste es indispensable al usar un acento neón luminoso como voltio ácido (#D4FF00)?",
                "Usar tinta negra o casi negra (#0A0A0A) encima del voltio logra contraste >15:1, mientras que el texto blanco encima falla completamente.",
                [
                    "Usar siempre texto oscuro (#0A0A0A) sobre el fondo voltio, nunca texto blanco.",
                    "Reducir la opacidad del botón al 30% para suavizarlo.",
                    "Colocar texto amarillo sobre fondo blanco.",
                    "Evitar botones primarios y usar solo enlaces subrayados.",
                ],
            ),
            (
                "¿Qué comportamiento de accesibilidad y UX debe incluir un cajón lateral de carrito (`drawer`)?",
                "Cierre con tecla Escape, cierre al pulsar el backdrop oscuro, rol/aria-modal y transición fluida mediante `transform: translateX`.",
                [
                    "Atributo aria-modal, cierre con tecla Escape o clic en el backdrop y animación fluida por transform translateX.",
                    "Bloquear la tecla Escape hasta completar el pago.",
                    "Abrir una nueva ventana emergente del navegador en cada adición.",
                    "Animar la propiedad `left` desde -1000px sin GPU.",
                ],
            ),
        ],
    },
    9: {
        "num": 9,
        "id": "es-l09",
        "demo_slug": "09-kinetik-os",
        "slug": "kinetik-os-portafolio-sistema-operativo-cmd-k",
        "title": "Kinetik OS: Portafolio tipo sistema operativo y Cmd+K",
        "intro_sub": "Clase 9 · Kinetik OS: Ventanas arrastrables y Cmd+K",
        "next_title": "Solaris Festival: Agenda interactiva, mapa y despliegue",
        "is_final": False,
        "prog_idx": 0,
        "seed": 309,
        "mode": "Experience + Operate",
        "palette": [
            ("Lienzo Obsidiana", "#0B0D12"),
            ("Vidrio Esmerilado", "#171C28"),
            ("Índigo Foco", "#5B8CFF"),
            ("Menta Estado", "#34D399"),
            ("Coral Cierre", "#FB7185"),
        ],
        "typography": {
            "display": "Plus Jakarta Sans",
            "body": "Inter",
            "mono": "JetBrains Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/09-kinetik-os/index.html",
        "repo_url": f"{BASE_REPO_URL}/09-kinetik-os",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Actúa con skills/impeccable/SKILL.md en modo Experience + Operate. Construye 'Kinetik OS' en demos/09-kinetik-os/ "
            "(DESIGN.md, index.html, styles.css, app.js): un portafolio creativo interactivo diseñado como un sistema operativo de escritorio "
            "minimalista. Paleta obsidiana (#0B0D12), superficies vidrio esmerilado (#171C28), índigo de foco (#5B8CFF), "
            "menta de estado (#34D399) y coral de control (#FB7185). Tipografía Plus Jakarta Sans, Inter y JetBrains Mono. "
            "Incluye barra de menú superior con reloj en vivo, escritorio con widgets, dock inferior y 5 apps internas "
            "(Proyectos, Sobre Mí, Terminal interactiva, Notas de Diseño y Contacto)."
        ),
        "prompt_2": (
            "Programa en demos/09-kinetik-os/app.js un gestor real de ventanas con z-index dinámico al enfocar, "
            "arrastre suave por barra de título con Pointer Events acotado dentro del viewport, minimizar al dock, maximizar y cerrar. "
            "Construye una paleta de comandos global activable con Cmd+K / Ctrl+K y desde la barra superior, con búsqueda difusa en vivo, "
            "navegación por flechas y Enter para lanzar apps, cambiar fondos de escritorio o copiar el correo. "
            "Incluye además una app Terminal funcional que responda a comandos reales (help, projects, stack, theme, clear)."
        ),
        "prompt_3_critique": (
            "Audita demos/09-kinetik-os/ con skills/impeccable/SKILL.md (critique + delight + adapt). "
            "Evita que las ventanas arrastrables queden atrapadas fuera de la pantalla, haz que la paleta Cmd+K capture el foco al abrir "
            "y cierre limpio con Escape, y transforma el escritorio en una experiencia tipo iOS/launcher de hojas apiladas en móvil 390px "
            "sin ventanas superpuestas imposibles ni desbordamiento horizontal."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Gestor de ventanas con Pointer Events y pila z-index",
                "keywords": ["pointerdown", "setPointerCapture", "zIndex", "clamp"],
                "takeaway": "setPointerCapture mantiene el arrastre fluido incluso si el cursor se mueve más rápido que el marco de la ventana.",
            },
            {
                "file": "app.js",
                "title": "Paleta Cmd+K con filtrado y navegación por teclado",
                "keywords": ["metaKey", "ctrlKey", "ArrowDown", "palette"],
                "takeaway": "Interceptar Meta+K y Ctrl+K con prevención de conflicto nativo entrega velocidad de power-user en Mac y Windows.",
            },
            {
                "file": "styles.css",
                "title": "Glassmorphism sobrio y adaptación móvil tipo launcher",
                "keywords": ["backdrop-filter", "@media", "dock", "window"],
                "takeaway": "En pantallas de 390px las ventanas pasan a vistas limpias a ancho completo manteniendo el dock accesible abajo.",
            },
        ],
        "critique_checklist": [
            "Arrastre acotado a los bordes visibles para nunca perder una barra de título",
            "Paleta Cmd+K / Ctrl+K operable 100% con teclado (flechas, Enter, Escape)",
            "App Terminal con comandos reales útiles (help, projects, stack, theme, clear)",
            "Adaptación móvil 390px tipo launcher moderno sin ventanas flotantes encimadas",
        ],
        "student_challenge": (
            "Agrega una sexta aplicación a Kinetik OS —un reproductor de música ambiente o visor de estudios de caso—"
            "registrada tanto en el dock como en la paleta Cmd+K y en los comandos de la terminal."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Si alguna vez has querido construir un portafolio que un reclutador o cliente recuerde durante meses, la clase nueve te va a encantar: hoy construimos Kinetik OS, un portafolio interactivo diseñado como un sistema operativo de escritorio real con ventanas arrastrables y paleta de comandos Comando K. "
                    "Aquí combinamos Experience y Operate dentro de la skill impeccable: la metáfora de sistema operativo sorprende de inmediato, pero solo funciona si se comporta con la misma precisión ergonómica que un escritorio real. "
                    "Establecemos un mundo visual sobrio y elegante en DESIGN punto md: lienzo obsidiana con fondos sutiles intercambiables, ventanas de vidrio esmerilado con bordes luminosos de un píxel, índigo de foco para la ventana activa y acentos menta y coral para estados del sistema. "
                    "Plus Jakarta Sans aporta limpieza de interfaz nativa, Inter ordena el contenido de proyectos y JetBrains Mono brilla en la barra de estado, los atajos de teclado y la terminal interactiva."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "En el primer prompt instruimos a GPT-6.3 Astra High para que organice demos barra cero nueve kinetik os como un verdadero entorno de ventanas modular. "
                    "Definimos cuatro capas claras del sistema: la barra superior con nombre del estudio, botón visible de búsqueda Comando K y reloj en vivo; el lienzo de escritorio con un par de widgets elegantes y accesos directos; la capa de ventanas gestionadas dinámicamente; y el dock inferior flotante con indicadores de aplicaciones abiertas. "
                    "Dentro del sistema incluimos cinco aplicaciones con contenido real: Proyectos con estudios de caso filtrables, Sobre Mí con trayectoria, una Terminal interactiva que responde comandos de verdad, Notas de Diseño con principios de trabajo y Contacto directo. "
                    "Al registrar cada aplicación en un manifiesto único dentro de app punto js, el dock, los iconos del escritorio y la paleta de comandos comparten exactamente la misma definición."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "En el segundo prompt programamos las tres mecánicas de ingeniería que hacen sentir a Kinetik OS genuinamente vivo. "
                    "Primero, el gestor de ventanas con Pointer Events: al pulsar la barra de título, la ventana salta al frente incrementando un contador global de z-index, captura el puntero con setPointerCapture y se desplaza por la pantalla mediante transformaciones suaves acotadas dentro del viewport, con soporte real para minimizar al dock, maximizar y cerrar. "
                    "Segundo, la paleta de comandos global activable tanto con Comando K en Mac como con Control K en Windows o desde la barra superior: filtra aplicaciones, proyectos y acciones rápidas mientras escribes y permite navegar todo con flechas arriba, abajo, Enter y Escape. "
                    "Tercero, la aplicación Terminal interpreta comandos reales como help, projects, stack, theme y clear, convirtiendo el portafolio en una experiencia interactiva que demuestra dominio técnico en vivo."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Observa Kinetik OS ejecutándose en tiempo real en Google Chrome. "
                    "Al arrancar, el escritorio recibe al visitante con una composición equilibrada y serena: reloj en directo en la barra superior, dock minimalista flotante abajo y una ventana de bienvenida perfectamente encuadrada sobre el lienzo obsidiana. "
                    "Mira cuando pulsamos los iconos del dock para abrir Proyectos y la Terminal interactiva: cada ventana aparece con su punto indicador activo en el dock y, al hacer clic sobre cualquiera de ellas, asciende inmediatamente al primer plano actualizando su borde índigo de foco. "
                    "Ahora arrastramos la barra de título por el escritorio: el movimiento es sedoso, acotado y sin selección accidental de texto. "
                    "A continuación presionamos Comando K: aparece la paleta centrada sobre un desenfoque sutil, escribimos work, los resultados se filtran al instante y al pulsar Enter lanzamos la vista deseada antes de cerrar limpio con Escape."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Abramos demos barra cero nueve kinetik os barra app punto js para ver por qué el arrastre y los atajos funcionan con solidez industrial. "
                    "El error más común al programar arrastre con mousemove es que si mueves el ratón rápido fuera de la barra de título, la ventana se queda atascada. "
                    "Aquí usamos pointerdown junto con element punto setPointerCapture: mientras el botón permanece pulsado, el navegador dirige todos los eventos pointermove hacia ese manejador hasta pointerup, funcionando de forma idéntica con ratón, trackpad o lápiz óptico. "
                    "Además, acotamos las coordenadas X e Y para que la barra de título nunca pueda desaparecer detrás de la barra superior ni salir fuera de los bordes laterales. "
                    "En la paleta Comando K, un índice de elemento activo con aritmética modular permite recorrer los resultados filtrados en bucle con las flechas del teclado y ejecutar cualquier acción sin despegar las manos."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "El mayor reto de cualquier portafolio tipo sistema operativo aparece al abrirlo en un teléfono de trescientos noventa píxeles, y ahí es donde brilla nuestra tercera pasada de impeccable con critique, delight y adapt. "
                    "Intentar arrastrar tres ventanas flotantes de seiscientos píxeles dentro de una pantalla estrecha es una pesadilla de usabilidad que arruina la primera impresión. "
                    "Por eso en nuestra iteración responsiva transformamos el comportamiento por debajo de setecientos sesenta y ocho píxeles: en móvil, Kinetik OS se adapta elegantemente a una experiencia tipo launcher móvil moderno, donde cada aplicación abierta se muestra como una hoja limpia a ancho completo con botón claro de regreso y dock inferior accesible con el pulgar. "
                    "También verificamos que las superficies con backdrop filter mantengan contraste doble A legible, que ninguna ventana quede atrapada fuera del viewport y que la paleta de comandos reciba el foco del input automáticamente al abrirse."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto",
                "text": (
                    "Nuestro gate automatizado en Playwright comprueba que las ventanas abren, se arrastran, cambian de foco y responden a Comando K sin ningún error de consola, que las fuentes Plus Jakarta Sans, Inter y JetBrains Mono cargan correctamente y que el modo móvil trescientos noventa píxeles mantiene cero píxeles de desbordamiento horizontal. "
                    "Puedes explorar Kinetik OS ahora mismo en vivo en aulasdeia punto com barra demos barra astra web pro barra cero nueve kinetik os —no olvides probar Comando K y escribir help dentro de la terminal. "
                    "El código completo te espera en GitHub en codeaustral oss barra astra web pro megacurso. "
                    "Tu reto práctico de esta clase es registrar una sexta aplicación propia en el manifiesto del sistema para que aparezca automáticamente en el dock, en Comando K y en la terminal. "
                    "En la décima y última clase coronaremos el megacurso con Solaris Festival: constructor de agenda musical, mapa interactivo y despliegue profesional en producción."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Por qué `setPointerCapture` es superior a escuchar `mousemove` solo sobre la barra de título al arrastrar ventanas?",
                "Mantiene el seguimiento continuo del puntero incluso si el cursor se mueve rápido fuera del borde de la barra de título, y unifica ratón, touch y stylus.",
                [
                    "Porque conserva el seguimiento del arrastre aunque el puntero salga momentáneamente de la barra de título y funciona igual con ratón o trackpad.",
                    "Porque desactiva el teclado mientras mueves la ventana.",
                    "Porque duplica la resolución del monitor automáticamente.",
                    "Porque impide usar CSS `backdrop-filter`.",
                ],
            ),
            (
                "¿Cómo resolvemos la experiencia móvil (390px) de un portafolio tipo sistema operativo en la pasada `adapt` de impeccable?",
                "Cambiando las ventanas flotantes superpuestas por hojas limpias a ancho completo estilo sistema operativo móvil con dock inferior táctil.",
                [
                    "Adaptando las ventanas flotantes a vistas a ancho completo estilo launcher móvil con navegación cómoda para el pulgar.",
                    "Obligando al usuario móvil a hacer pellizco-zoom sobre un escritorio de 1440px.",
                    "Ocultando todas las aplicaciones y mostrando solo un correo electrónico.",
                    "Desactivando el botón de cierre de ventanas.",
                ],
            ),
            (
                "¿Qué ventaja arquitectónica da definir las 5 aplicaciones en un manifiesto único dentro de `app.js`?",
                "El dock, los iconos del escritorio, la paleta Cmd+K y los comandos de terminal se alimentan de la misma fuente sin duplicar registros.",
                [
                    "Dock, escritorio, paleta Cmd+K y terminal leen la misma definición, evitando desincronización al añadir nuevas apps.",
                    "Reduce el número máximo de ventanas abiertas a una.",
                    "Evita que el navegador guarde estilos en caché.",
                    "Elimina la necesidad de gestionar el orden `z-index`.",
                ],
            ),
        ],
    },
    10: {
        "num": 10,
        "id": "es-l10",
        "demo_slug": "10-solaris-festival",
        "slug": "solaris-festival-agenda-mapa-despliegue",
        "title": "Solaris Festival: Agenda interactiva, mapa y despliegue",
        "intro_sub": "Clase 10 · Solaris Festival: Lineup, mapa y despliegue final",
        "next_title": "Megacurso completado · Publica tu portafolio Pro",
        "is_final": True,
        "prog_idx": 3,
        "seed": 310,
        "mode": "Persuade + Experience + Operate",
        "palette": [
            ("Índigo Medianoche", "#090617"),
            ("Ámbar Solar", "#FF7A18"),
            ("Ultravioleta", "#8B5CF6"),
            ("Lima Láser", "#C8FF2E"),
            ("Arena Cálida", "#FFF4E6"),
        ],
        "typography": {
            "display": "Syne",
            "body": "Plus Jakarta Sans",
            "mono": "Space Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/10-solaris-festival/index.html",
        "repo_url": f"{BASE_REPO_URL}/10-solaris-festival",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Actúa con skills/impeccable/SKILL.md combinando Persuade + Experience + Operate. Construye 'Solaris Festival 2026' "
            "en demos/10-solaris-festival/ (DESIGN.md, index.html, styles.css, app.js): un festival de música electrónica e indie de tres días. "
            "Paleta vibrante y controlada: índigo medianoche (#090617), ámbar solar (#FF7A18), ultravioleta (#8B5CF6), "
            "lima láser (#C8FF2E) y arena cálida (#FFF4E6). Tipografía Syne para póster y escenarios, Plus Jakarta Sans para horarios "
            "y Space Mono para horas de set y coordenadas. Incluye hero festivalero con parallax de luz, cartel por días y secciones de pases."
        ),
        "prompt_2": (
            "Programa en demos/10-solaris-festival/app.js un constructor interactivo de agenda personal ('Mi Lineup') "
            "con filtros combinables por día (Vie, Sáb, Dom), escenario (Solaris Main, Nebula Dome, Horizon Deck) y género; "
            "detección automática de choques de horario cuando el asistente marca dos artistas simultáneos; "
            "un mapa interactivo SVG del recinto con pines clickeables que filtran los próximos shows de cada escenario "
            "y exportación/resumen del itinerario personal guardado en localStorage."
        ),
        "prompt_3_critique": (
            "Ejecuta la auditoría final de lanzamiento con skills/impeccable/SKILL.md (critique + audit + polish + adapt) "
            "sobre demos/10-solaris-festival/. Verifica accesibilidad de pines del mapa y alertas de choque de horario, "
            "contraste AA sobre fondos oscuros con degradados cálidos, optimización de rendimiento sin layout shift "
            "y usabilidad perfecta en móvil 390px para asistentes usándolo en vivo durante el festival."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Detector de conflictos de horario en la agenda personal",
                "keywords": ["conflict", "overlap", "schedule", "start"],
                "takeaway": "Comparar intervalos en minutos detecta superposiciones reales al instante y alerta al asistente antes de perder un show.",
            },
            {
                "file": "index.html",
                "title": "Mapa interactivo SVG del recinto con pines accesibles",
                "keywords": ["svg", "data-stage", "aria-", "map"],
                "takeaway": "Un mapa vectorial SVG escala nítido en cualquier pantalla y enlaza cada escenario directamente con su cartel activo.",
            },
            {
                "file": "styles.css",
                "title": "Energía cromática controlada y microinteracciones de póster",
                "keywords": ["--solar", "--laser", "grid", "clamp("],
                "takeaway": "Reservar los acentos saturados para escenarios y estados seleccionados mantiene el caos bajo control.",
            },
        ],
        "critique_checklist": [
            "Detección instantánea de choques horarios con aviso claro sin perder selecciones",
            "Mapa SVG interactivo con pines grandes y foco visible en teclado y móvil",
            "Filtros de día, escenario y género combinables con contador de artistas activos",
            "Agenda personal persistente en localStorage lista para despliegue estático global",
        ],
        "student_challenge": (
            "Publica tu propia versión de Solaris Festival —o el portfolio con los 10 proyectos del megacurso— "
            "en GitHub Pages o Cloudflare Pages siguiendo el checklist de QA de Playwright y compártelo con la comunidad."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Llegamos a la décima y última clase del megacurso, y vamos a reunir absolutamente todo lo que dominaste a lo largo del programa en un proyecto bandera: Solaris Festival dos mil veintiséis, un festival internacional de música electrónica e indie con constructor interactivo de agenda, mapa vectorial del recinto y flujo completo de despliegue a producción. "
                    "Este proyecto es especial porque exige dominar los tres modos principales de la skill impeccable en armonía: Persuade para vender pases y transmitir la energía del cartel, Experience para la atmósfera luminosa y el mapa del recinto, y Operate para que miles de asistentes armen su agenda sin perderse a sus artistas favoritos. "
                    "Nuestra paleta combina índigo de medianoche con ámbar solar, ultravioleta y lima láser, anclados por arena cálida de lectura fácil. "
                    "Syne aporta energía de póster musical, Plus Jakarta Sans ordena la grilla y Space Mono marca horas exactas de cada set."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "En el primer prompt instruimos a GPT-6.3 Astra High para levantar demos barra diez solaris festival con una estructura pensada tanto para escritorio panorámico como para el uso real con el teléfono en medio de un concierto nocturno. "
                    "El hero escenográfico utiliza capas de luz en parallax suave, fechas del evento y acceso directo al cartel y a los pases. "
                    "Debajo organizamos tres módulos interconectados: el explorador completo del lineup con dieciocho artistas repartidos en tres días y tres escenarios distintos, el mapa interactivo del recinto en formato SVG vectorial y el panel lateral Mi Lineup donde el usuario arma su propio recorrido del fin de semana. "
                    "Gracias a DESIGN punto md, cada escenario recibe un código cromático consistente —ámbar para Solaris Main, ultravioleta para Nebula Dome y lima láser para Horizon Deck— que se repite en filtros, tarjetas, mapa y horario personal."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "Con el segundo prompt convertimos el cartel estático en una herramienta inteligente que resuelve un problema real de cualquier festival: los choques de horario entre escenarios. "
                    "Le pedimos a GPT-6.3 Astra High programar filtros combinables por día —viernes, sábado y domingo—, por escenario y por género musical, manteniendo un contador en vivo de presentaciones visibles. "
                    "Cada tarjeta de artista incluye un botón claro de añadir a Mi Lineup que guarda la selección en localStorage y ejecuta un algoritmo inmediato de comprobación de intervalos en minutos. "
                    "Si el asistente selecciona dos shows el mismo día cuyos horarios se superponen, el sistema ilumina un aviso elegante de conflicto horario mostrando exactamente qué dos artistas chocan para que decida con anticipación. "
                    "En paralelo, pulsar cualquier pin en el mapa SVG del recinto destaca el escenario elegido, muestra servicios cercanos y filtra al instante los próximos sets que sonarán en esa tarima."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Observa Solaris Festival funcionando en vivo en Chrome. "
                    "El hero te atrapa desde el primer cuadro con su energía nocturna, la tipografía escultural Syne y un parallax luminoso limpio que aporta profundidad sin volverse estridente. "
                    "Al bajar al cartel, alternamos entre los días viernes, sábado y domingo y filtramos por escenario: el conteo de artistas y los códigos de color responden instantáneamente sin recargar nada. "
                    "Ahora hacemos clic en añadir a varios artistas para construir nuestra agenda personal: mira cómo el contador de Mi Lineup aumenta y, cuando marcamos dos presentaciones simultáneas, salta de inmediato el badge de choque horario indicando ambos horarios con claridad meridiana. "
                    "Más abajo interactuamos con los pines del mapa vectorial del recinto: al tocar Solaris Main, Nebula Dome y Horizon Deck, la tarjeta de escenario revela distancia a pie, aforo estimado y próximos horarios en vivo, listo para consultar toda la noche."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Revisemos la lógica limpia dentro de demos barra diez solaris festival barra app punto js. "
                    "Para detectar choques de horario sin errores de cadenas de texto ni zonas horarias, cada presentación almacena su hora de inicio y fin convertida a minutos desde el inicio de la jornada —incluyendo sets de madrugada después de medianoche—. "
                    "Dos shows del mismo día entran en conflicto si y solo si el inicio del primero es menor que el fin del segundo y el inicio del segundo es menor que el fin del primero: una condición matemática infalible de tres líneas. "
                    "En el mapa interactivo, cada pin dentro del SVG lleva un atributo data stage y foco por teclado, enlazado directamente al mismo estado de filtro que los botones del cartel. "
                    "Eso significa que todo el sitio se comporta como una aplicación reactiva cohesiva construida con HTML, CSS y JavaScript estándar que carga en milisegundos desde cualquier CDN estático."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "En el tercer prompt realizamos la auditoría de grado producción completa con critique, audit, polish y adapt de impeccable. "
                    "En paletas vibrantes con varios colores de escenario es muy fácil perder jerarquía visual; afinamos las superficies secundarias hacia tonos índigo más profundos para que el ámbar, el ultravioleta y el lima funcionen como señalética precisa y no como confeti desordenado. "
                    "Verificamos contraste doble A sobre cada etiqueta y horario, confirmamos que los pines del mapa SVG tengan áreas clicables cómodas con foco visible en teclado y móvil, y revisamos que la vista de trescientos noventa píxeles apile filtros, tarjetas, mapa y resumen de agenda sin un solo píxel de desplazamiento lateral. "
                    "Y aquí cerramos con el flujo profesional de despliegue: verificación local con nuestro script automatizado de QA en Playwright, commit limpio en GitHub y publicación estática instantánea lista para tráfico real."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto Final",
                "text": (
                    "Con Solaris Festival aprobado en nuestro gate automatizado de Playwright —cero errores de consola, cero imágenes rotas, tipografías Syne, Plus Jakarta Sans y Space Mono verificadas y cero desbordamiento en escritorio y móvil— completamos los diez productos reales de este megacurso. "
                    "Abre la demo en vivo en aulasdeia punto com barra demos barra astra web pro barra diez solaris festival y arma tu propia agenda del fin de semana. "
                    "Recuerda que tienes los diez proyectos completos, sus diez archivos DESIGN punto md, el script de QA automatizado y la skill impeccable en GitHub bajo codeaustral oss barra astra web pro megacurso. "
                    "Tu gran reto final es elegir tu vertical favorito, construir tu propia pieza original siguiendo este flujo de tres prompts y auditoría visual con GPT-6.3 Astra High y publicarla hoy mismo en producción. "
                    "Muchas gracias por acompañarme en todo el megacurso: nos vemos construyendo en Aulas de IA."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Cuál es la condición matemática exacta para detectar si dos shows `[s1, e1]` y `[s2, e2]` del mismo día tienen choque de horario?",
                "Dos intervalos se superponen exactamente cuando `s1 < e2 && s2 < e1`, trabajando con minutos normalizados (incluyendo horarios de madrugada).",
                [
                    "`s1 < e2 && s2 < e1` convirtiendo los horarios a minutos lineales de jornada.",
                    "Comparar únicamente si los nombres de los artistas tienen la misma inicial.",
                    "Comprobar si `s1 === e2` como cadenas de texto.",
                    "Restar el número de escenarios al total de días.",
                ],
            ),
            (
                "¿Por qué un mapa de recinto en SVG interactivo es ideal para una web de festival frente a una imagen plana?",
                "Escala sin pixelarse en cualquier densidad de pantalla, pesa muy poco y permite pines accesibles vinculados directamente al estado del lineup.",
                [
                    "Se mantiene nítido a cualquier tamaño, pesa pocos kilobytes y cada escenario puede ser un elemento interactivo accesible sincronizado con los filtros.",
                    "Porque SVG reproduce automáticamente música en segundo plano.",
                    "Porque impide que el usuario haga clic en los escenarios.",
                    "Porque solo funciona en monitores ultrawide.",
                ],
            ),
            (
                "¿Cuál es el flujo completo de producción que dominaste a lo largo de las 10 clases del megacurso?",
                "Mundo visual + DESIGN.md con impeccable -> Arquitectura y código interactivo con GPT-6.3 Astra High -> Auditoría visual/responsive + QA Playwright -> Despliegue.",
                [
                    "Brief y mundo visual con `impeccable` -> Prompts estructurados en GPT-6.3 Astra High -> Crítica visual y QA en 1440px/390px -> Despliegue limpio.",
                    "Escribir un solo prompt genérico y subir el primer borrador sin revisar móvil.",
                    "Reutilizar siempre la misma paleta y plantilla para las diez industrias.",
                    "Evitar JavaScript nativo y renderizar todo como capturas de pantalla estáticas.",
                ],
            ),
        ],
    },
}
