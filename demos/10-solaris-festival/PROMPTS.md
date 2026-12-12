# SOLARIS FESTIVAL — Prompts de GPT-6.3 Astra High (ES & PT-BR)

## Español (ES)

### Prompt 1 — Hero Parallax Volumétrico y Arquitectura Editorial (`impeccable` + Astra High)
```text
Actúa como Principal Creative Technologist aplicando el skill `impeccable` y los documentos PRODUCT.md y DESIGN.md.
Construye SOLARIS FESTIVAL en HTML, CSS y JavaScript vanilla sin dependencias (`index.html`, `styles.css`, `app.js`), usando la fotografía `./assets/hero-stage.jpg`.
Paleta estricta: twilight indigo `#070913`, solar amber `#FF9E1B`, electric ultramarine `#2B59FF`, alabaster ink `#F5F3EE`; tipografías `Unbounded`, `Plus Jakarta Sans` y `JetBrains Mono`.
Crea:
1. Un hero full-bleed con parallax multicapa controlado por scroll: imagen de fondo `./assets/hero-stage.jpg`, rayos volumétricos sutiles en Canvas (ámbar y ultramar) y tipografía cinética `SOLARIS 26`.
2. Un constructor interactivo de agenda para 3 días (`Viernes 14`, `Sábado 15`, `Domingo 16`) y 3 escenarios (`Monolith Main`, `Aurora Dome`, `Subterranean Lab`) en formato tabla/horario editorial, donde cada artista se añade o quita de "Mi Itinerario" con detección automática de solapamientos de horario y un cajón lateral exportable (copiar + descargar `.txt`).
3. Un mapa SVG interactivo clickeable del recinto con densidad de público en vivo, tiempos a pie entre escenarios y cuenta regresiva al próximo set.
4. Selector interactivo de pases (`Pase 1 Día`, `Abono 3 Días`, `Solaris Backstage`) con cálculo de total y confirmación inmediata.
Respeta el craft floor de `impeccable`: cero eyebrows encima de títulos, cero tarjetas genéricas de iconos, cero texto con gradiente, cero emojis como iconos (solo SVG inline) y cero overflow en 1440px y 390px.
```

### Prompt 2 — Motor de Conflictos de Agenda, Telemetría de Mapa y Fluidez 60fps
```text
Refina la ingeniería de SOLARIS FESTIVAL:
- Implementa detección real de solapamiento de intervalos horarios (inicio/fin en minutos por día, soportando sets pasada la medianoche como 00:30–02:00) tanto en las filas del cartel como dentro del cajón "Mi Itinerario", con botón directo para resolver el conflicto.
- Haz que el mapa SVG resalte dinámicamente las rutas peatonales desde el escenario seleccionado hacia los otros dos con minutos a pie y actualice una cuenta regresiva real cada segundo.
- Optimiza el Canvas volumétrico y el scroll parallax con `requestAnimationFrame`, `IntersectionObserver` (pausa fuera de pantalla) y soporte `prefers-reduced-motion`.
```

### Prompt 3 — Auditoría Visual `impeccable` en Desktop y Mobile
```text
Audita SOLARIS FESTIVAL en 1440×900 y 390×844 usando Playwright + Chrome sandboxed:
- Verifica que `./assets/hero-stage.jpg` cargue completa (`naturalWidth > 0`) y que el título hero mantenga contraste > 10:1 sin tapar el monolito principal del escenario.
- Comprueba que el filtro de días/escenarios, la detección de conflictos en "Mi Itinerario", el cajón lateral, el mapa SVG y el selector de pases funcionen sin errores de consola ni desbordamiento horizontal en 390px.
```

---

## Português (PT-BR)

### Prompt 1 — Hero Parallax Volumétrico e Arquitetura Editorial (`impeccable` + Astra High)
```text
Atue como Principal Creative Technologist aplicando a skill `impeccable` e os documentos PRODUCT.md e DESIGN.md.
Construa o SOLARIS FESTIVAL em HTML, CSS e JavaScript vanilla sem dependências (`index.html`, `styles.css`, `app.js`), usando a fotografia `./assets/hero-stage.jpg`.
Paleta estrita: twilight indigo `#070913`, solar amber `#FF9E1B`, electric ultramarine `#2B59FF`, alabaster ink `#F5F3EE`; tipografias `Unbounded`, `Plus Jakarta Sans` e `JetBrains Mono`.
Crie:
1. Um hero full-bleed com parallax multicamadas guiado por scroll: fotografia `./assets/hero-stage.jpg`, feixes volumétricos sutis em Canvas (âmbar e ultramar) e tipografia cinética `SOLARIS 26`.
2. Um construtor interativo de agenda para 3 dias (`Viernes 14`, `Sábado 15`, `Domingo 16`) e 3 palcos (`Monolith Main`, `Aurora Dome`, `Subterranean Lab`) em formato de grade horária editorial, permitindo adicionar/remover artistas de "Mi Itinerario" com detecção automática de conflitos de horário e gaveta lateral exportável (copiar + baixar `.txt`).
3. Um mapa SVG interativo clicável do recinto com densidade de público ao vivo, tempos de caminhada entre palcos e contagem regressiva para o próximo set.
4. Seletor interativo de passes com cálculo de total em tempo real e reserva validada.
Siga rigorosamente o craft floor da `impeccable`: zero eyebrows acima de títulos, zero cards genéricos de ícones, zero texto em gradiente, zero emojis como ícones (apenas SVG inline) e zero overflow em 1440px e 390px.
```

### Prompt 2 — Motor de Conflitos de Agenda, Telemetria do Mapa e Fluidez 60fps
```text
Refine a engenharia do SOLARIS FESTIVAL:
- Implemente detecção real de sobreposição de horários (início/fim em minutos por dia, tratando sets após a meia-noite como 00:30–02:00) tanto na grade quanto na gaveta "Mi Itinerario", com resolução em 1 clique.
- Faça o mapa SVG destacar dinamicamente os caminhos de caminhada entre o palco selecionado e os demais, além de atualizar a contagem regressiva ao vivo a cada segundo.
- Otimize o Canvas volumétrico e o scroll parallax com `requestAnimationFrame`, pausa via `IntersectionObserver` fora da viewport e suporte a `prefers-reduced-motion`.
```

### Prompt 3 — Auditoria Visual `impeccable` em Desktop e Mobile
```text
Audite o SOLARIS FESTIVAL em 1440×900 e 390×844 com Playwright + Chrome sandboxed:
- Verifique se `./assets/hero-stage.jpg` carrega integralmente (`naturalWidth > 0`) e se o título hero preserva contraste > 10:1 sem obstruir o monólito principal do palco.
- Confirme funcionamento sem erros de console nem overflow horizontal em 390px para filtros, detecção de conflitos, gaveta exportável, mapa SVG e seletor de passes.
```
