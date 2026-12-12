# Megacurso: Diseño Web y Productos Pro con GPT-6.3 Astra High

**ES** · Repositorio oficial del megacurso de **Aulas de IA** — 10 proyectos interactivos completos construidos con **GPT-6.3 Astra High**, el sistema de diseño **`impeccable`** y nuestro skill personalizado **`astra-web-craft`**.  
**PT-BR** · Repositório oficial do megacurso da **Aulas de IA** — 10 projetos interativos completos construídos com **GPT-6.3 Astra High**, o sistema de design **`impeccable`** e a nossa skill personalizada **`astra-web-craft`**.

- **Showcase interactivo (10 demos):** [`demos/index.html`](./demos/index.html)
- **Demos en vivo / Ao vivo:** `https://aulasdeia.com/demos/astra-web-pro/`
- **Repositorio GitHub:** `https://github.com/codeaustral-oss/astra-web-pro-megacurso`

---

## Los 10 Proyectos Interactivos / Os 10 Projetos Interativos

Todos los demos son aplicaciones estáticas autocontenidas sin dependencias externas (`index.html`, `styles.css`, `app.js`, `./assets/`), acompañadas de `PRODUCT.md`, `DESIGN.md` y `PROMPTS.md` (en Español y Português).

| # | Demo | Modo `impeccable` | Descripción (ES) | Descrição (PT-BR) | Ruta local |
|---|---|---|---|---|---|
| 01 | **Casa Brava** | `Persuade + Experience` | Arquitectura brutalista de lujo con parallax espacial y galería editorial | Arquitetura brutalista de luxo com parallax espacial e galeria editorial | [`demos/01-casa-brava/`](./demos/01-casa-brava/index.html) |
| 02 | **Kuroshio Omakase** | `Persuade + Experience` | Gastronomía Michelin, narrativa atmosférica y mapa interactivo de reservas en barra | Gastronomia Michelin, narrativa atmosférica e mapa interativo de reservas no balcão | [`demos/02-kuroshio-omakase/`](./demos/02-kuroshio-omakase/index.html) |
| 03 | **Vektor Terminal** | `Operate` | Dashboard financiero en tiempo real, velas Canvas y simulador interactivo de riesgo | Dashboard financeiro em tempo real, candles em Canvas e simulador interativo de risco | [`demos/03-vektor-terminal/`](./demos/03-vektor-terminal/index.html) |
| 04 | **Tactile Synth** | `Persuade + Experience` | Lanzamiento de hardware con parallax y sintetizador WebAudio jugable en vivo | Lançamento de hardware com parallax e sintetizador WebAudio tocável ao vivo | [`demos/04-tactile-synth/`](./demos/04-tactile-synth/index.html) |
| 05 | **Aether Drift** | `Experience` | Videojuego arcade web a 60 fps con física, parallax, audio procedural y mejoras | Jogo arcade web a 60 fps com física, parallax, áudio procedural e upgrades | [`demos/05-aether-drift/`](./demos/05-aether-drift/index.html) |
| 06 | **Termas Patagonia** | `Persuade + Experience` | Hospitalidad de lujo en la Patagonia con parallax de montaña y cambio de clima y luz | Hospitalidade de luxo na Patagônia com parallax de montanha e alternância de clima/luz | [`demos/06-termas-patagonia/`](./demos/06-termas-patagonia/index.html) |
| 07 | **Helix Bio** | `Operate + Experience` | Plataforma clínica de genómica, hélice DNA interactiva y panel de biomarcadores | Plataforma clínica de genômica, hélice de DNA interativa e painel de biomarcadores | [`demos/07-helix-bio/`](./demos/07-helix-bio/index.html) |
| 08 | **Monolith Drop** | `Persuade + Operate` | E-commerce drop de streetwear/sneakers con lookbook parallax y carrito en vivo | E-commerce drop de streetwear/sneakers com lookbook parallax e carrinho ao vivo | [`demos/08-monolith-drop/`](./demos/08-monolith-drop/index.html) |
| 09 | **Kinetik OS** | `Experience` | Portafolio interactivo tipo sistema operativo con ventanas arrastrables, laboratorio cinético Canvas, CLI y `Cmd+K` | Portfólio interativo estilo sistema operacional com janelas arrastáveis, laboratório cinético Canvas, CLI e `Cmd+K` | [`demos/09-kinetik-os/`](./demos/09-kinetik-os/index.html) |
| 10 | **Solaris Festival** | `Persuade + Experience` | Festival electrónico con hero parallax volumétrico, constructor de itinerario con conflictos y mapa SVG en vivo | Festival eletrônico com hero parallax volumétrico, construtor de agenda com conflitos e mapa SVG ao vivo | [`demos/10-solaris-festival/`](./demos/10-solaris-festival/index.html) |

---

## Cómo Clonar y Ejecutar Localmente (ES)

```bash
# 1. Clona el repositorio
git clone https://github.com/codeaustral-oss/astra-web-pro-megacurso.git
cd astra-web-pro-megacurso

# 2. Inicia un servidor HTTP estático local sobre la carpeta demos/
python3 -m http.server 8080 --directory demos

# 3. Abre el Showcase Hub con los 10 proyectos interactivos:
# http://localhost:8080/
```

> **Tip:** Abre siempre los demos vía `http://localhost:8080/` (no con doble clic `file://`) para que fuentes, rutas relativas `./assets/...`, módulos de Canvas y WebAudio funcionen exactamente igual que en producción.

---

## Como Clonar e Executar Localmente (PT-BR)

```bash
# 1. Clone o repositório
git clone https://github.com/codeaustral-oss/astra-web-pro-megacurso.git
cd astra-web-pro-megacurso

# 2. Inicie um servidor HTTP estático local na pasta demos/
python3 -m http.server 8080 --directory demos

# 3. Abra o Showcase Hub com os 10 projetos interativos:
# http://localhost:8080/
```

> **Dica:** Abra sempre os demos via `http://localhost:8080/` (nunca via `file://`) para garantir o carregamento correto de fontes, assets relativos `./assets/...`, Canvas e WebAudio.

---

## Instalar los Skills del Curso (`impeccable` + `astra-web-craft`)

Este repositorio incluye dos skills listos para usar en **Codex / Antigravity / Claude Code / agentes compatibles con `SKILL.md`**:

1. **`skills/impeccable/`** — Dirección de arte, modos de superficie (`Persuade`, `Operate`, `Read`, `Experience`), `PRODUCT.md`, `DESIGN.md` y reglas anti-slop (`reference/craft-floor.md`).
2. **`skills/astra-web-craft/`** — Patrones de ingeniería creativa pro para GPT-6.3 Astra High: parallax multicapa a 60fps, Canvas con `devicePixelRatio`, WebAudio seguro, gestión de estado vanilla y QA visual con Playwright.

### Instalación rápida / Instalação rápida

```bash
# Copia ambos skills a tu carpeta global de skills (Codex / Antigravity / agentes)
mkdir -p ~/.agents/skills
cp -R skills/impeccable ~/.agents/skills/impeccable
cp -R skills/astra-web-craft ~/.agents/skills/astra-web-craft
```

Si trabajas en un proyecto específico, también puedes copiarlos dentro de `.agent/skills/` en la raíz de tu repositorio:

```bash
mkdir -p .agent/skills
cp -R skills/impeccable .agent/skills/impeccable
cp -R skills/astra-web-craft .agent/skills/astra-web-craft
```

---

## Estructura de Cada Demo / Estrutura de Cada Demo

```text
demos/09-kinetik-os/
├── index.html       # Markup semántico limpio y accesible
├── styles.css       # Tokens visuales, tipografía y layout responsivo (1440px + 390px)
├── app.js           # Motor interactivo vanilla (Canvas, WebAudio, drag/resize, estado)
├── PRODUCT.md       # Brief de producto y modo de superficie
├── DESIGN.md        # Mundo visual, paleta, tipografía y coreografía de movimiento
├── PROMPTS.md       # Prompts exactos usados con GPT-6.3 Astra High (ES & PT-BR)
└── assets/          # Fotografía y recursos locales con rutas relativas
```

---

Hecho con dedicación para la comunidad de **Aulas de IA** · Diseño Web y Productos Pro con **GPT-6.3 Astra High**.
