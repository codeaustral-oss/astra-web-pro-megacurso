#!/opt/homebrew/opt/python@3.13/bin/python3.13
"""
Master Bilingual Curriculum Specifications (10 Lessons ES + 10 Lessons PT-BR)
for Aulas de IA Megacurso: "Diseño Web y Productos Pro con GPT-6.3 Astra High".

Each lesson has:
- 7 distinct spoken chapters (~150-175 words each = ~1,100-1,200 words total = ~7.5-8.5 min!)
- Unique product-specific visual world (palette, typography, impeccable mode)
- 3 concrete prompts (prompt_1, prompt_2, prompt_3_critique)
- Live demo URL, GitHub repo URL, impeccable skill URL
- Real source code highlights, critique checklist, student challenge, and 3 deep quizzes
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from specs_es_m1 import LESSONS_ES_M1
from specs_es_m2 import LESSONS_ES_M2
from specs_pt_m1 import LESSONS_PT_M1
from specs_pt_m2 import LESSONS_PT_M2

CANONICAL_DEMOS = [
    "01-casa-brava",
    "02-kuroshio-omakase",
    "03-vektor-terminal",
    "04-tactile-synth",
    "05-aether-drift",
    "06-termas-patagonia",
    "07-helix-bio",
    "08-monolith-drop",
    "09-kinetik-os",
    "10-solaris-festival",
]

REPO_ROOT_URL = "https://github.com/codeaustral-oss/astra-web-pro-megacurso"
SKILL_REPO_URL = f"{REPO_ROOT_URL}/tree/main/skills/impeccable"

COURSE_META = {
    "es": {
        "id": "course-astra-web-pro-es",
        "slug": "diseno-web-y-productos-pro-con-astra-6-3",
        "title": "Diseño Web y Productos Pro con GPT-6.3 Astra High",
        "course_tag": "DISEÑO WEB PRO · GPT-6.3 ASTRA HIGH",
        "description": (
            "Domina el diseño web editorial y la ingeniería de productos interactivos de nivel agencia con "
            "GPT-6.3 Astra High y la skill impeccable. Construye 10 proyectos reales desde cero —arquitectura brutalista "
            "con parallax, reservas Michelin, terminal financiero con velas Canvas, sintetizador WebAudio, videojuego "
            "arcade a 60 fps, hospitalidad patagónica con clima dinámico, plataforma clínica DNA, drop de sneakers con "
            "carrito, portafolio tipo sistema operativo con Cmd+K y festival musical interactivo— con QA automatizado en Playwright."
        ),
        "cover_url": "/es/covers/20261212/diseno-web-y-productos-pro-con-astra-6-3.jpg",
        "cdn_prefix": "/es/cdn/courses/diseno-web-y-productos-pro-con-astra-6-3",
        "file_prefix": "leccion",
        "id_prefix": "astra-web-pro-es",
        "brand_url": "AULASDEIA.COM/ES",
        "mod1_id": "astra-web-pro-es-mod-1",
        "mod1_title": "Módulo 1: Mundos Visuales, Parallax, Finanzas Canvas, WebAudio y Juegos 60 fps",
        "mod2_id": "astra-web-pro-es-mod-2",
        "mod2_title": "Módulo 2: Clima Dinámico, Genómica 3D, E-Commerce Drop, OS Interactivo y Despliegue",
    },
    "pt": {
        "id": "course-astra-web-pro-pt",
        "slug": "design-web-e-produtos-pro-com-astra-6-3",
        "title": "Design Web e Produtos Pro com GPT-6.3 Astra High",
        "course_tag": "DESIGN WEB PRO · GPT-6.3 ASTRA HIGH",
        "description": (
            "Domine o design web editorial e a engenharia de produtos interativos de nível agência com "
            "GPT-6.3 Astra High e a skill impeccable. Construa 10 projetos reais do zero —arquitetura brutalista "
            "com parallax, reservas Michelin, terminal financeiro com velas Canvas, sintetizador WebAudio, jogo "
            "arcade a 60 fps, hotelaria patagônica com clima dinâmico, plataforma clínica de DNA, drop de sneakers "
            "com carrinho, portfólio estilo sistema operacional com Cmd+K e festival interativo— com QA em Playwright."
        ),
        "cover_url": "/covers/20261212/design-web-e-produtos-pro-com-astra-6-3.jpg",
        "cdn_prefix": "/cdn/courses/design-web-e-produtos-pro-com-astra-6-3",
        "file_prefix": "aula",
        "id_prefix": "astra-web-pro-pt",
        "brand_url": "AULASDEIA.COM",
        "mod1_id": "astra-web-pro-pt-mod-1",
        "mod1_title": "Módulo 1: Mundos Visuais, Parallax, Finanças Canvas, WebAudio e Jogos 60 fps",
        "mod2_id": "astra-web-pro-pt-mod-2",
        "mod2_title": "Módulo 2: Clima Dinâmico, Genômica 3D, E-Commerce Drop, OS Interativo e Publicação",
    },
}

LESSONS_ES: dict[int, dict] = {**LESSONS_ES_M1, **LESSONS_ES_M2}
LESSONS_PT: dict[int, dict] = {**LESSONS_PT_M1, **LESSONS_PT_M2}
LESSONS: dict[str, dict[int, dict]] = {"es": LESSONS_ES, "pt": LESSONS_PT}


def full_narration(lesson: dict) -> str:
    return "\n\n".join(ch["text"].strip() for ch in lesson["chapters"])


def word_count(text: str) -> int:
    return len(text.split())


def validate_specs(min_chapter_words: int = 125, max_chapter_words: int = 200, min_total_words: int = 980) -> dict:
    """Validate structure, slugs, chapter counts, word counts, URLs, and quizzes across all 20 lessons."""
    errors: list[str] = []
    stats: dict[str, dict[int, dict]] = {"es": {}, "pt": {}}

    for lang in ("es", "pt"):
        lessons = LESSONS[lang]
        if sorted(lessons.keys()) != list(range(1, 11)):
            errors.append(f"[{lang}] Missing lesson numbers: {sorted(lessons.keys())}")
            continue
        for num in range(1, 11):
            l = lessons[num]
            expected_slug = CANONICAL_DEMOS[num - 1]
            if l["demo_slug"] != expected_slug:
                errors.append(f"[{lang} L{num:02d}] demo_slug={l['demo_slug']} != {expected_slug}")
            if len(l["chapters"]) != 7:
                errors.append(f"[{lang} L{num:02d}] expected 7 chapters, got {len(l['chapters'])}")
            if len(l["quizzes"]) != 3:
                errors.append(f"[{lang} L{num:02d}] expected 3 quizzes, got {len(l['quizzes'])}")
            for fld in ("prompt_1", "prompt_2", "prompt_3_critique", "demo_url_live", "repo_url", "code_highlights"):
                if not l.get(fld):
                    errors.append(f"[{lang} L{num:02d}] missing field {fld}")

            ch_counts = [word_count(c["text"]) for c in l["chapters"]]
            tot = sum(ch_counts)
            for ci, wc in enumerate(ch_counts, 1):
                if wc < min_chapter_words or wc > max_chapter_words:
                    errors.append(f"[{lang} L{num:02d} ch{ci}] word count {wc} outside [{min_chapter_words}, {max_chapter_words}]")
            if tot < min_total_words:
                errors.append(f"[{lang} L{num:02d}] total words {tot} < {min_total_words}")

            est_sec = round(tot / 2.38 + 6 * 0.45 + 2.80 + 3.10)
            stats[lang][num] = {
                "demo_slug": l["demo_slug"],
                "chapter_words": ch_counts,
                "total_words": tot,
                "est_duration_sec": est_sec,
            }

    return {"ok": len(errors) == 0, "errors": errors, "stats": stats}


if __name__ == "__main__":
    res = validate_specs()
    print(json.dumps(res, ensure_ascii=False, indent=2))
    if not res["ok"]:
        sys.exit(1)
