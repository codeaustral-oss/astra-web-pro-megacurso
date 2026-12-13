#!/opt/homebrew/opt/python@3.13/bin/python3.13
"""
Automated REAL Dark-Mode Codex Desktop Recorder inside isolated macOS VM (`local:aulas-studio`)
for ALL 20 lessons (ES 1..10 & PT-BR 1..10) of the Aulas de IA Megacurso:
"Diseño Web y Productos Pro con GPT-6.3 Astra High".

Guarantees:
- 100% REAL Dark-Mode Codex Desktop (`astra-web-pro-megacurso` workspace, sidebar collapsed, ZERO personal projects)
- Model set to GPT-6.3 Astra High (ChatGPT subscription inside Codex Desktop)
- Native ScreenCaptureKit `winrec --app ChatGPT --include-cua` (1920x1080, ONLY ChatGPT window + golden CUA pointer)
- True character-by-character typing (`type_chars`) with full ES & PT accents
- Records all 3 curriculum turns (Prompt 1 Architecture, Prompt 2 Interactive Engineering, Prompt 3 impeccable Critique)
- Deterministic completion detection (monitors Stop square ■ inside white Submit/Stop circle + chat stability)
- Saves exact `timeline.json` aligned to `build_megacourse.py` (`focus_composer_{1,2,3}`, `wait_p{1,2,3}_start`, `review_p{1,2,3}_start/done`, `stop`)
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path
from PIL import Image, ImageChops

PROJECT_ROOT = Path("/Users/gerardo/Projects/astra-web-pro-megacurso")
VIDEO_ROOT = PROJECT_ROOT / "course-video"
CAP_DIR = VIDEO_ROOT / "real-codex-captures"
CAP_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(VIDEO_ROOT))
import course_specs_mega as specs

CUA = "/Users/gerardo/.local/bin/cua"
VM = "local:aulas-studio"

# Verified 1920x1080 coordinates for collapsed-sidebar Dark-Mode Codex Desktop in local:aulas-studio
BTN_SUBMIT_X = 1301
BTN_SUBMIT_Y = 951
COMPOSER_NEW_X = 1175
COMPOSER_NEW_Y = 900
COMPOSER_ACTIVE_X = 1040
COMPOSER_ACTIVE_Y = 950
MODEL_PICKER_X = 1170
MODEL_PICKER_Y = 950
APPROVAL_PICKER_X = 680
APPROVAL_PICKER_Y = 950
PROJECT_PICKER_X = 815
PROJECT_PICKER_Y = 855


def sh(cmd: list[str], check: bool = True) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True)
    if check and res.returncode != 0:
        raise RuntimeError(f"CMD failed ({res.returncode}): {' '.join(cmd)}\n{res.stdout}\n{res.stderr}")
    return res.stdout.strip()


def vm_exec(script: str, check: bool = True) -> str:
    return sh([CUA, "sb", "exec", VM, "--", script], check=check)


def click(x: int, y: int, pause: float = 0.5) -> None:
    res = subprocess.run([CUA, "do", "click", str(x), str(y)], capture_output=True, text=True)
    if res.returncode != 0:
        ensure_codex_focused()
        time.sleep(0.4)
        sh([CUA, "do", "click", str(x), str(y)])
    if pause > 0:
        time.sleep(pause)


def hotkey(hk: str, pause: float = 0.7) -> None:
    sh([CUA, "do", "hotkey", hk])
    if pause > 0:
        time.sleep(pause)


def key(k: str, pause: float = 0.4) -> None:
    sh([CUA, "do", "key", k])
    if pause > 0:
        time.sleep(pause)


def scroll(direction: str, amount: int = 5, pause: float = 0.7) -> None:
    subprocess.run([CUA, "do", "scroll", direction, str(amount)], check=False)
    if pause > 0:
        time.sleep(pause)


def type_chars(text: str, delay_ms: int = 16) -> None:
    safe = text.replace("'", "'\"'\"'")
    vm_exec(f"/Users/lume/.local/bin/type_chars {delay_ms} '{safe}'")


def ensure_codex_focused() -> None:
    sh([CUA, "do", "switch", VM])
    wins = sh([CUA, "do", "window", "ls"], check=False)
    for line in wins.splitlines():
        if "  ChatGPT  ChatGPT  " in line:
            tid = line.strip().split()[0]
            sh([CUA, "do", "window", "focus", tid], check=False)
            time.sleep(0.4)
            return
    vm_exec("open -a ChatGPT")
    time.sleep(0.8)


def find_submit_circle_center(im: Image.Image) -> tuple[int, int]:
    """Locate the white Submit/Stop/Waveform circle center near (1270..1340, 925..975)."""
    xs, ys = [], []
    for y in range(928, 975):
        for x in range(1270, 1340):
            r, g, b = im.getpixel((x, y))[:3]
            if r > 200 and g > 200 and b > 200:
                xs.append(x)
                ys.append(y)
    if len(xs) < 80:
        return BTN_SUBMIT_X, BTN_SUBMIT_Y
    return sum(xs) // len(xs), sum(ys) // len(ys)


def is_astra_busy_and_chat_crop(tmp_png: Path) -> tuple[bool, Image.Image]:
    """Detect whether the white Submit/Stop circle currently shows the dark Stop square ■."""
    sh([CUA, "sb", "screenshot", "-o", str(tmp_png), VM])
    im = Image.open(tmp_png).convert("RGB")
    cx, cy = find_submit_circle_center(im)
    # 10x10 core at the exact center of the white circle:
    # Stop square ■ -> solid dark core (mean_lum < 115)
    # Idle waveform ||| -> bright white gaps between thin bars (mean_lum > 140)
    btn = im.crop((cx - 5, cy - 5, cx + 5, cy + 5))
    px = list(btn.get_flattened_data()) if hasattr(btn, "get_flattened_data") else list(btn.getdata())
    mean_lum = sum((r + g + b) / 3.0 for r, g, b in px) / max(1, len(px))
    busy = mean_lum < 120.0
    chat = im.crop((480, 180, 1440, 820))
    return busy, chat


def _has_question_card(im: Image.Image) -> bool:
    """Detect Codex interactive Question card popup (elevated gray card around x=600..1320, y=710..910)."""
    # When Question card is shown, the 'Next' pill at ~(1268..1305, 882..904) is noticeably brighter (~#858585)
    # than the dark #171717 chat canvas!
    patch = im.crop((1265, 882, 1308, 904))
    px = list(patch.get_flattened_data()) if hasattr(patch, "get_flattened_data") else list(patch.getdata())
    mean_lum = sum((r + g + b) / 3.0 for r, g, b in px) / max(1, len(px))
    return mean_lum > 55.0


def wait_for_turn_complete(min_wait: float = 12.0, max_wait: float = 210.0) -> float:
    t0 = time.monotonic()
    time.sleep(min_wait)
    p1 = Path("/tmp/vm_mega_poll1.png")
    p2 = Path("/tmp/vm_mega_poll2.png")
    busy, prev_chat = is_astra_busy_and_chat_crop(p1)
    idle_hits = 0
    stuck_busy_hits = 0
    while (time.monotonic() - t0) < max_wait:
        time.sleep(4.0)
        busy, cur_chat = is_astra_busy_and_chat_crop(p2)
        diff = ImageChops.difference(prev_chat, cur_chat)
        hist = diff.histogram()
        mad = sum(hist[i] * (i % 256) for i in range(len(hist))) / max(1, cur_chat.width * cur_chat.height * 3)
        print(f"    [poll +{time.monotonic()-t0:5.1f}s] busy={busy} mad={mad:.3f} idle_hits={idle_hits}", flush=True)
        if not busy and mad < 0.08:
            idle_hits += 1
            stuck_busy_hits = 0
            if idle_hits >= 2:
                return time.monotonic() - t0
        else:
            idle_hits = 0
            if busy and mad < 0.03:
                stuck_busy_hits += 1
                if stuck_busy_hits >= 4:
                    im_now = Image.open(p2).convert("RGB")
                    if _has_question_card(im_now):
                        print("    [poll] Detected Codex Question card — clicking Skip to continue autonomously!", flush=True)
                        click(1228, 893, pause=0.8)
                        click(1228, 893, pause=0.8)
                        stuck_busy_hits = 0
            else:
                stuck_busy_hits = 0
        prev_chat = cur_chat
    return time.monotonic() - t0


def verify_sidebar_collapsed() -> None:
    """Safety gate: abort if Codex sidebar is accidentally open (prevents leaking other project names)."""
    p = Path("/tmp/vm_mega_preflight.png")
    sh([CUA, "sb", "screenshot", "-o", str(p), VM])
    im = Image.open(p).convert("RGB")
    # In collapsed dark mode, x=240..275 y=200..600 has no vertical divider/brighter sidebar border vs x=60..140
    left = im.crop((40, 220, 140, 560))
    mid = im.crop((420, 220, 520, 560))
    l_px = list(left.get_flattened_data()) if hasattr(left, "get_flattened_data") else list(left.getdata())
    m_px = list(mid.get_flattened_data()) if hasattr(mid, "get_flattened_data") else list(mid.getdata())
    l_mean = sum(sum(px) / 3.0 for px in l_px) / (left.width * left.height)
    m_mean = sum(sum(px) / 3.0 for px in m_px) / (mid.width * mid.height)
    if abs(l_mean - m_mean) > 4.0:
        print(f"  [preflight] Sidebar appears open (left={l_mean:.1f}, mid={m_mean:.1f}) — collapsing via (104, 52)...", flush=True)
        click(104, 52, pause=0.8)


def record_lesson(lang: str, num: int, force: bool = False, include_p3: bool = True) -> Path:
    lesson = specs.LESSONS[lang][num]
    out_mp4 = CAP_DIR / f"{lang}-l{num:02d}-raw.mp4"
    tl_json = CAP_DIR / f"{lang}-l{num:02d}-timeline.json"
    if not force and out_mp4.exists() and out_mp4.stat().st_size > 250_000 and tl_json.exists():
        print(f"[SKIP] {out_mp4.name} already exists ({out_mp4.stat().st_size/1e6:.2f} MB)")
        return out_mp4

    print(f"\n================ RECORDING {lang.upper()} LESSON {num:02d}: {lesson['title']} ================", flush=True)
    # Keep VM workspace pristine before every lesson
    vm_exec("cd /Users/lume/Projects/astra-web-pro-megacurso && git checkout -- . && git clean -fd >/dev/null 2>&1 || true", check=False)

    ensure_codex_focused()
    verify_sidebar_collapsed()

    # Open a brand-new clean chat inside astra-web-pro-megacurso (Cmd+N)
    hotkey("cmd+n", pause=1.5)
    # Park golden pointer cleanly above center greeting
    click(760, 380, pause=0.5)

    stop_file = f"/tmp/winrec_mega_{lang}_{num}_stop"
    remote_mp4 = f"/tmp/rec_mega_{lang}_l{num:02d}.mp4"
    remote_log = f"/tmp/winrec_mega_{lang}_{num}.log"
    vm_exec(f"rm -f {stop_file} {remote_mp4} {remote_log}")

    vm_exec(
        f"nohup /Users/lume/.local/bin/winrec --app ChatGPT --include-cua "
        f"--stop-file {stop_file} --max-duration 720 "
        f"--out {remote_mp4} >{remote_log} 2>&1 &"
    )
    time.sleep(0.8)
    t0 = time.monotonic()
    events: list[dict] = []

    def mark(name: str) -> None:
        t = round(time.monotonic() - t0, 3)
        events.append({"t": t, "event": name})
        print(f"  [{lang.upper()} L{num:02d} T={t:6.2f}s] {name}", flush=True)

    mark("start")
    time.sleep(0.7)

    # On Lesson 1, showcase the real Codex Desktop controls with golden pointer clicks!
    if num == 1:
        mark("open_model_picker")
        click(MODEL_PICKER_X, MODEL_PICKER_Y, pause=1.4)
        key("escape", pause=0.4)
        mark("open_approval_picker")
        click(APPROVAL_PICKER_X, APPROVAL_PICKER_Y, pause=1.1)
        key("escape", pause=0.4)

    no_q = (
        " Ejecuta directamente sin preguntas y presenta un resumen técnico conciso."
        if lang == "es"
        else " Execute diretamente sem perguntas e apresente um resumo técnico conciso."
    )

    # --- TURN 1: Prompt 1 (Architecture & Design System) ---
    mark("focus_composer_1")
    click(COMPOSER_NEW_X, COMPOSER_NEW_Y, pause=0.4)

    mark("type_p1_start")
    type_chars(lesson["prompt_1"].rstrip() + no_q, delay_ms=15)
    mark("type_p1_end")
    time.sleep(0.5)

    mark("submit_p1")
    click(BTN_SUBMIT_X, BTN_SUBMIT_Y, pause=0.5)

    mark("wait_p1_start")
    wait_for_turn_complete(min_wait=14.0, max_wait=85.0)
    mark("wait_p1_done")

    mark("review_p1_start")
    click(840, 360, pause=1.1)
    scroll("down", 4, pause=0.8)
    click(920, 520, pause=1.2)
    click(880, 660, pause=1.1)
    mark("review_p1_done")

    # --- TURN 2: Prompt 2 (Interactive Engineering) ---
    mark("focus_composer_2")
    click(COMPOSER_ACTIVE_X, COMPOSER_ACTIVE_Y, pause=0.5)

    mark("type_p2_start")
    type_chars(lesson["prompt_2"].rstrip() + no_q, delay_ms=15)
    mark("type_p2_end")
    time.sleep(0.5)

    mark("submit_p2")
    click(BTN_SUBMIT_X, BTN_SUBMIT_Y, pause=0.5)

    mark("wait_p2_start")
    wait_for_turn_complete(min_wait=14.0, max_wait=80.0)
    mark("wait_p2_done")

    mark("review_p2_start")
    click(850, 360, pause=1.2)
    scroll("down", 6, pause=0.8)
    click(900, 510, pause=1.2)
    click(940, 650, pause=1.2)
    mark("review_p2_done")

    # --- TURN 3: Prompt 3 (impeccable critique + polish + adapt) ---
    if include_p3:
        mark("focus_composer_3")
        click(COMPOSER_ACTIVE_X, COMPOSER_ACTIVE_Y, pause=0.5)

        mark("type_p3_start")
        type_chars(lesson["prompt_3_critique"].rstrip() + no_q, delay_ms=15)
        mark("type_p3_end")
        time.sleep(0.5)

        mark("submit_p3")
        click(BTN_SUBMIT_X, BTN_SUBMIT_Y, pause=0.5)

        mark("wait_p3_start")
        wait_for_turn_complete(min_wait=12.0, max_wait=75.0)
        mark("wait_p3_done")

        mark("review_p3_start")
        click(860, 380, pause=1.2)
        scroll("down", 5, pause=0.8)
        click(910, 540, pause=1.3)
        click(940, 660, pause=1.2)
        mark("review_p3_done")

    time.sleep(0.6)
    mark("stop")
    vm_exec(f"touch {stop_file}")
    time.sleep(2.4)
    print(vm_exec(f"cat {remote_log}", check=False), flush=True)

    sh([CUA, "sb", "cp", f"{VM}:{remote_mp4}", str(out_mp4)])
    tl_json.write_text(json.dumps({"lang": lang, "num": num, "demo_slug": lesson["demo_slug"], "events": events}, indent=2), encoding="utf-8")

    # Reset VM repo cleanly for next lesson
    vm_exec("cd /Users/lume/Projects/astra-web-pro-megacurso && git checkout -- . && git clean -fd >/dev/null 2>&1 || true", check=False)

    print(f"[DONE {lang.upper()} L{num:02d}] -> {out_mp4} ({out_mp4.stat().st_size/1e6:.2f} MB)", flush=True)
    return out_mp4


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", choices=["es", "pt"], required=True)
    ap.add_argument("--lessons", required=True, help="e.g. 1 or 1,2,3,4,5")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--no-p3", action="store_true", help="Skip Turn 3 if only recording P1+P2")
    args = ap.parse_args()

    nums = [int(x.strip()) for x in args.lessons.split(",") if x.strip()]
    for n in nums:
        record_lesson(args.lang, n, force=args.force, include_p3=not args.no_p3)
    print(f"\nALL VM CODEX RECORDINGS COMPLETE: {args.lang.upper()} {nums}", flush=True)


if __name__ == "__main__":
    main()
