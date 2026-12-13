"""Spanish Curriculum — Module 1 (Lessons 1 to 5) for Astra Web Pro Megacurso."""
from __future__ import annotations

BASE_DEMO_URL = "https://aulasdeia.com/demos/astra-web-pro"
BASE_REPO_URL = "https://github.com/codeaustral-oss/astra-web-pro-megacurso/tree/main/demos"
SKILL_URL = "https://github.com/codeaustral-oss/astra-web-pro-megacurso/tree/main/skills/impeccable"

LESSONS_ES_M1: dict[int, dict] = {
    1: {
        "num": 1,
        "id": "es-l01",
        "demo_slug": "01-casa-brava",
        "slug": "casa-brava-arquitectura-brutalista-parallax",
        "title": "Casa Brava: Arquitectura brutalista y parallax espacial",
        "intro_sub": "Clase 1 · Casa Brava: Arquitectura brutalista y parallax",
        "next_title": "Kuroshio Omakase: Narrativa Michelin y mapa de reservas",
        "is_final": False,
        "prog_idx": 0,
        "seed": 301,
        "mode": "Persuade + Experience",
        "palette": [
            ("Obsidiana Hormigón", "#11100E"),
            ("Concreto Crudo", "#1C1B19"),
            ("Travertino Cálido", "#ECE8E0"),
            ("Bronce Oxidado", "#9E7B4F"),
            ("Piedra Mineral", "#6F6A61"),
        ],
        "typography": {
            "display": "Cormorant Garamond",
            "body": "Space Grotesk",
            "mono": "JetBrains Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/01-casa-brava/index.html",
        "repo_url": f"{BASE_REPO_URL}/01-casa-brava",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Actúa usando la skill skills/impeccable/SKILL.md en modo Persuade + Experience. "
            "Diseña y construye el sitio web de estudio arquitectónico brutalista de lujo 'Casa Brava' "
            "dentro de demos/01-casa-brava/ con DESIGN.md, index.html, styles.css y app.js. "
            "Establece una paleta inspirada en hormigón crudo (#11100E), travertino cálido (#ECE8E0) y bronce oxidado (#9E7B4F), "
            "tipografía editorial Cormorant Garamond con Space Grotesk y JetBrains Mono para cotas técnicas. "
            "Incluye hero arquitectónico de pantalla completa, manifiesto espacial, portafolio de tres residencias "
            "con retícula asimétrica y sección de materialidad."
        ),
        "prompt_2": (
            "Añade a demos/01-casa-brava/ un sistema de parallax multicapa gobernado por requestAnimationFrame "
            "que desplace fotografía, planos de cota y tipografía monumental a velocidades diferenciadas sin provocar layout thrashing. "
            "Construye un selector interactivo de luz solar (Alba, Mediodía, Atardecer) que transforme la temperatura cromática "
            "y sombras proyectadas de los planos, un visor interactivo de plantas arquitectónicas con hotspots técnicos "
            "y un cajón de solicitud de visita privada con validación inmediata."
        ),
        "prompt_3_critique": (
            "Ejecuta una auditoría visual y técnica con skills/impeccable/SKILL.md (critique + polish + adapt) "
            "sobre demos/01-casa-brava/ en 1440x900 y 390x844. Verifica contraste AA en subtítulos sobre travertino, "
            "elimina cualquier desbordamiento horizontal en móvil, ajusta la escala fluida con clamp() en los titulares "
            "monumentales y garantiza prefers-reduced-motion para usuarios sensibles al parallax."
        ),
        "code_highlights": [
            {
                "file": "styles.css",
                "title": "Tokens arquitectónicos y escala fluida monumental",
                "keywords": [":root", "clamp(", "--"],
                "takeaway": "Variables semánticas de materialidad y tipografía fluida garantizan ritmo editorial desde 390px hasta 1920px.",
            },
            {
                "file": "app.js",
                "title": "Motor parallax multicapa sin layout thrashing",
                "keywords": ["requestAnimationFrame", "translate3d", "scrollY"],
                "takeaway": "Leer scrollY una sola vez por cuadro y escribir únicamente transform translate3d mantiene 60 fps constantes.",
            },
            {
                "file": "index.html",
                "title": "Estructura semántica de plantas y hotspots interactivos",
                "keywords": ["data-", "section", "aria-"],
                "takeaway": "Atributos de datos limpios conectan la iluminación solar y las cotas arquitectónicas sin acoplar lógica al marcado.",
            },
        ],
        "critique_checklist": [
            "Contraste AA verificado en etiquetas de bronce sobre hormigón y travertino",
            "Titulares monumentales acotados con clamp() sin cortes ni scroll lateral en 390px",
            "Parallax desacoplado con will-change selectivo y soporte prefers-reduced-motion",
            "Cajón de consulta privada accesible por teclado y botón táctil mínimo de 44px",
        ],
        "student_challenge": (
            "Clona demos/01-casa-brava, sustituye las tres residencias por un estudio real de arquitectura o interiorismo "
            "y crea un cuarto modo de iluminación nocturna con reflejos cálidos sobre el hormigón."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Bienvenido a la primera clase del megacurso de diseño web y productos profesionales con GPT-6.3 Astra High. "
                    "Hoy vamos a construir Casa Brava, el sitio editorial de un estudio de arquitectura brutalista de lujo con parallax espacial real. "
                    "Antes de tocar una sola línea de código, debemos entender por qué fracasan casi todas las páginas creadas con inteligencia artificial. "
                    "Cuando le das una instrucción vaga a un modelo, cae de inmediato en el mismo molde genérico de fondo blanco, tarjetas con bordes redondeados, degradados violetas y cero atmósfera. "
                    "Para romper ese piloto automático usamos la skill impeccable en modo Persuade combinado con Experience. "
                    "Eso obliga a definir un mundo visual propio antes de programar: elegimos hormigón crudo en tono obsidiana, piedra travertino cálida para los planos de lectura y bronce oxidado como único acento metálico. "
                    "En tipografía combinamos la elegancia escultural de Cormorant Garamond para titulares monumentales, Space Grotesk para lectura limpia y JetBrains Mono para coordenadas, escalas y cotas técnicas reales."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "Con el mundo visual definido, abrimos Codex Desktop y seleccionamos GPT-6.3 Astra High con razonamiento profundo activado. "
                    "El primer prompt nunca debe pedirlo todo revuelto en un párrafo desordenado; debe establecer una arquitectura de archivos limpia y un contrato de diseño explícito. "
                    "Le indicamos a Astra que consulte primero skills barra impeccable barra SKILL punto md y que cree cuatro piezas sincronizadas dentro de demos barra cero uno casa brava: "
                    "un documento DESIGN punto md con la paleta, la jerarquía tipográfica y el ritmo de secciones, seguido de un index punto html semántico, una hoja styles punto css ordenada por capas y un archivo app punto js modular. "
                    "Observa cómo le pedimos una retícula asimétrica inspirada en monografías de arquitectura impresa, con márgenes amplios, numeración de láminas y tres residencias emblemáticas. "
                    "Al separar el sistema de diseño del contenido desde el primer turno, GPT-6.3 Astra High produce una base estructural sólida que ya respira lujo arquitectónico antes incluso de agregar movimiento."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "Una gran página de arquitectura no se queda estática como un folleto en PDF; responde a la presencia y al desplazamiento del visitante como un espacio físico. "
                    "Por eso en el segundo prompt elevamos la ingeniería interactiva con tres sistemas coordinados. "
                    "Primero, un motor de parallax multicapa impulsado por requestAnimationFrame que mueve la fotografía principal, los planos de referencia y los rótulos de elevación a distintas profundidades sin tocar propiedades costosas del layout. "
                    "Segundo, un selector de luz solar con tres momentos del día —alba, mediodía y atardecer— que recalcula variables CSS de temperatura, exposición y dirección de sombra en tiempo real. "
                    "Tercero, un explorador interactivo de plantas arquitectónicas con puntos de interés técnicos y un cajón lateral de reserva de visita privada con validación instantánea. "
                    "Al formular el prompt dos con criterios claros de rendimiento y arquitectura de eventos, Astra High evita librerías pesadas innecesarias y entrega JavaScript nativo ultrarrápido y fácil de mantener."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Ahora observa en pantalla completa el resultado real ejecutándose en Google Chrome a mil novecientos veinte por mil ochenta píxeles. "
                    "Mira cómo abre el hero: la tipografía monumental en Cormorant Garamond descansa sobre la fotografía de hormigón brutalista mientras las coordenadas técnicas en JetBrains Mono anclan las esquinas con precisión de plano constructivo. "
                    "Al iniciar el desplazamiento suave, nota la separación real de profundidad: el fondo arquitectónico avanza más lento que los bloques de texto y las tarjetas de proyectos, creando una sensación tridimensional limpia sin marear la vista. "
                    "Al pasar el cursor sobre cada residencia aparecen detalles de ubicación, superficie en metros cuadrados y año de obra. "
                    "Ahora observa cuando activamos el selector de iluminación solar: toda la atmósfera cromática muta con suavidad del brillo frío del alba a la calidez dorada del atardecer. "
                    "Finalmente, al pulsar los hotspots del plano se revelan especificaciones estructurales y el cajón de consulta privada desliza desde el borde derecho sin romper el ritmo editorial."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Entremos al código real generado en demos barra cero uno casa brava para entender por qué se siente tan fluido y profesional. "
                    "En styles punto css, el bloque root declara tokens semánticos para superficie, tinta, borde y acento, lo que permite que cambiar la luz solar actualice toda la interfaz con un único atributo en el documento. "
                    "Fíjate en los encabezados: en lugar de escribir saltos bruscos con media queries en cinco puntos distintos, usamos la función clamp con unidades de viewport, logrando una escala tipográfica continua y siempre proporcional. "
                    "Ahora revisa app punto js: el controlador de parallax almacena una bandera de cuadro pendiente y ejecuta todos los cálculos dentro de requestAnimationFrame. "
                    "Primero lee el desplazamiento vertical del documento una sola vez y después aplica transformaciones translate tres D aceleradas por GPU sobre cada capa según su atributo data speed. "
                    "Esta disciplina de leer primero y escribir después elimina el reflujo forzado del navegador y mantiene sesenta cuadros por segundo incluso en portátiles ligeros."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "Ningún equipo de diseño de élite publica la primera versión sin una pasada crítica rigurosa. "
                    "En nuestro tercer prompt invocamos los comandos critique, polish y adapt de la skill impeccable, comparando capturas reales de escritorio a mil cuatrocientos cuarenta píxeles y de móvil a trescientos noventa píxeles. "
                    "¿Qué problemas reales detectamos y corregimos en esta iteración? Primero, algunas etiquetas en bronce oxidado sobre travertino quedaban justo por debajo del contraste doble A, así que oscurecimos el tono del texto de acento manteniendo intacto el calor metálico. "
                    "Segundo, en pantallas estrechas un titular monumental demasiado largo podía empujar el ancho horizontal; ajustamos el límite mínimo de clamp y el corte de palabra para lograr cero píxeles de desbordamiento. "
                    "Tercero, añadimos la consulta de medios prefers reduced motion para desactivar desplazamientos agresivos cuando el usuario prefiere navegación serena. "
                    "Ese hábito de auditar visualmente lo renderizado separa una demo vistosa de un producto listo para un cliente exigente."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto",
                "text": (
                    "Antes de dar por cerrada la lección, nuestro pipeline automatizado en Playwright valida ambas vistas: escritorio mil cuatrocientos cuarenta y móvil trescientos noventa por ochocientos cuarenta y cuatro. "
                    "Comprobamos cero errores de consola, cero imágenes rotas, carga completa de fuentes web, cero desbordamiento horizontal y respuesta real en botones y cajones táctiles. "
                    "Puedes abrir ahora mismo la demo publicada en vivo en aulasdeia punto com barra demos barra astra web pro barra cero uno casa brava y explorar cada interacción desde tu computadora o tu teléfono. "
                    "Además, todo el código fuente, el archivo DESIGN punto md y la skill impeccable están disponibles en el repositorio oficial en GitHub bajo codeaustral oss barra astra web pro megacurso. "
                    "Tu reto práctico de esta clase es claro: clona el proyecto, adapta la paleta y las obras a un estudio real de arquitectura o interiorismo y programa un cuarto estado de luz nocturna. "
                    "En la próxima clase entraremos al universo Michelin con Kuroshio Omakase y un mapa interactivo de reservas."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Por qué usamos la skill impeccable en modo Persuade + Experience antes de escribir código en Casa Brava?",
                "Definir el mundo visual, la paleta de materiales y la tipografía en DESIGN.md evita el estilo SaaS genérico y da coherencia editorial a toda la página.",
                [
                    "Para fijar un mundo visual arquitectónico propio (hormigón, travertino y bronce) y evitar el diseño genérico por defecto.",
                    "Porque HTML5 no permite usar fuentes de Google sin un archivo Markdown previo.",
                    "Para desactivar completamente las animaciones y el parallax en escritorio.",
                    "Para sustituir CSS por imágenes estáticas sin texto seleccionable.",
                ],
            ),
            (
                "¿Qué práctica en app.js mantiene el parallax multicapa a 60 fps sin layout thrashing?",
                "Batching de lecturas de scrollY dentro de requestAnimationFrame y escritura exclusiva de transform: translate3d acelerado por GPU.",
                [
                    "Leer scrollY una sola vez por cuadro dentro de requestAnimationFrame y actualizar únicamente transform translate3d.",
                    "Modificar top, margin-top y height directamente en cada evento scroll sin throttling.",
                    "Recargar el DOM completo en cada desplazamiento del ratón.",
                    "Ejecutar setInterval cada 5 milisegundos leyendo offsetTop de cada nodo.",
                ],
            ),
            (
                "¿Qué valida el pase de crítica con impeccable y Playwright antes de entregar el proyecto?",
                "Contraste AA legible, cero desbordamiento horizontal en 390px, tipografía cargada, cero imágenes rotas y soporte de prefers-reduced-motion.",
                [
                    "Contraste AA, cero scroll horizontal en 390px, fuentes cargadas, cero errores de consola y prefers-reduced-motion.",
                    "Únicamente que el archivo index.html pese menos de 2 kilobytes.",
                    "Que todas las secciones tengan exactamente la misma altura fija en píxeles.",
                    "Ocultar el contenido interactivo cuando se abre en teléfono móvil.",
                ],
            ),
        ],
    },
    2: {
        "num": 2,
        "id": "es-l02",
        "demo_slug": "02-kuroshio-omakase",
        "slug": "kuroshio-omakase-narrativa-michelin-reservas",
        "title": "Kuroshio Omakase: Narrativa Michelin y mapa de reservas",
        "intro_sub": "Clase 2 · Kuroshio Omakase: Gastronomía y reservas en vivo",
        "next_title": "Vektor Terminal: Dashboard financiero y velas Canvas",
        "is_final": False,
        "prog_idx": 1,
        "seed": 302,
        "mode": "Experience + Persuade",
        "palette": [
            ("Tinta Sumi", "#0E0F11"),
            ("Laca Profunda", "#17181B"),
            ("Madera Hinoki", "#D8B888"),
            ("Bermellón Laca", "#B8382A"),
            ("Papel Washi", "#F2EDE4"),
        ],
        "typography": {
            "display": "Shippori Mincho",
            "body": "Inter",
            "mono": "IBM Plex Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/02-kuroshio-omakase/index.html",
        "repo_url": f"{BASE_REPO_URL}/02-kuroshio-omakase",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Usando skills/impeccable/SKILL.md en modo Experience + Persuade, crea la experiencia web de 'Kuroshio Omakase', "
            "un restaurante omakase de doce plazas con dos estrellas Michelin en demos/02-kuroshio-omakase/. "
            "Crea DESIGN.md, index.html, styles.css y app.js con estética japonesa contemporánea: fondo tinta sumi (#0E0F11), "
            "acentos de madera hinoki (#D8B888), sello bermellón (#B8382A) y papel washi (#F2EDE4). "
            "Utiliza Shippori Mincho para titulares, Inter para descripciones y IBM Plex Mono para horarios y temperaturas de sake. "
            "Incluye narrativa atmosférica de temporada, menú degustación de 8 tiempos con maridaje y sección del chef."
        ),
        "prompt_2": (
            "Implementa en demos/02-kuroshio-omakase/ un mapa interactivo de la barra de cedro hinoki con 12 asientos reales "
            "(disponibles, ocupados y seleccionados), selector de turno de cena (18:30 y 21:15), selector de comensales "
            "y opción de maridaje de sake o té artesanal que recalcula el total en tiempo real. "
            "Agrega notas interactivas por cada tiempo del menú con origen de la pesca, temporada y temperatura de servicio, "
            "además de una confirmación de reserva con código único sin recargar la página."
        ),
        "prompt_3_critique": (
            "Audita demos/02-kuroshio-omakase/ con skills/impeccable/SKILL.md (critique + clarify + adapt). "
            "Asegura que el mapa de asientos de la barra sea perfectamente legible y táctil en móvil 390px, "
            "mejora el estado focus-visible y los atributos aria-pressed de cada asiento, afina el espaciado entre tiempos del menú "
            "y comprueba que la confirmación muestre resumen completo de fecha, asientos y total."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Máquina de estado de la barra de 12 asientos",
                "keywords": ["seat", "selected", "turn", "render"],
                "takeaway": "Un estado centralizado sincroniza turno, asientos disponibles, cupo máximo y cálculo de maridaje sin inconsistencias.",
            },
            {
                "file": "styles.css",
                "title": "Atmósfera sumi, textura sutil y foco accesible",
                "keywords": ["focus-visible", "--hinoki", "transition"],
                "takeaway": "Transiciones serenas y estados visuales nítidos transmiten hospitalidad silenciosa sin sobrecargar el navegador.",
            },
            {
                "file": "index.html",
                "title": "Barra interactiva accesible con roles y etiquetas ARIA",
                "keywords": ["aria-", "data-seat", "button"],
                "takeaway": "Cada asiento es un botón nativo con estado anunciado para teclado y lectores de pantalla.",
            },
        ],
        "critique_checklist": [
            "Asientos de barra con objetivo táctil cómodo y leyenda clara de estado en 390px",
            "Atributos aria-pressed y focus-visible en bermellón/hinoki para navegación por teclado",
            "Cálculo dinámico de maridaje y recargo sincronizado con el número exacto de plazas",
            "Ritmo pausado de lectura en el menú de ocho tiempos sin muros de texto",
        ],
        "student_challenge": (
            "Adapta el mapa interactivo de demos/02-kuroshio-omakase a una sala de catas o restaurante de autor local "
            "añadiendo restricciones alimentarias opcionales que se reflejen en el ticket final."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "En esta segunda clase nos sumergimos en la alta gastronomía con Kuroshio Omakase, un restaurante de doce plazas inspirado en las barras de cedro hinoki de Kioto. "
                    "Aquí la meta de diseño es completamente distinta a un comercio masivo: no queremos botones chillones ni banners de descuento, sino tensión silenciosa, ritual y precisión sensorial. "
                    "Cuando activamos la skill impeccable en modo Experience más Persuade, definimos primero el vocabulario de materiales en DESIGN punto md. "
                    "Elegimos tinta sumi casi negra como lienzo nocturno para que la fotografía culinaria brille con dramatismo controlado, madera hinoki cálida para la barra y líneas divisorias, papel washi para tipografía principal y un único toque de rojo bermellón inspirado en los sellos japoneses hanko. "
                    "A nivel tipográfico, Shippori Mincho aporta trazos caligráficos refinados, Inter garantiza lectura cristalina en descripciones y IBM Plex Mono comunica horarios, temperaturas de servicio del sake y números de plaza con elegancia clínica."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "Lanzamos el primer prompt en GPT-6.3 Astra High manteniendo nuestra disciplina de arquitectura clara. "
                    "En lugar de pedir una web de restaurante genérica con cuatro tarjetas de platos, le pedimos una narrativa secuencial que reproduzca el ritmo real de una cena omakase. "
                    "El flujo abre con un hero atmosférico con parallax sutil, continúa con la filosofía estacional de la corriente marina Kuroshio, presenta el menú degustación de ocho tiempos con origen del producto y culmina en la experiencia de reserva directa en la barra. "
                    "Astra High estructura el contenido separando los datos del menú y los turnos en estructuras limpias dentro de app punto js, lo que facilita actualizar platos de temporada sin tocar la maquetación HTML. "
                    "Además, gracias a las reglas de impeccable, se evita la sobrecarga de cajas y sombras pesadas, dejando que el espacio negativo respire y dirija la atención del comensal exactamente hacia la secuencia de platos y la invitación a reservar."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "El corazón técnico de esta lección llega con el segundo prompt: construir un mapa interactivo real de la barra de doce asientos con gestión completa de estado. "
                    "Le pedimos a GPT-6.3 Astra High que modele dos turnos nocturnos distintos —dieciocho treinta y veintiuno quince— donde cada horario tiene su propia matriz de asientos ya reservados y plazas libres. "
                    "Cuando el usuario elige el número de comensales y pulsa asientos contiguos en la barra de madera hinoki, la interfaz valida la disponibilidad en tiempo real, impide seleccionar plazas ocupadas y actualiza el resumen financiero al instante si se añade maridaje de sake artesanal o infusiones japonesas. "
                    "En paralelo, cada tiempo del menú degustación incluye un panel desplegable o pestaña interactiva con la procedencia de la pesca, maduración en días y temperatura exacta de servicio. "
                    "Todo culmina en una confirmación de reserva con código alfanumérico generado en el cliente y resumen imprimible sin recargar la página."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Veamos el producto terminado corriendo en vivo en Chrome. "
                    "Observa primero la atmósfera del hero: el contraste entre el fondo tinta sumi, la tipografía Shippori Mincho y el sello bermellón transmite prestigio inmediato en menos de un segundo. "
                    "A medida que descendemos con el scroll suave, las secciones del relato culinario revelan la filosofía del chef y los ocho tiempos del menú con microtransiciones serenas que respetan el carácter ceremonial del lugar. "
                    "Al hacer clic sobre distintos tiempos del menú, las fichas técnicas cambian mostrando notas de cata, temporada y maridaje sugerido. "
                    "Ahora llega el momento clave: la barra interactiva de doce plazas. "
                    "Mira cómo al alternar entre el primer y segundo turno cambian los asientos ocupados, cómo al seleccionar dos lugares frente al chef se iluminan con contorno hinoki y cómo el desglose del precio se recalcula en directo al activar el maridaje de sake, cerrando con la confirmación elegante de la reserva."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Analicemos las decisiones técnicas dentro de demos barra cero dos kuroshio omakase que hacen que esta reserva se sienta como software a medida. "
                    "En app punto js definimos una única fuente de verdad llamada state que almacena el turno activo, el conjunto de asientos seleccionados, la cantidad de invitados y la modalidad de maridaje. "
                    "Cada interacción del usuario muta el estado y dispara una función render pura que sincroniza tanto los atributos visuales del mapa de barra como el resumen lateral y el estado habilitado del botón de confirmar. "
                    "Así eliminamos el clásico error de interfaces desincronizadas donde el precio dice una cosa y los asientos marcados otra. "
                    "En index punto html y styles punto css, cada asiento es un elemento button semántico con atributos data seat y aria pressed, estilos focus visible nítidos para teclado y transiciones cortas de ciento ochenta milisegundos que responden con tactilidad instantánea."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "Al pasar nuestra auditoría impeccable con critique, clarify y adapt sobre las capturas de mil cuatrocientos cuarenta y trescientos noventa píxeles, encontramos detalles sutiles que elevan la calidad de buena a memorable. "
                    "Primero, en la versión móvil de trescientos noventa píxeles, una barra lineal de doce asientos en una sola fila quedaba demasiado estrecha para pulsar con el pulgar; la reorganizamos en una geometría ergonómica que mantiene la forma en L o en dos bloques claros con objetivos táctiles superiores a cuarenta y cuatro píxeles. "
                    "Segundo, refinamos la microcopia de los estados de asiento —libre, seleccionado y reservado— acompañando el color con un patrón visual distinto para que personas con daltonismo distingan cada plaza sin esfuerzo. "
                    "Tercero, equilibramos el interlineado y los márgenes verticales de los ocho tiempos para que la lectura en móvil fluya como una carta impresa sin sensación de muro de texto."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto",
                "text": (
                    "Nuestro gate automatizado de Playwright confirma que Kuroshio Omakase aprueba todas las métricas: cero errores en consola, cero imágenes sin cargar, fuentes Shippori Mincho, Inter e IBM Plex Mono renderizadas correctamente, cero desbordamiento horizontal en móvil y respuesta verificada sobre los selectores de turno y asientos. "
                    "Puedes probar la barra interactiva ahora mismo en la URL pública aulasdeia punto com barra demos barra astra web pro barra cero dos kuroshio omakase. "
                    "También tienes todo el código fuente y la guía de diseño en GitHub dentro de codeaustral oss barra astra web pro megacurso. "
                    "Para tu reto práctico de esta clase, adapta el sistema de reservas a un restaurante local o barra de café de especialidad y agrega un selector de alergias o preferencias alimentarias que quede impreso en el resumen de confirmación. "
                    "En la próxima clase cambiamos por completo de registro al modo Operate con Vektor Terminal, un dashboard financiero en tiempo real con velas en Canvas."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Por qué modelamos el selector de asientos de Kuroshio Omakase con un único objeto de estado centralizado?",
                "Centralizar turno, plazas elegidas y maridaje en una sola fuente de verdad evita inconsistencias entre el mapa visual, el contador y el total.",
                [
                    "Para mantener sincronizados el turno activo, los asientos elegidos, la disponibilidad y el precio total sin desajustes.",
                    "Porque los navegadores no permiten tener más de un evento click por página.",
                    "Para recargar toda la página cada vez que el cliente pulsa una silla.",
                    "Para ocultar los precios hasta que el cliente envíe un correo.",
                ],
            ),
            (
                "¿Qué mejora de accesibilidad aplicamos en los 12 asientos durante la auditoría impeccable?",
                "Usar botones nativos con aria-pressed, focus-visible nítido, objetivos táctiles >=44px y diferenciación no basada solo en color.",
                [
                    "Botones nativos con aria-pressed, foco visible claro, área táctil cómoda en móvil y estados distinguibles más allá del color.",
                    "Convertir toda la barra en un único mapa de imagen sin soporte de teclado.",
                    "Reducir cada asiento a 18 píxeles para que quepan doce en línea en 390px.",
                    "Eliminar la leyenda de asientos ocupados para ahorrar espacio.",
                ],
            ),
            (
                "¿Cómo refuerza la elección tipográfica (Shippori Mincho + Inter + IBM Plex Mono) el mundo visual omakase?",
                "Cada familia cumple una función editorial precisa: ceremonial en titulares, legible en narrativa y técnica en horarios y temperaturas.",
                [
                    "Shippori Mincho aporta carácter ceremonial, Inter claridad descriptiva y IBM Plex Mono precisión en turnos y temperaturas.",
                    "Usar tres fuentes aleatorias hace que el sitio parezca más colorido.",
                    "IBM Plex Mono se usa para ocultar el menú en pantallas pequeñas.",
                    "Shippori Mincho reemplaza la necesidad de definir paleta de colores.",
                ],
            ),
        ],
    },
    3: {
        "num": 3,
        "id": "es-l03",
        "demo_slug": "03-vektor-terminal",
        "slug": "vektor-terminal-dashboard-financiero-canvas",
        "title": "Vektor Terminal: Dashboard financiero y velas Canvas",
        "intro_sub": "Clase 3 · Vektor Terminal: Velas Canvas y riesgo en vivo",
        "next_title": "Tactile Synth: Hardware parallax y sintetizador WebAudio",
        "is_final": False,
        "prog_idx": 2,
        "seed": 303,
        "mode": "Operate",
        "palette": [
            ("Pizarra Terminal", "#080B10"),
            ("Grafito Panel", "#111622"),
            ("Esmeralda Bid", "#18C97E"),
            ("Carmesí Ask", "#F04A5E"),
            ("Ámbar Telemetría", "#F5A524"),
        ],
        "typography": {
            "display": "Space Grotesk",
            "body": "Inter",
            "mono": "JetBrains Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/03-vektor-terminal/index.html",
        "repo_url": f"{BASE_REPO_URL}/03-vektor-terminal",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Actúa con skills/impeccable/SKILL.md en modo Operate. Construye 'Vektor Terminal' en demos/03-vektor-terminal/ "
            "(DESIGN.md, index.html, styles.css, app.js): una estación de trading institucional de alta densidad y máxima legibilidad. "
            "Paleta pizarra terminal (#080B10), paneles grafito (#111622) con bordes sutiles de 1px, esmeralda alcista (#18C97E), "
            "carmesí bajista (#F04A5E) y ámbar de telemetría (#F5A524). Tipografía Space Grotesk, Inter y JetBrains Mono "
            "con font-variant-numeric: tabular-nums en cada cifra. Incluye barra superior de mercados, gráfico central, libro de órdenes y ticket."
        ),
        "prompt_2": (
            "Programa en demos/03-vektor-terminal/app.js un motor de gráfico de velas japonesas en HTML5 Canvas de alta densidad "
            "(devicePixelRatio) con retícula, media móvil exponencial, barras de volumen, crosshair interactivo con tooltip OHLC "
            "y simulación de ticks en vivo. Conecta selectores de activo (BTC/USD, ETH/USD, NVDA, XAU/USD) y temporalidad (1m, 15m, 1H, 1D), "
            "libro de órdenes animado y un simulador de riesgo con sliders de tamaño de posición, apalancamiento y stop-loss "
            "que calcula precio de liquidación, relación riesgo/beneficio y PnL proyectado al instante."
        ),
        "prompt_3_critique": (
            "Ejecuta skills/impeccable/SKILL.md (critique + optimize + adapt) sobre demos/03-vektor-terminal/. "
            "Elimina parpadeos numéricos asegurando tabular-nums en toda la tabla de órdenes, haz que el Canvas se redimensione "
            "nítidamente con ResizeObserver en 1440px y 390px, verifica contraste AA en badges de estado y organiza la vista móvil "
            "en pestañas claras (Gráfico, Libro, Riesgo) sin desbordamiento horizontal."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Renderizado HiDPI de velas OHLC y crosshair en Canvas",
                "keywords": ["devicePixelRatio", "getContext", "strokeStyle", "fillRect"],
                "takeaway": "Escalar el buffer físico por devicePixelRatio y recalcular escalas con ResizeObserver entrega líneas quirúrgicas en pantallas Retina.",
            },
            {
                "file": "app.js",
                "title": "Motor determinista de riesgo y precio de liquidación",
                "keywords": ["leverage", "stop", "risk", "liquid"],
                "takeaway": "Separar las fórmulas financieras en funciones puras permite recalcular exposición y ratio R:R al mover cada slider.",
            },
            {
                "file": "styles.css",
                "title": "Densidad operativa y números tabulares sin temblor",
                "keywords": ["tabular-nums", "grid-template", "--bid"],
                "takeaway": "font-variant-numeric: tabular-nums evita que las columnas bailen horizontalmente cuando llegan nuevos ticks cada segundo.",
            },
        ],
        "critique_checklist": [
            "font-variant-numeric: tabular-nums aplicado a precios, porcentajes y volumen",
            "Canvas redimensionado con ResizeObserver + devicePixelRatio sin borrosidad",
            "Vista móvil 390px reordenada en paneles apilados/pestañas sin overflow",
            "Controles de apalancamiento con advertencias cromáticas claras al subir el riesgo",
        ],
        "student_challenge": (
            "Agrega un botón en Vektor Terminal que registre órdenes simuladas en una tabla de posiciones abiertas "
            "con cálculo de ganancia o pérdida flotante en vivo según el último tick del Canvas."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "En la clase tres cambiamos radicalmente de disciplina: pasamos de páginas de marca narrativas al modo Operate con Vektor Terminal, un dashboard financiero institucional en tiempo real. "
                    "Aquí la regla número uno de la skill impeccable es contención y escaneabilidad extrema. "
                    "Cuando un operador observa precios, profundidad de mercado y exposición al riesgo, cualquier adorno gratuito, sombra difusa o animación lenta se convierte en ruido peligroso. "
                    "Por eso diseñamos un sistema visual sobrio y quirúrgico en DESIGN punto md: fondo pizarra profundo, paneles grafito separados por bordes precisos de un píxel, verde esmeralda reservado estrictamente para bids y velas alcistas, carmesí para asks y caídas, y ámbar únicamente para alertas de telemetría. "
                    "El secreto tipográfico más importante de cualquier producto financiero serio es usar JetBrains Mono con font variant numeric en modo tabular nums, garantizando que cada dígito ocupe el mismo ancho y las tablas nunca tiemblen al actualizarse en vivo."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "En el primer prompt instruimos a GPT-6.3 Astra High para que estructure la estación completa dentro de demos barra cero tres vektor terminal siguiendo el modo Operate de impeccable. "
                    "Definimos una retícula de aplicación de pantalla completa compuesta por cuatro zonas funcionales que cualquier trader reconoce en medio segundo: una cinta superior de activos con variación porcentual diaria, el lienzo principal del gráfico con barra de temporalidades, un libro de órdenes con profundidad visual por nivel y el módulo lateral de ejecución y simulación de riesgo. "
                    "Observa que no le pedimos a Astra que instale librerías gigantescas de gráficos ni dependencias externas que rompen el despliegue estático o imponen estilos imposibles de personalizar. "
                    "Le indicamos que prepare un contenedor limpio para HTML5 Canvas y una jerarquía de paneles basada en CSS Grid con áreas nombradas que mantenga proporciones equilibradas en monitores panorámicos y colapse con total claridad operativa en pantallas pequeñas."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "El segundo prompt convierte esta maqueta en una herramienta viva y fascinante de usar. "
                    "Le pedimos a Astra High que escriba desde cero un motor de velas japonesas en HTML5 Canvas preparado para pantallas de alta densidad con devicePixelRatio. "
                    "El gráfico dibuja velas de apertura, máximo, mínimo y cierre, barras de volumen semitransparentes, una media móvil exponencial suave y un crosshair interactivo que sigue el puntero mostrando el desglose exacto OHLC en la cabecera. "
                    "Además, conectamos cuatro mercados con personalidades distintas —Bitcoin, Ethereum, Nvidia y Oro— junto con cuatro temporalidades de un minuto a un día y un generador de ticks en tiempo real que mantiene la última vela respirando. "
                    "Finalmente construimos el simulador de riesgo: sliders reales para capital, apalancamiento y distancia de stop loss que calculan al instante el precio estimado de liquidación, la pérdida máxima en dólares y la relación riesgo beneficio."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Observa Vektor Terminal operando en vivo dentro de Google Chrome. "
                    "Mira cómo el crosshair se desliza suavemente por encima de las velas en el Canvas: la línea punteada alinea precio y hora en los ejes mientras los valores de apertura, máximo, mínimo y cierre se actualizan arriba sin ningún retraso. "
                    "Al cambiar de temporalidad entre quince minutos, una hora y un día, la escala vertical se recalcula automáticamente con márgenes limpios para que las mechas nunca choquen contra el techo del gráfico. "
                    "Al pulsar otro activo en la barra superior, el libro de órdenes ajusta su precisión decimal y sus barras horizontales de profundidad instantáneamente. "
                    "Ahora fíjate en el panel derecho cuando arrastramos los deslizadores de apalancamiento y stop loss: el indicador de riesgo cambia de verde prudente a ámbar y carmesí al acercarse el nivel de liquidación, ofreciendo retroalimentación financiera comprensible al instante."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Exploremos las claves de ingeniería dentro de demos barra cero tres vektor terminal barra app punto js. "
                    "El primer truco de nivel senior está en la nitidez del Canvas: muchos gráficos web se ven borrosos en pantallas Retina porque dibujan a resolución CSS uno a uno. "
                    "Aquí medimos el contenedor con ResizeObserver, multiplicamos el ancho y alto internos del Canvas por window punto devicePixelRatio y aplicamos ctx punto scale antes de trazar cada línea en coordenadas de medio píxel para conseguir cuadrículas ultra afiladas. "
                    "El segundo bloque destacado es la separación de la lógica matemática: la función que computa la media móvil exponencial y la que calcula el precio de liquidación y la relación riesgo beneficio no tocan el DOM. "
                    "Reciben números puros y devuelven un objeto estructurado, lo que hace el código fácil de auditar, extender o cubrir con pruebas unitarias en proyectos de producción."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "Con nuestra tercera pasada de impeccable usando critique, optimize y adapt, revisamos Vektor Terminal con lupa tanto en mil cuatrocientos cuarenta como en trescientos noventa píxeles. "
                    "En dashboards densos suelen aparecer tres defectos clásicos que aquí corregimos de raíz. "
                    "Primero, detectamos que las etiquetas de precio del eje derecho podían quedar demasiado juntas al reducir el alto de la ventana; introdujimos un paso dinámico de etiquetas que garantiza respiración vertical constante. "
                    "Segundo, verificamos que todos los valores del libro de órdenes y de la barra superior mantuvieran alineación perfecta con tabular nums para evitar cualquier vibración ocular cuando llegan ticks nuevos cada segundo. "
                    "Tercero, en móvil trescientos noventa píxeles, intentar mostrar gráfico, libro y ticket a la vez aplastaría toda la interfaz; reestructuramos el flujo en bloques verticales limpios con altura táctil generosa para los sliders de riesgo, etiquetas de estado con contraste doble A verificado y cero píxeles de desbordamiento horizontal."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto",
                "text": (
                    "Nuestro verificador automatizado en Playwright comprueba que el Canvas renderiza sin errores, que las fuentes Space Grotesk, Inter y JetBrains Mono están activas, que los sliders y botones de temporalidad responden en vivo y que tanto la vista de escritorio como la móvil pasan con cero desbordamiento. "
                    "Puedes abrir Vektor Terminal ahora mismo desde tu navegador en aulasdeia punto com barra demos barra astra web pro barra cero tres vektor terminal. "
                    "El código completo, el archivo DESIGN punto md y la skill impeccable te esperan en GitHub en codeaustral oss barra astra web pro megacurso. "
                    "Tu reto de esta clase consiste en añadir un botón de ejecución simulada que guarde cada operación en una tabla de posiciones abiertas y actualice la ganancia o pérdida flotante con cada nuevo tick del mercado. "
                    "En la siguiente clase daremos un salto increíble hacia el diseño de hardware y audio interactivo con Tactile Synth y un sintetizador WebAudio jugable en vivo."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Por qué es esencial `font-variant-numeric: tabular-nums` en un dashboard financiero en tiempo real?",
                "Los dígitos monoespaciados evitan que las columnas de precios y porcentajes salten horizontalmente con cada actualización.",
                [
                    "Porque asigna el mismo ancho a cada dígito, evitando temblores visuales cuando los precios cambian en vivo.",
                    "Porque convierte automáticamente los precios de dólares a euros.",
                    "Porque reduce el tamaño del archivo HTML a la mitad.",
                    "Porque es obligatorio para que funcione el elemento HTML5 Canvas.",
                ],
            ),
            (
                "¿Cómo se logra que un gráfico HTML5 Canvas se vea nítido en pantallas Retina y responda al redimensionar?",
                "Multiplicando el buffer interno del Canvas por window.devicePixelRatio y recalculando dimensiones dentro de un ResizeObserver.",
                [
                    "Escalando el buffer interno por window.devicePixelRatio y escuchando cambios de tamaño con ResizeObserver.",
                    "Estirando un Canvas de 400×200 píxeles con width: 100% únicamente en CSS.",
                    "Exportando el gráfico como JPEG cada segundo.",
                    "Desactivando el suavizado del navegador en toda la página.",
                ],
            ),
            (
                "¿Qué prioriza el modo Operate de la skill impeccable frente al modo Persuade?",
                "Escaneabilidad inmediata, jerarquía de datos limpia, contención visual y eficiencia en la tarea repetitiva del usuario.",
                [
                    "Escaneabilidad, precisión en los datos, densidad controlada y patrones claros que aceleran la tarea del usuario.",
                    "Titulares gigantescos que ocupan tres pantallas antes de mostrar cualquier dato.",
                    "Animaciones decorativas lentas en cada clic del operador.",
                    "Ocultar controles numéricos detrás de carruseles de marketing.",
                ],
            ),
        ],
    },
    4: {
        "num": 4,
        "id": "es-l04",
        "demo_slug": "04-tactile-synth",
        "slug": "tactile-synth-hardware-parallax-webaudio",
        "title": "Tactile Synth: Hardware parallax y sintetizador WebAudio",
        "intro_sub": "Clase 4 · Tactile Synth: Lanzamiento hardware + WebAudio",
        "next_title": "Aether Drift: Videojuego arcade web a 60 fps",
        "is_final": False,
        "prog_idx": 3,
        "seed": 304,
        "mode": "Experience + Persuade",
        "palette": [
            ("Aluminio Anodizado", "#E6E7E9"),
            ("Chasis Mate", "#141517"),
            ("Naranja Señal", "#FF4D00"),
            ("Fósforo Menta", "#2EE59D"),
            ("Acero Cepillado", "#8E939B"),
        ],
        "typography": {
            "display": "Space Grotesk",
            "body": "DM Sans",
            "mono": "Space Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/04-tactile-synth/index.html",
        "repo_url": f"{BASE_REPO_URL}/04-tactile-synth",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Actúa con skills/impeccable/SKILL.md en modo Experience + Persuade. Crea el sitio de lanzamiento de hardware "
            "'Tactile Synth TS-01' en demos/04-tactile-synth/ (DESIGN.md, index.html, styles.css, app.js). "
            "Estética de diseño industrial escandinavo y hardware de audio: aluminio anodizado (#E6E7E9), chasis negro mate (#141517), "
            "naranja señal (#FF4D00) y fósforo menta (#2EE59D) para el osciloscopio OLED. Tipografía Space Grotesk, DM Sans y Space Mono. "
            "Incluye hero con parallax de chasis, despiece de especificaciones táctiles y sección de ingeniería acústica."
        ),
        "prompt_2": (
            "Integra dentro de demos/04-tactile-synth/ un sintetizador polifónico real impulsado por la WebAudio API "
            "que se pueda tocar con ratón, pantalla táctil y teclado físico (teclas A a K). "
            "Incluye selector de forma de onda (sawtooth, square, triangle, sine), filtro paso bajo BiquadFilter con cutoff y resonancia, "
            "envolvente ADSR real, 4 presets musicales, arpegiador opcional y un osciloscopio en tiempo real dibujado con AnalyserNode en Canvas."
        ),
        "prompt_3_critique": (
            "Audita demos/04-tactile-synth/ con skills/impeccable/SKILL.md (critique + delight + adapt). "
            "Asegura desbloqueo limpio de AudioContext tras el primer gesto del usuario sin errores de consola, "
            "añade retroalimentación visual táctil en teclas y perillas, garantiza que el teclado sea usable en móvil 390px "
            "sin scroll accidental y revisa que el contraste sobre aluminio y chasis negro cumpla AA."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Cadena de síntesis WebAudio: Oscilador -> Filtro -> Envolvente -> Analyser",
                "keywords": ["AudioContext", "createBiquadFilter", "createAnalyser", "exponentialRamp"],
                "takeaway": "Encadenar nodos nativos con rampas exponenciales elimina clics audibles y produce respuesta musical con latencia mínima.",
            },
            {
                "file": "app.js",
                "title": "Osciloscopio OLED en tiempo real con AnalyserNode",
                "keywords": ["getByteTimeDomainData", "requestAnimationFrame", "canvas"],
                "takeaway": "Leer el buffer temporal del AnalyserNode en cada cuadro dibuja la onda física exacta que estás escuchando.",
            },
            {
                "file": "styles.css",
                "title": "Superficies de hardware táctil y microsombras de teclado",
                "keywords": ["active", "inset", "--signal", "key"],
                "takeaway": "Sombras internas sutiles y desplazamiento de dos píxeles al pulsar dan sensación de tecla mecánica real.",
            },
        ],
        "critique_checklist": [
            "AudioContext inicializado perezosamente tras el primer gesto sin advertencias",
            "Rampas de ganancia suaves para eliminar chasquidos al soltar teclas rápidas",
            "Teclado táctil con touch-action: manipulation y respuesta limpia en 390px",
            "Osciloscopio OLED legible con acento fósforo menta sobre chasis oscuro",
        ],
        "student_challenge": (
            "Añade un efecto de delay estéreo con perillas de tiempo y feedback a Tactile Synth "
            "y crea un quinto preset inspirado en bandas sonoras de ciencia ficción."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Cuando visitas el lanzamiento de un instrumento electrónico de culto, no quieres leer cinco párrafos genéricos prometiendo innovación: quieres sentir el peso del aluminio anodizado y probar el sonido al instante. "
                    "En esta cuarta clase construimos Tactile Synth TS cero uno, una página de lanzamiento de hardware con parallax industrial y un sintetizador polifónico real programado con la WebAudio API. "
                    "Con la skill impeccable en modo Experience más Persuade definimos un mundo visual inconfundible inspirado en el diseño industrial escandinavo y los instrumentos portátiles de estudio. "
                    "Combinamos paneles de aluminio anodizado claro con un chasis central negro mate de alto contraste, un naranja señal vibrante para los controles primarios y verde fósforo menta exclusivo para la pantalla OLED del osciloscopio. "
                    "La tipografía mezcla geometría precisa en Space Grotesk, lectura amable en DM Sans y serigrafía técnica en Space Mono, imitando las inscripciones grabadas sobre un sintetizador físico."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "En el primer prompt le entregamos a GPT-6.3 Astra High el manifiesto visual y le pedimos levantar la base de demos barra cero cuatro tactile synth. "
                    "Dividimos la experiencia en tres actos muy claros: un hero escultural con capas de parallax que destacan las perillas y la serigrafía del instrumento, una sección de ingeniería táctil donde se explican el chasis mecanizado en aluminio y el motor analógico virtual, y el bloque estrella: el propio instrumento jugable incrustado a ancho completo dentro de la página. "
                    "Al pedirle explícitamente a Astra que trate la interfaz del sintetizador como una pieza de diseño industrial real —con tornillos sutiles, etiquetas serigrafiadas en Space Mono, indicadores LED y espaciado modular— evitamos que parezca un simple formulario de controles HTML sin alma. "
                    "Todo queda respaldado por DESIGN punto md para que cada botón, deslizador, tecla y estado activo respete exactamente la misma lógica material desde el primer borrador."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "Ahora pasamos al segundo prompt, donde ocurre la verdadera magia de ingeniería en el navegador. "
                    "Le pedimos a GPT-6.3 Astra High que programe un sintetizador polifónico nativo usando exclusivamente la WebAudio API, sin muestras de audio externas ni librerías pesadas. "
                    "Cada tecla pulsada —sea con clic, dedo en pantalla táctil o teclado físico de la A a la K— crea un grafo de audio real: un oscilador configurable en sierra, cuadrada, triángulo o seno, conectado a un filtro paso bajo BiquadFilter con controles en vivo de frecuencia de corte y resonancia, pasando por una envolvente ADSR real de ataque, decaimiento, sostenido y liberación. "
                    "Además, conectamos toda la salida maestra a un AnalyserNode que alimenta un osciloscopio OLED en Canvas en tiempo real, más cuatro presets musicales afinados y un botón de arpegiador para que cualquier visitante genere un riff memorable con un solo clic."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Observa el recorrido real de Tactile Synth en Google Chrome. "
                    "Al descender por el hero, el parallax revela la arquitectura industrial del TS cero uno con transiciones nítidas y un contraste impecable entre el aluminio anodizado claro y el chasis negro mate. "
                    "Cuando llegamos a la consola del sintetizador, mira cómo todo cobra vida al instante: seleccionamos uno de los cuatro presets musicales y pulsamos la secuencia de teclas tanto con el puntero en pantalla como desde el teclado físico. "
                    "Cada tecla se hunde visualmente con sombra interna mientras el indicador LED responde sin latencia perceptible. "
                    "Fíjate en la pantalla OLED superior: la onda fósforo menta se deforma en tiempo real conforme arrastramos el deslizador de cutoff del filtro paso bajo y subimos la resonancia. "
                    "Cambiar de onda triangular cálida a diente de sierra agresiva transforma de inmediato tanto el timbre acústico como la geometría exacta dibujada en el osciloscopio."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Abramos el código de demos barra cero cuatro tactile synth para estudiar tres patrones profesionales de audio web que elevan cualquier producto interactivo. "
                    "Primero, la inicialización perezosa de AudioContext: los navegadores modernos bloquean el sonido automático hasta el primer gesto real del usuario, así que nuestra función ensureAudio crea o reanuda el contexto justo en el primer evento pointerdown o keydown sin arrojar advertencias en consola. "
                    "Segundo, la gestión limpia de envolventes: nunca cambiamos gain punto value a cero de golpe porque produce un chasquido audible; usamos linearRampToValueAtTime y exponentialRampToValueAtTime para ataques y liberaciones sedosas, desconectando cada oscilador tras finalizar la nota para garantizar cero fugas de memoria. "
                    "Tercero, el osciloscopio utiliza un Uint8Array preasignado fuera del bucle requestAnimationFrame junto con analyser punto getByteTimeDomainData, evitando crear miles de arreglos temporales por minuto y manteniendo sesenta cuadros por segundo completamente estables."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "Durante el tercer prompt aplicamos critique, delight y adapt de la skill impeccable sobre las capturas de mil cuatrocientos cuarenta y trescientos noventa píxeles. "
                    "Esta pasada reveló tres mejoras clave de usabilidad táctil y acabado industrial. "
                    "Primero, en dispositivos móviles tocar rápido varias teclas consecutivas podía disparar zoom accidental o selección de texto; añadimos user select none y touch action manipulation sobre todo el teclado y los deslizadores de filtro. "
                    "Segundo, afinamos las etiquetas de serigrafía en Space Mono sobre aluminio anodizado y sobre el chasis negro para asegurar una relación de contraste doble A cómoda en cualquier brillo de pantalla. "
                    "Tercero, mejoramos la transición de las teclas negras y blancas con un microdesplazamiento vertical de dos píxeles y brillo naranja señal en las teclas activas, logrando una sensación física adictiva que invita al visitante a quedarse experimentando mucho más tiempo que en una landing convencional."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto",
                "text": (
                    "Playwright verifica que Tactile Synth cargue sin un solo error de consola, que el teclado responda a clics y pulsaciones de teclas, que los controles de filtro y presets reaccionen en vivo y que la vista móvil de trescientos noventa píxeles mantenga cero desbordamiento horizontal. "
                    "Te invito a abrir ahora mismo la demo en vivo en aulasdeia punto com barra demos barra astra web pro barra cero cuatro tactile synth, subir el volumen y tocar una melodía directamente en tu navegador. "
                    "Todo el proyecto está abierto en GitHub en codeaustral oss barra astra web pro megacurso junto con la skill impeccable. "
                    "Tu reto práctico para dominar esta lección es insertar un nodo DelayNode con retroalimentación controlada por dos perillas nuevas de tiempo y eco, y diseñar un quinto preset cinematográfico. "
                    "En la clase cinco llevaremos Canvas y el rendimiento a sesenta cuadros por segundo al límite construyendo un videojuego arcade completo: Aether Drift."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Por qué debemos usar rampas (`linearRampToValueAtTime` / `exponentialRampToValueAtTime`) al encender y apagar notas en WebAudio?",
                "Cambiar la ganancia bruscamente de 1 a 0 crea una discontinuidad en la onda sonora que se escucha como un clic o chasquido molesto.",
                [
                    "Para evitar clics y chasquidos audibles causados por cortes instantáneos en la amplitud de la onda.",
                    "Porque WebAudio solo reproduce sonido si el volumen llega a 100.",
                    "Para obligar al navegador a descargar archivos MP3 externos.",
                    "Para reducir la frecuencia de muestreo a 8 kHz.",
                ],
            ),
            (
                "¿Cómo se dibuja el osciloscopio en tiempo real de Tactile Synth sin generar basura de memoria en cada frame?",
                "Conectando un AnalyserNode al bus maestro y reutilizando un único Uint8Array dentro del bucle requestAnimationFrame.",
                [
                    "Leyendo `getByteTimeDomainData` desde un AnalyserNode sobre un Uint8Array preasignado y reutilizado en cada cuadro.",
                    "Creando un nuevo AudioContext en cada milisegundo.",
                    "Grabando un archivo WAV temporal y subiéndolo al servidor.",
                    "Animando una curva SVG fija desconectada del audio real.",
                ],
            ),
            (
                "¿Qué propiedad CSS impide gestos de zoom accidental al tocar rápido un teclado musical en móvil?",
                "`touch-action: manipulation` junto con `user-select: none` asegura respuesta táctil inmediata sin seleccionar texto ni hacer doble tap zoom.",
                [
                    "`touch-action: manipulation` combinado con `user-select: none`.",
                    "`overflow: scroll` en cada tecla individual.",
                    "`pointer-events: none` sobre todo el teclado.",
                    "`position: static` en el contenedor del osciloscopio.",
                ],
            ),
        ],
    },
    5: {
        "num": 5,
        "id": "es-l05",
        "demo_slug": "05-aether-drift",
        "slug": "aether-drift-videojuego-arcade-60fps-canvas",
        "title": "Aether Drift: Videojuego arcade web a 60 fps",
        "intro_sub": "Clase 5 · Aether Drift: Física, parallax y audio procedural",
        "next_title": "Termas Patagonia: Hospitalidad de lujo y clima dinámico",
        "is_final": False,
        "prog_idx": 0,
        "seed": 305,
        "mode": "Experience",
        "palette": [
            ("Vacío Orbital", "#070914"),
            ("Cian Plasma", "#00F0FF"),
            ("Magenta Propulsor", "#FF2A85"),
            ("Oro Solar", "#FFD166"),
            ("Nebulosa Índigo", "#161B33"),
        ],
        "typography": {
            "display": "Oxanium",
            "body": "Space Grotesk",
            "mono": "JetBrains Mono",
        },
        "demo_url_live": f"{BASE_DEMO_URL}/05-aether-drift/index.html",
        "repo_url": f"{BASE_REPO_URL}/05-aether-drift",
        "skill_url": SKILL_URL,
        "prompt_1": (
            "Actúa con skills/impeccable/SKILL.md en modo Experience. Diseña y programa 'Aether Drift' en demos/05-aether-drift/ "
            "(DESIGN.md, index.html, styles.css, app.js): un videojuego arcade espacial de nave a 60 fps en HTML5 Canvas. "
            "Estética retro-futurista de precisión: vacío orbital (#070914), cian plasma (#00F0FF), magenta propulsor (#FF2A85) "
            "y oro solar (#FFD166). Tipografía Oxanium para HUD y título, Space Grotesk para paneles y JetBrains Mono para puntuación. "
            "Incluye pantalla de título limpia, HUD táctico no intrusivo, controles por teclado y controles táctiles en móvil."
        ),
        "prompt_2": (
            "Desarrolla en demos/05-aether-drift/app.js un bucle de juego con delta-time fijo/clampado a 60 fps, "
            "fondo de campo estelar y nebulosa en 3 capas de parallax, física de inercia y propulsor de la nave, "
            "oleadas progresivas de asteroides y drones, colisiones circulares precisas, sistema de partículas con screen-shake "
            "al destruir enemigos, audio procedural WebAudio (láser, propulsor, explosión, combo) "
            "y hangar de mejoras entre oleadas (cadencia de disparo, escudo regenerativo y doble cañón) con récord guardado en localStorage."
        ),
        "prompt_3_critique": (
            "Audita demos/05-aether-drift/ con skills/impeccable/SKILL.md (critique + optimize + adapt). "
            "Asegura que el juego inicie sin errores, que el HUD nunca tape la zona jugable, que exista pausa con tecla P o botón, "
            "que el Canvas escale limpio tanto en 1440x900 como en 390x844 con botones táctiles ergonómicos abajo "
            "y que el bucle detenga el delta-time si la pestaña pierde foco."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Bucle requestAnimationFrame con delta-time acotado",
                "keywords": ["requestAnimationFrame", "dt", "Math.min", "update"],
                "takeaway": "Acotar dt a 0.05s evita saltos gigantes de física cuando el usuario cambia de pestaña o vuelve de una pausa.",
            },
            {
                "file": "app.js",
                "title": "Sistema de partículas, parallax estelar y colisiones",
                "keywords": ["particles", "stars", "hypot", "shake"],
                "takeaway": "Un pool ligero de partículas más micro screen-shake da sensación de impacto arcade con costo mínimo de CPU.",
            },
            {
                "file": "app.js",
                "title": "Audio procedural WebAudio para láser y explosiones",
                "keywords": ["AudioContext", "createOscillator", "noise", "gain"],
                "takeaway": "Sintetizar disparos y explosiones con barridos de frecuencia y ruido filtrado elimina descargas de assets de audio.",
            },
        ],
        "critique_checklist": [
            "Delta-time acotado (dt <= 0.05) para física estable en monitores de 60Hz y 120Hz",
            "Controles táctiles ergonómicos visibles y responsivos en móvil 390px",
            "HUD compacto con JetBrains Mono tabular-nums sin obstruir el centro del Canvas",
            "Hangar de mejoras funcional con persistencia de récord en localStorage",
        ],
        "student_challenge": (
            "Añade un enemigo jefe al final de la tercera oleada en Aether Drift con barra de energía en el HUD "
            "y un patrón de disparo radial que el jugador deba esquivar con el propulsor."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "En la clase cinco cerramos el primer módulo demostrando que GPT-6.3 Astra High no solo diseña sitios web: también construye productos interactivos en tiempo real como Aether Drift, un videojuego arcade espacial a sesenta cuadros por segundo en HTML5 Canvas. "
                    "Aquí trabajamos en modo Experience puro de la skill impeccable, donde el arte y el juego lideran la pantalla y la interfaz cede el protagonismo. "
                    "En lugar de caer en una pantalla saturada de botones confusos, diseñamos una dirección visual retro-futurista de alta legibilidad: vacío orbital profundo para maximizar el contraste de proyectiles y enemigos, cian plasma para la nave y escudos del jugador, magenta propulsor para amenazas y láseres hostiles, y oro solar reservado a multiplicadores, monedas de energía y mejoras. "
                    "Oxanium da identidad de cabina espacial a los títulos, Space Grotesk mantiene limpio el hangar de mejoras y JetBrains Mono mantiene estable el marcador durante la acción."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitectura & Prompt 1 en Astra High",
                "text": (
                    "Para programar un buen juego con inteligencia artificial, la arquitectura del primer prompt marca toda la diferencia entre un prototipo caótico y un motor extensible. "
                    "En demos barra cero cinco aether drift le pedimos a GPT-6.3 Astra High separar explícitamente la máquina de estados del juego —menú de inicio, partida activa, hangar de mejoras, pausa y fin de partida— de la capa de renderizado en Canvas y del HUD superpuesto. "
                    "Le indicamos que la pantalla de entrada ocupe el cien por cien del viewport con el campo estelar ya en movimiento detrás, un único botón primario contundente y una guía visual instantánea de controles para teclado y pantalla táctil. "
                    "Al estructurar entidades limpias con responsabilidades claras para la nave, proyectiles, asteroides, drones y partículas desde el primer turno, garantizamos que agregar nuevos enemigos, poderes o niveles en iteraciones futuras jamás obligue a reescribir el motor completo."
                ),
            },
            {
                "id": "ch3",
                "label": "Ingeniería Interactiva & Prompt 2",
                "text": (
                    "En el segundo prompt inyectamos el alma arcade que hace que un juego se sienta irresistible: game feel, física pulida y audio procedural. "
                    "Le pedimos a Astra High implementar un bucle de actualización basado en delta-time acotado para que la nave vuele a la misma velocidad exacta tanto en una pantalla de sesenta hercios como en un MacBook Pro de ciento veinte hercios. "
                    "Añadimos tres capas de parallax espacial —estrellas lejanas, polvo de nebulosa y partículas cercanas— que reaccionan a la velocidad lateral de la nave. "
                    "Integramos física con inercia suave, empuje con estela luminosa, detección de colisiones circulares con hitbox justa, ráfagas de partículas y un sutil screen-shake al destruir oleadas. "
                    "Lo mejor: cada efecto de sonido —láser, impacto, explosión y compra de mejora— se sintetiza al vuelo con WebAudio, y el hangar entre oleadas permite invertir energía en doble cañón, cadencia rápida o escudo regenerativo."
                ),
            },
            {
                "id": "ch4",
                "label": "Recorrido Real en Escritorio",
                "text": (
                    "Mira Aether Drift en acción directa dentro de Chrome. "
                    "Al pulsar iniciar, la cámara se sumerge en el vacío orbital y las tres capas de estrellas comienzan a desplazarse a distinta velocidad conforme maniobramos la nave con las flechas o las teclas W, A, S y D. "
                    "Observa la precisión del control: la nave tiene una inercia justa que premia el dominio sin sentirse resbaladiza, y al disparar con barra espaciadora cada ráfaga cian ilumina brevemente el morro de la nave. "
                    "Cuando un proyectil impacta un asteroide o un dron magenta, estalla en chispas vectoriales con un micro temblor de cámara que hace tangible cada acierto mientras el combo y la puntuación escalan en el HUD superior. "
                    "Al abrir el hangar de mejoras, puedes gastar los créditos recolectados en doble cañón o refuerzo de escudo y volver de inmediato al combate con una sensación real de progresión."
                ),
            },
            {
                "id": "ch5",
                "label": "Desglose de Código Profesional",
                "text": (
                    "Revisemos tres piezas de código real en demos barra cero cinco aether drift barra app punto js que todo desarrollador web creativo debería dominar. "
                    "Primero, la protección del delta-time: calculamos el tiempo transcurrido en segundos entre cuadros y aplicamos Math punto min con cero punto cero cinco segundos como tope máximo. "
                    "Sin ese candado, cambiar de pestaña cinco segundos provocaría un salto enorme que teletransportaría a los enemigos encima de tu nave. "
                    "Segundo, la detección de colisiones utiliza distancias al cuadrado entre centros, evitando raíces cuadradas innecesarias dentro de bucles anidados y manteniendo el rendimiento impecable incluso con decenas de proyectiles y partículas simultáneas. "
                    "Tercero, el motor de sonido procedural combina un oscilador con barrido descendente exponencial para el láser y un buffer de ruido blanco filtrado paso banda para las explosiones, logrando audio arcade completo en menos de sesenta líneas de código."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteración",
                "text": (
                    "Con nuestro tercer prompt ejecutamos critique, optimize y adapt de impeccable para pulir la jugabilidad en ambos formatos. "
                    "En un videojuego web, los errores más frecuentes aparecen en la ergonomía, el cambio de ventana y los bordes de pantalla. "
                    "Detectamos y corregimos cuatro puntos críticos: primero, añadimos límites suaves con rebote amortiguado para que la nave nunca escape fuera del Canvas al redimensionar la ventana. "
                    "Segundo, rediseñamos el HUD superior en JetBrains Mono tabular para que sea compacto y translúcido, liberando visión periférica para anticipar oleadas entrantes sin ruido visual. "
                    "Tercero, vinculamos el evento visibilitychange del navegador para pausar automáticamente el combate si el jugador cambia de pestaña. "
                    "Cuarto, en la vista móvil de trescientos noventa por ochocientos cuarenta y cuatro píxeles incorporamos controles táctiles inferiores claros para movimiento y disparo que responden a pointerdown sin disparar scroll ni menús contextuales."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Móvil, Demo en Vivo y Reto",
                "text": (
                    "El pase automatizado de Playwright verifica que el Canvas arranque con cero errores de JavaScript, que el bucle responda a las entradas de teclado y al hangar de mejoras, y que tanto el escritorio como el móvil cumplan cero desbordamiento horizontal. "
                    "Ya puedes jugar una partida completa en la demo publicada en vivo en aulasdeia punto com barra demos barra astra web pro barra cero cinco aether drift e intentar superar tu propio récord guardado en localStorage. "
                    "Encuentra el código fuente íntegro y la skill impeccable en GitHub en codeaustral oss barra astra web pro megacurso. "
                    "Tu reto de cierre del Módulo Uno es ambicioso y divertido: diseña un jefe final al terminar la tercera oleada con barra de salud propia en el HUD y un patrón radial de proyectiles. "
                    "En la clase seis abrimos el Módulo Dos viajando al sur del mundo con Termas Patagonia, parallax de montaña y cambio dinámico de clima y luz."
                ),
            },
        ],
        "quizzes": [
            (
                "¿Por qué debemos acotar `dt` (por ejemplo `Math.min(dt, 0.05)`) en el bucle de un juego con requestAnimationFrame?",
                "Evita saltos masivos de posición y colisiones falsas cuando el usuario cambia de pestaña o el navegador pausa momentáneamente el render.",
                [
                    "Para impedir saltos bruscos de física si la pestaña pierde foco y mantener velocidad constante entre 60Hz y 120Hz.",
                    "Para limitar el juego a 5 cuadros por segundo y ahorrar batería.",
                    "Porque Canvas no acepta números decimales en coordenadas.",
                    "Para reiniciar la puntuación cada vez que el jugador pausa.",
                ],
            ),
            (
                "¿Qué ventaja aporta sintetizar el audio del juego con WebAudio procedural frente a cargar decenas de archivos MP3?",
                "Cero latencia de red, cero archivos pesados que puedan fallar al cargar y variación dinámica de tono en cada disparo o explosión.",
                [
                    "Carga instantánea sin archivos externos, latencia mínima y posibilidad de modular el sonido según el combo o impacto.",
                    "Permite reproducir música sin que el usuario interactúe nunca con la página.",
                    "Aumenta el tamaño del repositorio en cientos de megabytes.",
                    "Reemplaza la necesidad de tener un bucle requestAnimationFrame.",
                ],
            ),
            (
                "¿Por qué comparamos distancias al cuadrado (`dx*dx + dy*dy < r*r`) al comprobar colisiones circulares?",
                "Evita calcular `Math.sqrt` cientos de veces por cuadro dentro de bucles de proyectiles y enemigos, manteniendo 60 fps estables.",
                [
                    "Porque evita llamadas costosas a `Math.sqrt` en cada par de entidades mientras ofrece exactamente el mismo resultado geométrico.",
                    "Porque JavaScript no tiene la función `Math.sqrt`.",
                    "Para hacer que las colisiones sean aleatorias.",
                    "Para dibujar cuadrados en lugar de círculos en el Canvas.",
                ],
            ),
        ],
    },
}
