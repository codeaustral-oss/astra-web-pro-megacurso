---
name: VEKTOR TERMINAL
description: Mesa de negociación simulada de Macro Fund I.
colors:
  bg: '#0A0D12'
  panel: '#0E1219'
  panel-2: '#121823'
  line: '#1C2330'
  line-strong: '#263042'
  text: '#E6EAF0'
  text-2: '#9AA4B2'
  text-3: '#6B7686'
  up: '#10B981'
  down: '#EF4444'
  accent: '#10B981'
  warn: '#F59E0B'
  focus: '#3B82F6'
  ma: '#8B5CF6'
  on-up: '#041B14'
  on-down: '#190306'
  positive: '#10B981'
  negative: '#FF6464'
  bg-light: '#F6F7F9'
  panel-light: '#FFFFFF'
  panel-2-light: '#F0F2F5'
  line-light: '#E1E5EB'
  line-strong-light: '#CBD2DC'
  text-light: '#0D1117'
  text-2-light: '#4B5563'
  text-3-light: '#6B7280'
  up-light: '#059669'
  down-light: '#DC2626'
  accent-light: '#059669'
  warn-light: '#B45309'
  focus-light: '#2563EB'
  ma-light: '#7C3AED'
  on-up-light: '#04130D'
  on-down-light: '#FFF'
  positive-light: '#047857'
  negative-light: '#C81E1E'
typography:
  body:
    fontFamily: IBM Plex Sans, sans-serif
    fontSize: 13px
    fontWeight: 400
    lineHeight: 1.35
  heading:
    fontFamily: IBM Plex Sans, sans-serif
    fontSize: 12px
    fontWeight: 600
    lineHeight: 1.35
  label:
    fontFamily: IBM Plex Sans, sans-serif
    fontSize: 11px
    fontWeight: 500
    lineHeight: 1.35
  last:
    fontFamily: JetBrains Mono, monospace
    fontSize: 28px
    fontWeight: 500
    lineHeight: 36px
    letterSpacing: -0.03em
  kpi:
    fontFamily: JetBrains Mono, monospace
    fontSize: 20px
    fontWeight: 500
    lineHeight: 1.35
    letterSpacing: -0.03em
  cell:
    fontFamily: JetBrains Mono, monospace
    fontSize: 12px
    fontWeight: 400
    lineHeight: 1.35
  axis:
    fontFamily: JetBrains Mono, monospace
    fontSize: 11px
    fontWeight: 400
rounded:
  control: 4px
  panel: 6px
spacing:
  xs: 4px
  sm: 8px
  gap: 12px
  pad: 16px
  kpi: 24px
components:
  buy:
    backgroundColor: '{colors.up}'
    textColor: '{colors.on-up}'
    height: 40px
    rounded: '{rounded.control}'
  sell:
    backgroundColor: '{colors.down}'
    textColor: '{colors.on-down}'
    height: 40px
    rounded: '{rounded.control}'
  quick:
    padding: 4px 8px
    rounded: '{rounded.control}'
    textColor: '{colors.text-2}'
  limit:
    padding: '{spacing.sm}'
    rounded: '{rounded.control}'
    backgroundColor: '{colors.bg}'
    textColor: '{colors.text}'
  area:
    height: 48px
    padding: 0 12px
    textColor: '{colors.text-2}'
  frame:
    width: 40px
    height: 24px
    rounded: '{rounded.control}'
  level:
    typography: '{typography.cell}'
    padding: 0 16px
    backgroundColor: '{colors.panel}'
  panel:
    rounded: '{rounded.panel}'
    backgroundColor: '{colors.panel}'
---

# Design System: VEKTOR TERMINAL

## Overview

**La mesa de negociación**

La cotización ocupa el primer plano. El gráfico y el libro comparten el ancho disponible para que el operador pueda comparar dirección y profundidad de un vistazo.

Al elegir una fila del libro, su precio pasa al ticket. El resumen muestra el impacto estimado en el VaR antes de enviar la orden.

**Rasgos principales**

- Cifras tabulares para seguir cada columna mientras cambian los precios.
- Separadores finos y fondos planos en ambos temas.
- Acciones de compra y venta identificadas por nombre y color.

## Colors

Los nombres simples corresponden al tema oscuro y los terminados en `-light` al claro. El tema inicial es siempre el oscuro (obsidiana, la identidad del producto); el claro «daylight» queda a un clic y la elección se guarda en localStorage.

- **Verde y rojo.** Las velas, barras y acciones usan `up` y `down`. El texto sobre cada botón usa `on-up` u `on-down`. Las cifras con signo usan `positive` y `negative`.
- **Referencias.** El verde de `accent` marca la selección y el azul de `focus` indica el foco de teclado. El ámbar identifica la simulación y la MA20. El violeta distingue la MA50.
- **Neutros.** Sobre `bg`, los paneles usan `panel`. La cinta, el centro del libro y las cabeceras de tabla usan `panel-2`.

Con contraste aumentado, las etiquetas de indicadores, leyendas y cabeceras adoptan el color principal del texto. Los bordes de paneles, selectores segmentados y barras de herramientas usan `text-3`.

## Typography

IBM Plex Sans distingue etiquetas, controles y títulos por peso. JetBrains Mono mantiene las cifras alineadas. El último precio domina la escala (28 px), seguido de los indicadores (20 px), el centro del libro (15 px), las celdas (12 px) y los ejes (11 px).

## Layout

La barra fija al desplazarse (48 px) precede a la cinta (32 px) y a seis indicadores. La retícula deja 16 px a los lados y 12 px entre paneles. El gráfico de velas mide 440 px de alto. El libro y el ticket comparten la columna derecha de 360 px. El simulador ocupa ambas columnas.

| Ancho máximo | Ajuste |
| --- | --- |
| 1220 px | Se reducen espacios en cabecera, indicadores y cotización. |
| 1100 px | Los indicadores pasan a tres columnas y los controles del gráfico pueden ocupar dos filas. |
| 940 px | Una columna reúne gráfico, libro, ticket, cartera y riesgo. El libro muestra ocho niveles por lado. |
| 740 px | Dos columnas de indicadores, margen de 8 px y gráfico de 300 px. Se oculta la navegación superior. |
| 380 px | Las pestañas conservan solo el símbolo y los indicadores bajan a 15 px. |

## Elevation & Depth

Los bordes de 1 px y el cambio de fondo separan planos sin sombras. El aviso de ejecución aparece en la esquina inferior derecha con un borde reforzado.

## Shapes

Los paneles y avisos usan esquinas de 6 px. Los botones y campos usan 4 px. Las filas del libro conservan esquinas rectas para alinear las barras acumuladas.

## Components

- **Navegación.** Una línea verde de 2 px marca el área y el instrumento activos. El intervalo seleccionado cambia de fondo.
- **Libro.** Doce niveles por lado en escritorio. Las columnas ocupan el 36 %, el 29 % y el 35 %. Las barras crecen desde la derecha al 16 % de opacidad en oscuro y al 10 % en claro (precio ≥4.5:1 sobre la barra) y comparten la escala del mayor acumulado visible.
- **Ticket.** Los campos numéricos llevan 8 px de relleno. El precio límite queda deshabilitado a mercado. Un borde rojo y un mensaje identifican los errores. El botón de envío de 40 px adopta el color del lado elegido y se aclara al pasar el puntero.
- **Cartera.** La primera columna permanece visible durante el desplazamiento horizontal. Al pasar el puntero se resalta la fila completa.
- **Riesgo.** Los deslizadores ajustan el escenario. En el abanico de 320 px, una línea discontinua indica la mediana y dos bandas distinguen los intervalos de percentiles.

## Do's and Don'ts

### Do:

- **Do** Alinear a la derecha el precio, el tamaño y el acumulado del libro.
- **Do** Conservar el contorno de foco de 2 px y el signo de las variaciones.

### Don't:

- **Don't** Usar el color de fondo de una orden como sustituto del texto de la acción.
- **Don't** Animar la última cotización cuando se solicita movimiento reducido.

## Pulido final (auditoría humana tras Astra High)

1. **v1 → v2 (Prompt 2, Astra):** tema oscuro por defecto; alineación óptica de celdas Plex/Mono (`line-height` 16px + `text-box: trim-both cap alphabetic`); cabecera sticky de 48px; ticket sticky a 60px en desktop acotado a la mesa (el simulador vive fuera de `.workspace`); barras de profundidad más ligeras; toast que nunca tapa el botón de envío.
2. **Pulido manual:** columnas de texto (Instrumento, Lado, Hora) alineadas a la izquierda en Órdenes vivas y Blotter; números siempre a la derecha.
3. **QA real verificado (Chrome + Playwright, sandbox activo):** cambio de instrumento (NVDA) y temporalidad (1H), crosshair con tooltip OHLC, orden de mercado que modifica posiciones, P&L realizado, blotter y VaR, slider de estrés a +200% que redibuja el abanico, conmutación de tema; 0 errores de consola y 0 desbordamiento a 1440/390.
