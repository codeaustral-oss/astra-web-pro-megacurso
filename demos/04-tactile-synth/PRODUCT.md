# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

HTML, CSS y JavaScript ES2020 estáticos, sin dependencias ni compilación. Web Audio API nativa, Canvas 2D y fuentes autoalojadas (`./assets/fonts`). Única imagen: `./assets/hero-synth.jpg` (Nano Banana 3, 1344×756).

## Producto

**TACTILE LABS · SYNTH-01** — sintetizador polifónico de bolsillo en aluminio 6061 mecanizado: 8 voces, 16 teclas mecánicas, 4 encoders, OLED de 2.4″ con osciloscopio y secuenciador de 16 pasos. Reserva a 349 USD con depósito reembolsable de 49 USD; envíos en marzo de 2027.

## Usuarios y objetivo

Músicos electrónicos, productores de dormitorio y coleccionistas de hardware de diseño (público Teenage Engineering / Elektron). Llegan desde redes o prensa especializada y deciden en minutos si reservan. La página debe:

1. Hacer la oferta comprensible y deseable en el primer viewport (nombre, promesa, precio, acción).
2. Dar la prueba que solo este producto puede dar: **tocar el instrumento real en la página** (Web Audio polifónico, knobs, secuenciador y osciloscopio que muestra la señal real).
3. Convertir con la acción en su forma real: formulario de reserva con acabado, cantidad, correo y confirmación.

## Modo impeccable

**Persuade + Experience.** El mundo (estudio de aluminio anodizado + panel de hardware negro mate) estructura la página; el instrumento es la obra.

## Restricciones

- Español neutro, tono de fabricante: preciso, breve, con datos.
- Sin backend: la reserva es una simulación declarada en pantalla (no cobra ni guarda el correo).
- El audio solo arranca tras un gesto del usuario (política de autoplay).
- Navegación por teclado completa (teclas A–L/W–P, Z/X para octava, flechas en knobs, espacio para Play/Stop), foco visible y `prefers-reduced-motion` (sin scroll-scrub; hero estático con callouts visibles).
- Cero desbordamiento horizontal a 1440 y 390 px.
