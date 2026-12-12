# PROMPTS — MØNØLITH STUDIO · DROP 04 (`08-monolith-drop`)

Prompts utilizados con **GPT-6.3 Astra High** (`run-astra-high workspace-write`) + el skill **`impeccable`** para diseñar, construir y elevar este e-commerce editorial de calzado técnico y streetwear brutalista.

---

## Prompt Principal (Español — ES)

```text
Actúa como Principal Product Designer y Staff Frontend Engineer aplicando el skill `impeccable` (modo Persuade + Experience).
Construye una aplicación web estática de producción sin dependencias externas (`index.html`, `styles.css`, `app.js`) para **MØNØLITH STUDIO · DROP 04**, un storefront editorial de calzado técnico y outerwear de vanguardia en estética de galería brutalista.

Dirección visual obligatoria:
- Mundo visual: galería brutalista de moda — concreto tiza `#EFEFED`, negro carbón `#0D0D0D`, grafito metálico `#6B6D70` (y `#4A4C4F` para contraste AA en texto sobre claro), indicador de drop verde lima ácido `#B8FF2C` (siempre sobre `#0D0D0D` o con texto `#0D0D0D`).
- Tipografía: `Syne` (titulares monumentales), `Inter` (UI y narrativa editorial), `JetBrains Mono` (SKUs, tallas EU/US, stock, coordenadas de lupa y precios con `tabular-nums`).
- Fotografía real obligatoria con rutas relativas: `./assets/hero-sneaker.jpg` y `./assets/lookbook-jacket.jpg`.
- Reglas estrictas anti-slop: CERO eyebrows/kickers sobre titulares, CERO cuadrículas genéricas de tarjetas con íconos, CERO texto con degradado, CERO emojis (solo SVGs inline propios), CERO imágenes rotas y CERO overflow horizontal en `1440px` y `390px`.

Ingeniería e interactividad requerida:
1. Hero de Drop 04 con fotografía de estudio `./assets/hero-sneaker.jpg` y una **lupa óptica interactiva de inspección macro 2.2×** controlada por el cursor (y tap en móvil) sobre el tejido knit y la suela esculpida, con botón de activación y lectura en vivo de materiales.
2. Selector real de colorways (*Chalk Bone*, *Volcanic Carbon*, *Raw Titanium*) que transforma la presentación de estudio, la lupa 2.2×, el SKU, el precio y el inventario por talla, más selector de tallas `EU / US` con stock real por talla (`2 left in EU 42`, talla agotada deshabilitada) y botón inmediato `Add to Bag`.
3. Lookbook editorial asimétrico con paralaje cinético suave al scroll protagonizado por `./assets/lookbook-jacket.jpg` y tipografía suiza monumental, con compra directa de la parka *S-09 Shell Parka*.
4. Catálogo interactivo de las 3 piezas de Drop 04 (*MØ-04 Runner*, *S-09 Shell Parka* y *T-02 Dyneema Sling* con plano técnico CAD SVG interactivo en vistas Exterior / Rayos X interno).
5. Carrito slide-over persistente (`localStorage`) con controles de cantidad `+/-`, eliminación de ítems, validador de código promocional (`ASTRA15` con 15% de descuento real y mensajes de error claros), cálculo automático de subtotal/envío y flujo nítido de confirmación de checkout con número de orden.
```

---

## Prompt Principal (Português — PT)

```text
Atue como Principal Product Designer e Staff Frontend Engineer aplicando o skill `impeccable` (modo Persuade + Experience).
Construa uma aplicação web estática de produção sem dependências externas (`index.html`, `styles.css`, `app.js`) para o **MØNØLITH STUDIO · DROP 04**, um e-commerce editorial de calçados técnicos e outerwear vanguardista em estética de galeria brutalista.

Direção visual obrigatória:
- Mundo visual: galeria brutalista de moda — concreto giz `#EFEFED`, preto carbono `#0D0D0D`, grafite metálico `#6B6D70` (e `#4A4C4F` para contraste AA em texto sobre claro), indicador de drop verde-lima ácido `#B8FF2C` (sempre sobre `#0D0D0D` ou com texto `#0D0D0D`).
- Tipografia: `Syne` (títulos monumentais), `Inter` (UI e narrativa editorial), `JetBrains Mono` (SKUs, tamanhos EU/US, estoque, coordenadas da lupa e preços com `tabular-nums`).
- Fotografia real obrigatória com caminhos relativos: `./assets/hero-sneaker.jpg` e `./assets/lookbook-jacket.jpg`.
- Regras estritas anti-slop: ZERO eyebrows/kickers acima de títulos, ZERO grades genéricas de cards com ícones, ZERO texto com gradiente, ZERO emojis (apenas SVGs inline autorais), ZERO imagens quebradas e ZERO overflow horizontal em `1440px` e `390px`.

Engenharia e interatividade obrigatória:
1. Hero do Drop 04 com fotografia de estúdio `./assets/hero-sneaker.jpg` e uma **lupa óptica interativa de inspeção macro 2.2×** guiada pelo cursor (e toque no mobile) sobre o cabedal knit e a entressola vazada, com toggle e leitura ao vivo de materiais.
2. Seletor real de colorways (*Chalk Bone*, *Volcanic Carbon*, *Raw Titanium*) que atualiza a apresentação de estúdio, a lupa 2.2×, SKU, preço e estoque por tamanho, além de seletor de numeração `EU / US` com estoque ao vivo (`2 left in EU 42`, tamanho esgotado desabilitado) e botão imediato `Add to Bag`.
3. Lookbook editorial assimétrico com paralaxe cinética suave no scroll destacando `./assets/lookbook-jacket.jpg` e tipografia suíça monumental, com compra direta da *S-09 Shell Parka*.
4. Loja interativa das 3 peças do Drop 04 (*MØ-04 Runner*, *S-09 Shell Parka* e *T-02 Dyneema Sling* com desenho técnico CAD SVG interativo em vistas Frontal / Raio-X interno).
5. Carrinho slide-over persistente (`localStorage`) com controles de quantidade `+/-`, remoção de itens, validador de cupom (`ASTRA15` com 15% de desconto real e mensagens claras de erro), cálculo automático de subtotal/frete e fluxo nítido de confirmação de checkout com número de pedido.
```
