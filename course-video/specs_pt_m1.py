"""Brazilian Portuguese Curriculum — Module 1 (Lessons 1 to 5) for Astra Web Pro Megacurso."""
from __future__ import annotations

BASE_DEMO_URL = "https://aulasdeia.com/demos/astra-web-pro"
BASE_REPO_URL = "https://github.com/codeaustral-oss/astra-web-pro-megacurso/tree/main/demos"
SKILL_URL = "https://github.com/codeaustral-oss/astra-web-pro-megacurso/tree/main/skills/impeccable"

LESSONS_PT_M1: dict[int, dict] = {
    1: {
        "num": 1,
        "id": "pt-l01",
        "demo_slug": "01-casa-brava",
        "slug": "casa-brava-arquitetura-brutalista-parallax",
        "title": "Casa Brava: Arquitetura brutalista e parallax espacial",
        "intro_sub": "Aula 1 · Casa Brava: Arquitetura brutalista e parallax",
        "next_title": "Kuroshio Omakase: Narrativa Michelin e mapa de reservas",
        "is_final": False,
        "prog_idx": 0,
        "seed": 401,
        "mode": "Persuade + Experience",
        "palette": [
            ("Obsidiana Concreto", "#11100E"),
            ("Concreto Bruto", "#1C1B19"),
            ("Travertino Quente", "#ECE8E0"),
            ("Bronze Oxidado", "#9E7B4F"),
            ("Pedra Mineral", "#6F6A61"),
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
            "Atue usando a skill skills/impeccable/SKILL.md no modo Persuade + Experience. "
            "Projete e construa o site de um escritório de arquitetura brutalista de alto padrão chamado 'Casa Brava' "
            "em demos/01-casa-brava/ com DESIGN.md, index.html, styles.css e app.js. "
            "Defina uma paleta inspirada em concreto bruto (#11100E), travertino quente (#ECE8E0) e bronze oxidado (#9E7B4F), "
            "com tipografia editorial Cormorant Garamond, Space Grotesk para leitura e JetBrains Mono para cotas técnicas. "
            "Inclua hero arquitetônico em tela cheia, manifesto espacial, portfólio de três residências em grade assimétrica e seção de materialidade."
        ),
        "prompt_2": (
            "Adicione em demos/01-casa-brava/ um motor de parallax multicamadas com requestAnimationFrame "
            "deslocando fotografia, linhas de cota e tipografia monumental em profundidades diferentes sem gerar layout thrashing. "
            "Crie um seletor interativo de luz solar (Alvorada, Meio-Dia, Pôr do Sol) que transforme a temperatura cromática e as sombras, "
            "um explorador de plantas arquitetônicas com hotspots técnicos e uma gaveta lateral de agendamento de visita privada com validação."
        ),
        "prompt_3_critique": (
            "Execute uma auditoria visual e técnica com skills/impeccable/SKILL.md (critique + polish + adapt) "
            "em demos/01-casa-brava/ nas resoluções 1440x900 e 390x844. Garanta contraste AA nos rótulos em bronze sobre travertino, "
            "zero rolagem horizontal no celular, escala fluida com clamp() nos títulos monumentais e suporte completo a prefers-reduced-motion."
        ),
        "code_highlights": [
            {
                "file": "styles.css",
                "title": "Tokens de materialidade e escala fluida monumental",
                "keywords": [":root", "clamp(", "--"],
                "takeaway": "Variáveis semânticas de superfície e tipografia fluida preservam proporção editorial de 390px até 1920px.",
            },
            {
                "file": "app.js",
                "title": "Parallax multicamadas sem layout thrashing",
                "keywords": ["requestAnimationFrame", "translate3d", "scrollY"],
                "takeaway": "Ler scrollY uma única vez por frame e gravar apenas transform translate3d mantém 60 fps constantes.",
            },
            {
                "file": "index.html",
                "title": "Marcação semântica de plantas e hotspots interativos",
                "keywords": ["data-", "section", "aria-"],
                "takeaway": "Atributos data desacoplam os controles de luz solar e cotas técnicas da estrutura HTML.",
            },
        ],
        "critique_checklist": [
            "Contraste AA validado nos rótulos bronze sobre concreto e travertino",
            "Títulos monumentais controlados com clamp() sem quebrar em 390px",
            "Parallax isolado em GPU com suporte a prefers-reduced-motion",
            "Gaveta de visita privada acessível por teclado e toque mínimo de 44px",
        ],
        "student_challenge": (
            "Clone demos/01-casa-brava, substitua as três residências por um estúdio real de arquitetura ou interiores "
            "e crie um quarto modo de iluminação noturna com reflexos quentes sobre o concreto."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Bem-vindo à primeira aula do megacurso de design web e produtos profissionais com GPT-6.3 Astra High. "
                    "Hoje vamos construir a Casa Brava, o site editorial de um escritório de arquitetura brutalista de luxo com parallax espacial de verdade. "
                    "Antes de gerar uma linha de código, precisamos entender por que quase todo site feito com inteligência artificial parece igual. "
                    "Quando você envia um pedido genérico, o modelo cai automaticamente na mesma receita cansada de fundo branco, cartões arredondados, gradiente roxo e zero personalidade. "
                    "Para quebrar esse piloto automático usamos a skill impeccable combinando os modos Persuade e Experience. "
                    "Isso exige construir primeiro um universo material autêntico em DESIGN ponto md: concreto bruto em tom obsidiana, pedra travertino quente para os planos de respiro e bronze oxidado como único acento metálico. "
                    "Na tipografia, juntamos a imponência escultural da Cormorant Garamond nos títulos, Space Grotesk no corpo de texto e JetBrains Mono para coordenadas, escalas e cotas técnicas."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "Com o mundo visual definido, abrimos o Codex Desktop e selecionamos o GPT-6.3 Astra High com raciocínio profundo ativado. "
                    "O primeiro prompt nunca deve despejar tudo em um parágrafo confuso; ele precisa estabelecer uma arquitetura limpa de arquivos e um contrato visual inequívoco. "
                    "Instruímos o Astra a ler primeiro skills barra impeccable barra SKILL ponto md e estruturar quatro arquivos integrados dentro de demos barra zero um casa brava: "
                    "o documento DESIGN ponto md com paleta, ritmo de seções e escala tipográfica, seguido por index ponto html semântico, styles ponto css organizado em tokens e app ponto js modular. "
                    "Repare que pedimos uma grade assimétrica inspirada em livros impressos de arquitetura contemporânea, com respiro generoso, numeração de pranchas e três residências autorais. "
                    "Ao separar o sistema visual do conteúdo logo no primeiro turno, o GPT-6.3 Astra High entrega uma fundação sólida que já transmite sofisticação arquitetônica antes mesmo da camada interativa."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "Um site de arquitetura memorável não fica congelado como um catálogo estático; ele responde à presença e ao deslocamento do visitante como um espaço físico real. "
                    "Por isso, no segundo prompt elevamos a engenharia interativa com três sistemas sincronizados. "
                    "Primeiro, um motor de parallax multicamadas guiado por requestAnimationFrame que move fotografia, planos técnicos e títulos monumentais em velocidades distintas sem provocar recálculos caros de layout. "
                    "Segundo, um seletor de luz solar com três momentos do dia —alvorada, meio-dia e pôr do sol— que recalcula variáveis CSS de temperatura cromática, exposição e sombras em tempo real. "
                    "Terceiro, um visor interativo de plantas baixas com hotspots técnicos e uma gaveta lateral para agendamento de visita privada com validação imediata. "
                    "Definindo requisitos claros de fluidez e arquitetura de eventos no prompt dois, o Astra High entrega JavaScript nativo ultraleve, rápido e fácil de manter."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Veja agora em tela cheia o resultado real rodando no Google Chrome em mil novecentos e vinte por mil e oitenta pixels. "
                    "Repare na abertura do hero: a tipografia monumental em Cormorant Garamond repousa sobre o concreto brutalista enquanto as coordenadas em JetBrains Mono ancoram os cantos com precisão de planta executiva. "
                    "Quando iniciamos a rolagem suave, observe a profundidade verdadeira entre as camadas: a fotografia de fundo desliza em ritmo mais lento que os blocos editoriais e os cartões de residências, criando tridimensionalidade elegante sem cansar os olhos. "
                    "Ao passar o cursor pelos projetos, surgem área construída, localização e ano da obra. "
                    "Agora veja o seletor de luz solar em ação: toda a atmosfera muda suavemente do frescor da alvorada ao dourado quente do pôr do sol. "
                    "Por fim, os hotspots revelam detalhes construtivos e a gaveta de consulta desliza pela lateral sem quebrar a narrativa."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos abrir o código real em demos barra zero um casa brava para entender o que torna essa experiência tão fluida. "
                    "No styles ponto css, o bloco root declara tokens semânticos de superfície, tinta, borda e acento; assim, alternar a luz solar atualiza a página inteira alterando apenas um atributo de dados no documento. "
                    "Nos títulos monumentais, em vez de empilhar media queries rígidas, usamos a função clamp com unidades de viewport para obter escala tipográfica contínua do celular até telas ultrawide. "
                    "Já no app ponto js, o motor de parallax utiliza uma trava de agendamento que concentra todo o cálculo dentro de requestAnimationFrame. "
                    "Ele lê window ponto scrollY uma única vez por quadro e aplica transformações translate três D aceleradas por GPU de acordo com o atributo data speed de cada camada. "
                    "Essa separação entre leitura e escrita elimina o layout thrashing e garante sessenta quadros por segundo constantes."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "Nenhum estúdio de alto nível publica a primeira versão sem uma revisão visual implacável. "
                    "No terceiro prompt acionamos os comandos critique, polish e adapt da skill impeccable comparando capturas reais em mil quatrocentos e quarenta pixels no desktop e trezentos e noventa pixels no celular. "
                    "Veja o que detectamos e refinamos de verdade nessa rodada: primeiro, alguns rótulos em bronze sobre travertino estavam perto do limite de legibilidade; escurecemos o tom do texto de acento para cumprir contraste duplo A sem perder o caráter metálico. "
                    "Segundo, ajustamos o limite inferior do clamp e a quebra de linha nos títulos gigantes para garantir zero pixels de rolagem horizontal em telas estreitas. "
                    "Terceiro, respeitamos a consulta prefers reduced motion para suavizar o parallax para pessoas sensíveis a movimento. "
                    "Esse ciclo de inspeção visual real é o que transforma um protótipo bonito em um produto digno de cliente exigente."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio",
                "text": (
                    "Antes de fechar a aula, nosso pipeline automatizado em Playwright audita desktop mil quatrocentos e quarenta e mobile trezentos e noventa por oitocentos e quarenta e quatro: zero erros de console, zero imagens quebradas, fontes web carregadas, zero overflow horizontal e resposta comprovada nos controles interativos. "
                    "Você pode abrir agora mesmo a demonstração publicada ao vivo em aulasdeia ponto com barra demos barra astra web pro barra zero um casa brava e testar cada detalhe no computador ou no celular. "
                    "Todo o código-fonte, o DESIGN ponto md e a skill impeccable estão abertos no GitHub em codeaustral oss barra astra web pro megacurso. "
                    "Seu desafio prático desta aula é clonar o projeto, adaptar as residências para um estúdio real de arquitetura ou interiores e programar um quarto modo de iluminação noturna. "
                    "Na próxima aula entramos na alta gastronomia com o Kuroshio Omakase e um mapa interativo de reservas no balcão."
                ),
            },
        ],
        "quizzes": [
            (
                "Por que ativamos a skill impeccable no modo Persuade + Experience antes de gerar o código da Casa Brava?",
                "Definir mundo visual, paleta de materiais e tipografia em DESIGN.md evita o visual SaaS genérico e cria coerência editorial.",
                [
                    "Para construir uma identidade arquitetônica autêntica (concreto, travertino e bronze) e evitar layouts genéricos de IA.",
                    "Porque o navegador não carrega Google Fonts sem um arquivo Markdown.",
                    "Para desligar completamente qualquer animação no desktop.",
                    "Para substituir todo o CSS por uma única imagem estática.",
                ],
            ),
            (
                "Qual técnica em app.js mantém o parallax multicamadas a 60 fps sem layout thrashing?",
                "Ler scrollY uma vez por frame dentro de requestAnimationFrame e gravar apenas transform: translate3d na GPU.",
                [
                    "Agrupar a leitura de scrollY dentro de requestAnimationFrame e atualizar apenas transform translate3d.",
                    "Alterar top, height e margin-top diretamente em cada evento scroll.",
                    "Recriar o DOM inteiro a cada movimento do mouse.",
                    "Rodar setInterval a cada 5 milissegundos medindo offsetTop de cada bloco.",
                ],
            ),
            (
                "O que valida a etapa de auditoria com impeccable e Playwright antes da entrega?",
                "Contraste AA, zero rolagem horizontal em 390px, fontes carregadas, zero imagens quebradas e prefers-reduced-motion.",
                [
                    "Contraste AA, zero overflow em 390px, fontes carregadas, zero erros de console e suporte a prefers-reduced-motion.",
                    "Apenas que o arquivo index.html tenha menos de 2 kilobytes.",
                    "Que todas as seções tenham a mesma altura fixa em pixels.",
                    "Esconder todos os botões interativos no celular.",
                ],
            ),
        ],
    },
    2: {
        "num": 2,
        "id": "pt-l02",
        "demo_slug": "02-kuroshio-omakase",
        "slug": "kuroshio-omakase-narrativa-michelin-reservas",
        "title": "Kuroshio Omakase: Narrativa Michelin e mapa de reservas",
        "intro_sub": "Aula 2 · Kuroshio Omakase: Gastronomia e reservas ao vivo",
        "next_title": "Vektor Terminal: Dashboard financeiro e velas Canvas",
        "is_final": False,
        "prog_idx": 1,
        "seed": 402,
        "mode": "Experience + Persuade",
        "palette": [
            ("Tinta Sumi", "#0E0F11"),
            ("Laca Profunda", "#17181B"),
            ("Madeira Hinoki", "#D8B888"),
            ("Vermelhão Laca", "#B8382A"),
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
            "Usando skills/impeccable/SKILL.md no modo Experience + Persuade, crie a experiência web 'Kuroshio Omakase', "
            "um restaurante omakase de 12 lugares com duas estrelas Michelin em demos/02-kuroshio-omakase/. "
            "Produza DESIGN.md, index.html, styles.css e app.js com estética japonesa contemporânea: fundo tinta sumi (#0E0F11), "
            "acentos madeira hinoki (#D8B888), selo vermelhão (#B8382A) e papel washi (#F2EDE4). "
            "Use Shippori Mincho nos títulos, Inter nas descrições e IBM Plex Mono para horários e temperaturas do saquê. "
            "Inclua narrativa sazonal, menu degustação de 8 tempos com harmonização e seção do chef."
        ),
        "prompt_2": (
            "Implemente em demos/02-kuroshio-omakase/ um mapa interativo do balcão de cedro hinoki com 12 lugares reais "
            "(livres, ocupados e selecionados), seletor de turno de jantar (18:30 e 21:15), quantidade de convidados "
            "e escolha de harmonização (saquê artesanal ou chás raros) recalculando o total em tempo real. "
            "Adicione fichas interativas em cada tempo do menu com origem do peixe, estação e temperatura de serviço, "
            "além de confirmação instantânea da reserva com código exclusivo."
        ),
        "prompt_3_critique": (
            "Audite demos/02-kuroshio-omakase/ com skills/impeccable/SKILL.md (critique + clarify + adapt). "
            "Garanta que o mapa de assentos seja confortável ao toque em 390px, melhore focus-visible e aria-pressed "
            "em cada lugar do balcão, refine o ritmo de leitura dos 8 tempos e assegure que a confirmação mostre todos os dados da reserva."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Estado centralizado do balcão de 12 lugares",
                "keywords": ["seat", "selected", "turn", "render"],
                "takeaway": "Uma única fonte de verdade sincroniza turno, assentos disponíveis, número de convidados e cálculo de harmonização.",
            },
            {
                "file": "styles.css",
                "title": "Atmosfera sumi e foco acessível refinado",
                "keywords": ["focus-visible", "--hinoki", "transition"],
                "takeaway": "Transições contidas e foco visível reforçam hospitalidade silenciosa e acessibilidade completa.",
            },
            {
                "file": "index.html",
                "title": "Balcão acessível com botões nativos e ARIA",
                "keywords": ["aria-", "data-seat", "button"],
                "takeaway": "Cada assento é um botão nativo com estado anunciado por leitores de tela e teclado.",
            },
        ],
        "critique_checklist": [
            "Assentos do balcão com área de toque >=44px e legenda clara no celular 390px",
            "Atributos aria-pressed e focus-visible bem definidos para navegação por teclado",
            "Total de harmonização sincronizado instantaneamente com o número de lugares",
            "Menu de oito tempos com respiro editorial sem blocos cansativos de texto",
        ],
        "student_challenge": (
            "Adapte o mapa de assentos de demos/02-kuroshio-omakase para um bar de cafés especiais ou sala de degustação "
            "adicionando restrições alimentares opcionais exibidas no recibo de confirmação."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Na segunda aula mergulhamos na alta gastronomia com o Kuroshio Omakase, um restaurante exclusivo de doze lugares inspirado nos balcões tradicionais de cedro hinoki de Quioto. "
                    "Aqui o objetivo de design muda completamente em relação a um comércio comum: nada de banners promocionais gritantes ou cartões cheios de ícones, e sim silêncio visual, ritual e precisão sensorial. "
                    "Ao acionar a skill impeccable no modo Experience combinado com Persuade, desenhamos primeiro todo o vocabulário material no DESIGN ponto md. "
                    "Escolhemos tinta sumi profunda como palco noturno para valorizar a fotografia gastronômica, madeira hinoki quente para o balcão e filetes divisórios, papel washi para leitura confortável e um único toque de vermelho vermelhão inspirado nos carimbos japoneses hanko. "
                    "Na tipografia, Shippori Mincho traz elegância caligráfica, Inter mantém as notas culinárias leves e IBM Plex Mono apresenta horários, temperaturas de saquê e numeração dos assentos."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "Enviamos o primeiro prompt ao GPT-6.3 Astra High seguindo a mesma disciplina arquitetural que vimos na primeira aula. "
                    "Em vez de pedir um site de restaurante genérico com quatro quadrados estáticos de pratos, desenhamos uma jornada sequencial que reproduz o ritmo autêntico de um jantar omakase de duas estrelas Michelin. "
                    "A experiência abre com um hero atmosférico em parallax suave, apresenta a filosofia sazonal da corrente marinha Kuroshio, conduz o visitante pelos oito tempos do menu degustação com origem de cada ingrediente e deságua naturalmente no balcão de reservas. "
                    "O Astra High separa os dados do menu e dos turnos em estruturas limpas dentro do app ponto js, permitindo trocar pratos da estação sem mexer no HTML. "
                    "Com as diretrizes da skill impeccable, o espaço negativo trabalha a nosso favor, guiando o olhar com calma desde o primeiro prato até a escolha do assento."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "O ponto alto de engenharia desta aula chega no segundo prompt: construir um mapa interativo real do balcão de cedro hinoki com doze lugares e gerenciamento completo de estado sem recarregar a página. "
                    "Pedimos ao GPT-6.3 Astra High que modele dois turnos de jantar distintos —dezoito e trinta e vinte e uma e quinze— cada um com seu próprio mapa de lugares já reservados e vagas disponíveis. "
                    "Quando o cliente define quantas pessoas vão jantar e clica nos assentos em frente ao chef, a interface valida a disponibilidade na hora, impede clicar em vagas ocupadas e recalcula o valor final automaticamente ao selecionar harmonização de saquês artesanais ou chás japoneses raros. "
                    "Além disso, cada tempo do menu abre notas técnicas sobre origem da pesca, tempo de maturação e temperatura exata de serviço, fechando com um comprovante de reserva elegante e código exclusivo."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Acompanhe agora o Kuroshio Omakase funcionando ao vivo no Google Chrome em tela cheia. "
                    "Observe logo no primeiro segundo o impacto da abertura: o contraste entre o fundo tinta sumi, a serifa da Shippori Mincho e o selo vermelhão comunica gastronomia estrelada instantaneamente sem precisar de nenhuma frase exagerada. "
                    "Enquanto rolamos suavemente pela página, a narrativa sazonal e os oito tempos do menu aparecem com transições contidas que respeitam o tom cerimonial do espaço. "
                    "Ao clicar em diferentes pratos do degustação, as fichas técnicas revelam origem da pesca, temporada e harmonização sugerida em tempo real. "
                    "Agora chegamos ao balcão interativo de doze lugares: repare que alternar entre o primeiro e o segundo turno atualiza imediatamente os assentos ocupados. "
                    "Selecionamos dois lugares frente ao chef, ativamos a harmonização de saquê artesanal, acompanhamos o recálculo do total e geramos a confirmação completa da reserva."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos inspecionar as decisões de código em demos barra zero dois kuroshio omakase que dão solidez de software profissional a esse sistema de reservas. "
                    "No app ponto js mantemos uma única fonte de verdade chamada state reunindo turno ativo, conjunto de assentos selecionados, número de convidados e modalidade de harmonização. "
                    "Toda interação do usuário atualiza esse objeto central e dispara uma função de renderização pura que sincroniza ao mesmo tempo o mapa visual do balcão, o resumo financeiro e o estado habilitado do botão de confirmar. "
                    "Isso elimina aquele erro clássico de interfaces desalinhadas em que o preço total não bate com os lugares marcados. "
                    "No index ponto html e no styles ponto css, cada lugar é um botão semântico com data seat e aria pressed, contornos focus visible nítidos para teclado e transições rápidas de cento e oitenta milissegundos."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "Na terceira etapa, rodamos critique, clarify e adapt da skill impeccable sobre as capturas em mil quatrocentos e quarenta e trezentos e noventa pixels. "
                    "Essa auditoria visual trouxe três melhorias decisivas de usabilidade e acessibilidade real. "
                    "Primeiro, no celular de trezentos e noventa pixels, colocar doze lugares lado a lado em uma única linha deixaria cada botão pequeno demais para o polegar; reorganizamos o balcão em uma geometria ergonômica em dois blocos claros com alvos de toque confortáveis acima de quarenta e quatro pixels. "
                    "Segundo, aprimoramos a microcópia e o padrão visual dos estados —livre, selecionado e ocupado— para não depender apenas de cor, beneficiando visitantes com daltonismo. "
                    "Terceiro, ajustamos espaçamento vertical e entrelinha nos oito tempos do menu para que a leitura no celular flua como um cardápio impresso refinado, sem blocos cansativos."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio",
                "text": (
                    "Nosso portão automatizado em Playwright confirma aprovação total em desktop e mobile: zero erros no console, zero imagens ausentes, fontes Shippori Mincho, Inter e IBM Plex Mono carregadas, zero rolagem horizontal no celular trezentos e noventa pixels e resposta validada nos seletores de turnos, pratos e assentos do balcão. "
                    "Você pode testar o mapa de reservas ao vivo agora mesmo em aulasdeia ponto com barra demos barra astra web pro barra zero dois kuroshio omakase. "
                    "O repositório completo com código-fonte, DESIGN ponto md e a skill impeccable está publicado no GitHub em codeaustral oss barra astra web pro megacurso. "
                    "Seu desafio prático desta aula é adaptar o balcão para um restaurante autoral ou bar de cafés especiais, incluindo seleção de restrições alimentares impressa no resumo final. "
                    "Na próxima aula mudamos totalmente para o modo Operate com o Vektor Terminal, um dashboard financeiro em tempo real com velas em Canvas."
                ),
            },
        ],
        "quizzes": [
            (
                "Por que modelamos o mapa de assentos do Kuroshio Omakase com um único objeto de estado centralizado?",
                "Centralizar turno, lugares escolhidos e harmonização garante que mapa visual, contador e preço fiquem sempre 100% sincronizados.",
                [
                    "Para manter turno ativo, assentos selecionados, disponibilidade e valor total sincronizados sem inconsistências.",
                    "Porque navegadores aceitam apenas um evento de clique por página.",
                    "Para recarregar a página toda vez que o cliente toca um assento.",
                    "Para ocultar os preços até o envio de um e-mail.",
                ],
            ),
            (
                "Qual melhoria de acessibilidade aplicamos nos 12 assentos durante a auditoria impeccable?",
                "Botões nativos com aria-pressed, focus-visible visível, toque confortável em 390px e estados distinguíveis além da cor.",
                [
                    "Botões nativos com aria-pressed, foco visível claro, área de toque ergonômica no celular e distinção visual além da cor.",
                    "Transformar todo o balcão em uma imagem fixa sem suporte a teclado.",
                    "Reduzir cada assento para 18 pixels para caber em uma única linha no celular.",
                    "Remover a legenda de lugares ocupados.",
                ],
            ),
            (
                "Como a combinação Shippori Mincho + Inter + IBM Plex Mono fortalece o universo omakase?",
                "Cada fonte cumpre um papel claro: elegância cerimonial nos títulos, leitura leve no menu e precisão técnica em horários e temperaturas.",
                [
                    "Shippori Mincho entrega caráter cerimonial, Inter clareza editorial e IBM Plex Mono precisão em horários e temperaturas.",
                    "Misturar três fontes aleatórias deixa o site mais colorido.",
                    "IBM Plex Mono serve para esconder o menu no celular.",
                    "Shippori Mincho dispensa a definição de paleta de cores.",
                ],
            ),
        ],
    },
    3: {
        "num": 3,
        "id": "pt-l03",
        "demo_slug": "03-vektor-terminal",
        "slug": "vektor-terminal-dashboard-financiero-canvas",
        "title": "Vektor Terminal: Dashboard financeiro e velas Canvas",
        "intro_sub": "Aula 3 · Vektor Terminal: Velas Canvas e risco ao vivo",
        "next_title": "Tactile Synth: Hardware parallax e sintetizador WebAudio",
        "is_final": False,
        "prog_idx": 2,
        "seed": 403,
        "mode": "Operate",
        "palette": [
            ("Ardósia Terminal", "#080B10"),
            ("Grafite Painel", "#111622"),
            ("Esmeralda Bid", "#18C97E"),
            ("Carmesim Ask", "#F04A5E"),
            ("Âmbar Telemetria", "#F5A524"),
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
            "Atue com skills/impeccable/SKILL.md no modo Operate. Construa 'Vektor Terminal' em demos/03-vektor-terminal/ "
            "(DESIGN.md, index.html, styles.css, app.js): uma estação de trading institucional densa e de altíssima escaneabilidade. "
            "Paleta ardósia terminal (#080B10), painéis grafite (#111622) com bordas de 1px, esmeralda de alta (#18C97E), "
            "carmesim de baixa (#F04A5E) e âmbar de telemetria (#F5A524). Tipografia Space Grotesk, Inter e JetBrains Mono "
            "com font-variant-numeric: tabular-nums em todos os números. Inclua barra de ativos, gráfico principal, livro de ofertas e painel de risco."
        ),
        "prompt_2": (
            "Programe em demos/03-vektor-terminal/app.js um motor de candles (velas japonesas) em HTML5 Canvas HiDPI "
            "(devicePixelRatio) com grade, média móvel exponencial, volume, crosshair interativo com leitura OHLC e ticks ao vivo. "
            "Conecte seletores de ativo (BTC/USD, ETH/USD, NVDA, XAU/USD) e timeframe (1m, 15m, 1H, 1D), livro de ofertas animado "
            "e simulador de risco com sliders de posição, alavancagem e stop-loss calculando preço de liquidação, risco/retorno e PnL na hora."
        ),
        "prompt_3_critique": (
            "Execute skills/impeccable/SKILL.md (critique + optimize + adapt) em demos/03-vektor-terminal/. "
            "Garanta zero tremulação numérica com tabular-nums no livro de ofertas, redimensionamento nítido do Canvas com ResizeObserver "
            "em 1440px e 390px, contraste AA em badges de status e organização mobile limpa sem overflow horizontal."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Renderização HiDPI de candles OHLC e crosshair no Canvas",
                "keywords": ["devicePixelRatio", "getContext", "strokeStyle", "fillRect"],
                "takeaway": "Escalar o buffer interno por devicePixelRatio com ResizeObserver garante linhas cirúrgicas em telas Retina.",
            },
            {
                "file": "app.js",
                "title": "Motor determinístico de risco e preço de liquidação",
                "keywords": ["leverage", "stop", "risk", "liquid"],
                "takeaway": "Funções matemáticas puras recalculam exposição, liquidação e relação risco-retorno a cada movimento do slider.",
            },
            {
                "file": "styles.css",
                "title": "Densidade operacional e números tabulares estáveis",
                "keywords": ["tabular-nums", "grid-template", "--bid"],
                "takeaway": "font-variant-numeric: tabular-nums impede que colunas de preço oscilem lateralmente a cada novo tick.",
            },
        ],
        "critique_checklist": [
            "font-variant-numeric: tabular-nums aplicado a todos os preços e percentuais",
            "Canvas HiDPI gerenciado via ResizeObserver sem qualquer borramento",
            "Layout mobile 390px reorganizado em blocos limpos sem rolagem lateral",
            "Sliders de alavancagem com alerta cromático progressivo de risco",
        ],
        "student_challenge": (
            "Adicione um botão no Vektor Terminal para registrar ordens simuladas em uma tabela de posições abertas "
            "calculando lucro ou prejuízo flutuante em tempo real conforme o último tick do Canvas."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Na terceira aula mudamos completamente de disciplina: saímos do universo narrativo e entramos no modo Operate com o Vektor Terminal, um dashboard financeiro institucional em tempo real. "
                    "Aqui a regra de ouro da skill impeccable é precisão, densidade controlada e contenção visual absoluta. "
                    "Quando um operador monitora cotações, profundidade de livro de ofertas e exposição ao risco, qualquer efeito decorativo excessivo ou sombra pesada vira ruído perigoso. "
                    "Por isso projetamos um sistema visual cirúrgico em DESIGN ponto md: fundo ardósia escuro, painéis grafite delimitados por bordas finas de um pixel, verde esmeralda reservado exclusivamente para compras e altas, carmesim para vendas e quedas, e âmbar apenas para alertas de telemetria. "
                    "O detalhe tipográfico obrigatório em qualquer produto financeiro profissional é Space Grotesk nos cabeçalhos com JetBrains Mono e font variant numeric em tabular nums, garantindo dígitos de largura idêntica para que as colunas nunca trepidem quando os preços mudam."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "No primeiro prompt orientamos o GPT-6.3 Astra High a estruturar demos barra zero três vektor terminal seguindo fielmente o modo Operate da skill impeccable. "
                    "Montamos uma estação de trabalho institucional em tela cheia dividida em quatro zonas funcionais que qualquer operador reconhece em meio segundo: a faixa superior de mercados com variação percentual diária, a área central do gráfico com controles de timeframe, o livro de ofertas com barras visuais de liquidez e o painel lateral de execução e simulação de risco. "
                    "Note que evitamos bibliotecas gigantescas de terceiros que quebram o carregamento estático, engessam o estilo visual e pesam megabytes no navegador. "
                    "Pedimos um contêiner limpo para HTML5 Canvas dentro de uma grade CSS Grid nomeada, equilibrada em monitores largos e pronta para empilhar com clareza operacional em telas menores."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "No segundo prompt damos vida real ao terminal financeiro com matemática precisa e resposta instantânea. "
                    "Pedimos ao GPT-6.3 Astra High que escreva do zero um motor de candles japoneses em HTML5 Canvas preparado para telas Retina com devicePixelRatio. "
                    "O gráfico desenha abertura, máxima, mínima e fechamento, barras de volume translúcidas, uma média móvel exponencial suave e um crosshair interativo que acompanha o ponteiro exibindo os quatro valores OHLC em tempo real no cabeçalho. "
                    "Conectamos quatro ativos com comportamentos distintos —Bitcoin, Ethereum, Nvidia e Ouro— em quatro tempos gráficos de um minuto até um dia, com gerador contínuo de ticks mantendo a última vela pulsando ao vivo. "
                    "No painel direito, implementamos um simulador de risco interativo: sliders reais de capital, alavancagem e stop loss recalculam na hora o preço de liquidação estimado, a perda máxima em dólares e a relação risco retorno."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Veja o Vektor Terminal operando ao vivo no Google Chrome em alta definição. "
                    "Observe como o crosshair desliza com suavidade absoluta sobre os candles no Canvas: as linhas tracejadas alinham preço e horário nos eixos enquanto o cabeçalho atualiza os quatro valores OHLC sem nenhum atraso perceptível. "
                    "Ao alternar os timeframes entre quinze minutos, uma hora e um dia, o eixo vertical recalcula automaticamente as margens para que nenhum pavio encoste no topo ou na base do gráfico. "
                    "Quando trocamos de ativo na barra superior, o livro de ofertas ajusta imediatamente as casas decimais e as barras horizontais de profundidade de liquidez. "
                    "Agora repare no painel lateral enquanto arrastamos os sliders de alavancagem e stop loss: o indicador de risco muda de verde controlado para âmbar e carmesim conforme o preço de liquidação se aproxima, entregando clareza financeira imediata."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos olhar os bastidores de engenharia em demos barra zero três vektor terminal barra app ponto js que fazem esse dashboard parecer software profissional. "
                    "O primeiro segredo de nível sênior está na nitidez do Canvas: gráficos web costumam parecer borrados em telas HiDPI quando desenham em escala um para um. "
                    "Aqui observamos o contêiner com ResizeObserver, multiplicamos a resolução interna do buffer por window ponto devicePixelRatio e aplicamos ctx ponto scale antes de desenhar linhas alinhadas em meio pixel, produzindo grades cirúrgicas em qualquer monitor. "
                    "O segundo destaque é isolar toda a matemática financeira em funções puras: o cálculo da média móvel exponencial, do preço de liquidação e da relação risco retorno não toca no DOM. "
                    "Elas recebem números puros e devolvem objetos estruturados, facilitando auditoria, testes automatizados e evolução segura em produtos reais de produção."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "No terceiro prompt rodamos critique, optimize e adapt da skill impeccable revisando o terminal com rigor tanto em mil quatrocentos e quarenta quanto em trezentos e noventa pixels. "
                    "Em dashboards densos existem três armadilhas clássicas que corrigimos aqui pela raiz. "
                    "Primeiro, implementamos um passo dinâmico no eixo vertical de preços para que os rótulos jamais se sobreponham quando a altura da janela diminui. "
                    "Segundo, conferimos que todas as colunas do livro de ofertas e da barra superior aplicam font variant numeric tabular nums, eliminando qualquer trepidação ocular quando chegam novos ticks a cada segundo. "
                    "Terceiro, no celular trezentos e noventa pixels, tentar espremer gráfico, livro e simulador lado a lado tornaria tudo inutilizável; reorganizamos o fluxo em blocos verticais limpos com contraste duplo A verificado, sliders de toque amplo e zero pixels de overflow horizontal."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio",
                "text": (
                    "Nosso pipeline Playwright valida o Vektor Terminal ponta a ponta em desktop e mobile: zero erros de console, zero imagens quebradas, Canvas HiDPI renderizando sem falhas, fontes Space Grotesk, Inter e JetBrains Mono carregadas, resposta real validada nos seletores de ativo, botões de timeframe e sliders de alavancagem, e zero rolagem horizontal tanto em mil quatrocentos e quarenta quanto em trezentos e noventa pixels. "
                    "Abra o terminal ao vivo agora mesmo em aulasdeia ponto com barra demos barra astra web pro barra zero três vektor terminal e teste o simulador de risco com diferentes alavancagens. "
                    "O código completo, o DESIGN ponto md e a skill impeccable estão no GitHub em codeaustral oss barra astra web pro megacurso. "
                    "Seu desafio prático é adicionar um botão de envio de ordem simulada que registre cada operação em uma tabela de posições abertas com lucro ou prejuízo flutuante ao vivo. "
                    "Na próxima aula entramos no design industrial de hardware e áudio em tempo real com o Tactile Synth e um sintetizador WebAudio tocável no navegador."
                ),
            },
        ],
        "quizzes": [
            (
                "Por que `font-variant-numeric: tabular-nums` é essencial em dashboards financeiros ao vivo?",
                "Dígitos com a mesma largura evitam que colunas de preço e porcentagem pulem horizontalmente a cada atualização.",
                [
                    "Porque dá a mesma largura a todos os dígitos, eliminando trepidação visual nas colunas quando os preços mudam.",
                    "Porque converte automaticamente dólares para reais.",
                    "Porque diminui o arquivo HTML pela metade.",
                    "Porque é obrigatório para desenhar no Canvas.",
                ],
            ),
            (
                "Como garantir nitidez perfeita de um gráfico HTML5 Canvas em telas Retina ao redimensionar a janela?",
                "Multiplicando largura e altura do buffer do Canvas por window.devicePixelRatio dentro de um ResizeObserver.",
                [
                    "Escalando o buffer interno por window.devicePixelRatio e recalculando dimensões com ResizeObserver.",
                    "Esticando um Canvas fixo de 400×200 apenas com `width: 100%` no CSS.",
                    "Salvando o gráfico como JPEG a cada segundo.",
                    "Desligando o antialiasing do navegador.",
                ],
            ),
            (
                "O que prioriza o modo Operate da skill impeccable em comparação ao modo Persuade?",
                "Escaneabilidade imediata, clareza de dados, contenção visual e velocidade nas tarefas recorrentes do usuário.",
                [
                    "Escaneabilidade, densidade bem organizada, precisão nos dados e padrões familiares que aceleram a operação.",
                    "Títulos gigantes ocupando três telas antes de qualquer número.",
                    "Animações longas e decorativas em cada clique.",
                    "Esconder métricas atrás de carrosséis promocionais.",
                ],
            ),
        ],
    },
    4: {
        "num": 4,
        "id": "pt-l04",
        "demo_slug": "04-tactile-synth",
        "slug": "tactile-synth-hardware-parallax-webaudio",
        "title": "Tactile Synth: Hardware parallax e sintetizador WebAudio",
        "intro_sub": "Aula 4 · Tactile Synth: Lançamento hardware + WebAudio",
        "next_title": "Aether Drift: Jogo arcade web a 60 fps",
        "is_final": False,
        "prog_idx": 3,
        "seed": 404,
        "mode": "Experience + Persuade",
        "palette": [
            ("Alumínio Anodizado", "#E6E7E9"),
            ("Chassi Fosco", "#141517"),
            ("Laranja Sinal", "#FF4D00"),
            ("Fósforo Menta", "#2EE59D"),
            ("Aço Escovado", "#8E939B"),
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
            "Atue com skills/impeccable/SKILL.md no modo Experience + Persuade. Crie a página de lançamento de hardware "
            "'Tactile Synth TS-01' em demos/04-tactile-synth/ (DESIGN.md, index.html, styles.css, app.js). "
            "Estética de design industrial escandinavo: alumínio anodizado (#E6E7E9), chassi preto fosco (#141517), "
            "laranja sinal (#FF4D00) e fósforo menta (#2EE59D) para o osciloscópio OLED. Tipografia Space Grotesk, DM Sans e Space Mono. "
            "Inclua hero com parallax de chassi, seção de engenharia tátil e espaço principal para o instrumento interativo."
        ),
        "prompt_2": (
            "Integre em demos/04-tactile-synth/ um sintetizador polifônico real usando a WebAudio API "
            "tocável com mouse, toque e teclado físico (teclas A até K). "
            "Inclua seleção de forma de onda (sawtooth, square, triangle, sine), filtro passa-baixa BiquadFilter com cutoff e ressonância, "
            "envelope ADSR real, 4 presets musicais, arpejador opcional e um osciloscópio em tempo real via AnalyserNode em Canvas."
        ),
        "prompt_3_critique": (
            "Audite demos/04-tactile-synth/ com skills/impeccable/SKILL.md (critique + delight + adapt). "
            "Garanta inicialização limpa do AudioContext após o primeiro gesto sem erros no console, "
            "adicione resposta visual tátil nas teclas e controles, evite zoom acidental ao tocar rápido em 390px "
            "e valide contraste AA sobre o alumínio anodizado e o chassi escuro."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Cadeia WebAudio: Oscilador -> Filtro -> Envelope -> Analyser",
                "keywords": ["AudioContext", "createBiquadFilter", "createAnalyser", "exponentialRamp"],
                "takeaway": "Encadear nós nativos com rampas suaves evita estalos audíveis e entrega resposta musical de baixa latência.",
            },
            {
                "file": "app.js",
                "title": "Osciloscópio OLED ao vivo com AnalyserNode",
                "keywords": ["getByteTimeDomainData", "requestAnimationFrame", "canvas"],
                "takeaway": "Ler o domínio do tempo no AnalyserNode a cada frame desenha exatamente a onda sonora gerada pelo usuário.",
            },
            {
                "file": "styles.css",
                "title": "Acabamento industrial tátil e microsombras das teclas",
                "keywords": ["active", "inset", "--signal", "key"],
                "takeaway": "Sombras internas e leve recuo vertical dão sensação física de tecla mecânica ao tocar.",
            },
        ],
        "critique_checklist": [
            "AudioContext inicializado sob demanda no primeiro gesto sem avisos no console",
            "Rampas de ganho suaves eliminando cliques ao soltar notas rápidas",
            "Teclado com touch-action: manipulation e user-select: none em 390px",
            "Osciloscópio OLED legível com traço fósforo menta sobre chassi fosco",
        ],
        "student_challenge": (
            "Adicione um efeito de delay estéreo com controles de tempo e feedback no Tactile Synth "
            "e crie um quinto preset inspirado em trilhas de ficção científica."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Quando você acessa o lançamento de um instrumento eletrônico icônico, não quer ler cinco parágrafos genéricos prometendo inovação: você quer sentir o alumínio anodizado e ouvir o som na hora. "
                    "Nesta quarta aula construímos o Tactile Synth TS zero um, uma landing de lançamento de hardware com parallax industrial e um sintetizador polifônico real feito com WebAudio API. "
                    "Com a skill impeccable no modo Experience mais Persuade criamos um universo visual inspirado no design industrial escandinavo e em sintetizadores portáteis de estúdio. "
                    "Combinamos painéis de alumínio anodizado claro com um chassi preto fosco de alto contraste, laranja sinal marcante nos controles principais e verde fósforo menta reservado ao visor OLED do osciloscópio. "
                    "Na tipografia, Space Grotesk traz geometria precisa, DM Sans facilita a leitura e Space Mono reproduz a serigrafia técnica gravada no metal de equipamentos de estúdio."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "No primeiro prompt entregamos esse manifesto visual ao GPT-6.3 Astra High e estruturamos demos barra zero quatro tactile synth com clareza industrial. "
                    "Organizamos a página em três atos bem marcados: um hero escultural com camadas de parallax destacando botões, dimensões e serigrafia do equipamento, uma seção de engenharia acústica explicando o chassi de alumínio usinado e o motor analógico virtual, e o grande protagonista: o próprio instrumento tocável embutido em largura total no centro da experiência. "
                    "Ao instruir o Astra a projetar o painel do sintetizador como uma peça de hardware real —com parafusos sutis, rótulos serigrafados em Space Mono, indicadores LED e espaçamento modular— fugimos completamente da cara genérica de formulário HTML. "
                    "Tudo nasce documentado no DESIGN ponto md para que cada tecla, seletor, slider e visor compartilhe exatamente a mesma linguagem tátil."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "No segundo prompt construímos o motor de síntese polifônica real direto no navegador sem nenhuma biblioteca pesada. "
                    "Pedimos ao GPT-6.3 Astra High que programe um sintetizador nativo usando exclusivamente a WebAudio API, sem depender de arquivos MP3 ou amostras externas que atrasam o carregamento. "
                    "Cada nota tocada —pelo mouse, tela sensível ao toque ou teclado físico das teclas A até K— instancia um grafo de áudio completo: oscilador selecionável entre dente de serra, quadrada, triângulo e senoidal, passando por um filtro passa-baixa BiquadFilter com controles ao vivo de frequência de corte e ressonância, moldado por um envelope ADSR real de ataque, decaimento, sustentação e liberação. "
                    "Ligamos a saída principal a um AnalyserNode que alimenta o osciloscópio OLED no Canvas em tempo real, além de quatro presets afinados e um arpejador para qualquer visitante tocar um riff inesquecível com um único clique."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Observe agora a demonstração real do Tactile Synth rodando no Google Chrome em tela cheia. "
                    "Ao rolar suavemente pelo hero, o parallax destaca as camadas industriais do TS zero um com contraste nítido entre o alumínio anodizado claro e o chassi preto fosco. "
                    "Quando chegamos ao painel do sintetizador, toda a interface ganha vida musical: alternamos entre os presets de estúdio e tocamos uma sequência de notas tanto clicando nas teclas em tela quanto pressionando o teclado físico. "
                    "Cada tecla responde visualmente afundando com sombra interna enquanto o LED indicador acende sem latência perceptível. "
                    "Repare no visor OLED acima das teclas: a onda em verde fósforo menta muda de geometria em tempo real enquanto arrastamos o cutoff do filtro passa-baixa e aumentamos a ressonância. "
                    "Trocar de onda triangular suave para dente de sierra transforma imediatamente o timbre sonoro e o desenho exibido no osciloscópio."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos abrir o código em demos barra zero quatro tactile synth para destacar três boas práticas profissionais de WebAudio que elevam qualquer produto interativo. "
                    "Primeiro, a inicialização sob demanda do AudioContext: os navegadores modernos bloqueiam som automático até a primeira interação real do usuário, então nossa função auxiliar cria ou retoma o contexto no primeiro evento pointerdown ou keydown sem gerar alertas no console. "
                    "Segundo, o controle limpo de envelopes: nunca zeramos o ganho bruscamente porque isso produz estalos audíveis; usamos linearRampToValueAtTime e exponentialRampToValueAtTime para ataques e cortes sedosos, desconectando cada oscilador ao encerrar a nota para garantir zero vazamento de memória. "
                    "Terceiro, o osciloscópio pré-aloca e reutiliza um único Uint8Array fora do loop requestAnimationFrame ao chamar getByteTimeDomainData, mantendo sessenta quadros por segundo estáveis sem sobrecarregar o coletor de lixo."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "No terceiro prompt executamos critique, delight e adapt da skill impeccable comparando lado a lado as capturas de mil quatrocentos e quarenta e trezentos e noventa pixels. "
                    "Essa revisão trouxe três ajustes decisivos para dispositivos móveis e acabamento industrial. "
                    "Primeiro, tocar rapidamente várias teclas no celular podia acionar zoom acidental de toque duplo ou seleção indesejada de texto; aplicamos touch action manipulation e user select none sobre todo o teclado e os sliders de filtro. "
                    "Segundo, conferimos a legibilidade da serigrafia em Space Mono tanto sobre o alumínio anodizado claro quanto sobre o chassi escuro para garantir contraste duplo A sob qualquer brilho de tela. "
                    "Terceiro, refinamos a resposta visual das teclas ativas com leve recuo vertical de dois pixels e brilho laranja sinal, criando uma sensação física envolvente que mantém o visitante explorando o produto por muito mais tempo."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio",
                "text": (
                    "Nosso QA automatizado em Playwright confirma aprovação completa no Tactile Synth: zero erros de console, zero imagens quebradas, fontes Space Grotesk, DM Sans e Space Mono carregadas, resposta real validada nas teclas, presets e controles de filtro, e zero rolagem horizontal tanto no desktop quanto no celular trezentos e noventa pixels. "
                    "Acesse agora a demonstração ao vivo em aulasdeia ponto com barra demos barra astra web pro barra zero quatro tactile synth, aumente o volume e toque uma melodia direto no seu navegador. "
                    "Todo o código-fonte e o arquivo DESIGN ponto md estão disponíveis no GitHub em codeaustral oss barra astra web pro megacurso junto com a skill impeccable. "
                    "Seu desafio prático desta aula é adicionar um nó DelayNode com controles de tempo e feedback para criar eco estéreo, além de um quinto preset cinematográfico. "
                    "Na aula cinco levamos o Canvas a sessenta quadros por segundo ao limite construindo um jogo arcade completo: o Aether Drift."
                ),
            },
        ],
        "quizzes": [
            (
                "Por que usamos rampas (`linearRampToValueAtTime` / `exponentialRampToValueAtTime`) ao iniciar e encerrar notas na WebAudio API?",
                "Cortar a amplitude de 1 para 0 instantaneamente gera uma descontinuidade na onda sonora ouvida como estalo ou clique.",
                [
                    "Para eliminar cliques e estalos audíveis causados por cortes bruscos na amplitude do áudio.",
                    "Porque a WebAudio API não aceita volumes menores que 100.",
                    "Para baixar amostras MP3 de um servidor externo.",
                    "Para diminuir a taxa de amostragem para 8 kHz.",
                ],
            ),
            (
                "Como o osciloscópio do Tactile Synth desenha a onda ao vivo sem gerar lixo de memória a cada frame?",
                "Conectando um AnalyserNode à saída e lendo getByteTimeDomainData para dentro de um único Uint8Array reutilizado.",
                [
                    "Lendo `getByteTimeDomainData` de um AnalyserNode dentro de um Uint8Array pré-alocado e reutilizado a cada frame.",
                    "Criando um novo AudioContext a cada milissegundo.",
                    "Gravando um arquivo WAV temporário no servidor.",
                    "Animando uma linha SVG fixa sem relação com o som.",
                ],
            ),
            (
                "Qual combinação de CSS evita zoom acidental ao tocar rapidamente no teclado musical pelo celular?",
                "`touch-action: manipulation` junto com `user-select: none` garante resposta imediata sem zoom de toque duplo.",
                [
                    "`touch-action: manipulation` combinado com `user-select: none`.",
                    "`overflow: scroll` em cada tecla individual.",
                    "`pointer-events: none` no teclado inteiro.",
                    "`position: static` no visor do osciloscópio.",
                ],
            ),
        ],
    },
    5: {
        "num": 5,
        "id": "pt-l05",
        "demo_slug": "05-aether-drift",
        "slug": "aether-drift-jogo-arcade-60fps-canvas",
        "title": "Aether Drift: Jogo arcade web a 60 fps",
        "intro_sub": "Aula 5 · Aether Drift: Física, parallax e áudio procedural",
        "next_title": "Termas Patagonia: Hospitalidade de luxo e clima dinâmico",
        "is_final": False,
        "prog_idx": 0,
        "seed": 405,
        "mode": "Experience",
        "palette": [
            ("Vazio Orbital", "#070914"),
            ("Ciano Plasma", "#00F0FF"),
            ("Magenta Propulsor", "#FF2A85"),
            ("Ouro Solar", "#FFD166"),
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
            "Atue com skills/impeccable/SKILL.md no modo Experience. Projete e programe 'Aether Drift' em demos/05-aether-drift/ "
            "(DESIGN.md, index.html, styles.css, app.js): um jogo arcade espacial de nave a 60 fps em HTML5 Canvas. "
            "Estética retro-futurista de precisão: vazio orbital (#070914), ciano plasma (#00F0FF), magenta propulsor (#FF2A85) "
            "e ouro solar (#FFD166). Tipografia Oxanium no HUD e título, Space Grotesk nos painéis e JetBrains Mono para pontuação. "
            "Inclua tela inicial limpa, HUD compacto e controles tanto por teclado quanto por toque no celular."
        ),
        "prompt_2": (
            "Desenvolva em demos/05-aether-drift/app.js um game loop com delta-time limitado a 60 fps, "
            "campo estelar em 3 camadas de parallax, física de inércia e propulsor da nave, ondas progressivas de asteroides e drones, "
            "colisões circulares precisas, partículas com screen-shake ao destruir inimigos, áudio procedural WebAudio "
            "(laser, propulsor, explosão, combo) e hangar de melhorias entre ondas (cadência, escudo regenerativo e canhão duplo) com recorde em localStorage."
        ),
        "prompt_3_critique": (
            "Audite demos/05-aether-drift/ com skills/impeccable/SKILL.md (critique + optimize + adapt). "
            "Assegure início sem erros, HUD que nunca obstrua a área jogável, pausa funcional com tecla P ou botão, "
            "Canvas nítido em 1440x900 e 390x844 com controles táteis ergonômicos na base e proteção do delta-time ao trocar de aba."
        ),
        "code_highlights": [
            {
                "file": "app.js",
                "title": "Game loop requestAnimationFrame com delta-time limitado",
                "keywords": ["requestAnimationFrame", "dt", "Math.min", "update"],
                "takeaway": "Limitar dt a 0.05s impede saltos gigantes de física se o jogador trocar de aba ou pausar.",
            },
            {
                "file": "app.js",
                "title": "Partículas, parallax estelar e colisões otimizadas",
                "keywords": ["particles", "stars", "hypot", "shake"],
                "takeaway": "Partículas leves somadas a um leve screen-shake entregam sensação arcade com mínimo custo de CPU.",
            },
            {
                "file": "app.js",
                "title": "Áudio procedural WebAudio para laser e explosões",
                "keywords": ["AudioContext", "createOscillator", "noise", "gain"],
                "takeaway": "Sintetizar efeitos sonoros em código elimina dependência de arquivos externos de áudio.",
            },
        ],
        "critique_checklist": [
            "Delta-time limitado (dt <= 0.05) garantindo mesma velocidade em 60Hz e 120Hz",
            "Controles táteis responsivos e confortáveis no celular 390px",
            "HUD enxuto com JetBrains Mono tabular-nums sem tampar o centro do Canvas",
            "Hangar de melhorias e recorde salvos com segurança em localStorage",
        ],
        "student_challenge": (
            "Adicione um chefe final ao encerrar a terceira onda do Aether Drift com barra de vida própria no HUD "
            "e padrão radial de disparos para o jogador desviar usando o propulsor."
        ),
        "chapters": [
            {
                "id": "ch1",
                "label": "Mundo Visual & Brief Impeccable",
                "text": (
                    "Na aula cinco fechamos o primeiro módulo mostrando que o GPT-6.3 Astra High vai muito além de sites institucionais: ele constrói produtos interativos em tempo real como o Aether Drift, um jogo arcade espacial rodando a sessenta quadros por segundo em HTML5 Canvas. "
                    "Aqui trabalhamos no modo Experience puro da skill impeccable, deixando a jogabilidade liderar cem por cento da tela enquanto o cromo da interface recua completamente. "
                    "Em vez de uma tela poluída com dezenas de botões e janelas, definimos no DESIGN ponto md uma direção retro-futurista de leitura instantânea: vazio orbital escuro para destacar cada projétil, ciano plasma identificando sua nave e escudos, magenta propulsor marcando ameaças e drones inimigos, e ouro solar reservado para combos, créditos e melhorias. "
                    "Oxanium dá cara de painel espacial aos títulos, Space Grotesk organiza o hangar e JetBrains Mono mantém o placar estável no calor da ação."
                ),
            },
            {
                "id": "ch2",
                "label": "Arquitetura & Prompt 1 no Astra High",
                "text": (
                    "Para programar um jogo realmente bom com inteligência artificial, a arquitetura do primeiro prompt separa um protótipo frágil de um motor extensível e prazeroso de manter. "
                    "Em demos barra zero cinco aether drift pedimos ao GPT-6.3 Astra High separar claramente a máquina de estados do jogo —tela inicial, partida ativa, hangar de melhorias, pausa e fim de jogo— da camada de renderização em Canvas e do HUD sobreposto. "
                    "Especificamos que a abertura ocupe cem por cento da viewport já com o campo estelar animado ao fundo, um único botão principal de alto contraste e instruções visuais imediatas tanto para teclado quanto para controles táteis no celular. "
                    "Organizando entidades independentes com responsabilidades claras para nave, disparos, asteroides, drones e partículas desde o início, conseguimos evoluir o jogo adicionando novos inimigos ou poderes sem jamais quebrar o núcleo do motor."
                ),
            },
            {
                "id": "ch3",
                "label": "Engenharia Interativa & Prompt 2",
                "text": (
                    "No segundo prompt injetamos o que faz um jogo arcade ser realmente viciante: game feel apurado, física refinada e sonoplastia procedural. "
                    "Pedimos ao GPT-6.3 Astra High um loop baseado em delta-time limitado para que a nave mantenha exatamente a mesma velocidade tanto em telas de sessenta hertz quanto em notebooks modernos de cento e vinte hertz. "
                    "Adicionamos três camadas de parallax espacial —estrelas distantes, poeira de nebulosa e partículas próximas— reagindo dinamicamente à velocidade lateral da nave. "
                    "Implementamos inércia suave, rastros luminosos de propulsão, colisões circulares justas, explosões em partículas vetoriais e um leve screen-shake que dá peso real a cada impacto. "
                    "E o melhor: todos os efeitos sonoros —laser, colisão, explosão e compra no hangar— são sintetizados na hora com WebAudio, enquanto o hangar entre ondas libera canhão duplo, cadência rápida e escudo regenerativo."
                ),
            },
            {
                "id": "ch4",
                "label": "Demonstração Real no Desktop",
                "text": (
                    "Assista ao Aether Drift rodando ao vivo no Google Chrome em sessenta quadros por segundo. "
                    "Assim que clicamos em iniciar, mergulhamos no vazio orbital com as três camadas de estrelas deslizando em profundidades diferentes enquanto pilotamos a nave com as setas ou as teclas W, A, S e D. "
                    "Note a resposta gostosa e precisa dos controles: há uma inércia equilibrada que recompensa manobras fechadas sem parecer escorregadia, e cada disparo com a barra de espaço ilumina o bico com feixes ciano plasma. "
                    "Quando atingimos asteroides e drones magenta, eles explodem em dezenas de faíscas acompanhadas por uma micro vibração de câmera enquanto o combo multiplicador e a pontuação sobem no HUD superior. "
                    "Ao abrir o hangar de melhorias, investimos os créditos coletados em canhão duplo ou escudo reforçado e voltamos para a ação sentindo evolução imediata."
                ),
            },
            {
                "id": "ch5",
                "label": "Análise do Código Profissional",
                "text": (
                    "Vamos estudar três técnicas reais dentro de demos barra zero cinco aether drift barra app ponto js que todo desenvolvedor web criativo precisa dominar. "
                    "Primeiro, a proteção do delta-time: calculamos o intervalo entre frames em segundos e aplicamos Math ponto min com zero vírgula zero cinco como teto máximo. "
                    "Sem essa trava de segurança, trocar de aba por cinco segundos faria todos os inimigos saltarem instantaneamente por cima da nave. "
                    "Segundo, a checagem de colisões compara distâncias ao quadrado entre os centros das entidades, evitando raízes quadradas caras dentro de loops cheios de tiros e asteroides para segurar sessenta quadros por segundo sem nenhum engasgo. "
                    "Terceiro, o motor de áudio procedural combina um oscilador com queda exponencial de frequência para o laser e ruído branco filtrado para as explosões, entregando sonoplastia arcade completa em menos de sessenta linhas de código."
                ),
            },
            {
                "id": "ch6",
                "label": "Crítica Visual Impeccable & Iteração",
                "text": (
                    "No terceiro prompt aplicamos critique, optimize e adapt da skill impeccable para lapidar a jogabilidade no desktop e no celular. "
                    "Em jogos web, os problemas mais frequentes aparecem nas bordas da tela, nas trocas de aba e na ergonomia de toque. "
                    "Corrigimos quatro detalhes decisivos: primeiro, criamos limites suaves com amortecimento para a nave nunca sumir fora do Canvas ao redimensionar a janela. "
                    "Segundo, deixamos o HUD superior compacto e translúcido em JetBrains Mono tabular para manter a visão periférica completamente livre durante ondas intensas. "
                    "Terceiro, conectamos o evento visibilitychange do navegador para pausar automaticamente a partida se o jogador trocar de aba. "
                    "Quarto, na resolução mobile de trezentos e noventa por oitocentos e quarenta e quatro pixels inserimos controles táteis claros na base para direção e disparo, reagindo a pointerdown sem acionar rolagem nem menus."
                ),
            },
            {
                "id": "ch7",
                "label": "QA Mobile, Demo ao Vivo e Desafio",
                "text": (
                    "Nosso portão automatizado em Playwright confirma aprovação completa no Aether Drift: zero erros de JavaScript, fontes Oxanium, Space Grotesk e JetBrains Mono carregadas, Canvas responsivo, controles de teclado e hangar de melhorias funcionando ao vivo e zero rolagem horizontal tanto no desktop quanto no celular trezentos e noventa pixels. "
                    "Você já pode jogar uma partida completa na demo publicada em aulasdeia ponto com barra demos barra astra web pro barra zero cinco aether drift e tentar bater seu recorde salvo no localStorage. "
                    "O código completo, o DESIGN ponto md e a skill impeccable estão disponíveis no GitHub em codeaustral oss barra astra web pro megacurso. "
                    "Seu desafio de encerramento do Módulo Um é criar um chefe final após a terceira onda com barra de vida própria no HUD e ataques radiais. "
                    "Na aula seis abrimos o Módulo Dois viajando aos Andes com o Termas Patagonia, parallax de montanha e clima dinâmico ao vivo."
                ),
            },
        ],
        "quizzes": [
            (
                "Por que limitar `dt` (ex.: `Math.min(dt, 0.05)`) no loop `requestAnimationFrame` de um jogo?",
                "Impede saltos bruscos de física quando a aba perde foco e mantém a mesma velocidade entre monitores de 60Hz e 120Hz.",
                [
                    "Para evitar saltos gigantes de física ao trocar de aba e manter jogabilidade idêntica em telas de 60Hz e 120Hz.",
                    "Para travar o jogo em 5 quadros por segundo.",
                    "Porque o Canvas não aceita números decimais.",
                    "Para apagar o recorde do jogador ao pausar.",
                ],
            ),
            (
                "Qual é a vantagem do áudio procedural em WebAudio frente a carregar vários arquivos MP3 no jogo?",
                "Zero latência de rede, nenhum arquivo externo quebrado e possibilidade de modular o som conforme o combo.",
                [
                    "Carregamento instantâneo sem arquivos externos, baixa latência e variação dinâmica do som conforme a ação.",
                    "Permite tocar música sem nenhum gesto do usuário.",
                    "Aumenta o repositório em centenas de megabytes.",
                    "Substitui o loop de renderização do Canvas.",
                ],
            ),
            (
                "Por que comparar distâncias ao quadrado (`dx*dx + dy*dy < r*r`) nas colisões circulares?",
                "Dispensa chamadas repetidas a `Math.sqrt` dentro de loops com muitos projéteis, preservando 60 fps estáveis.",
                [
                    "Porque evita chamadas desnecessárias a `Math.sqrt` em cada par de objetos com exatamente a mesma precisão geométrica.",
                    "Porque JavaScript não possui a função `Math.sqrt`.",
                    "Para deixar as colisões aleatórias.",
                    "Para desenhar quadrados em vez de círculos.",
                ],
            ),
        ],
    },
}
