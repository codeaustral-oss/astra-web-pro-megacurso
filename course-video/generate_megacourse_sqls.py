#!/opt/homebrew/opt/python@3.13/bin/python3.13
"""
Idempotent PostgreSQL Seed Generator (ES + PT-BR) for Aulas de IA Megacurso:
"Diseño Web y Productos Pro con GPT-6.3 Astra High" / "Design Web e Produtos Pro com GPT-6.3 Astra High".

Outputs:
- /Users/gerardo/Projects/aulasdeia/live/xvps/srv-aulasdeia/ops/content/20261212-diseno-web-y-productos-pro-con-astra-6-3-es.sql
- /Users/gerardo/Projects/aulasdeia/live/xvps/srv-aulasdeia/ops/content/20261212-design-web-e-produtos-pro-com-astra-6-3-pt.sql

Includes:
- Module 1 (Lessons 1-5) & Module 2 (Lessons 6-10)
- Exact probed MP4 durations (with realistic word-count estimate fallback before render)
- All 3 prompts per lesson (Prompt 1, Prompt 2, Prompt 3 Critique)
- Direct clickable Live Demo URL, GitHub Repo URL & impeccable Skill URL
- 3 deep multiple-choice quiz questions per lesson (idempotent upsert)
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

VIDEO_ROOT = Path("/Users/gerardo/Projects/astra-web-pro-megacurso/course-video")
AULAS_CONTENT = Path("/Users/gerardo/Projects/aulasdeia/live/xvps/srv-aulasdeia/ops/content")
FFPROBE = "/opt/homebrew/bin/ffprobe"

if str(VIDEO_ROOT) not in sys.path:
    sys.path.insert(0, str(VIDEO_ROOT))

import course_specs_mega as specs

OUTPUT_FILES = {
    "es": AULAS_CONTENT / "20261212-diseno-web-y-productos-pro-con-astra-6-3-es.sql",
    "pt": AULAS_CONTENT / "20261212-design-web-e-produtos-pro-com-astra-6-3-pt.sql",
}


def sq(s: str) -> str:
    return "'" + s.replace("'", "''") + "'"


def probe_duration_seconds(mp4: Path, fallback_words: int) -> tuple[int, bool]:
    """Return (duration_seconds, probed_from_mp4)."""
    if mp4.exists():
        out = subprocess.check_output(
            [
                FFPROBE, "-v", "error",
                "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1",
                str(mp4),
            ],
            text=True,
        ).strip()
        return int(round(float(out))), True
    est = int(round(fallback_words / 2.38 + 6 * 0.45 + 2.80 + 3.10))
    return max(420, est), False


def build_lesson_markdown(lang: str, lesson: dict, summary: str) -> str:
    is_pt = lang == "pt"
    hdr_links = "## Demo ao vivo, código e Skill" if is_pt else "## Demo en vivo, código y Skill"
    lbl_demo = "Abrir Demo Interativa ao Vivo" if is_pt else "Abrir Demo Interactiva en Vivo"
    lbl_repo = "Ver código-fonte e DESIGN.md no GitHub" if is_pt else "Ver código fuente y DESIGN.md en GitHub"
    lbl_skill = "Abrir Skill impeccable (SKILL.md) no GitHub" if is_pt else "Abrir Skill impeccable (SKILL.md) en GitHub"
    lbl_all_repo = "Repositório completo do Megacurso (10 projetos)" if is_pt else "Repositorio completo del Megacurso (10 proyectos)"

    hdr_prompts = "## Os 3 prompts usados na aula (GPT-6.3 Astra High)" if is_pt else "## Los 3 prompts usados en la clase (GPT-6.3 Astra High)"
    p1_lbl = "Prompt 1 — Mundo Visual, DESIGN.md e Arquitetura Base" if is_pt else "Prompt 1 — Mundo Visual, DESIGN.md y Arquitectura Base"
    p2_lbl = "Prompt 2 — Engenharia Interativa Profunda" if is_pt else "Prompt 2 — Ingeniería Interactiva Profunda"
    p3_lbl = "Prompt 3 — Crítica Visual, Polish e Adaptação Mobile (`impeccable`)" if is_pt else "Prompt 3 — Crítica Visual, Polish y Adaptación Móvil (`impeccable`)"

    hdr_code = "## Destaques técnicos do código" if is_pt else "## Claves técnicas del código"
    hdr_challenge = "## Desafio prático da aula" if is_pt else "## Reto práctico de la clase"

    code_bullets = "\n".join(
        f"- **`{hl['file']}` — {hl['title']}:** {hl['takeaway']}"
        for hl in lesson["code_highlights"]
    )
    palette_str = " · ".join(f"{name} (`{hx}`)" for name, hx in lesson["palette"])
    typo = lesson["typography"]
    meta_line = (
        f"**Modo `impeccable`:** `{lesson['mode']}` · **Tipografia:** {typo['display']} / {typo['body']} / {typo['mono']}\n"
        f"**Paleta:** {palette_str}"
        if is_pt
        else f"**Modo `impeccable`:** `{lesson['mode']}` · **Tipografía:** {typo['display']} / {typo['body']} / {typo['mono']}\n"
        f"**Paleta:** {palette_str}"
    )

    return f"""{summary}

{meta_line}

{hdr_links}

- [{lbl_demo}]({lesson['demo_url_live']})
- [{lbl_repo}]({lesson['repo_url']})
- [{lbl_skill}]({lesson['skill_url']})
- [{lbl_all_repo}]({specs.REPO_ROOT_URL})

{hdr_prompts}

**{p1_lbl}**

```text
{lesson['prompt_1']}
```

**{p2_lbl}**

```text
{lesson['prompt_2']}
```

**{p3_lbl}**

```text
{lesson['prompt_3_critique']}
```

{hdr_code}

{code_bullets}

{hdr_challenge}

{lesson['student_challenge']}
"""


def build_sql(lang: str) -> tuple[str, dict]:
    meta = specs.COURSE_META[lang]
    lessons = specs.LESSONS[lang]
    is_pt = lang == "pt"
    pub_ts = "2026-12-12T20:00:00Z"
    up_dir = VIDEO_ROOT / f"web-upload-{lang}"

    preview_url = (
        f"https://aulasdeia.com{meta['cdn_prefix']}/{meta['file_prefix']}-01.mp4"
        if is_pt
        else f"{meta['cdn_prefix']}/{meta['file_prefix']}-01.mp4"
    )

    lines = [
        f"-- Megacurso Idempotent Seed: {meta['title']} ({lang.upper()})",
        "BEGIN;",
        "",
    ]

    if is_pt:
        lines.append(
            f"""INSERT INTO courses (id, slug, title, description, cover_image_url, status, published_at, preview_video_url, workload_hours, created_at, updated_at)
VALUES ({sq(meta['id'])}, {sq(meta['slug'])}, {sq(meta['title'])}, {sq(meta['description'])}, {sq(meta['cover_url'])}, 'published', {sq(pub_ts)}, {sq(preview_url)}, 8, {sq(pub_ts)}, NOW())
ON CONFLICT (slug) DO UPDATE SET
  title = EXCLUDED.title, description = EXCLUDED.description, cover_image_url = EXCLUDED.cover_image_url,
  status = 'published', preview_video_url = EXCLUDED.preview_video_url, workload_hours = EXCLUDED.workload_hours, updated_at = NOW();"""
        )
    else:
        lines.append(
            f"""INSERT INTO courses (id, slug, title, description, cover_image_url, status, published_at, preview_video_url, is_free, created_at, updated_at)
VALUES ({sq(meta['id'])}, {sq(meta['slug'])}, {sq(meta['title'])}, {sq(meta['description'])}, {sq(meta['cover_url'])}, 'published', {sq(pub_ts)}, {sq(preview_url)}, false, {sq(pub_ts)}, NOW())
ON CONFLICT (slug) DO UPDATE SET
  title = EXCLUDED.title, description = EXCLUDED.description, cover_image_url = EXCLUDED.cover_image_url,
  status = 'published', preview_video_url = EXCLUDED.preview_video_url, is_free = EXCLUDED.is_free, updated_at = NOW();"""
        )

    lines.append(
        f"""
INSERT INTO modules (id, course_id, title, order_index, created_at)
VALUES
  ({sq(meta['mod1_id'])}, (SELECT id FROM courses WHERE slug = {sq(meta['slug'])}), {sq(meta['mod1_title'])}, 1, {sq(pub_ts)}),
  ({sq(meta['mod2_id'])}, (SELECT id FROM courses WHERE slug = {sq(meta['slug'])}), {sq(meta['mod2_title'])}, 2, {sq(pub_ts)})
ON CONFLICT (id) DO UPDATE SET title = EXCLUDED.title, order_index = EXCLUDED.order_index;
"""
    )

    video_col = "video_hls_url" if is_pt else "video_url"
    probed_count = 0
    total_dur_s = 0
    quiz_q_total = 0

    for num in range(1, 11):
        l = lessons[num]
        lid = f"{meta['id_prefix']}-{num:02d}"
        mod_id = meta["mod1_id"] if num <= 5 else meta["mod2_id"]
        order_idx = num if num <= 5 else num - 5
        is_preview = "true" if num == 1 else "false"
        vid_file = up_dir / f"{meta['file_prefix']}-{num:02d}.mp4"

        tot_words = sum(len(c["text"].split()) for c in l["chapters"])
        dur_s, was_probed = probe_duration_seconds(vid_file, tot_words)
        if was_probed:
            probed_count += 1
        total_dur_s += dur_s

        vid_url = f"{meta['cdn_prefix']}/{meta['file_prefix']}-{num:02d}.mp4"

        sents = re.split(r"(?<=[.!?])\s+", l["chapters"][0]["text"].strip())
        summary = sents[0].strip()
        if len(summary) < 95 and len(sents) > 1:
            summary = f"{sents[0].strip()} {sents[1].strip()}"

        content_md = build_lesson_markdown(lang, l, summary)

        lines.append(
            f"""INSERT INTO lessons (id, module_id, slug, title, summary, {video_col}, duration_seconds, order_index, is_preview, content, created_at, updated_at)
VALUES ({sq(lid)}, {sq(mod_id)}, {sq(l['slug'])}, {sq(l['title'])}, {sq(summary)}, {sq(vid_url)}, {dur_s}, {order_idx}, {is_preview}, {sq(content_md)}, {sq(pub_ts)}, NOW())
ON CONFLICT (id) DO UPDATE SET
  module_id = EXCLUDED.module_id, slug = EXCLUDED.slug, title = EXCLUDED.title,
  summary = EXCLUDED.summary, {video_col} = EXCLUDED.{video_col},
  duration_seconds = EXCLUDED.duration_seconds, order_index = EXCLUDED.order_index,
  is_preview = EXCLUDED.is_preview, content = EXCLUDED.content, updated_at = NOW();
"""
        )

        qid = f"quiz-{lid}"
        q_title = f"Quiz · {l['title']}"
        q_desc = (
            f"Confirme que você domina a arquitetura, o design e o código da Aula {num:02d}."
            if is_pt
            else f"Comprueba que dominas la arquitectura, el diseño y el código de la Clase {num:02d}."
        )
        lines.append(
            f"""INSERT INTO lesson_quizzes (id, lesson_id, title, description, pass_threshold_pct, gates_next_lesson, max_attempts, locale, active, created_at, updated_at)
SELECT {sq(qid)}, {sq(lid)}, {sq(q_title)}, {sq(q_desc)}, 70, false, 3, {sq(lang)}, true, NOW(), NOW()
WHERE EXISTS (SELECT 1 FROM lessons WHERE id = {sq(lid)})
ON CONFLICT (lesson_id) DO UPDATE SET title = EXCLUDED.title, description = EXCLUDED.description, active = true, updated_at = NOW();
DELETE FROM lesson_quiz_questions WHERE quiz_id = (SELECT id FROM lesson_quizzes WHERE lesson_id = {sq(lid)});"""
        )

        for qi, (qp, qexp, choices) in enumerate(l["quizzes"], 1):
            quiz_q_total += 1
            qqid = f"{qid}-q{qi}"
            lines.append(
                f"INSERT INTO lesson_quiz_questions (id, quiz_id, kind, prompt, explanation, order_idx, points, created_at) "
                f"SELECT {sq(qqid)}, id, 'multiple_choice', {sq(qp)}, {sq(qexp)}, {qi}, 1, NOW() "
                f"FROM lesson_quizzes WHERE lesson_id = {sq(lid)};"
            )
            for ci, ch in enumerate(choices, 1):
                is_ok = "true" if ci == 1 else "false"
                lines.append(
                    f"INSERT INTO lesson_quiz_choices (id, question_id, label, is_correct, order_idx) "
                    f"SELECT {sq(f'{qqid}-c{ci}')}, {sq(qqid)}, {sq(ch)}, {is_ok}, {ci} "
                    f"WHERE EXISTS (SELECT 1 FROM lesson_quiz_questions WHERE id = {sq(qqid)});"
                )
        lines.append("")

    lines.append("COMMIT;")
    sql_text = "\n".join(lines) + "\n"
    stats = {
        "lang": lang,
        "course_slug": meta["slug"],
        "output_path": str(OUTPUT_FILES[lang]),
        "lessons": 10,
        "modules": 2,
        "quiz_questions": quiz_q_total,
        "probed_mp4s": probed_count,
        "total_duration_seconds": total_dur_s,
        "sql_bytes": len(sql_text.encode("utf-8")),
    }
    return sql_text, stats


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate idempotent ES & PT PostgreSQL seeds for Astra Web Pro Megacurso")
    ap.add_argument("--dry-run", action="store_true", help="Build and validate both SQL seeds in memory without writing to ops/content/")
    args = ap.parse_args()

    spec_res = specs.validate_specs()
    if not spec_res["ok"]:
        raise SystemExit(f"Specs validation failed: {spec_res['errors']}")

    report = []
    for lang in ("es", "pt"):
        sql_text, st = build_sql(lang)
        # Basic SQL structural assertions
        assert sql_text.startswith("-- Megacurso Idempotent Seed:")
        assert "BEGIN;" in sql_text and sql_text.strip().endswith("COMMIT;")
        assert sql_text.count("INSERT INTO lessons ") == 10
        assert sql_text.count("INSERT INTO lesson_quizzes ") == 10
        assert sql_text.count("INSERT INTO lesson_quiz_questions ") == 30
        assert sql_text.count("INSERT INTO lesson_quiz_choices ") == 120
        assert "https://aulasdeia.com/demos/astra-web-pro/01-casa-brava/index.html" in sql_text
        assert "https://aulasdeia.com/demos/astra-web-pro/10-solaris-festival/index.html" in sql_text
        assert "https://github.com/codeaustral-oss/astra-web-pro-megacurso/tree/main/skills/impeccable" in sql_text

        if not args.dry_run:
            out_path = OUTPUT_FILES[lang]
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(sql_text, encoding="utf-8")
            st["written"] = True
        else:
            st["written"] = False
        report.append(st)

    print(json.dumps({"ok": True, "dry_run": args.dry_run, "seeds": report}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
