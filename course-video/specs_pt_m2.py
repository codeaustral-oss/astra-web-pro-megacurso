"""Brazilian Portuguese Curriculum — Module 2 (Lessons 6 to 10) for Astra Web Pro Megacurso."""
from __future__ import annotations

BASE_DEMO_URL = "https://aulasdeia.com/demos/astra-web-pro"
BASE_REPO_URL = "https://github.com/codeaustral-oss/astra-web-pro-megacurso/tree/main/demos"
SKILL_URL = "https://github.com/codeaustral-oss/astra-web-pro-megacurso/tree/main/skills/impeccable"

LESSONS_PT_M2: dict[int, dict] = {
    6: {
        "num": 6,
        "id": "pt-l06",
        "demo_slug": "06-termas-patagonia",
        "slug": "termas-patagonia-hospitalidade-parallax-clima",
        "title": "Termas Patagonia: Hospitalidade de luxo e clima dinâmico",
        "intro_sub": "Aula 6 · Termas Patagonia: Parallax alpino e atmosfera viva",
        "next_title": "Helix Bio: Plataforma clínica de genômica e hélice DNA",
        "is_final": False,
        "prog_idx": 1,
        "seed": 406,
        "mode": "Persuade + Experience",
        "palette": [
            ("Ardósia Glacial", "#101920"),
            ("Névoa de Neve", "#EDF2F4"),
            ("Basalto Termal", "#253237"),
            ("Cobre Poente", "#D48252"),
            ("Pinheiro Austral", "#4A7C6F"),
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
            "Atue com skills/impeccable/SKILL.md no modo Persuade + Experience. Crie 'Termas Patagonia' em "
            "demos/06-termas-patagonia/ (DESIGN.md, index.html, styles.css, app.js): um santuário termal de luxo nos Andes austrais. "
            "Paleta ardósia glacial (#101920), névoa de neve (#EDF2F4), basalto termal (#253237), cobre poente (#D48252) e pinheiro austral (#4A7C6F). "
            "Tipografia Fraunces editorial, Plus Jakarta Sans e IBM Plex Mono para altitudes, temperaturas das piscinas e coordenadas. "
            "Monte um hero de cordilheira em múltiplas camadas com parallax, circuito termal e suítes panorâmicas."
        ),
        "prompt_2": (
            "Adicione em demos/06-termas-patagonia/ um seletor atmosférico de clima e luz ao vivo com 4 modos reais "
            "(Alvorada Glacial, Sol Austral, Entardecer Cobre e Noite Nevada) transformando os gradientes do céu, "
            "as camadas de montanha em parallax, uma camada leve de partículas de neve ou vapor termal em Canvas "
            "e a telemetria ambiental (temperatura externa, água termal em °C e vento). "
            "Inclua ainda um simulador interativo de estadia (noites, suíte e ritual termal) com estimativa instantânea."
        ),
        "prompt_3_critique": (
            "Execute skills/impeccable/SKILL.md (critique + colorize + adapt) em demos/06-termas-patagonia/. "
            "Garanta legibilidade AA nos 4 modos climáticos —especialmente sobre o céu claro de Sol Austral—, "
            "assegure pointer-events: none na camada Canvas de partículas e valide responsividade perfeita em 390px sem overflow."
        ),
        "code_highlights": [
            {
                "file": "styles.css",
                "title": "Temas climáticos controlados via data-atmosphere",
                "keywords": ["data-atmosphere", "data-weather", "data-mode", "--sky"],
                "takeaway": "Definir cada clima como um conjunto de tokens CSS cria transições cinematográficas de céu, montanha e contraste.",
            },
            {
                "file": "app.js",
                "title": "Cordilheira em parallax e partículas de neve/vapor",
                "keywords": ["requestAnimationFrame", "canvas", "parallax", "snow"],
                "takeaway": "Unir camadas vetoriais em profundidade com partículas leves cria imersão sem vídeos pesados.",
            },
            {
                "file": "app.js",
                "title": "Estimador interativo de suíte e ritual termal",
                "keywords": ["nights", "suite", "total", "ritual"],
                "takeaway": "Mostrar valores transparentes em tempo real reduz atrito em reservas de hotelaria de alto padrão.",
            },
        ],
        "critique_checklist": [
            "Contraste AA validado nos quatro modos: Alvorada, Sol, Poente e Noite Nevada",
            "Partículas de neve e vapor com pointer-events: none e suporte a reduced-motion",
            "Camadas de montanha e cartões fluidos sem rolagem horizontal em 390px",
            "Seletor de clima acessível sincronizado com telemetria ambiental",
        ],
        "student_challenge": (
            "Adicione um quinto modo climático 'Tempestade Austral' ao Termas Patagonia com gotas diagonais de chuva "
            "no Canvas e destaque automático para as piscinas cobertas no circuito."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Bem-vindo ao Módulo Dois do megacurso. Na aula seis viajamos até os Andes austrais para criar o Termas Patagonia, um santuário termal de alta hospitalidade com parallax de montanha e troca dinâmica de clima e luz. "
                    "Na hotelaria de luxo, a maioria dos sites se resume a galerias frias com um calendário sem graça colado no topo. "
                    "Com a skill impeccable no modo Persuade somado a Experience, queremos que o hóspede sinta o contraste entre o ar glacial e o vapor de trinta e nove graus desde o primeiro segundo. "
                    "Construímos um universo visual próprio em DESIGN ponto md: ardósia glacial e basalto termal como base mineral, névoa de neve para leitura cristalina, cobre poente para o calor do entardecer e pinheiro austral como acento natural. "
                    "Fraunces traz sofisticação editorial, Plus Jakarta Sans oferece clareza contemporânea e IBM Plex Mono marca altitudes e temperaturas das piscinas."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "Enviamos o primeiro prompt ao GPT-6.3 Astra High estruturando demos barra zero seis termas patagonia com foco em profundidade escenográfica. "
                    "O coração visual da página é um hero panorâmico montado em múltiplas camadas reais de profundidade: céu atmosférico, picos nevados distantes, encostas intermediárias de pinheiros austrais, vapor termal em primeiro plano e tipografia editorial perfeitamente equilibrada. "
                    "Logo abaixo organizamos a arquitetura de conversão em três seções pensadas para viajantes exigentes: o circuito sensorial de piscinas termais detalhando temperatura exata e composição mineral, a coleção de suítes panorâmicas voltadas para a cordilheira e um simulador transparente de estadia. "
                    "Ao arquitetar cada camada visual com tokens CSS semânticos logo no primeiro turno, preparamos o terreno para que a troca de clima transforme toda a iluminação, o céu e o contraste da página com naturalidade cinematográfica."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "No segundo prompt construímos o recurso mais memorável do Termas Patagonia: um seletor de atmosfera e clima ao vivo com quatro cenários completos —Alvorada Glacial, Sol Austral, Entardecer Cobre e Noite Nevada. "
                    "Ao clicar em qualquer um dos quatro modos, toda a página transita suavemente: mudam os gradientes do céu, a luz projetada sobre as cristas da cordilheira, os acentos cromáticos e o painel de telemetria ambiental em tempo real mostrando temperatura externa, velocidade do vento e calor da piscina principal. "
                    "Ao mesmo tempo, uma camada Canvas ultraleve anima vapor termal subindo nos modos quentes ou flocos de neve derivando suavemente com o vento na Noite Nevada, enquanto a rolagem move as camadas da montanha em parallax. "
                    "Fechamos a jornada comercial com um configurador de estadia onde o viajante escolhe noites, suíte e ritual termal acompanhando o valor total atualizado na hora."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Veja agora o Termas Patagonia rodando ao vivo no Google Chrome em alta definição. "
                    "Antes mesmo de rolar a página, observe o seletor atmosférico no topo: alternamos entre Alvorada Glacial, Sol Austral, Entardecer Cobre e Noite Nevada e toda a cordilheira muda de luz, temperatura cromática e contraste como um timelapse real filmado na Patagônia. "
                    "Repare como a neve e o vapor flutuam com suavidade sem jamais interferir na leitura nítida dos títulos em Fraunces. "
                    "Quando iniciamos a rolagem suave, as camadas da montanha se separam em profundidade revelando o circuito de piscinas termais com suas temperaturas exatas e propriedades minerais destacadas. "
                    "Mais abaixo exploramos as suítes panorâmicas e ajustamos o simulador de estadia: ao deslizar o número de noites e incluir um ritual noturno sob as estrelas, o resumo recalcula tarifas e experiências incluídas instantaneamente."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos analisar a engenharia dentro de demos barra zero seis termas patagonia que torna esse efeito tão leve e fácil de manter. "
                    "No styles ponto css, todo o sistema de clima é governado por um único atributo de dados na raiz do documento, como data atmosphere ou data mode. "
                    "Cada estado redefine variáveis semânticas de céu superior, horizonte, silhueta das montanhas, superfície de cartões e cor de texto com transições suaves de seiscentos milissegundos, mantendo o JavaScript enxuto e livre de estilos inline espalhados. "
                    "No app ponto js, o motor de partículas no Canvas adapta velocidade vertical, opacidade e direção do vento conforme o clima ativo: vetores ascendentes suaves para o vapor quente e queda com balanço senoidal para os flocos de neve. "
                    "Além disso, tudo pausa automaticamente com prefers reduced motion ou quando o hero sai da área visível do navegador."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "No terceiro prompt executamos critique, colorize e adapt da skill impeccable para testar a legibilidade dos quatro modos climáticos no desktop e no celular. "
                    "Um erro muito frequente em páginas com troca de tema ou clima é o modo noturno ficar deslumbrante enquanto o modo diurno deixa textos claros quase invisíveis sobre o céu iluminado. "
                    "Na nossa revisão ajustamos explicitamente os tokens de tinta, bordas de cartões e véus sutis de contraste no modo Sol Austral para cumprir contraste duplo A em todos os títulos, botões e indicadores de telemetria ambiental. "
                    "Também confirmamos que o Canvas de partículas usa pointer events none para nunca bloquear cliques ou seleção de texto, validamos a pausa em reduced motion e organizamos o seletor de climas no celular trezentos e noventa pixels em chips compactos sem qualquer rolagem lateral."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio",
                "text": (
                    "Nosso portão automatizado em Playwright aprova o Termas Patagonia com nota máxima em ambas as resoluções: zero erros de console, zero imagens quebradas, fontes Fraunces, Plus Jakarta Sans e IBM Plex Mono carregadas, resposta verificada nos quatro modos de clima e no simulador de estadia, e zero overflow horizontal no desktop e no celular trezentos e noventa pixels. "
                    "Experimente os quatro climas agora mesmo na demo ao vivo em aulasdeia ponto com barra demos barra astra web pro barra zero seis termas patagonia. "
                    "Todo o projeto, o DESIGN ponto md e a skill impeccable estão publicados no GitHub em codeaustral oss barra astra web pro megacurso. "
                    "Seu desafio prático é criar um quinto modo chamado Tempestade Austral com chuva diagonal no Canvas e recomendação automática das piscinas cobertas. "
                    "Na aula sete entramos no universo científico com a Helix Bio, uma plataforma clínica de genômica com hélice de DNA interativa."
                ),
            },
        ],
        "quizzes": [
            (
                "Qual é a melhor técnica para controlar 4 modos de clima e luz sem poluir o JavaScript?",
                "Trocar um único atributo de dados na raiz que redefina variáveis CSS semânticas de céu, montanhas, superfícies e contraste.",
                [
                    "Alternar um atributo de dados no documento que troque um conjunto completo de tokens CSS semânticos por clima.",
                    "Duplicar quatro arquivos HTML inteiros e recarregar a página.",
                    "Alterar estilos inline em 80 nós manualmente via JavaScript.",
                    "Aplicar `filter: invert(1)` sobre a página inteira.",
                ],
            ),
            (
                "Qual erro crítico costuma surgir ao trocar de um clima noturno para um clima diurno claro e como a auditoria impeccable resolve?",
                "Textos brancos perdem contraste sobre céus claros; resolvemos redefinindo tokens de tinta e véus de leitura para cumprir AA nos 4 modos.",
                [
                    "Perda de contraste em textos claros sobre céu luminoso; corrigido redefinindo tokens de tinta e scrims para cumprir AA em todos os modos.",
                    "As camadas SVG somem durante o dia.",
                    "O navegador bloqueia fontes externas em temas claros.",
                    "O layout duplica a largura horizontal automaticamente.",
                ],
            ),
            (
                "Qual propriedade CSS é obrigatória em uma camada Canvas decorativa de neve ou vapor sobre o hero?",
                "`pointer-events: none` garante que cliques e toques passem normalmente para botões e seletores abaixo.",
                [
                    "`pointer-events: none` para jamais bloquear botões, links ou seletores abaixo.",
                    "`z-index: -9999` atrás do fundo sólido.",
                    "`display: inline-table` para centralizar partículas.",
                    "`overflow: scroll` para arrastar flocos de neve.",
                ],
            ),
        ],
    },
    7: {
        "num": 7,
        "id": "pt-l07",
        "demo_slug": "07-helix-bio",
        "slug": "helix-bio-plataforma-genomica-dna-biomarcadores",
        "title": "Helix Bio: Plataforma clínica de genômica e hélice DNA",
        "intro_sub": "Aula 7 · Helix Bio: Hélice DNA 3D e painel de biomarcadores",
        "next_title": "Monolith Drop: E-commerce streetwear e carrinho ao vivo",
        "is_final": False,
        "prog_idx": 2,
        "seed": 407,
        "mode": "Operate + Read",
        "palette": [
            ("Porcelana Clínica", "#F7FAFC"),
            ("Tinta Diagnóstica", "#0C1B2A"),
            ("Cobalto Hélice", "#1D63ED"),
            ("Turquesa Ensaio", "#0FA3B1"),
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
            "Atue com skills/impeccable/SKILL.md no modo Operate + Read. Construa 'Helix Bio' em demos/07-helix-bio/ "
            "(DESIGN.md, index.html, styles.css, app.js): uma plataforma clínica de genômica e longevidade preventiva com máxima clareza científica. "
            "Paleta luminosa de porcelana clínica (#F7FAFC), tinta diagnóstica (#0C1B2A), cobalto hélice (#1D63ED), "
            "turquesa ensaio (#0FA3B1) e coral reservado apenas para alertas de variantes (#E5484D). "
            "Tipografia Plus Jakarta Sans, Inter e JetBrains Mono para sequências de pares de bases e faixas laboratoriais."
        ),
        "prompt_2": (
            "Programe em demos/07-helix-bio/app.js uma dupla hélice de DNA em projeção 3D interativa no HTML5 Canvas "
            "que o usuário possa girar arrastando com o ponteiro e que destaque cada par de bases (A-T, C-G) ao selecionar um gene. "
            "Conecte um painel clínico de biomarcadores com filtros por categoria (Cardiometabólico, Longevidade, Farmacogenômica, Inflamação), "
            "busca instantânea, barras de faixa ótima versus valor do paciente e ficha detalhada de recomendação clínica."
        ),
        "prompt_3_critique": (
            "Audite demos/07-helix-bio/ com skills/impeccable/SKILL.md (critique + clarify + harden + adapt). "
            "Garanta que os status clínicos (Ótimo, Em observação, Atenção) combinem rótulo explícito, ícone e contraste AA, "
            "trate buscas vazias com estado elegante, garanta nitidez HiDPI na hélice 3D e zero overflow em 390px."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Projeção 3D trigonométrica da dupla hélice no Canvas",
                "keywords": ["Math.sin", "Math.cos", "perspective", "base"],
                "takeaway": "Ordenar os pares de bases por profundidade Z antes de pintar gera profundidade 3D fluida sem WebGL pesado.",
            },
            {
                "file": "app.js",
                "title": "Filtragem clínica sincronizada com destaque de genes",
                "keywords": ["filter", "biomarker", "category", "gene"],
                "takeaway": "Selecionar uma variante genética ilumina o locus correspondente na hélice ligando visual e dado clínico.",
            },
            {
                "file": "styles.css",
                "title": "Tema clínico luminoso e barras de referência diagnóstica",
                "keywords": ["--clinical", "range", "badge", "tabular-nums"],
                "takeaway": "Superfícies claras e limpas reforçam confiança médica e facilitam a leitura de faixas laboratoriais.",
            },
        ],
        "critique_checklist": [
            "Tema clínico claro com contraste AA rigoroso nos status e faixas",
            "Estado vazio útil quando a busca por gene não retorna resultados",
            "Hélice DNA interativa com rotação por arraste e ordenação de profundidade Z",
            "Filtros e cartões de biomarcadores legíveis sem rolagem lateral em 390px",
        ],
        "student_challenge": (
            "Adicione um modo 'Comparar exame anterior' na Helix Bio desenhando em cada barra de biomarcador "
            "o marcador de seis meses atrás junto com a evolução percentual do paciente."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Na aula sete enfrentamos um dos domínios mais exigentes do design de produto digital: saúde e biotecnologia com a Helix Bio, uma plataforma clínica de genômica e longevidade preventiva. "
                    "Aqui rejeitamos deliberadamente o clichê de fundo preto com neon verde que quase toda inteligência artificial gera quando ouve a palavra genética. "
                    "Na medicina real, médicos e pacientes precisam de confiança imediata, serenidade cognitiva e leitura confortável durante sessões longas de consulta. "
                    "Usando a skill impeccable nos modos Operate e Read, criamos no DESIGN ponto md uma paleta luminosa de porcelana clínica com tinta azul-marinho profunda, cobalto científico para a cadeia principal do DNA, turquesa de ensaio para faixas ideais e coral reservado exclusivamente para variantes que pedem acompanhamento clínico. "
                    "Plus Jakarta Sans estrutura a hierarquia, Inter sustenta as explicações médicas e JetBrains Mono alinha loci genéticos, pares de bases e unidades laboratoriais."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "No primeiro prompt instruímos o GPT-6.3 Astra High a construir demos barra zero sete helix bio como uma estação diagnóstica equilibrada em duas colunas no desktop. "
                    "À esquerda, o módulo de visualização genômica abriga a dupla hélice interativa acompanhada pela leitura de sequência em tempo real e pelos metadados estruturados da amostra do paciente. "
                    "À direita, o painel clínico exibe indicadores resumidos de biomarcadores dentro da faixa ótima, filtros por categoria biológica —cardiometabólico, longevidade, farmacogenômica e inflamação—, um campo de busca instantânea por gene e cartões detalhados com barra visual de referência. "
                    "Note como combinar os modos Operate e Read orienta o Astra a controlar o comprimento máximo de linha nas notas clínicas, evitar siglas crípticas sem explicação e traduzir achados genômicos complexos em linguagem compreensível sem perder rigor científico."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "Com o segundo prompt damos vida à dupla hélice de DNA e à sincronização em tempo real com todo o painel de biomarcadores. "
                    "Em vez de importar um modelo três D pesado de vários megabytes que atrasa o primeiro carregamento, pedimos ao GPT-6.3 Astra High uma projeção três D matemática limpa no HTML5 Canvas. "
                    "Cada degrau da dupla hélice calcula sua posição angular usando seno e cosseno, aplica escala de perspectiva e ordena os nucleotídeos pela profundidade Z para que as fitas da frente cubram naturalmente as de trás ao girar. "
                    "O usuário pode arrastar a hélice com o mouse ou o dedo para inspecioná-la de qualquer ângulo, ou clicar em qualquer gene do painel —como APOE, MTHFR ou CYP2C19— fazendo a hélice iluminar aquele locus exato enquanto abre a ficha completa com faixa laboratorial, interpretação médica e recomendações."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Veja agora a Helix Bio rodando ao vivo no Google Chrome em alta resolução. "
                    "Logo no primeiro olhar chama atenção a clareza serena da superfície porcelana clínica: a dupla hélice em azul cobalto e turquesa gira suavemente com profundidade tridimensional real e pares de bases adenina-timina e citosina-guanina bem diferenciados. "
                    "Observe quando arrastamos o cursor sobre o Canvas: a hélice responde com inércia fluida e o indicador do locus selecionado atualiza em tempo real sem nenhum engasgo. "
                    "Em seguida testamos os filtros de Cardiometabólico, Longevidade e Farmacogenômica no painel clínico: os cartões filtram instantaneamente mostrando onde o exame do paciente cai dentro da barra ótima, em observação ou em alerta coral. "
                    "Clicando em uma variante específica, o painel lateral expõe a sequência de pares de bases, unidades em JetBrains Mono e orientações práticas com hierarquia impecável."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos abrir o código real em demos barra zero sete helix bio barra app ponto js para entender a engenharia por trás dessa leveza. "
                    "O destaque técnico é o algoritmo do pintor aplicado à hélice de DNA: a cada frame geramos a lista de nós correspondentes às duas fitas de fosfato e suas pontes de hidrogênio, calculamos a profundidade Z projetada e ordenamos o vetor do fundo para a frente antes de pintar. "
                    "Escalando raio e opacidade de cada esfera conforme sua profundidade, obtemos um efeito três D convincente a sessenta quadros por segundo em cerca de cem linhas de JavaScript puro e zero dependências externas. "
                    "Do lado clínico, a barra de referência calcula o percentual do valor do paciente entre o mínimo e o máximo laboratorial usando uma função clamp pura, garantindo que valores fora da curva jamais quebrem o layout nem escapem do trilho."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "No terceiro prompt rodamos critique, clarify, harden e adapt da skill impeccable porque em interfaces médicas os casos extremos importam o dobro do que em uma página promocional. "
                    "Nessa passagem consolidamos três pilares de qualidade clínica e acessibilidade. "
                    "Primeiro, jamais dependemos apenas de cor para comunicar risco: cada status combina rótulo explícito —Ótimo, Em observação ou Atenção—, símbolo geométrico claro e contraste duplo A validado sobre a porcelana clara. "
                    "Segundo, usando o comando harden adicionamos um estado vazio acolhedor e informativo quando uma busca não encontra genes correspondentes, acompanhado por um botão imediato para limpar filtros em um toque. "
                    "Terceiro, no celular trezentos e noventa pixels ajustamos a altura proporcional do Canvas da hélice e organizamos os filtros de categoria em chips limpos, garantindo zero rolagem lateral e leitura confortável."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio",
                "text": (
                    "O QA automatizado em Playwright aprova toda a plataforma Helix Bio em desktop e mobile: zero erros de console, zero imagens quebradas, fontes Plus Jakarta Sans, Inter e JetBrains Mono carregadas, Canvas HiDPI respondendo suavemente ao arraste, filtros de biomarcadores ativos e zero overflow horizontal em mil quatrocentos e quarenta e trezentos e noventa pixels. "
                    "Explore a hélice interativa e os biomarcadores ao vivo em aulasdeia ponto com barra demos barra astra web pro barra zero sete helix bio. "
                    "Todo o código-fonte, o DESIGN ponto md e a skill impeccable estão publicados no GitHub em codeaustral oss barra astra web pro megacurso. "
                    "Seu desafio prático desta aula é incluir um botão de comparação histórica que desenhe na barra clínica o resultado de seis meses atrás e destaque a evolução percentual. "
                    "Na aula oito mudamos totalmente de clima para o e-commerce de impacto com o Monolith Drop, um lançamento de sneakers com lookbook parallax e carrinho ao vivo."
                ),
            },
        ],
        "quizzes": [
            (
                "Por que escolhemos um tema claro ('porcelana clínica') na Helix Bio em vez de fundo preto neon?",
                "Em produtos médicos e painéis de leitura diagnóstica, superfícies claras de alto contraste transmitem rigor científico e reduzem fadiga ocular.",
                [
                    "Porque transmite confiança clínica, facilita a leitura prolongada de faixas laboratoriais e reserva o coral apenas para alertas reais.",
                    "Porque o Canvas não consegue desenhar 3D sobre fundos escuros.",
                    "Porque temas claros não precisam respeitar contraste AA.",
                    "Para impedir o acesso em celulares.",
                ],
            ),
            (
                "Como a hélice DNA 3D no Canvas faz as fitas da frente cobrirem corretamente as de trás sem WebGL?",
                "Calculando a coordenada Z projetada de cada nucleotídeo e ordenando de trás para a frente (algoritmo do pintor) antes de pintar.",
                [
                    "Ordenando nós e ligações pela profundidade Z antes de desenhar, ajustando raio e opacidade conforme a distância.",
                    "Girando sempre uma imagem PNG estática no CSS.",
                    "Escondendo metade da hélice em cada quadro.",
                    "Reduzindo o jogo de frames para 5 fps.",
                ],
            ),
            (
                "Qual valor o comando `harden` da skill impeccable entrega na busca e no painel de biomarcadores?",
                "Trata cenários extremos como buscas sem resultado, botões de limpeza e valores fora da faixa limitados visualmente.",
                [
                    "Trata casos de borda como buscas vazias com estado amigável e limita valores atípicos dentro da barra de referência.",
                    "Remove o campo de busca da interface.",
                    "Desativa os filtros no desktop.",
                    "Esconde os valores numéricos do exame.",
                ],
            ),
        ],
    },
    8: {
        "num": 8,
        "id": "pt-l08",
        "demo_slug": "08-monolith-drop",
        "slug": "monolith-drop-ecommerce-streetwear-carrinho",
        "title": "Monolith Drop: E-commerce streetwear e carrinho ao vivo",
        "intro_sub": "Aula 8 · Monolith Drop: Lookbook parallax e carrinho vivo",
        "next_title": "Kinetik OS: Portfólio estilo sistema operacional e Cmd+K",
        "is_final": False,
        "prog_idx": 3,
        "seed": 408,
        "mode": "Persuade + Operate",
        "palette": [
            ("Asfalto Puro", "#0A0A0A"),
            ("Concreto Urbano", "#1E1E1E"),
            ("Volt Ácido", "#D4FF00"),
            ("Giz Editorial", "#F5F5F3"),
            ("Titânio Neutro", "#8A8A85"),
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
            "Atue com skills/impeccable/SKILL.md no modo Persuade + Operate. Crie 'Monolith Drop — Edition 04' em "
            "demos/08-monolith-drop/ (DESIGN.md, index.html, styles.css, app.js): uma flagship de lançamento limitado de sneakers e streetwear. "
            "Paleta urbana de alto impacto: asfalto puro (#0A0A0A), concreto (#1E1E1E), giz editorial (#F5F5F3) e volt ácido (#D4FF00). "
            "Tipografia condensada Anton nos títulos, Inter nos detalhes e Space Mono para tamanhos, SKU e contagem regressiva. "
            "Inclua hero com relógio de drop ao vivo, lookbook em parallax assimétrico e ficha principal do Monolith 04."
        ),
        "prompt_2": (
            "Implemente em demos/08-monolith-drop/ o fluxo completo de compra interativa: seletor de 3 colorways "
            "(Obsidian, Chalk Concrete, Volt Signal) atualizando galeria, preço e SKU ao vivo; grade de tamanhos com estoque real "
            "e alerta de últimas unidades; gaveta lateral de carrinho deslizante com ajuste de quantidade, remoção, barra de frete grátis, "
            "cupom promocional ('MONOLITH15') e persistência em localStorage."
        ),
        "prompt_3_critique": (
            "Audite demos/08-monolith-drop/ com skills/impeccable/SKILL.md (critique + bolder + adapt). "
            "Valide texto preto (#0A0A0A) sobre volt ácido (#D4FF00), garanta fechamento da gaveta com Escape ou clique fora, "
            "verifique botões táteis de tamanho em 390px e elimine qualquer salto de layout ao atualizar o badge do carrinho."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Estado persistente do carrinho com cupom promocional",
                "keywords": ["localStorage", "cart", "subtotal", "promo"],
                "takeaway": "Indexar itens por SKU e tamanho permite comprar múltiplas variantes do mesmo tênis sem colisões.",
            },
            {
                "file": "styles.css",
                "title": "Lookbook em parallax e gaveta deslizante em GPU",
                "keywords": ["translateX", "drawer", "--volt", "backdrop"],
                "takeaway": "Animar a gaveta com transform translateX garante abertura fluida a 60 fps em qualquer dispositivo.",
            },
            {
                "file": "index.html",
                "title": "Seletor de tamanhos, cores e diálogo de carrinho acessível",
                "keywords": ["aria-modal", "data-size", "data-color"],
                "takeaway": "Atributos data e aria-modal mantêm o fluxo de checkout acessível tanto por teclado quanto por toque.",
            },
        ],
        "critique_checklist": [
            "Texto asfalto (#0A0A0A) sobre volt (#D4FF00) superando contraste AAA (>15:1)",
            "Gaveta do carrinho acessível fechando com Escape e clique no backdrop",
            "Variantes indexadas por modelo + colorway + tamanho com persistência segura",
            "Grade de numeração e lookbook responsivos em 390px sem overflow",
        ],
        "student_challenge": (
            "Inclua três peças cápsula adicionais no lookbook do Monolith Drop (moletom, boné técnico e meias) "
            "com botão de compra rápida adicionando diretamente ao mesmo carrinho persistente."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Na aula oito entramos no e-commerce de alto desejo com o Monolith Drop, um lançamento limitado de sneakers e streetwear que une lookbook em parallax com um carrinho de compras totalmente funcional. "
                    "Lojas genéricas costumam fracassar porque tratam um lançamento exclusivo como catálogo comum de prateleira: grades apertadas, fichas frias e zero tensão editorial. "
                    "Aqui combinamos Persuade na skill impeccable para criar desejo aspiracional no lookbook e Operate para que escolher cor, conferir numeração e fechar o pedido seja instantâneo e sem atrito. "
                    "Definimos um mundo visual contundente no DESIGN ponto md: asfalto puro e concreto escuro, giz editorial de altíssimo contraste e um único golpe de volt ácido reservado às ações principais. "
                    "A fonte condensada Anton comanda os títulos em escala de pôster, Inter deixa claras especificações e prazos de entrega, e Space Mono assina códigos SKU, edição numerada e contagem regressiva."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "No primeiro prompt pedimos ao GPT-6.3 Astra High estruturar demos barra zero oito monolith drop com o ritmo editorial de uma flagship digital contemporânea. "
                    "O cabeçalho minimalista mantém sempre visíveis o status ativo do lançamento e o botão do carrinho com contador numérico atualizado ao vivo. "
                    "O hero abre com tipografia condensada de grande impacto, cronômetro regressivo rodando em tempo real e enquadramento dramático do modelo Monolith zero quatro. "
                    "Logo abaixo construímos um lookbook editorial com composições assimétricas em parallax espacial destacando texturas, solado esculpido e proporções antes de aterrissar no configurador principal de produto. "
                    "Separar desde o início todas as variantes em um dicionário de dados estruturado no app ponto js permite que cada colorway carregue seu próprio código SKU, estoque real por numeração, descrição de materiais e acento visual sem duplicar HTML."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "Com o segundo prompt implementamos toda a engenharia transacional de um e-commerce moderno em JavaScript puro, sem depender de frameworks pesados. "
                    "Primeiro, o seletor de três colorways —Obsidian, Chalk Concrete e Volt Signal— atualiza instantaneamente a galeria visual, o código SKU, o preço e a disponibilidade real de tamanhos. "
                    "Segundo, a grade de numeração valida estoque verdadeiro por variante, sinaliza visualmente os tamanhos esgotados e orienta o comprador com um aviso claro caso tente adicionar à sacola sem escolher numeração. "
                    "Terceiro, ao clicar em adicionar, desliza suavemente pela direita uma gaveta completa de carrinho mostrando miniatura, cor, tamanho, controles táteis de somar e subtrair quantidade, remoção rápida, barra de progresso dinâmica para frete expresso grátis e campo funcional de cupom com o código MONOLITH quinze, recalculando desconto, subtotal e total com persistência automática em localStorage."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Acompanhe agora o Monolith Drop funcionando ao vivo no Google Chrome em tela cheia. "
                    "Veja o impacto imediato da abertura: a fonte condensada Anton em escala de pôster junto à contagem regressiva em Space Mono cria urgência autêntica sem parecer propaganda invasiva. "
                    "Rolando suavemente pelo lookbook, as fotos editoriais e os detalhes técnicos se deslocam em camadas de parallax valorizando cada ângulo da silhueta do sneaker. "
                    "Ao chegar no configurador, clicamos nas amostras de cor para alternar entre Obsidian, Chalk Concrete e Volt Signal, escolhemos uma numeração disponível e adicionamos à sacola. "
                    "A gaveta lateral abre com fluidez pela direita: aumentamos a quantidade, aplicamos o cupom promocional e acompanhamos a barra de frete grátis completar enquanto o subtotal recalcula sem nenhum piscar. "
                    "Pressionando Escape, o carrinho fecha limpo devolvendo o visitante ao lookbook."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos revisar três decisões de código em demos barra zero oito monolith drop que elevam essa loja ao padrão profissional de produção. "
                    "Primeiro, a chave composta do carrinho: cada linha de item é indexada pela combinação única de identificador do modelo, colorway e tamanho selecionado. "
                    "Assim, comprar um par Obsidian tamanho quarenta e um Chalk tamanho quarenta gera duas entradas corretas e independentes, enquanto adicionar outro par idêntico apenas incrementa a quantidade e recalcula o frete grátis. "
                    "Segundo, a gaveta lateral usa transform translate X cem por cento quando fechada e zero quando aberta, animada exclusivamente pela GPU com curva cubic bezier ágil e backdrop translúcido com leve desfoque. "
                    "Terceiro, a leitura do localStorage envolve JSON ponto parse dentro de um bloco try catch defensivo, garantindo que dados antigos ou corrompidos no navegador nunca travem o carregamento da loja."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "No terceiro prompt executamos critique, bolder e adapt da skill impeccable comparando cuidadosamente as capturas de mil quatrocentos e quarenta e trezentos e noventa pixels. "
                    "Em paletas com acento amarelo volt ou neon, existe uma regra inegociável de design: jamais coloque texto branco sobre volt ácido porque a legibilidade despenca em qualquer monitor ou celular sob luz forte. "
                    "Nossa auditoria garantiu tinta preta asfalto em todos os botões, etiquetas e selos volt, superando quinze para um de contraste —muito acima do nível triplo A. "
                    "Também reforçamos a acessibilidade da gaveta lateral com atributo aria modal, retorno limpo de foco ao fechar, fechamento imediato por Escape e clique no fundo escuro, além de zerar saltos de layout no badge de contagem. "
                    "No celular trezentos e noventa pixels, o carrinho ocupa cem por cento da largura e a grade de tamanhos oferece botões amplos perfeitos para o polegar."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio",
                "text": (
                    "O portão automatizado em Playwright aprova o Monolith Drop em todas as verificações: zero erros de console, fontes Anton, Inter e Space Mono carregadas, zero imagens quebradas, interação real validada em cores, tamanhos, cupom e carrinho, e zero overflow horizontal no desktop e mobile trezentos e noventa pixels. "
                    "Teste o fluxo completo ao vivo em aulasdeia ponto com barra demos barra astra web pro barra zero oito monolith drop, aplique o cupom MONOLITH quinze e recarregue a aba para conferir o carrinho persistido. "
                    "Todo o código-fonte, o DESIGN ponto md e a skill impeccable estão no GitHub em codeaustral oss barra astra web pro megacurso. "
                    "Seu desafio prático é adicionar três peças cápsula ao lookbook —moletom, boné técnico e meias— com adição direta ao carrinho. "
                    "Na aula nove vamos construir um dos projetos mais criativos do megacurso: o Kinetik OS, um portfólio estilo sistema operacional com janelas arrastáveis e Comando K."
                ),
            },
        ],
        "quizzes": [
            (
                "Por que indexar itens do carrinho com chave composta (`modelo + colorway + tamanho`)?",
                "Distingue variantes diferentes do mesmo tênis sem sobrescrevê-las e soma quantidades apenas quando todas as propriedades coincidem.",
                [
                    "Para que cores ou tamanhos distintos do mesmo sneaker apareçam separados enquanto pares idênticos somam quantidade.",
                    "Porque localStorage exige chaves com mais de 50 caracteres.",
                    "Para impedir a compra de mais de um par.",
                    "Para desabilitar cupons no celular.",
                ],
            ),
            (
                "Qual regra de contraste é obrigatória ao usar um acento luminoso como volt ácido (#D4FF00)?",
                "Usar sempre texto bem escuro (#0A0A0A) sobre volt garante contraste acima de 15:1; texto branco sobre volt falha.",
                [
                    "Usar sempre texto escuro (#0A0A0A) sobre o fundo volt, jamais texto branco.",
                    "Reduzir a opacidade do botão para 30%.",
                    "Colocar texto amarelo sobre fundo branco.",
                    "Eliminar botões primários da loja.",
                ],
            ),
            (
                "O que uma gaveta lateral de carrinho (`drawer`) profissional precisa oferecer em UX e acessibilidade?",
                "aria-modal, fechamento com tecla Escape ou clique no backdrop e animação fluida via `transform: translateX`.",
                [
                    "Atributo aria-modal, fechamento com tecla Escape ou backdrop e transição acelerada via transform translateX.",
                    "Bloquear a tecla Escape até finalizar a compra.",
                    "Abrir uma nova janela pop-up a cada clique.",
                    "Animar `left` de -1000px sem aceleração de GPU.",
                ],
            ),
        ],
    },
    9: {
        "num": 9,
        "id": "pt-l09",
        "demo_slug": "09-kinetik-os",
        "slug": "kinetik-os-portfolio-sistema-operacional-cmd-k",
        "title": "Kinetik OS: Portfólio estilo sistema operacional e Cmd+K",
        "intro_sub": "Aula 9 · Kinetik OS: Janelas arrastáveis e Cmd+K",
        "next_title": "Solaris Festival: Agenda interativa, mapa e publicação",
        "is_final": False,
        "prog_idx": 0,
        "seed": 409,
        "mode": "Experience + Operate",
        "palette": [
            ("Tela Obsidiana", "#0B0D12"),
            ("Vidro Fosco", "#171C28"),
            ("Índigo Foco", "#5B8CFF"),
            ("Menta Status", "#34D399"),
            ("Coral Controle", "#FB7185"),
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
            "Atue com skills/impeccable/SKILL.md no modo Experience + Operate. Construa 'Kinetik OS' em demos/09-kinetik-os/ "
            "(DESIGN.md, index.html, styles.css, app.js): um portfólio interativo projetado como um sistema operacional de desktop minimalista. "
            "Paleta obsidiana (#0B0D12), superfícies em vidro fosco (#171C28), índigo de foco (#5B8CFF), menta de status (#34D399) "
            "e coral de controle (#FB7185). Tipografia Plus Jakarta Sans, Inter e JetBrains Mono. "
            "Inclua barra superior com relógio ao vivo, área de trabalho com widgets, dock inferior e 5 apps internos "
            "(Projetos, Sobre Mim, Terminal interativo, Notas de Design e Contato)."
        ),
        "prompt_2": (
            "Programe em demos/09-kinetik-os/app.js um gerenciador real de janelas com pilha dinâmica de z-index, "
            "arraste suave pela barra de título com Pointer Events limitado à viewport, minimizar para o dock, maximizar e fechar. "
            "Crie uma paleta de comandos global ativada por Cmd+K / Ctrl+K e pela barra superior, com busca instantânea, "
            "navegação por setas e Enter para abrir apps, alternar papéis de parede ou copiar contato. "
            "Inclua um Terminal funcional respondendo a comandos reais (help, projects, stack, theme, clear)."
        ),
        "prompt_3_critique": (
            "Audite demos/09-kinetik-os/ com skills/impeccable/SKILL.md (critique + delight + adapt). "
            "Evite que janelas arrastadas fiquem presas fora da tela, faça a paleta Cmd+K focar automaticamente o campo de busca "
            "e fechar com Escape, e transforme a interface em um launcher mobile limpo em 390px sem janelas flutuantes empilhadas nem overflow."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Gerenciador de janelas com Pointer Events e z-index",
                "keywords": ["pointerdown", "setPointerCapture", "zIndex", "clamp"],
                "takeaway": "setPointerCapture mantém o arraste contínuo mesmo quando o cursor se move mais rápido que a barra de título.",
            },
            {
                "file": "app.js",
                "title": "Paleta Cmd+K com filtro ao vivo e teclado completo",
                "keywords": ["metaKey", "ctrlKey", "ArrowDown", "palette"],
                "takeaway": "Interceptar Meta+K e Ctrl+K entrega velocidade de power-user tanto no Mac quanto no Windows.",
            },
            {
                "file": "styles.css",
                "title": "Vidro fosco contido e adaptação mobile estilo launcher",
                "keywords": ["backdrop-filter", "@media", "dock", "window"],
                "takeaway": "Em telas de 390px cada app abre em tela limpa mantendo o dock sempre acessível na base.",
            },
        ],
        "critique_checklist": [
            "Arraste limitado às bordas visíveis para nunca perder uma janela fora da tela",
            "Paleta Cmd+K / Ctrl+K operável 100% no teclado (setas, Enter e Escape)",
            "App Terminal respondendo a comandos reais (help, projects, stack, theme, clear)",
            "Adaptação mobile 390px estilo launcher sem janelas sobrepostas",
        ],
        "student_challenge": (
            "Adicione um sexto aplicativo ao Kinetik OS —como um player de áudio ambiente ou galeria de estudos de caso—"
            "registrado no manifesto para surgir automaticamente no dock, no Cmd+K e no terminal."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Se você sempre quis criar um portfólio que clientes e recrutadores lembram meses depois, vai adorar a aula nove: hoje construímos o Kinetik OS, um portfólio interativo em formato de sistema operacional com janelas arrastáveis e paleta de comandos Comando K. "
                    "Aqui combinamos Experience e Operate na skill impeccable: a metáfora de desktop surpreende no primeiro segundo, mas só convence de verdade se entregar a ergonomia precisa e a responsividade de um sistema real. "
                    "Definimos um mundo visual sóbrio no DESIGN ponto md: fundo obsidiana com papéis de parede alternáveis, janelas em vidro fosco com filete luminoso de um pixel, índigo indicando a janela ativa e acentos menta e coral nos controles do sistema. "
                    "Plus Jakarta Sans traz nitidez de interface nativa, Inter organiza os estudos de caso e JetBrains Mono brilha no relógio, nos atalhos de teclado e no terminal interativo."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "No primeiro prompt orientamos o GPT-6.3 Astra High a estruturar demos barra zero nove kinetik os como um ambiente modular de janelas de alta qualidade. "
                    "Separamos quatro camadas arquiteturais limpas: a barra superior com identidade do estúdio, botão visível de busca Comando K e relógio ao vivo; a área de trabalho com widgets sutis e atalhos organizados; a camada de janelas gerenciadas dinamicamente; e o dock flutuante inferior com indicadores luminosos de aplicativos abertos. "
                    "Embutimos cinco aplicativos completos com conteúdo útil: Projetos com estudos de caso filtráveis, Sobre Mim com trajetória, um Terminal interativo que executa comandos de verdade, Notas de Design com princípios de processo e Contato direto. "
                    "Ao declarar todos os aplicativos em um único manifesto central dentro do app ponto js, o dock, os ícones do desktop e a paleta de comandos permanecem sempre perfeitamente sincronizados."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "No segundo prompt implementamos os três pilares de engenharia interativa que fazem o Kinetik OS parecer um software nativo de desktop. "
                    "Primeiro, o gerenciador de janelas baseado em Pointer Events: clicar na barra de título traz a janela imediatamente para frente atualizando o contador global de z-index, captura o ponteiro com setPointerCapture e desloca a janela suavemente dentro dos limites visíveis da tela, com botões funcionais de minimizar para o dock, maximizar e fechar. "
                    "Segundo, a paleta de comandos global acionada por Comando K no Mac, Control K no Windows ou pelo botão superior: filtra aplicativos, projetos e ações rápidas enquanto você digita, navegável integralmente com setas, Enter e Escape. "
                    "Terceiro, o aplicativo Terminal interpreta comandos reais como help, projects, stack, theme e clear, comprovando domínio técnico vivo diretamente dentro do seu portfólio."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Veja agora o Kinetik OS rodando ao vivo no Google Chrome em mil novecentos e vinte por mil e oitenta pixels. "
                    "Logo ao abrir, o desktop recebe o visitante com equilíbrio e personalidade imediata: relógio ativo na barra superior, dock minimalista flutuante na base e janela de boas-vindas centralizada sobre o fundo obsidiana. "
                    "Repare quando clicamos nos ícones do dock para abrir Projetos e o Terminal interativo: cada janela ganha seu ponto luminoso indicador no dock e sobe instantaneamente para o primeiro plano destacando a borda índigo de foco. "
                    "Agora seguramos e arrastamos a barra de título pela área de trabalho: o movimento desliza com suavidade total sem selecionar texto acidentalmente. "
                    "Em seguida acionamos Comando K: a paleta central surge sobre um desfoque sutil, digitamos work para filtrar na hora e pressionamos Enter para abrir a janela certa, fechando limpo com Escape."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos abrir demos barra zero nove kinetik os barra app ponto js para entender por que o arraste e os atalhos funcionam com precisão industrial. "
                    "O erro mais clássico ao programar arraste apenas com mousemove é perder o controle quando o ponteiro sai rápido demais da barra de título. "
                    "Aqui usamos pointerdown combinado com element ponto setPointerCapture: enquanto o botão segue pressionado, todos os eventos pointermove continuam roteados para o mesmo manipulador até pointerup, funcionando de maneira idêntica com mouse, trackpad ou caneta digital. "
                    "Também aplicamos travas nas coordenadas X e Y para que a barra de título nunca desapareça atrás do menu superior nem escape das bordas laterais. "
                    "Na paleta Comando K, um índice circular com aritmética modular permite percorrer resultados filtrados com as setas e executar qualquer ação sem tirar as mãos do teclado."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "O maior desafio de qualquer portfólio estilo desktop aparece quando abrimos no celular de trezentos e noventa pixels, e é exatamente aí que brilha nossa auditoria impeccable com critique, delight e adapt. "
                    "Tentar arrastar três janelas flutuantes de seiscentos pixels dentro de uma tela estreita vira frustração instantânea e arruína a primeira impressão do visitante. "
                    "Por isso, na rodada responsiva, abaixo de setecentos e sessenta e oito pixels o Kinetik OS se transforma em um sistema mobile moderno estilo launcher: cada aplicativo aberto assume largura total limpa com cabeçalho fixo, botão evidente de voltar e dock acessível confortavelmente pelo polegar na base. "
                    "Também validamos o contraste duplo A sobre o backdrop filter, bloqueamos janelas de saírem da viewport e garantimos foco automático no campo de busca assim que a paleta Comando K abre."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio",
                "text": (
                    "Nosso pipeline automatizado em Playwright valida o Kinetik OS de ponta a ponta: abertura, foco, minimização e arraste das janelas, ativação do Comando K, zero erros de console, fontes Plus Jakarta Sans, Inter e JetBrains Mono carregadas e modo mobile trezentos e noventa pixels com zero overflow horizontal. "
                    "Explore o Kinetik OS ao vivo agora mesmo em aulasdeia ponto com barra demos barra astra web pro barra zero nove kinetik os —não deixe de testar Comando K e digitar help dentro do terminal. "
                    "Todo o código-fonte, o DESIGN ponto md e a skill impeccable estão no GitHub em codeaustral oss barra astra web pro megacurso. "
                    "Seu desafio prático é registrar um sexto aplicativo no manifesto único do sistema para que ele apareça automaticamente no dock, no Comando K e no terminal. "
                    "Na décima e última aula fechamos o megacurso em grande estilo com o Solaris Festival: construtor de agenda musical, mapa interativo e publicação final."
                ),
            },
        ],
        "quizzes": [
            (
                "Por que `setPointerCapture` é superior a escutar `mousemove` apenas na barra de título ao arrastar janelas?",
                "Mantém o rastreamento contínuo mesmo se o ponteiro sair rápido da barra de título e funciona igualmente para mouse e trackpad.",
                [
                    "Mantém o arraste contínuo mesmo se o cursor escapar momentaneamente da barra de título e unifica mouse e toque.",
                    "Desliga o teclado durante o movimento.",
                    "Dobra automaticamente a resolução do monitor.",
                    "Impede o uso de `backdrop-filter` no CSS.",
                ],
            ),
            (
                "Como resolvemos a versão mobile (390px) de um portfólio estilo sistema operacional na etapa `adapt` da impeccable?",
                "Convertendo janelas flutuantes em telas limpas de largura total estilo launcher mobile com dock confortável na base.",
                [
                    "Transformando janelas flutuantes em visualizações de largura total estilo launcher mobile com navegação fácil para o polegar.",
                    "Forçando zoom de pinça sobre um desktop fixo de 1440px.",
                    "Escondendo todos os aplicativos no celular.",
                    "Removendo o botão de fechar janelas.",
                ],
            ),
            (
                "Qual benefício arquitetural traz registrar os 5 aplicativos em um único manifesto dentro do `app.js`?",
                "Dock, desktop, paleta Cmd+K e terminal consomem a mesma fonte sem registros duplicados.",
                [
                    "Dock, ícones, paleta Cmd+K e terminal leem a mesma definição, evitando dessincronização ao adicionar novos apps.",
                    "Limita o usuário a abrir apenas uma janela por vez.",
                    "Impede o cache de folhas de estilo.",
                    "Dispensa o controle dinâmico de `z-index`.",
                ],
            ),
        ],
    },
    10: {
        "num": 10,
        "id": "pt-l10",
        "demo_slug": "10-solaris-festival",
        "slug": "solaris-festival-agenda-mapa-publicacao",
        "title": "Solaris Festival: Agenda interativa, mapa e publicação",
        "intro_sub": "Aula 10 · Solaris Festival: Lineup, mapa e publicação final",
        "next_title": "Megacurso concluído · Publique seu portfólio Pro",
        "is_final": True,
        "prog_idx": 3,
        "seed": 410,
        "mode": "Persuade + Experience + Operate",
        "palette": [
            ("Índigo Meia-Noite", "#090617"),
            ("Âmbar Solar", "#FF7A18"),
            ("Ultravioleta", "#8B5CF6"),
            ("Lima Laser", "#C8FF2E"),
            ("Areia Quente", "#FFF4E6"),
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
            "Atue com skills/impeccable/SKILL.md combinando Persuade + Experience + Operate. Construa 'Solaris Festival 2026' "
            "em demos/10-solaris-festival/ (DESIGN.md, index.html, styles.css, app.js): um festival de música eletrônica e indie de 3 dias. "
            "Paleta vibrante e controlada: índigo meia-noite (#090617), âmbar solar (#FF7A18), ultravioleta (#8B5CF6), "
            "lima laser (#C8FF2E) e areia quente (#FFF4E6). Tipografia Syne para pôster e palcos, Plus Jakarta Sans para grade "
            "e Space Mono para horários de set e coordenadas. Inclua hero com parallax luminoso, lineup por dia e seção de ingressos."
        ),
        "prompt_2": (
            "Programe em demos/10-solaris-festival/app.js um construtor interativo de agenda pessoal ('Meu Lineup') "
            "com filtros combináveis por dia (Sex, Sáb, Dom), palco (Solaris Main, Nebula Dome, Horizon Deck) e gênero; "
            "detecção automática de conflito de horários ao selecionar shows simultâneos; "
            "um mapa interativo SVG do festival com pinos clicáveis filtrando os próximos shows daquele palco "
            "e resumo persistido em localStorage pronto para consulta no celular."
        ),
        "prompt_3_critique": (
            "Execute a auditoria final de lançamento com skills/impeccable/SKILL.md (critique + audit + polish + adapt) "
            "em demos/10-solaris-festival/. Valide acessibilidade dos pinos do mapa e alertas de conflito, contraste AA "
            "sobre fundos escuros com gradientes quentes, zero layout shift e usabilidade impecável em 390px para uso ao vivo no festival."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Detector automático de conflitos de horário no lineup",
                "keywords": ["conflict", "overlap", "schedule", "start"],
                "takeaway": "Comparar intervalos em minutos normalizados avisa o público na hora quando dois shows se sobrepõem.",
            },
            {
                "file": "index.html",
                "title": "Mapa vetorial SVG interativo com pinos acessíveis",
                "keywords": ["svg", "data-stage", "aria-", "map"],
                "takeaway": "Um mapa SVG mantém nitidez absoluta em qualquer tela e conecta cada palco ao filtro ativo do lineup.",
            },
            {
                "file": "styles.css",
                "title": "Energia cromática controlada por palco e estado ativo",
                "keywords": ["--solar", "--laser", "grid", "clamp("],
                "takeaway": "Usar cores saturadas como sinalização consistente de palco evita poluição visual mesmo em estética vibrante.",
            },
        ],
        "critique_checklist": [
            "Detecção instantânea de conflitos de horário com alerta claro e não destrutivo",
            "Mapa SVG interativo com pinos amplos e foco visível para teclado e toque",
            "Filtros combináveis por dia, palco e gênero com contagem em tempo real",
            "Agenda pessoal salva em localStorage pronta para publicação estática global",
        ],
        "student_challenge": (
            "Publique sua versão do Solaris Festival —ou um portfólio reunindo seus projetos do megacurso— "
            "no GitHub Pages ou Cloudflare Pages passando antes pelo checklist de QA em Playwright."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Chegamos à décima e última aula do megacurso reunindo tudo o que você dominou em um projeto completo de fechamento: o Solaris Festival dois mil e vinte e seis, um festival internacional de música eletrônica e indie com construtor interativo de agenda, mapa vetorial do evento e fluxo profissional de publicação. "
                    "Esse projeto é o teste definitivo porque exige equilibrar os três modos da skill impeccable ao mesmo tempo: Persuade para vender ingressos e despertar empolgação, Experience na atmosfera luminosa e no mapa do recinto, e Operate para que o público monte sua programação sem perder nenhum show. "
                    "Nossa paleta junta índigo meia-noite com âmbar solar, ultravioleta e lima laser, equilibrados pelo tom areia quente para leitura confortável. "
                    "Syne entrega energia de pôster musical, Plus Jakarta Sans organiza a grade e Space Mono marca os horários exatos de cada apresentação."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "No primeiro prompt instruímos o GPT-6.3 Astra High a estruturar demos barra dez solaris festival pensando tanto no impacto visual em telas panorâmicas quanto no uso prático no celular à noite no meio da pista. "
                    "O hero cenográfico combina feixes de luz em parallax suave, datas oficiais do festival e acesso imediato ao lineup completo e aos ingressos. "
                    "Logo abaixo conectamos três módulos interligados: o explorador completo com dezoito atrações distribuídas em três dias e três palcos distintos, o mapa interativo do recinto em SVG vetorial e o painel Meu Lineup onde cada pessoa monta e salva seu roteiro do fim de semana. "
                    "Graças ao DESIGN ponto md, cada palco recebe uma cor de sinalização fixa —âmbar para Solaris Main, ultravioleta para Nebula Dome e lima laser para Horizon Deck— mantida em filtros, cartões, mapa e agenda pessoal."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "Com o segundo prompt transformamos o cartaz estático em uma ferramenta inteligente que resolve uma dor real de qualquer festival: os choques de horário entre palcos distantes. "
                    "Pedimos ao GPT-6.3 Astra High filtros combináveis por dia —sexta, sábado e domingo—, por palco e por estilo musical, com contador ao vivo de atrações visíveis. "
                    "Cada cartão de artista traz um botão claro para adicionar ao Meu Lineup, persistindo a escolha no localStorage e rodando um algoritmo imediato de verificação de intervalos em minutos. "
                    "Se o usuário marca dois shows no mesmo dia cujos horários se cruzam, o sistema acende um aviso elegante de conflito indicando exatamente quais atrações coincidem para que ele decida com antecedência. "
                    "Em paralelo, clicar em qualquer pino no mapa SVG destaca o palco escolhido, exibe serviços próximos e filtra na hora os próximos sets daquela área."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Veja agora o Solaris Festival rodando ao vivo no Google Chrome em tela cheia. "
                    "O hero envolve desde o primeiro quadro com sua energia noturna, a tipografia Syne em escala expressiva de pôster e um parallax luminoso controlado que dá profundidade sem exageros. "
                    "Descendo para o lineup, alternamos entre sexta, sábado e domingo e filtramos por palco: a contagem de atrações e as cores sinaléticas de cada palco respondem instantaneamente sem recarregar a página. "
                    "Agora adicionamos vários artistas para montar nossa agenda pessoal: repare no contador Meu Lineup subindo e, assim que escolhemos duas apresentações simultâneas, o badge de conflito de horário surge com clareza absoluta. "
                    "Logo abaixo interagimos com os pinos do mapa vetorial do evento: clicando em Solaris Main, Nebula Dome e Horizon Deck, o cartão do palco mostra distância a pé, capacidade e próximos horários ao vivo."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos inspecionar a lógica limpa em demos barra dez solaris festival barra app ponto js que sustenta toda essa interatividade. "
                    "Para detectar choques de horário sem bugs de comparação de texto ou virada de meia-noite, cada apresentação guarda início e término convertidos em minutos lineares desde a abertura do dia —incluindo sets da madrugada após zero hora. "
                    "Dois shows no mesmo dia entram em conflito se e somente se o início do primeiro for menor que o fim do segundo e o início do segundo for menor que o fim do primeiro: uma verificação matemática infalível escrita em três linhas. "
                    "No mapa SVG, cada pino possui atributo data stage e suporte a teclado, ligado diretamente ao mesmo estado de filtro dos botões do lineup. "
                    "Tudo roda como uma aplicação reativa coesa em HTML, CSS e JavaScript padrão, carregando em milissegundos em qualquer CDN estático."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "No terceiro prompt executamos a auditoria completa de nível produção com critique, audit, polish e adapt da skill impeccable. "
                    "Em paletas vibrantes com múltiplas cores de palco é muito fácil perder hierarquia visual; aprofundamos as superfícies secundárias em índigo escuro para que âmbar, ultravioleta e lima atuem como sinalização cirúrgica em vez de confete visual. "
                    "Validamos contraste duplo A em cada etiqueta e horário, ampliamos a área de toque e o foco visível dos pinos do mapa SVG para teclado e celular, e confirmamos que a tela de trezentos e noventa pixels empilha filtros, lineup, mapa e agenda sem um único pixel de rolagem lateral. "
                    "Fechamos com o fluxo profissional completo de entrega: validação automatizada no Playwright, commit limpo no GitHub e publicação estática instantânea pronta para tráfego real."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio Final",
                "text": (
                    "Com o Solaris Festival aprovado no nosso portão automatizado em Playwright —zero erros de console, zero imagens quebradas, fontes Syne, Plus Jakarta Sans e Space Mono verificadas e zero overflow em desktop e mobile— completamos os dez produtos reais deste megacurso. "
                    "Acesse a demo ao vivo em aulasdeia ponto com barra demos barra astra web pro barra dez solaris festival e monte sua agenda do fim de semana. "
                    "Lembre-se de que todos os dez projetos, seus arquivos DESIGN ponto md, o script de QA e a skill impeccable estão disponíveis no GitHub em codeaustral oss barra astra web pro megacurso. "
                    "Seu grande desafio final é escolher seu setor favorito, criar sua própria peça autoral seguindo esse método de três prompts e auditoria visual com GPT-6.3 Astra High e publicar hoje mesmo no ar. "
                    "Muito obrigado por caminhar comigo em todo o megacurso: a gente se vê construindo na Aulas de IA."
                ),
            },
        ],
        "quizzes": [
            (
                "Qual é a condição matemática exata para detectar conflito entre dois shows `[s1, e1]` e `[s2, e2]` no mesmo dia?",
                "Dois intervalos se sobrepõem exatamente quando `s1 < e2 && s2 < e1`, usando minutos lineares (incluindo horários após meia-noite).",
                [
                    "`s1 < e2 && s2 < e1` convertendo os horários em minutos lineares da jornada.",
                    "Comparar se o nome dos dois artistas começa com a mesma letra.",
                    "Verificar apenas se `s1 === e2` como texto.",
                    "Subtrair o número de palcos do total de dias.",
                ],
            ),
            (
                "Por que um mapa vetorial SVG interativo supera uma imagem estática no site de um festival?",
                "Escala com nitidez perfeita em qualquer tela, pesa poucos kilobytes e permite pinos clicáveis sincronizados com o lineup.",
                [
                    "Mantém nitidez absoluta em qualquer tela, pesa muito pouco e permite pinos acessíveis conectados aos filtros do lineup.",
                    "Porque o SVG toca música automaticamente em segundo plano.",
                    "Porque impede cliques nos palcos.",
                    "Porque funciona apenas em monitores ultrawide.",
                ],
            ),
            (
                "Qual é o fluxo completo de produção dominado nas 10 aulas do megacurso?",
                "Mundo visual + DESIGN.md com impeccable -> Prompts estruturados no GPT-6.3 Astra High -> Auditoria visual e QA Playwright -> Publicação.",
                [
                    "Mundo visual com `impeccable` -> Prompts estruturados no GPT-6.3 Astra High -> Crítica visual e QA 1440px/390px -> Publicação limpa.",
                    "Enviar um único prompt genérico e subir o primeiro rascunho sem testar no celular.",
                    "Reaproveitar a mesma paleta e template para todas as dez indústrias.",
                    "Evitar JavaScript nativo e entregar apenas capturas estáticas.",
                ],
            ),
        ],
    },
}
