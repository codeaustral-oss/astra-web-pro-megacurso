---
name: TACTILE LABS · SYNTH-01
description: Landing de lanzamiento con sintetizador Web Audio tocable.
colors:
  alu: '#ECEAE4'
  alu-2: '#E2DFD7'
  alu-line: '#CFCBC1'
  ink: '#141517'
  ink-2: '#1E2023'
  ink-3: '#2A2C30'
  ink-text-2: '#9C9A93'
  text-2: '#55534D'
  orange: '#FF4D00'
  cobalt: '#1D56E0'
  oled: '#0A0B0C'
  key-natural: '#D9D6CE'
  key-sharp: '#2A2C30'
typography:
  display:
    fontFamily: Syne, sans-serif
    fontWeight: 800
    fontSize: clamp(56px, 6.6vw, 96px)
    letterSpacing: -0.03em
  h2:
    fontFamily: Syne, sans-serif
    fontWeight: 700
    fontSize: clamp(34px, 4.6vw, 56px)
  body:
    fontFamily: DM Sans, sans-serif
    fontSize: 17px
    lineHeight: 1.55
  value:
    fontFamily: JetBrains Mono, monospace
    fontSize: 11-13px
rounded:
  control: 2px
  chassis: 10px
  knob: 50%
spacing:
  base: 8px
  gutter: clamp(24px, 5vw, 104px)
  section: clamp(72px, 8vw, 128px)
---

# Design System: TACTILE LABS · SYNTH-01

## Overview

**Un objeto, visto una vez.** La página es el SYNTH-01: primero la fotografía del aparato sobre pizarra (escena sticky de 300vh con scroll-scrub), después el mismo aparato traducido a un panel de hardware negro mate que se puede tocar, apoyado sobre un estudio de aluminio anodizado cálido. Nada de tarjetas: hojas técnicas con hairlines, dibujo técnico con cotas y una placa de reserva.

**Movimiento firma (uno solo):** el hero. La foto pasa de `scale 1.18` a `1.0` mientras el titular se desplaza a 1.6× y se desenfoca (`blur 0→6px`); después aparecen cuatro callouts mecanizados cuyas líneas guía se dibujan con `stroke-dashoffset` hasta puntos calculados sobre el rectángulo transformado real de la foto (`object-fit: cover`), así que siguen apuntando bien en cualquier viewport.

## Colors

- **Aluminio (`alu`, `alu-2`, `alu-line`)**: suelo del estudio, secciones Tocar, Especificaciones y footer. Texto secundario `text-2` (≥4.5:1 sobre `alu`).
- **Negro mate (`ink`, `ink-2`, `ink-3`)**: escenario del hero, chasis del instrumento, placa de reserva. Texto secundario `ink-text-2` (≥4.5:1 sobre `ink`).
- **International Orange (`orange`)**: acción primaria (Reservar), LED del paso activo, arcos de valor de los knobs, trazo del osciloscopio y anillos de los callouts.
- **Cobalto anodizado (`cobalt`)**: selección (pasos activos del secuenciador, preset elegido, acabado elegido, arco del knob Forma de onda) y anillo de foco de 2px.
- **OLED (`oled`)**: fondo de la pantalla con retícula 8×4 tenue.

## Typography

- **Syne 800** solo para el nombre del producto y titulares; máximo 6rem (craft floor).
- **DM Sans** para el copy (17px/1.55, medida ≤70ch).
- **JetBrains Mono** solo para valores reales: notas (`Do4`, `Re#5`), teclas del computador, BPM, Hz, Q, porcentajes, medidas y el código de reserva. Nunca como disfraz.

## Layout

| Zona | Desktop 1440 | Móvil 390 |
| --- | --- | --- |
| Nav | 64px fija; transparente sobre el hero → `alu` con hairline | Logotipo + Reservar + menú |
| Hero | 300vh, escenario sticky 100vh, copy a la izquierda, aparato a la derecha | 100svh, callouts compactos sin solapes |
| Instrumento | Panel `max-width 1120px`: OLED + 5 knobs / secuenciador 3×16 / teclado 16 | OLED ancho completo, knobs 3+2, secuenciador con scroll propio, teclado 2×8 |
| Especificaciones | Tabla de 2 columnas + dibujo técnico SVG con cotas | Tabla a ancho completo, dibujo debajo |
| Reserva | Placa `ink`: resumen a la izquierda, formulario a la derecha | Una columna |

El panel completo (OLED, knobs, secuenciador, teclado) cabe en un viewport de 900px al pulsar «Tócalo aquí».

## Elevation & Depth

Solo sombras físicas con offset vertical: chasis `0 18px 40px -18px rgba(0,0,0,.45)`, teclas que bajan 2px al pulsarse y pierden sombra, highlight interior de 1px en tapas. Sin halos ni glass.

## Components

- **Knob** (`role="slider"`): tapa de aluminio estriada con marca, arco de valor −135°…+135°; arrastre vertical/horizontal con pointer capture (Shift = fino), rueda, flechas/PageUp/Home/End, doble clic restablece. Forma de onda con 4 detents (clic avanza).
- **Paso del secuenciador** (`aria-pressed`): tecla cuadrada; activo en cobalto; paso en reproducción con LED naranja sincronizado al reloj de audio (cola de pasos programados leída en rAF).
- **Tecla**: natural `#D9D6CE` / sostenido `#2A2C30`, nota + tecla del computador en mono, LED al sonar; multitouch y glissando.
- **OLED**: `AnalyserNode` (fftSize 2048) con disparo por cruce por cero, dos pasadas de trazo (6px al 18% + 1.5px sólido) para el fósforo.

## Motor de audio

8 voces con robo de la más antigua · 2 osciladores por voz (+7 cents) · ADSR con `setTargetAtTime` · BiquadFilter lowpass → seco + delay 3/16 sincronizado al BPM (feedback 0.38) + reverb por convolución con impulso generado (2.4s) → compresor → master → analyser. Bombo y hi-hat sintetizados entran tras el filtro. Scheduler con lookahead (25ms / 0.12s).

## Do's and Don'ts

### Do
- Mantener el aparato como un solo objeto: misma escala y punto de vista en el hero.
- Usar naranja solo donde hay acción o señal viva.

### Don't
- Eyebrows sobre títulos, rejillas de tarjetas icono+texto, texto con gradiente, emojis o glifos Unicode como iconos (todos los iconos son SVG autorados).
- Mono como decoración.

## Pulido final (auditoría humana tras Astra High)

1. **v1 → v2 (Prompt 2, Astra):** h1 limitado a 6rem; objetivos de callouts recalculados sobre el rect transformado; panel completo en 900px; knobs con arrastre horizontal + `pointercancel`; `aria-label` estable en Play/Stop; «Escuchar demo» desplaza y arranca el groove; ritmo de sección entre instrumento y especificaciones.
2. **QA real verificado (Chrome + Playwright, sandbox activo):** AudioContext `running`, pico del analyser 0.16 con acorde y 0.25 con secuenciador, knob de corte 3200→12000 Hz por arrastre, reserva con validación de correo y código `SY01-XXXX`, 0 errores de consola, 0 desbordamiento a 1440/390.
