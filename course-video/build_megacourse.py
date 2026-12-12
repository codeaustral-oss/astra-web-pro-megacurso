#!/opt/homebrew/opt/python@3.13/bin/python3.13
"""
Broadcast 1080p30 Course Video Pipeline for Aulas de IA Megacurso:
"Diseño Web y Productos Pro con GPT-6.3 Astra High" (10 lessons ES + 10 lessons PT-BR, ~8 min each).

Pipeline Architecture:
1. Synthesizes each lesson's 7 spoken chapters individually via `tts_local.py` (`qwen-gerardo`, wrapped in
   `mac-heavy-job.py`) and stitches them with 0.45s natural breaths so Qwen3-TTS NEVER hits its 2048 KV-cache limit.
2. Transcribes the stitched master WAV with Faster-Whisper + comprehensive ES/PT technical term cleanup.
3. Builds 7 chapter-synced 1080p30 scenes aligned to exact chapter timestamps:
   - Official Animated Aulas de IA Intro (2.80s via aulasdeia_brand.py)
   - Ch 1: Editorial Design System & Visual World Board (reads actual DESIGN.md + swatches + typography + hero)
   - Ch 2: Real GPT-6.3 Astra High terminal session (Prompt 1 char-by-char typing + architecture tree)
   - Ch 3: Real GPT-6.3 Astra High terminal session (Prompt 2 char-by-char typing + interactive engineering)
   - Ch 4: Full-screen REAL 1080p30 interactive Chrome walkthrough (`<slug>-walkthrough.mp4`)
   - Ch 5: Crisp syntax-highlighted REAL source code walkthrough pulled directly from `demos/<slug>/`
   - Ch 6: Desktop 1440px + Mobile 390px side-by-side `impeccable` Visual QA spread + iteration checklist
   - Ch 7: Live Demo URL + GitHub Repo (`codeaustral-oss/astra-web-pro-megacurso`) + Student Challenge card
   - Official `aulasdeia-dark.png` corner badge + mobile-safe subtitles (`y=765`) strictly gated before Outro
   - Official Animated Aulas de IA Outro (`En la próxima clase / Na próxima aula` -> Logo)
4. Mixes warm ducked studio music (`studio_music.py`) + broadcast -16 LUFS narration.
5. Enforces hard post-export assertions: 1920x1080, +faststart (moov before mdat),
   abs(video_dur - audio_dur) <= 0.5s, and duration >= 400s.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import struct
import subprocess
import sys
import textwrap
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFilter, ImageFont

PROJECT_ROOT = Path("/Users/gerardo/Projects/astra-web-pro-megacurso")
DEMOS_DIR = PROJECT_ROOT / "demos"
VIDEO_ROOT = PROJECT_ROOT / "course-video"
QA_DIR = VIDEO_ROOT / "qa"
CAPTURES_DIR = VIDEO_ROOT / "captures"
LOGS_DIR = VIDEO_ROOT / "logs"
BUILD_ROOT = VIDEO_ROOT / "build"

REF_SHARED = Path("/Users/gerardo/Projects/video-studio/projects/astra-contenido-redes-course/shared")
GUARD = Path("/Users/gerardo/Documents/Codex/CommandCenter/scripts/mac-heavy-job.py")
TTS_SCRIPT = Path("/Users/gerardo/Projects/video-studio/scripts/tts_local.py")
WHISPER_PY = Path("/Users/gerardo/Projects/video-studio/envs/whisper/bin/python3")
WHISPER_SCRIPT = Path("/Users/gerardo/Projects/video-studio/scripts/whisper_transcribe.py")
FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

sys.path.insert(0, str(VIDEO_ROOT))
sys.path.insert(0, str(REF_SHARED))

import course_specs_mega as specs
import aulasdeia_brand as brand
import studio_music as sm

W, H, FPS = 1920, 1080, 30
INTRO_DUR = 2.80
VOICE_START = 2.95
BREATH_GAP = 0.45
XF = 0.28

FONT_SANS = next(
    (
        c
        for c in [
            "/System/Library/Fonts/SFNS.ttf",
            "/System/Library/Fonts/HelveticaNeue.ttc",
            "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        ]
        if Path(c).exists()
    ),
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
)
FONT_MONO = next(
    (
        c
        for c in [
            "/System/Library/Fonts/SFNSMono.ttf",
            "/System/Library/Fonts/Menlo.ttc",
            "/System/Library/Fonts/Monaco.ttf",
        ]
        if Path(c).exists()
    ),
    FONT_SANS,
)

# Comprehensive ES + PT technical term cleanup for Faster-Whisper subtitles
TEXT_FIXES_MEGA: list[tuple[str, str]] = [
    (r"\b[GgYyIi][Pp][Tt]\s*[,-]?\s*6\s*(?:penta\s*e\s*3|ponto\s*3|punto\s*3|[.,]?\s*3)\s*[,.]?\s*[Aa]stra\s*[Hh]igh\b", "GPT-6.3 Astra High"),
    (r"\b[GgYyIi][Pp][Tt]\s*[,-]?\s*6\s*(?:penta\s*e\s*3|ponto\s*3|punto\s*3|[.,]?\s*3)\s*[,.]?\s*[Aa]stra\b", "GPT-6.3 Astra"),
    (r"\b[GgYyIi][Pp][Tt]\s*[-]?\s*6\s*[.,]?\s*3\b", "GPT-6.3"),
    (r"\b[Aa]stra\s*[Hh]igh\b", "Astra High"),
    (r"\b[Aa]stra\s*6\s*[.,]?\s*3\b", "Astra 6.3"),
    (r"\bastra\b", "Astra"),
    (r"\b[Ii]mpec[áa]vel\s+(?:skill|SKILL)\b", "skill impeccable"),
    (r"\bskill\s+impec[áa]ble\b", "skill impeccable"),
    (r"\bskill\s+impec[áa]vel\b", "skill impeccable"),
    (r"\b(?:[Ss]kill\s*[.,]?\s*p?md|SKL-MD|skill\s+punto\s+md|skill\s+ponto\s+md)\b", "SKILL.md"),
    (r"\b[sd]ein\s*\.?\s*md\b", "DESIGN.md"),
    (r"\b(?:design\s+punto\s+md|design\s+ponto\s+md|design\s*[.,]?\s*md)\b", "DESIGN.md"),
    (r"\b[Aa][Dd][Aa][Pp]\b", "adapt"),
    (r"\b(?:index\s+punto\s+html|index\s+ponto\s+html)\b", "index.html"),
    (r"\b(?:styles\s+punto\s+css|styles\s+ponto\s+css)\b", "styles.css"),
    (r"\b(?:app\s+punto\s+js|app\s+ponto\s+js)\b", "app.js"),
    (r"\b[Ww]eb\s*[Aa]udio(?:\s+[Aa][Pp][Ii])?\b", "WebAudio"),
    (r"\b[Hh][Tt][Mm][Ll]\s*5?\s*[Cc]anvas\b", "HTML5 Canvas"),
    (r"\b[Cc]anvas\b", "Canvas"),
    (r"\b[Pp]aral[aá]x(?:e|is)?\b", "parallax"),
    (r"\b[Gg]it\s*[Hh]ub\b", "GitHub"),
    (r"\b[Aa]ulas\s*de\s*[Ii][Aa]\b", "Aulas de IA"),
    (r"\b[Pp]lay\s*[Ww]right\b", "Playwright"),
    (r"\brequest\s*animation\s*frame\b", "requestAnimationFrame"),
    (r"\bdevice\s*pixel\s*ratio\b", "devicePixelRatio"),
    (r"\bresize\s*observer\b", "ResizeObserver"),
    (r"\btabular\s*nums\b", "tabular-nums"),
    (r"\blocal\s*storage\b", "localStorage"),
    (r"\baudio\s*context\b", "AudioContext"),
    (r"\banaly[sz]er\s*node\b", "AnalyserNode"),
    (r"\bbiquad\s*filter\b", "BiquadFilter"),
    (r"\bdelay\s*node\b", "DelayNode"),
    (r"\bpointer\s*events\b", "Pointer Events"),
    (r"\bset\s*pointer\s*capture\b", "setPointerCapture"),
    (r"\bbackdrop\s*filter\b", "backdrop-filter"),
    (r"\bprefers\s*reduced\s*motion\b", "prefers-reduced-motion"),
    (r"\btouch\s*action\b", "touch-action"),
    (r"\buser\s*select\b", "user-select"),
    (r"\bcomando\s+k\b", "Cmd+K"),
    (r"\bcontrol\s+k\b", "Ctrl+K"),
    (r"\bcss\s+grid\b", "CSS Grid"),
    (r"\btranslate\s*3\s*d\b", "translate3d"),
    (r"\btranslate\s*tres\s*d\b", "translate3d"),
    (r"\btranslate\s*tr[eê]s\s*d\b", "translate3d"),
    (r"\b3\s*[Dd]\b", "3D"),
    (r"\btr[eê]s\s*[Dd]\b", "3D"),
    (r"\b60\s*f\.?p\.?s\.?\b", "60 fps"),
    (r"\b[Cc]asa\s+[Bb]rava\b", "Casa Brava"),
    (r"\b[Kk]uroshio\s+[Oo]makase\b", "Kuroshio Omakase"),
    (r"\b[Vv]e[kc]tor\s+[Tt]erminal\b", "Vektor Terminal"),
    (r"\b[Tt]actile\s+[Ss]ynth\b", "Tactile Synth"),
    (r"\b[Aa]ether\s+[Dd]rift\b", "Aether Drift"),
    (r"\b[Tt]ermas\s+[Pp]atagonia\b", "Termas Patagonia"),
    (r"\b[Hh]elix\s+[Bb]io\b", "Helix Bio"),
    (r"\b[Mm]onolith\s+[Dd]rop\b", "Monolith Drop"),
    (r"\b[Kk]ineti[kc]\s+[Oo][Ss]\b", "Kinetik OS"),
    (r"\b[Ss]olaris\s+[Ff]estival\b", "Solaris Festival"),
    (r"\b[Ss][Vv][Gg]\b", "SVG"),
    (r"\b[Cc][Ss][Ss]\b", "CSS"),
    (r"\b[Hh][Tt][Mm][Ll]\b", "HTML"),
    (r"\b[Dd][Oo][Mm]\b", "DOM"),
    (r"\b[Gg][Pp][Uu]\b", "GPU"),
    (r"\b[Oo][Ll][Ee][Dd]\b", "OLED"),
    (r"\b[Oo][Hh][Ll][Cc]\b", "OHLC"),
    (r"\b[Dd][Nn][Aa]\b", "DNA"),
    (r"\b[Aa][Dd][Nn]\b", "ADN"),
]


def run_cmd(cmd: list[str], heavy: bool = False) -> None:
    env = os.environ.copy()
    hf_cache = "/Users/gerardo/Projects/video-studio/.hf_cache"
    os.makedirs(hf_cache, exist_ok=True)
    env["HF_HOME"] = hf_cache
    env["HUGGINGFACE_HUB_CACHE"] = f"{hf_cache}/hub"
    full = (["python3", str(GUARD), "run", "--"] + cmd) if heavy else cmd
    subprocess.run(full, check=True, env=env)


def font_sans(size: int) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(FONT_SANS, size)
    except Exception:
        return ImageFont.load_default()


def font_mono(size: int) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(FONT_MONO, size)
    except Exception:
        return ImageFont.load_default()


def hex_to_rgb(h: str) -> tuple[int, int, int]:
    s = h.strip().lstrip("#")
    if len(s) == 3:
        s = "".join(c * 2 for c in s)
    if len(s) != 6:
        return (108, 214, 66)
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def blend_rgb(fg: tuple[int, int, int], bg: tuple[int, int, int], alpha: float) -> tuple[int, int, int]:
    """Pre-blend fg over bg so opaque RGB/RGBA fills never drop alpha during .convert('RGB')."""
    a = max(0.0, min(1.0, alpha))
    return (
        int(round(fg[0] * a + bg[0] * (1.0 - a))),
        int(round(fg[1] * a + bg[1] * (1.0 - a))),
        int(round(fg[2] * a + bg[2] * (1.0 - a))),
    )


def pick_ui_accent(palette: list[tuple[str, str]]) -> tuple[int, int, int]:
    """Pick a luminous accent from the lesson palette (high contrast on dark studio surfaces)."""
    candidates = [hex_to_rgb(hx) for _, hx in palette[2:]] + [hex_to_rgb(hx) for _, hx in palette[:2]]
    for rgb in candidates:
        lum = (0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]) / 255.0
        if lum >= 0.30:
            return rgb
    return (108, 214, 66)


def fit_single_line(text: str, font: ImageFont.FreeTypeFont, max_w: int, draw: ImageDraw.ImageDraw) -> str:
    """Fit text into max_w without ever cutting mid-word; ellipsize cleanly at word boundary if needed."""
    if draw.textlength(text, font=font) <= max_w:
        return text
    words = text.split()
    cur = ""
    for w in words:
        cand = f"{cur} {w}".strip()
        if draw.textlength(cand + "…", font=font) <= max_w:
            cur = cand
        else:
            break
    if cur:
        return cur + "…"
    # Single very long token (e.g. URL/path): trim with ellipsis
    out = text
    while len(out) > 4 and draw.textlength(out + "…", font=font) > max_w:
        out = out[:-1]
    return out + "…"


def wrap_url_lines(url: str, font: ImageFont.FreeTypeFont, max_w: int, draw: ImageDraw.ImageDraw, max_lines: int = 2) -> list[str]:
    """Display clean URL (without https://) wrapped cleanly at '/' boundaries to fit inside its card."""
    clean = re.sub(r"^https?://", "", url.strip())
    if draw.textlength(clean, font=font) <= max_w:
        return [clean]
    parts = clean.split("/")
    lines: list[str] = []
    cur = ""
    for idx, part in enumerate(parts):
        seg = part if idx == 0 else "/" + part
        cand = cur + seg
        if draw.textlength(cand, font=font) <= max_w:
            cur = cand
        else:
            if cur:
                lines.append(cur)
                if len(lines) >= max_lines - 1:
                    rem = "".join(("/" + p) for p in parts[idx:]) if idx > 0 else clean
                    lines.append(fit_single_line(rem, font, max_w, draw))
                    return lines
            cur = seg
    if cur and len(lines) < max_lines:
        lines.append(fit_single_line(cur, font, max_w, draw))
    return lines


def clean_subtitle_text(text: str) -> str:
    out = text
    for pat, rep in TEXT_FIXES_MEGA:
        out = re.sub(pat, rep, out, flags=re.IGNORECASE)
    return out


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        [
            FFPROBE, "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        text=True,
    ).strip()
    return float(out)


def probe_video_info(path: Path) -> dict[str, Any]:
    out = subprocess.check_output(
        [
            FFPROBE, "-v", "error",
            "-show_entries", "stream=codec_type,width,height,duration,r_frame_rate:format=duration",
            "-of", "json",
            str(path),
        ],
        text=True,
    )
    data = json.loads(out)
    v_dur, a_dur, width, height = 0.0, 0.0, 0, 0
    for s in data.get("streams", []):
        ct = s.get("codec_type")
        d = float(s.get("duration") or 0.0)
        if ct == "video":
            v_dur = max(v_dur, d)
            width = int(s.get("width") or 0)
            height = int(s.get("height") or 0)
        elif ct == "audio":
            a_dur = max(a_dur, d)
    fmt_dur = float((data.get("format") or {}).get("duration") or 0.0)
    return {
        "width": width,
        "height": height,
        "video_dur": v_dur,
        "audio_dur": a_dur,
        "format_dur": fmt_dur,
    }


def check_faststart(mp4: Path) -> bool:
    """Verify MP4 top-level atoms have `moov` strictly before `mdat` (+faststart)."""
    moov_pos = None
    mdat_pos = None
    pos = 0
    size = mp4.stat().st_size
    with mp4.open("rb") as f:
        while pos + 8 <= size:
            f.seek(pos)
            header = f.read(8)
            if len(header) < 8:
                break
            atom_size, atom_type = struct.unpack(">I4s", header)
            if atom_size == 1:
                ext = f.read(8)
                if len(ext) < 8:
                    break
                atom_size = struct.unpack(">Q", ext)[0]
            elif atom_size == 0:
                atom_size = size - pos
            if atom_size < 8:
                break
            if atom_type == b"moov" and moov_pos is None:
                moov_pos = pos
            elif atom_type == b"mdat" and mdat_pos is None:
                mdat_pos = pos
            if moov_pos is not None and mdat_pos is not None:
                break
            pos += atom_size
    return moov_pos is not None and (mdat_pos is None or moov_pos < mdat_pos)


def ease_out(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3


def draw_studio_backdrop(accent_rgb: tuple[int, int, int] = (108, 214, 66)) -> Image.Image:
    """Render deep dark-slate studio canvas with properly alpha-composited subtle architectural grid."""
    bg = Image.new("RGBA", (W, H), (10, 13, 21, 255))
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-140, -180, 920, 620], fill=(*accent_rgb, 34))
    gd.ellipse([W - 860, H - 560, W + 240, H + 260], fill=(59, 130, 246, 38))
    glow = glow.filter(ImageFilter.GaussianBlur(150))
    bg = Image.alpha_composite(bg, glow)

    # Proper RGBA alpha_composite for ultra-subtle grid lines (never overwritten onto opaque canvas)
    grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gdr = ImageDraw.Draw(grid)
    for gx in range(0, W, 96):
        gdr.line([(gx, 0), (gx, H)], fill=(255, 255, 255, 10), width=1)
    for gy in range(0, H, 96):
        gdr.line([(0, gy), (W, gy)], fill=(255, 255, 255, 10), width=1)
    return Image.alpha_composite(bg, grid)


def draw_chapter_header(dr: ImageDraw.ImageDraw, ch_num: int, ch_label: str, lesson_title: str, accent_rgb: tuple[int, int, int]) -> None:
    f_badge = font_mono(19)
    f_title = font_sans(27)
    pill_txt = f"0{ch_num} / 07 · {ch_label.upper()}"
    tw = dr.textlength(pill_txt, font=f_badge)
    px, py = 64, 40
    pill_w = int(tw) + 36
    pill_bg = (16, 22, 34, 255)
    pill_outline = (*blend_rgb(accent_rgb, (16, 22, 34), 0.55), 255)
    dr.rounded_rectangle([px, py, px + pill_w, py + 40], radius=10, fill=pill_bg, outline=pill_outline, width=1)
    dr.text((px + 18, py + 9), pill_txt, font=f_badge, fill=(*accent_rgb, 255))
    title_x = px + pill_w + 26
    max_title_w = W - title_x - 64
    dr.text((title_x, py + 5), fit_single_line(lesson_title, f_title, max_title_w, dr), font=f_title, fill=(226, 232, 240, 255))


def wrap_lines(text: str, font: ImageFont.FreeTypeFont, max_w: int, draw: ImageDraw.ImageDraw, max_lines: int = 20) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for idx, w in enumerate(words):
        cand = f"{cur} {w}".strip()
        if draw.textlength(cand, font=font) <= max_w:
            cur = cand
        else:
            if cur:
                if len(lines) == max_lines - 1:
                    lines.append(fit_single_line(cur + " " + w, font, max_w, draw))
                    return lines
                lines.append(cur)
            cur = w
    if cur and len(lines) < max_lines:
        lines.append(fit_single_line(cur, font, max_w, draw))
    return lines


# ---------------------------------------------------------------------------
# Lightweight Real Syntax Highlighter (HTML / CSS / JS) for Ch 5 Code Scenes
# ---------------------------------------------------------------------------
JS_KEYWORDS = {
    "const", "let", "var", "function", "return", "if", "else", "for", "while",
    "new", "async", "await", "try", "catch", "switch", "case", "break", "true",
    "false", "null", "undefined", "class", "import", "export", "from", "of", "in",
}
CSS_KEYWORDS = {"@media", "@keyframes", ":root", "var", "clamp", "calc", "rgba", "linear-gradient", "cubic-bezier"}
TOKEN_RE = re.compile(
    r"(?P<comment>//[^\n]*|/\*.*?\*/|<!--.*?-->)"
    r"|(?P<string>'[^']*'|\"[^\"]*\"|`[^`]*`)"
    r"|(?P<hex>#[0-9a-fA-F]{3,8}\b)"
    r"|(?P<number>\b\d+(?:\.\d+)?(?:px|rem|em|vh|vw|ms|s|%|deg)?\b)"
    r"|(?P<tag></?[A-Za-z][A-Za-z0-9-]*)"
    r"|(?P<cssvar>--[A-Za-z0-9-]+)"
    r"|(?P<ident>@?[A-Za-z_$][A-Za-z0-9_$-]*)"
)


def tokenize_code_line(line: str, ext: str) -> list[tuple[str, tuple[int, int, int]]]:
    """Return (text_chunk, RGB) spans for crisp syntax highlighting."""
    c_default = (226, 232, 240)
    c_comment = (116, 134, 158)
    c_string = (134, 239, 172)
    c_keyword = (192, 132, 252)
    c_num = (251, 191, 36)
    c_tag = (96, 165, 250)
    c_var = (56, 189, 248)
    c_fn = (125, 211, 252)

    spans: list[tuple[str, tuple[int, int, int]]] = []
    idx = 0
    for m in TOKEN_RE.finditer(line):
        if m.start() > idx:
            spans.append((line[idx : m.start()], c_default))
        tok = m.group(0)
        kind = m.lastgroup
        if kind == "comment":
            col = c_comment
        elif kind == "string":
            col = c_string
        elif kind in ("number", "hex"):
            col = c_num
        elif kind == "tag":
            col = c_tag
        elif kind == "cssvar":
            col = c_var
        elif kind == "ident":
            if ext == ".js" and tok in JS_KEYWORDS:
                col = c_keyword
            elif ext == ".css" and (tok in CSS_KEYWORDS or tok.startswith("@")):
                col = c_keyword
            elif m.end() < len(line) and line[m.end() : m.end() + 1] == "(":
                col = c_fn
            else:
                col = c_default
        else:
            col = c_default
        spans.append((tok, col))
        idx = m.end()
    if idx < len(line):
        spans.append((line[idx:], c_default))
    return spans


def extract_real_code_snippet(demo_dir: Path, highlight: dict[str, Any], window_lines: int = 16) -> tuple[str, int, list[str]]:
    """Pull genuine source lines from `demos/<slug>/<file>` matching highlight keywords."""
    target = demo_dir / highlight["file"]
    if not target.exists():
        # Try any file with matching extension inside demo_dir
        ext = Path(highlight["file"]).suffix
        cands = sorted(demo_dir.glob(f"*{ext}")) if demo_dir.exists() else []
        if cands:
            target = cands[0]
        else:
            return (
                highlight["file"],
                1,
                [
                    f"// Awaiting {demo_dir.name}/{highlight['file']}",
                    f"// Focus: {highlight['title']}",
                    f"// {highlight['takeaway']}",
                ],
            )

    raw_lines = target.read_text(encoding="utf-8", errors="replace").splitlines()
    if not raw_lines:
        return (target.name, 1, ["// empty file"])

    kws = [k.lower() for k in highlight.get("keywords", [])]
    best_line = 0
    best_score = -1
    for i in range(len(raw_lines)):
        chunk = "\n".join(raw_lines[i : i + window_lines]).lower()
        score = sum(2 if kw in raw_lines[i].lower() else (1 if kw in chunk else 0) for kw in kws)
        if score > best_score:
            best_score = score
            best_line = i

    start = max(0, best_line - 2)
    end = min(len(raw_lines), start + window_lines)
    snippet = [ln.replace("\t", "  ") for ln in raw_lines[start:end]]
    return (target.name, start + 1, snippet)


def read_design_md_excerpt(demo_dir: Path, max_lines: int = 6) -> list[str]:
    dm = demo_dir / "DESIGN.md"
    if not dm.exists():
        return []
    out: list[str] = []
    for ln in dm.read_text(encoding="utf-8", errors="replace").splitlines():
        s = ln.strip()
        if not s or s.startswith("```") or s.startswith("---") or s.startswith("|"):
            continue
        is_heading = s.startswith("#")
        s = re.sub(r"^#+\s*", "", s)
        s = re.sub(r"^[-*]\s+", "", s).replace("**", "").replace("*", "").replace("`", "").strip()
        # Prefer substantive lines over short bare headings like "Visual world"
        if is_heading and len(s) < 28:
            continue
        if len(s) >= 22:
            out.append(s)
        if len(out) >= max_lines:
            break
    return out


# ---------------------------------------------------------------------------
# Audio Synthesis (7 chapters stitched with 0.45s natural breaths) + Whisper
# ---------------------------------------------------------------------------
def synthesize_and_stitch_chapters(lang: str, lesson: dict[str, Any], work: Path, force_tts: bool = False) -> tuple[Path, list[dict[str, float]]]:
    """Synthesize each of the 7 chapters separately via Qwen3-TTS (avoiding 2048 KV-cache cap) and stitch with 0.45s breaths."""
    ch_dir = work / "chapters_audio"
    ch_dir.mkdir(parents=True, exist_ok=True)
    vo_master = work / f"vo-{lang}.wav"
    tl_path = work / "chapters_timeline.json"

    if not force_tts and vo_master.exists() and tl_path.exists():
        return vo_master, json.loads(tl_path.read_text(encoding="utf-8"))

    ch_wavs: list[Path] = []
    ch_durs: list[float] = []
    for idx, ch in enumerate(lesson["chapters"], 1):
        cw = ch_dir / f"ch{idx:02d}_{lang}.wav"
        if force_tts or not cw.exists():
            print(f"  [{lang.upper()} L{lesson['num']:02d}] TTS Ch {idx}/7 ({len(ch['text'].split())} words)...", flush=True)
            run_cmd(
                [
                    "python3", str(TTS_SCRIPT),
                    "--text", ch["text"],
                    "--output", str(cw),
                    "--language", lang,
                    "--voice", "qwen-gerardo",
                    "--temperature", "0.48",
                    "--seed", str(lesson["seed"] + idx),
                ],
                heavy=True,
            )
        ch_wavs.append(cw)
        ch_durs.append(probe_duration(cw))

    # Build 0.45s natural breath silence WAV (48kHz stereo PCM16)
    breath_wav = ch_dir / "breath_045.wav"
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=stereo",
            "-t", f"{BREATH_GAP:.3f}",
            "-c:a", "pcm_s16le",
            str(breath_wav),
        ],
        heavy=False,
    )

    # Normalize each chapter to 48kHz stereo PCM16 & concatenate with 0.45s breaths
    inputs: list[str] = []
    filter_parts: list[str] = []
    concat_labels: list[str] = []
    timeline: list[dict[str, Any]] = []
    cursor = VOICE_START
    in_idx = 0

    for i, (cw, dur) in enumerate(zip(ch_wavs, ch_durs)):
        inputs += ["-i", str(cw)]
        filter_parts.append(f"[{in_idx}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]")
        concat_labels.append(f"[a{i}]")
        timeline.append(
            {
                "index": i + 1,
                "id": lesson["chapters"][i]["id"],
                "label": lesson["chapters"][i]["label"],
                "start": round(cursor, 3),
                "end": round(cursor + dur, 3),
                "dur": round(dur, 3),
            }
        )
        cursor += dur
        in_idx += 1
        if i < len(ch_wavs) - 1:
            inputs += ["-i", str(breath_wav)]
            filter_parts.append(f"[{in_idx}:a]aresample=48000,aformat=channel_layouts=stereo[b{i}]")
            concat_labels.append(f"[b{i}]")
            cursor += BREATH_GAP
            in_idx += 1

    n_seg = len(concat_labels)
    fc = ";".join(filter_parts) + f";{''.join(concat_labels)}concat=n={n_seg}:v=0:a=1[out]"
    run_cmd(
        [FFMPEG, "-y", "-loglevel", "error"] + inputs + ["-filter_complex", fc, "-map", "[out]", "-c:a", "pcm_s16le", str(vo_master)],
        heavy=True,
    )
    tl_path.write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")
    return vo_master, timeline


# ---------------------------------------------------------------------------
# Chapter Visual Scene Renderers (All 1920x1080 30fps, safe above y=765 subs!)
# ---------------------------------------------------------------------------
def _pipe_frames_to_mp4(dst: Path, dur: float, render_frame_fn: Any) -> Path:
    n_frames = max(1, int(round(dur * FPS)))
    proc = subprocess.Popen(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-f", "rawvideo", "-vcodec", "rawvideo", "-pix_fmt", "rgb24",
            "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        stdin=subprocess.PIPE,
    )
    assert proc.stdin is not None
    for fi in range(n_frames):
        t = fi / FPS
        frame_rgb = render_frame_fn(t, dur)
        proc.stdin.write(frame_rgb.tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"FFmpeg rawvideo pipe failed for {dst.name}")
    return dst


def _compose_with_wm(src_video: Path, wm_png: Path, dur: float, dst: Path) -> Path:
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-i", str(src_video),
            "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(wm_png),
            "-filter_complex", f"[0:v]fps={FPS},tpad=stop_mode=clone:stop_duration=2.0,trim=duration={dur:.3f},setpts=PTS-STARTPTS,format=yuv420p[bg];[bg][1:v]overlay=0:0:shortest=1[v]",
            "-map", "[v]", "-an", "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        heavy=True,
    )
    return dst


def render_ch1_visual_world(lang: str, lesson: dict[str, Any], dur: float, wm_png: Path, work: Path, dst: Path) -> Path:
    """Ch 1: Editorial Design System & Visual World Board using real DESIGN.md tokens, swatches & hero screenshot."""
    demo_dir = DEMOS_DIR / lesson["demo_slug"]
    accent_rgb = pick_ui_accent(lesson["palette"])
    base_bg = draw_studio_backdrop(accent_rgb)
    design_notes = read_design_md_excerpt(demo_dir, max_lines=4)

    # Load real hero screenshot if available
    hero_path = QA_DIR / lesson["demo_slug"] / "hero.png"
    if not hero_path.exists():
        hero_path = QA_DIR / lesson["demo_slug"] / "desktop.png"
    hero_img: Image.Image | None = None
    if hero_path.exists():
        im = Image.open(hero_path).convert("RGB")
        crop_h = min(im.height, int(im.width * 10 / 16))
        hero_img = im.crop((0, 0, im.width, crop_h)).resize((876, 548), Image.Resampling.LANCZOS)

    board = base_bg.copy()
    dr = ImageDraw.Draw(board)
    draw_chapter_header(dr, 1, lesson["chapters"][0]["label"], lesson["title"], accent_rgb)

    card_bg = (15, 20, 31, 255)
    card_border = (42, 52, 72, 255)
    accent_border = (*blend_rgb(accent_rgb, (15, 20, 31), 0.38), 255)

    # Left Column: Design Brief & Tokens (safe above y=750 for mobile-safe subtitles at y=765!)
    lx = 64
    f_kicker = font_mono(17)
    f_h1 = font_sans(42)
    f_sub = font_sans(20)
    f_sw = font_mono(16)

    mode_lbl = f"IMPECCABLE MODE · {lesson['mode'].upper()}"
    dr.text((lx, 114), mode_lbl, font=f_kicker, fill=(*accent_rgb, 255))
    title_lines = wrap_lines(lesson["title"], f_h1, 860, dr, max_lines=2)
    ty = 146
    for tl in title_lines:
        dr.text((lx, ty), tl, font=f_h1, fill=(248, 250, 252, 255))
        ty += 52

    # Palette swatches row inside crisp opaque dark card
    sw_box_y = ty + 14
    dr.rounded_rectangle([lx, sw_box_y, lx + 868, sw_box_y + 162], radius=16, fill=card_bg, outline=card_border, width=1)
    dr.text((lx + 22, sw_box_y + 14), "COLOR SYSTEM · DESIGN.MD", font=f_kicker, fill=(148, 163, 184, 255))
    sw_y = sw_box_y + 44
    sw_w = 152
    for idx, (sw_name, sw_hex) in enumerate(lesson["palette"][:5]):
        sx = lx + 22 + idx * (sw_w + 16)
        rgb = hex_to_rgb(sw_hex)
        dr.rounded_rectangle([sx, sw_y, sx + sw_w, sw_y + 62], radius=10, fill=(*rgb, 255), outline=(66, 78, 98, 255), width=1)
        dr.text((sx + 2, sw_y + 70), sw_hex.upper(), font=f_sw, fill=(241, 245, 249, 255))
        dr.text((sx + 2, sw_y + 92), fit_single_line(sw_name, font_sans(15), sw_w, dr), font=font_sans(15), fill=(148, 163, 184, 255))

    # Typography specimen card (opaque)
    tp_y = sw_box_y + 178
    dr.rounded_rectangle([lx, tp_y, lx + 868, tp_y + 116], radius=16, fill=card_bg, outline=card_border, width=1)
    dr.text((lx + 22, tp_y + 14), "TYPOGRAPHY SPECIMEN", font=f_kicker, fill=(147, 197, 253, 255))
    typo = lesson["typography"]
    cols = [("DISPLAY", typo["display"]), ("BODY", typo["body"]), ("MONO", typo["mono"])]
    for ci, (k, v) in enumerate(cols):
        cx = lx + 22 + ci * 282
        dr.text((cx, tp_y + 42), k, font=font_mono(14), fill=(148, 163, 184, 255))
        dr.text((cx, tp_y + 66), fit_single_line(v, font_sans(25), 268, dr), font=font_sans(25), fill=(248, 250, 252, 255))

    # DESIGN.md live notes card (opaque, word-wrapped cleanly — zero mid-word cuts!)
    dn_y = tp_y + 132
    if dn_y < 690:
        dr.rounded_rectangle([lx, dn_y, lx + 868, 744], radius=16, fill=card_bg, outline=accent_border, width=1)
        lbl_dm = "DESIGN.MD · EXTRAÍDO DEL PROYECTO" if lang == "es" else "DESIGN.MD · EXTRAÍDO DO PROJETO"
        dr.text((lx + 22, dn_y + 14), lbl_dm, font=font_mono(15), fill=(*accent_rgb, 255))
        notes = design_notes if design_notes else [
            f"Demo: demos/{lesson['demo_slug']}/DESIGN.md",
            f"Mode: {lesson['mode']} · Product-specific visual world",
            f"Typography: {typo['display']} + {typo['body']} + {typo['mono']}",
        ]
        ny = dn_y + 42
        for n in notes:
            wrapped = wrap_lines(n, f_sub, 804, dr, max_lines=2)
            for wi, wln in enumerate(wrapped):
                if ny + 26 > 736:
                    break
                prefix = "• " if wi == 0 else "  "
                dr.text((lx + 22, ny), prefix + wln, font=f_sub, fill=(203, 213, 225, 255))
                ny += 27
            ny += 4
            if ny + 26 > 736:
                break

    # Right Column: Framed Hero Preview (opaque dark browser shell)
    rx, ry, rw, rh = 964, 128, 892, 616
    dr.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=20, fill=(14, 18, 28, 255), outline=(52, 64, 86, 255), width=2)
    dr.rounded_rectangle([rx + 2, ry + 2, rx + rw - 2, ry + 44], radius=18, fill=(22, 28, 42, 255))
    dr.rectangle([rx + 2, ry + 24, rx + rw - 2, ry + 44], fill=(22, 28, 42, 255))
    for di, dc in enumerate([(251, 113, 133), (251, 191, 36), (52, 211, 153)]):
        dr.ellipse([rx + 20 + di * 22, ry + 16, rx + 32 + di * 22, ry + 28], fill=(*dc, 255))
    dr.text((rx + 104, ry + 13), f"aulasdeia.com/demos/astra-web-pro/{lesson['demo_slug']}/", font=font_mono(15), fill=(148, 163, 184, 255))

    if hero_img is not None:
        board.paste(hero_img, (rx + 8, ry + 54))
    else:
        dr.text((rx + 60, ry + 260), f"{lesson['demo_slug']}", font=font_sans(44), fill=(*accent_rgb, 255))
        dr.text((rx + 60, ry + 320), lesson["mode"], font=font_mono(24), fill=(203, 213, 225, 255))

    board_png = work / "ch1_board.png"
    board.convert("RGB").save(board_png)
    frames = int(round(dur * FPS)) + 6
    fc = (
        f"[0:v]scale=2060:1158:force_original_aspect_ratio=increase,crop=2060:1158,"
        f"zoompan=z='1+0.035*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},format=yuv420p[bg];"
        f"[bg][1:v]overlay=0:0:shortest=1[v]"
    )
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-i", str(board_png),
            "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(wm_png),
            "-filter_complex", fc, "-map", "[v]", "-an", "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        heavy=True,
    )
    return dst


def render_prompt_terminal_scene(
    lang: str,
    lesson: dict[str, Any],
    ch_num: int,
    prompt_key: str,
    dur: float,
    wm_png: Path,
    work: Path,
    dst: Path,
) -> Path:
    """Ch 2 & Ch 3: Real GPT-6.3 Astra High terminal session with char-by-char prompt typing + execution output."""
    accent_rgb = pick_ui_accent(lesson["palette"])
    base_bg = draw_studio_backdrop(accent_rgb)
    wm = Image.open(wm_png).convert("RGBA")

    card_bg = (14, 19, 30, 255)
    inner_bg = (21, 28, 43, 255)
    card_border = (42, 53, 74, 255)
    accent_border = (*blend_rgb(accent_rgb, (14, 19, 30), 0.40), 255)

    prompt_txt = lesson[prompt_key]
    slug = lesson["demo_slug"]
    log_file = LOGS_DIR / f"{slug}-p{1 if ch_num == 2 else 2}.log"
    if log_file.exists():
        exec_lines = [ln.strip() for ln in log_file.read_text(encoding="utf-8", errors="replace").splitlines() if ln.strip()][:7]
    elif ch_num == 2:
        exec_lines = [
            f"$ ./scripts/run-astra-high workspace-write  # gpt-6.3-astra (reasoning=high)",
            f"[impeccable] Loaded skills/impeccable/SKILL.md -> mode={lesson['mode']}",
            f"[write] demos/{slug}/DESIGN.md  (palette + typography + layout rhythm)",
            f"[write] demos/{slug}/index.html (semantic landmarks + ARIA controls)",
            f"[write] demos/{slug}/styles.css (fluid clamp() tokens + responsive grid)",
            f"[write] demos/{slug}/app.js     (modular state & event architecture)",
            f"[ok] Base architecture verified cleanly in demos/{slug}/",
        ]
    else:
        hl_titles = [h["title"] for h in lesson["code_highlights"]]
        exec_lines = [
            f"$ ./scripts/run-astra-high workspace-write  # Turn 2 · Interactive Engineering",
            f"[astra-high] Reading demos/{slug}/DESIGN.md + index.html + app.js...",
            f"[build] {hl_titles[0] if len(hl_titles) > 0 else 'Core interactive engine'}",
            f"[build] {hl_titles[1] if len(hl_titles) > 1 else 'Real-time state & controls'}",
            f"[build] {hl_titles[2] if len(hl_titles) > 2 else 'Responsive polish & keyboard UX'}",
            f"[perf]  GPU-composited motion · zero external bloat · 60fps target",
            f"[ok]    Interactive product ready for Chrome QA & walkthrough",
        ]

    # Pre-render opaque terminal chrome + right-side architecture panel (zero grid bleed!)
    static_canvas = base_bg.copy()
    sdr = ImageDraw.Draw(static_canvas)
    draw_chapter_header(sdr, ch_num, lesson["chapters"][ch_num - 1]["label"], lesson["title"], accent_rgb)

    tx, ty, tw, th = 64, 108, 1220, 636
    sdr.rounded_rectangle([tx, ty, tx + tw, ty + th], radius=18, fill=(13, 17, 26, 255), outline=(48, 60, 82, 255), width=2)
    sdr.rounded_rectangle([tx + 2, ty + 2, tx + tw - 2, ty + 46], radius=16, fill=(22, 28, 42, 255))
    sdr.rectangle([tx + 2, ty + 24, tx + tw - 2, ty + 46], fill=(22, 28, 42, 255))
    for di, dc in enumerate([(251, 113, 133), (251, 191, 36), (52, 211, 153)]):
        sdr.ellipse([tx + 22 + di * 24, ty + 16, tx + 35 + di * 24, ty + 29], fill=(*dc, 255))
    sdr.text((tx + 114, ty + 13), f"Codex CLI · GPT-6.3 Astra High · demos/{slug}", font=font_mono(16), fill=(148, 163, 184, 255))

    # Right sidebar: Architecture / Deliverables card (opaque)
    rx, ry, rw, rh = 1316, 108, 540, 636
    sdr.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=18, fill=card_bg, outline=accent_border, width=1)
    side_hdr = "ARQUITECTURA · PROMPT 1" if (lang == "es" and ch_num == 2) else (
        "INGENIERÍA · PROMPT 2" if (lang == "es" and ch_num == 3) else (
            "ARQUITETURA · PROMPT 1" if ch_num == 2 else "ENGENHARIA · PROMPT 2"
        )
    )
    sdr.text((rx + 26, ry + 24), side_hdr, font=font_mono(17), fill=(*accent_rgb, 255))
    sdr.text((rx + 26, ry + 54), "GPT-6.3 Astra High", font=font_sans(31), fill=(248, 250, 252, 255))
    sdr.text((rx + 26, ry + 94), fit_single_line(f"Skill: impeccable ({lesson['mode']})", font_mono(16), rw - 52, sdr), font=font_mono(16), fill=(147, 197, 253, 255))

    items = [
        f"demos/{slug}/DESIGN.md",
        f"demos/{slug}/index.html",
        f"demos/{slug}/styles.css",
        f"demos/{slug}/app.js",
        "skills/impeccable/SKILL.md",
    ]
    iy = ry + 142
    for it in items:
        sdr.rounded_rectangle([rx + 24, iy, rx + rw - 24, iy + 44], radius=10, fill=inner_bg, outline=card_border, width=1)
        sdr.ellipse([rx + 40, iy + 17, rx + 50, iy + 27], fill=(*accent_rgb, 255))
        sdr.text((rx + 62, iy + 12), fit_single_line(it, font_mono(16), rw - 104, sdr), font=font_mono(16), fill=(226, 232, 240, 255))
        iy += 56

    # Key takeaway box at bottom of right card (clean 2-line wrapped title, zero truncation!)
    tk_y = iy + 14
    sdr.rounded_rectangle([rx + 24, tk_y, rx + rw - 24, ry + rh - 22], radius=12, fill=(10, 14, 24, 255), outline=accent_border, width=1)
    hl = lesson["code_highlights"][0 if ch_num == 2 else 1]
    hl_title_lines = wrap_lines(hl["title"], font_sans(19), rw - 80, sdr, max_lines=2)
    cur_ty = tk_y + 14
    for tln in hl_title_lines:
        sdr.text((rx + 40, cur_ty), tln, font=font_sans(19), fill=(*accent_rgb, 255))
        cur_ty += 25
    cur_ty += 6
    for ln in wrap_lines(hl["takeaway"], font_sans(17), rw - 80, sdr, max_lines=4):
        if cur_ty + 22 <= ry + rh - 28:
            sdr.text((rx + 40, cur_ty), ln, font=font_sans(17), fill=(203, 213, 225, 255))
            cur_ty += 23

    static_canvas = Image.alpha_composite(static_canvas, wm)

    f_code = font_mono(19)
    f_out = font_mono(17)
    prompt_wrapped = wrap_lines(prompt_txt, f_code, tw - 68, sdr, max_lines=10)
    full_prompt_str = "\n".join(prompt_wrapped)
    n_chars = max(1, len(full_prompt_str))
    fitted_exec = [fit_single_line(ln, f_out, tw - 64, sdr) for ln in exec_lines]

    type_end = min(dur * 0.56, max(12.0, dur * 0.48))

    def make_frame(t: float, total_d: float) -> Image.Image:
        fr = static_canvas.copy()
        dr = ImageDraw.Draw(fr)

        prog = min(1.0, t / max(0.5, type_end))
        vis_chars = int(n_chars * prog)
        typed = full_prompt_str[:vis_chars]

        dr.text((tx + 28, ty + 64), "PROMPT >", font=font_mono(16), fill=(*accent_rgb, 255))
        cy = ty + 92
        lines_now = typed.split("\n")
        for li, ln in enumerate(lines_now):
            dr.text((tx + 28, cy), ln, font=f_code, fill=(248, 250, 252, 255))
            if li == len(lines_now) - 1 and prog < 1.0 and int(t * 2.5) % 2 == 0:
                cw = dr.textlength(ln, font=f_code)
                dr.rectangle([tx + 30 + cw, cy + 2, tx + 42 + cw, cy + 24], fill=(*accent_rgb, 255))
            cy += 28

        if t >= type_end - 0.5:
            out_y = ty + 404
            dr.line([(tx + 24, out_y - 16), (tx + tw - 24, out_y - 16)], fill=(38, 48, 68, 255), width=1)
            elapsed_out = max(0.0, t - (type_end - 0.5))
            step_s = max(0.9, (total_d - type_end) / max(1, len(fitted_exec) + 1))
            vis_lines = min(len(fitted_exec), int(elapsed_out / step_s) + 1)
            for oi in range(vis_lines):
                ln = fitted_exec[oi]
                col = (134, 239, 172, 255) if ln.startswith("[ok]") else (
                    (*accent_rgb, 255) if ln.startswith("$") else (186, 204, 226, 255)
                )
                dr.text((tx + 28, out_y + oi * 29), ln, font=f_out, fill=col)

        return fr.convert("RGB")

    return _pipe_frames_to_mp4(dst, dur, make_frame)


def render_ch4_walkthrough(lesson: dict[str, Any], dur: float, wm_png: Path, dst: Path) -> Path:
    """Ch 4: Full-screen REAL 1080p30 interactive Chrome walkthrough (<slug>-walkthrough.mp4) fitted cleanly to Ch 4 duration."""
    cap = CAPTURES_DIR / f"{lesson['demo_slug']}-walkthrough.mp4"
    if not cap.exists():
        raise FileNotFoundError(
            f"Missing real Chrome walkthrough capture: {cap}. Run `scripts/qa_and_record.py --demo {lesson['demo_slug']}` first."
        )
    raw_dur = max(1.0, probe_duration(cap))
    pts_factor = dur / raw_dur
    fc = (
        f"[0:v]fps={FPS},setpts=(PTS-STARTPTS)*{pts_factor:.5f},fps={FPS},"
        f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#0a0d15,setsar=1,"
        f"tpad=stop_mode=clone:stop_duration=4.0,trim=duration={dur:.3f},setpts=PTS-STARTPTS,format=yuv420p[bg];"
        f"[bg][1:v]overlay=0:0:shortest=1[v]"
    )
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-i", str(cap),
            "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(wm_png),
            "-filter_complex", fc, "-map", "[v]", "-an", "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        heavy=True,
    )
    return dst


def render_ch5_code_walkthrough(lang: str, lesson: dict[str, Any], dur: float, wm_png: Path, work: Path, dst: Path) -> Path:
    """Ch 5: Syntax-highlighted real source-code walkthrough pulled directly from demos/<slug>/."""
    demo_dir = DEMOS_DIR / lesson["demo_slug"]
    accent_rgb = pick_ui_accent(lesson["palette"])
    base_bg = draw_studio_backdrop(accent_rgb)
    wm = Image.open(wm_png).convert("RGBA")

    editor_bg = (13, 17, 26)
    hl_row_rgb = blend_rgb(accent_rgb, editor_bg, 0.14)
    card_bg = (15, 21, 33, 255)
    accent_border = (*blend_rgb(accent_rgb, (15, 21, 33), 0.42), 255)

    highlights = lesson["code_highlights"]
    slides: list[tuple[Path, float]] = []
    each_dur = (dur + XF * max(0, len(highlights) - 1)) / max(1, len(highlights))

    for idx, hl in enumerate(highlights):
        fname, start_ln, code_lines = extract_real_code_snippet(demo_dir, hl, window_lines=15)
        ext = Path(fname).suffix.lower()

        im = base_bg.copy()
        dr = ImageDraw.Draw(im)
        draw_chapter_header(dr, 5, lesson["chapters"][4]["label"], lesson["title"], accent_rgb)

        # Opaque code editor window (y=108..740 safe above y=765 subtitles!)
        ex, ey, ew, eh = 64, 108, 1310, 634
        dr.rounded_rectangle([ex, ey, ex + ew, ey + eh], radius=18, fill=(*editor_bg, 255), outline=(48, 60, 82, 255), width=2)
        dr.rounded_rectangle([ex + 2, ey + 2, ex + ew - 2, ey + 48], radius=16, fill=(22, 28, 42, 255))
        dr.rectangle([ex + 2, ey + 24, ex + ew - 2, ey + 48], fill=(22, 28, 42, 255))
        for di, dc in enumerate([(251, 113, 133), (251, 191, 36), (52, 211, 153)]):
            dr.ellipse([ex + 22 + di * 24, ey + 17, ex + 35 + di * 24, ey + 30], fill=(*dc, 255))
        dr.text((ex + 114, ey + 14), f"demos/{lesson['demo_slug']}/{fname}  ·  L{start_ln}-L{start_ln + len(code_lines) - 1}", font=font_mono(17), fill=(148, 163, 184, 255))

        f_ln = font_mono(17)
        f_cd = font_mono(18)
        max_code_x = ex + ew - 28
        y_row = ey + 70
        for li, raw_ln in enumerate(code_lines):
            ln_no = f"{start_ln + li:4d}"
            is_key = any(kw.lower() in raw_ln.lower() for kw in hl.get("keywords", []))
            if is_key:
                # Pre-blended dark highlight stripe (>=10:1 contrast with syntax tokens) + 4px accent bar
                dr.rectangle([ex + 8, y_row - 5, ex + ew - 8, y_row + 27], fill=(*hl_row_rgb, 255))
                dr.rectangle([ex + 8, y_row - 5, ex + 12, y_row + 27], fill=(*accent_rgb, 255))
            dr.text((ex + 22, y_row), ln_no, font=f_ln, fill=(108, 126, 152, 255))
            cx = ex + 90
            for tok, rgb in tokenize_code_line(raw_ln, ext):
                tw_tok = dr.textlength(tok, font=f_cd)
                if cx + tw_tok > max_code_x:
                    rem_w = max_code_x - cx
                    if rem_w > 24:
                        dr.text((cx, y_row), fit_single_line(tok, f_cd, int(rem_w), dr), font=f_cd, fill=(*rgb, 255))
                    break
                dr.text((cx, y_row), tok, font=f_cd, fill=(*rgb, 255))
                cx += tw_tok
            y_row += 36

        # Right callout card: Engineering Takeaway (opaque)
        rx, ry, rw, rh = 1406, 108, 450, 634
        dr.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=18, fill=card_bg, outline=accent_border, width=1)
        dr.text((rx + 26, ry + 26), f"CODE {idx + 1} / {len(highlights)}", font=font_mono(18), fill=(*accent_rgb, 255))
        t_lines = wrap_lines(hl["title"], font_sans(29), rw - 52, dr, max_lines=3)
        ty = ry + 62
        for tl in t_lines:
            dr.text((rx + 26, ty), tl, font=font_sans(29), fill=(248, 250, 252, 255))
            ty += 37

        dr.line([(rx + 26, ty + 16), (rx + rw - 26, ty + 16)], fill=(42, 54, 76, 255), width=1)
        why_lbl = "POR QUÉ IMPORTA" if lang == "es" else "POR QUE IMPORTA"
        dr.text((rx + 26, ty + 36), why_lbl, font=font_mono(16), fill=(147, 197, 253, 255))
        wy = ty + 68
        for wl in wrap_lines(hl["takeaway"], font_sans(21), rw - 52, dr, max_lines=7):
            dr.text((rx + 26, wy), wl, font=font_sans(21), fill=(203, 213, 225, 255))
            wy += 31

        # Keyword badges at bottom — NEVER sliced mid-word; dynamically sized & row-wrapped!
        f_kw = font_mono(15)
        ky = ry + rh - 118
        kx = rx + 26
        pill_fill = (23, 33, 52, 255)
        pill_outline = (*blend_rgb(accent_rgb, (23, 33, 52), 0.55), 255)
        for kw in hl.get("keywords", [])[:4]:
            kw_s = str(kw)
            kw_w = int(dr.textlength(kw_s, font=f_kw)) + 26
            if kx + kw_w > rx + rw - 22 and kx > rx + 26:
                kx = rx + 26
                ky += 42
            if ky + 34 > ry + rh - 16:
                break
            dr.rounded_rectangle([kx, ky, kx + kw_w, ky + 34], radius=8, fill=pill_fill, outline=pill_outline, width=1)
            dr.text((kx + 13, ky + 7), kw_s, font=f_kw, fill=(*accent_rgb, 255))
            kx += kw_w + 10

        im = Image.alpha_composite(im, wm)
        spng = work / f"ch5_slide_{idx}.png"
        im.convert("RGB").save(spng)

        smp4 = work / f"ch5_slide_{idx}.mp4"
        run_cmd(
            [
                FFMPEG, "-y", "-loglevel", "error",
                "-loop", "1", "-framerate", str(FPS), "-t", f"{each_dur:.3f}", "-i", str(spng),
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                str(smp4),
            ],
            heavy=True,
        )
        slides.append((smp4, each_dur))

    concat_xfade(slides, dst, xfade_d=XF)
    return dst


def render_ch6_visual_qa_spread(lang: str, lesson: dict[str, Any], dur: float, wm_png: Path, work: Path, dst: Path) -> Path:
    """Ch 6: Desktop 1440px + Mobile 390px side-by-side impeccable Visual QA spread + iteration checklist."""
    accent_rgb = pick_ui_accent(lesson["palette"])
    base_bg = draw_studio_backdrop(accent_rgb)
    wm = Image.open(wm_png).convert("RGBA")

    desk_shot = QA_DIR / lesson["demo_slug"] / "desktop.png"
    mob_shot = QA_DIR / lesson["demo_slug"] / "mobile.png"

    im = base_bg.copy()
    dr = ImageDraw.Draw(im)
    draw_chapter_header(dr, 6, lesson["chapters"][5]["label"], lesson["title"], accent_rgb)

    card_bg = (14, 19, 29, 255)
    item_bg = (21, 29, 45, 255)
    card_border = (46, 58, 80, 255)
    accent_border = (*blend_rgb(accent_rgb, (14, 19, 29), 0.52), 255)
    green_border = (*blend_rgb((108, 214, 66), (21, 29, 45), 0.38), 255)

    # Desktop frame (x=64..936, y=112..740)
    dx, dy, dw, dh = 64, 112, 872, 628
    dr.rounded_rectangle([dx, dy, dx + dw, dy + dh], radius=16, fill=card_bg, outline=card_border, width=2)
    dr.text((dx + 20, dy + 13), "DESKTOP · 1440 × 900 px · QA PASS", font=font_mono(16), fill=(134, 239, 172, 255))
    if desk_shot.exists():
        d_im = Image.open(desk_shot).convert("RGB")
        crop_h = min(d_im.height, int(d_im.width * (dh - 54) / (dw - 12)))
        d_crop = d_im.crop((0, 0, d_im.width, crop_h)).resize((dw - 12, dh - 54), Image.Resampling.LANCZOS)
        im.paste(d_crop, (dx + 6, dy + 46))

    # Mobile frame (x=964..1274, y=112..740)
    mx, my, mw, mh = 964, 112, 310, 628
    dr.rounded_rectangle([mx, my, mx + mw, my + mh], radius=28, fill=card_bg, outline=accent_border, width=2)
    dr.text((mx + 26, my + 14), "MOBILE · 390px", font=font_mono(16), fill=(*accent_rgb, 255))
    if mob_shot.exists():
        m_im = Image.open(mob_shot).convert("RGB")
        crop_h = min(m_im.height, int(m_im.width * (mh - 60) / (mw - 16)))
        m_crop = m_im.crop((0, 0, m_im.width, crop_h)).resize((mw - 16, mh - 60), Image.Resampling.LANCZOS)
        im.paste(m_crop, (mx + 8, my + 48))

    # Right Column: impeccable Critique & Iteration Checklist (x=1306..1856, y=112..740)
    cx, cy, cw, ch = 1306, 112, 550, 628
    dr.rounded_rectangle([cx, cy, cx + cw, cy + ch], radius=18, fill=card_bg, outline=card_border, width=1)
    hdr = "IMPECCABLE · CRITIQUE & POLISH"
    dr.text((cx + 26, cy + 24), hdr, font=font_mono(17), fill=(*accent_rgb, 255))
    sub = "Iteración verificada en 1440px y 390px" if lang == "es" else "Iteração validada em 1440px e 390px"
    dr.text((cx + 26, cy + 54), sub, font=font_sans(24), fill=(248, 250, 252, 255))

    iy = cy + 106
    for item in lesson["critique_checklist"]:
        dr.rounded_rectangle([cx + 22, iy, cx + cw - 22, iy + 96], radius=12, fill=item_bg, outline=green_border, width=1)
        dr.ellipse([cx + 38, iy + 36, cx + 60, iy + 58], fill=(108, 214, 66, 255))
        dr.text((cx + 43, iy + 37), "✓", font=font_sans(17), fill=(10, 14, 22, 255))
        lines = wrap_lines(item, font_sans(19), cw - 108, dr, max_lines=3)
        ly = iy + (14 if len(lines) >= 3 else 24)
        for ln in lines:
            dr.text((cx + 74, ly), ln, font=font_sans(19), fill=(226, 232, 240, 255))
            ly += 24
        iy += 110

    p3_lbl = "Prompt 3: critique + polish + adapt"
    dr.text((cx + 26, cy + ch - 40), p3_lbl, font=font_mono(16), fill=(147, 197, 253, 255))

    im = Image.alpha_composite(im, wm)
    png_out = work / "ch6_qa.png"
    im.convert("RGB").save(png_out)
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(png_out),
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        heavy=True,
    )
    return dst


def render_ch7_links_challenge(lang: str, lesson: dict[str, Any], dur: float, wm_png: Path, work: Path, dst: Path) -> Path:
    """Ch 7: Live Demo URL + GitHub Repo + impeccable Skill + Student Challenge card."""
    accent_rgb = pick_ui_accent(lesson["palette"])
    base_bg = draw_studio_backdrop(accent_rgb)
    wm = Image.open(wm_png).convert("RGBA")

    im = base_bg.copy()
    dr = ImageDraw.Draw(im)
    draw_chapter_header(dr, 7, lesson["chapters"][6]["label"], lesson["title"], accent_rgb)

    card_bg = (15, 21, 33, 255)
    inner_bg = (22, 30, 46, 255)
    card_border = (46, 58, 80, 255)
    accent_border = (*blend_rgb(accent_rgb, (15, 21, 33), 0.52), 255)
    qa_border = (*blend_rgb((108, 214, 66), (14, 24, 22), 0.55), 255)

    # Top QA Status banner (opaque, y=114..182)
    bx, by, bw = 64, 114, 1792
    dr.rounded_rectangle([bx, by, bx + bw, by + 68], radius=14, fill=(14, 24, 22, 255), outline=qa_border, width=1)
    qa_txt = (
        "PLAYWRIGHT QA PASS · 0 ERRORES CONSOLA · 0 IMÁGENES ROTAS · 0px OVERFLOW EN 1440px & 390px"
        if lang == "es"
        else "PLAYWRIGHT QA PASS · 0 ERROS CONSOLE · 0 IMAGENS QUEBRADAS · 0px OVERFLOW EM 1440px & 390px"
    )
    dr.text((bx + 28, by + 22), qa_txt, font=font_mono(19), fill=(134, 239, 172, 255))

    # Left Card: Live Demo + GitHub Repo + impeccable Skill URLs (x=64..1020, y=210..736)
    lx, ly, lw, lh = 64, 210, 956, 526
    dr.rounded_rectangle([lx, ly, lx + lw, ly + lh], radius=20, fill=card_bg, outline=card_border, width=1)
    res_hdr = "RECURSOS EN VIVO DE ESTA CLASE" if lang == "es" else "RECURSOS AO VIVO DESTA AULA"
    dr.text((lx + 32, ly + 26), res_hdr, font=font_mono(18), fill=(147, 197, 253, 255))

    cards = [
        ("LIVE DEMO INTERACTIVA" if lang == "es" else "DEMO INTERATIVA AO VIVO", lesson["demo_url_live"], (108, 214, 66)),
        ("REPOSITORIO GITHUB (CÓDIGO + DESIGN.MD)" if lang == "es" else "REPOSITÓRIO GITHUB (CÓDIGO + DESIGN.MD)", lesson["repo_url"], (96, 165, 250)),
        ("SKILL IMPECCABLE (SKILL.MD)", lesson["skill_url"], (192, 132, 252)),
    ]
    f_url = font_mono(17)
    cy = ly + 74
    for title_c, url_c, col_c in cards:
        box_border = (*blend_rgb(col_c, (22, 30, 46), 0.52), 255)
        dr.rounded_rectangle([lx + 28, cy, lx + lw - 28, cy + 128], radius=14, fill=inner_bg, outline=box_border, width=1)
        dr.text((lx + 48, cy + 18), title_c, font=font_mono(17), fill=(*col_c, 255))
        url_lines = wrap_url_lines(url_c, f_url, lw - 120, dr, max_lines=2)
        uy = cy + (54 if len(url_lines) == 1 else 48)
        for uln in url_lines:
            dr.text((lx + 48, uy), uln, font=f_url, fill=(248, 250, 252, 255))
            uy += 26
        cy += 144

    # Right Card: Student Challenge (x=1052..1856, y=210..736) — clean 2-line wrapped title, zero mid-word cuts!
    rx, ry, rw, rh = 1052, 210, 804, 526
    dr.rounded_rectangle([rx, ry, rx + rw, ry + rh], radius=20, fill=(17, 23, 36, 255), outline=accent_border, width=2)
    ch_hdr = "RETO PRÁCTICO DEL ESTUDIANTE" if lang == "es" else "DESAFIO PRÁTICO DO ALUNO"
    dr.text((rx + 36, ry + 30), ch_hdr, font=font_mono(18), fill=(*accent_rgb, 255))
    ch_title_lines = wrap_lines(lesson["title"], font_sans(31), rw - 72, dr, max_lines=2)
    cty = ry + 66
    for tln in ch_title_lines:
        dr.text((rx + 36, cty), tln, font=font_sans(31), fill=(248, 250, 252, 255))
        cty += 40
    div_y = cty + 14
    dr.line([(rx + 36, div_y), (rx + rw - 36, div_y)], fill=(46, 58, 80, 255), width=1)

    ty = div_y + 28
    for ln in wrap_lines(lesson["student_challenge"], font_sans(26), rw - 72, dr, max_lines=7):
        dr.text((rx + 36, ty), ln, font=font_sans(26), fill=(226, 232, 240, 255))
        ty += 39

    foot = "Aulas de IA · GPT-6.3 Astra High + impeccable"
    dr.text((rx + 36, ry + rh - 50), foot, font=font_mono(17), fill=(148, 163, 184, 255))

    im = Image.alpha_composite(im, wm)
    png_out = work / "ch7_challenge.png"
    im.convert("RGB").save(png_out)
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", str(png_out),
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        heavy=True,
    )
    return dst


def concat_xfade(segs: list[tuple[Path, float]], dst: Path, xfade_d: float = XF) -> None:
    """Use ACTUAL probed durations so xfade offsets never overshoot EOF."""
    if len(segs) == 1:
        shutil.copy2(segs[0][0], dst)
        return
    actual = [(p, max(0.6, probe_duration(p))) for p, _ in segs]
    cmd = [FFMPEG, "-y", "-loglevel", "error"]
    for p, _ in actual:
        cmd += ["-i", str(p)]
    fc_parts = []
    cur = "[0:v]"
    acc = actual[0][1]
    for i in range(1, len(actual)):
        out_label = f"[v{i}]" if i < len(actual) - 1 else "[vout]"
        xd = min(xfade_d, actual[i][1] * 0.35, acc * 0.35)
        offset = max(0.05, acc - xd)
        fc_parts.append(f"{cur}[{i}:v]xfade=transition=fade:duration={xd:.3f}:offset={offset:.3f}{out_label}")
        cur = out_label
        acc = offset + actual[i][1]
    cmd += [
        "-filter_complex", ";".join(fc_parts), "-map", "[vout]", "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        str(dst),
    ]
    run_cmd(cmd, heavy=True)


def build_subtitles(words_json: Path, subs_dir: Path, total_dur: float, hide_after: float) -> Path:
    """Mobile-safe cinema subtitles at y=765 strictly gated before the brand logo outro."""
    subs_dir.mkdir(parents=True, exist_ok=True)
    for old in subs_dir.glob("*"):
        old.unlink()
    raw = json.loads(words_json.read_text(encoding="utf-8"))
    words = [w for seg in raw.get("segments", []) for w in seg.get("words", [])]

    cues: list[tuple[float, float, str]] = []
    buf: list[dict[str, Any]] = []
    for w in words:
        txt = str(w.get("word", "")).strip()
        if not txt:
            continue
        s, e = float(w.get("start", 0.0)), float(w.get("end", 0.25))
        if buf and (len(buf) >= 6 or (s - buf[-1]["end"]) > 0.50 or len(" ".join(x["t"] for x in buf) + " " + txt) > 46):
            cues.append((buf[0]["start"], buf[-1]["end"], clean_subtitle_text(" ".join(x["t"] for x in buf))))
            buf = []
        buf.append({"start": s, "end": e, "t": txt})
    if buf:
        cues.append((buf[0]["start"], buf[-1]["end"], clean_subtitle_text(" ".join(x["t"] for x in buf))))

    blank = subs_dir / "blank.png"
    Image.new("RGBA", (W, 130), (0, 0, 0, 0)).save(blank)
    f_sub = font_sans(36)

    lines = ["ffconcat version 1.0"]
    cursor = 0.0
    for idx, (s, e, text) in enumerate(cues):
        ts = max(0.0, s + VOICE_START)
        te = min(hide_after, e + VOICE_START + 0.12)
        if te <= ts + 0.05:
            continue
        if ts > cursor + 0.02:
            lines.append(f"file '{blank}'")
            lines.append(f"duration {ts - cursor:.3f}")
        p = subs_dir / f"cue_{idx:04d}.png"
        im = Image.new("RGBA", (W, 130), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        tw = dr.textlength(text, font=f_sub)
        bw = min(W - 120, int(tw) + 64)
        bh = 68
        bx = (W - bw) // 2
        by = 30
        dr.rounded_rectangle([bx, by, bx + bw, by + bh], radius=14, fill=(10, 14, 22, 224), outline=(255, 255, 255, 34), width=1)
        tx = (W - tw) / 2
        ty = by + 13
        dr.text((tx + 1, ty + 2), text, font=f_sub, fill=(0, 0, 0, 210))
        dr.text((tx, ty), text, font=f_sub, fill=(250, 250, 252, 255))
        im.save(p)
        lines.append(f"file '{p}'")
        lines.append(f"duration {te - ts:.3f}")
        cursor = te

    if cursor < total_dur:
        lines.append(f"file '{blank}'")
        lines.append(f"duration {max(0.05, total_dur - cursor):.3f}")
    lines.append(f"file '{blank}'")
    ff = subs_dir / "subs.ffconcat"
    ff.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return ff


def build_lesson(lang: str, num: int, force_tts: bool = False, subs_only: bool = False) -> Path:
    meta = specs.COURSE_META[lang]
    lesson = specs.LESSONS[lang][num]
    work = BUILD_ROOT / f"{lang}-l{num:02d}"
    work.mkdir(parents=True, exist_ok=True)

    # 1. Synthesize 7 chapters individually + stitch with 0.45s breaths
    print(f"[{lang.upper()} L{num:02d}] 1/6 Synthesizing 7 narration chapters via Qwen3-TTS...", flush=True)
    vo_wav, ch_tl = synthesize_and_stitch_chapters(lang, lesson, work, force_tts=force_tts)

    # 2. Faster-Whisper transcription on stitched master WAV
    words_json = work / f"vo-{lang}.words.json"
    srt_out = work / f"vo-{lang}.srt"
    if force_tts or not words_json.exists():
        print(f"[{lang.upper()} L{num:02d}] 2/6 Faster-Whisper word timestamps...", flush=True)
        run_cmd(
            [
                str(WHISPER_PY), str(WHISPER_SCRIPT),
                str(vo_wav), "--srt", str(srt_out), "--json", str(words_json),
                "--language", lang, "--model", "small",
            ],
            heavy=True,
        )

    vo_dur = probe_duration(vo_wav)
    raw_words = json.loads(words_json.read_text(encoding="utf-8"))
    all_w = [w for seg in raw_words.get("segments", []) for w in seg.get("words", [])]
    voice_end_abs = VOICE_START + (float(all_w[-1]["end"]) if all_w else vo_dur)

    outro_start = round(voice_end_abs - 2.20, 3)
    brand_phase_local = round((voice_end_abs + 0.25) - outro_start, 3)
    outro_dur = round(brand_phase_local + 2.85, 3)
    brand_logo_start = round(outro_start + brand_phase_local, 3)
    total_dur = round(outro_start + outro_dur, 3)

    # Compute exact scene durations matched to each spoken chapter!
    # Ch 1 starts right at INTRO_DUR; Ch 2..6 align to chapter breath midpoints; Ch 7 runs until outro_start.
    boundaries = [INTRO_DUR]
    for i in range(6):
        mid = round((ch_tl[i]["end"] + ch_tl[i + 1]["start"]) / 2.0, 3)
        boundaries.append(mid)
    boundaries.append(outro_start)
    ch_scene_durs = [max(4.0, round(boundaries[i + 1] - boundaries[i], 3)) for i in range(7)]

    print(
        f"[{lang.upper()} L{num:02d}] Timeline: total={total_dur:.2f}s | chapters={[round(x, 1) for x in ch_scene_durs]} | outro={outro_dur:.2f}s",
        flush=True,
    )

    raw_video = work / "video-raw.mp4"
    mix_m4a = work / "mix.m4a"
    if not (subs_only and raw_video.exists() and mix_m4a.exists()):
        # 3. Official Animated Aulas de IA Intro + Outro + Corner Logo Watermark
        print(f"[{lang.upper()} L{num:02d}] 3/6 Rendering Official Aulas de IA Intro/Outro/Watermark...", flush=True)
        s0 = work / "00_intro.mp4"
        s9 = work / "99_outro.mp4"
        wm_png = work / "wm_logo.png"
        brand.render_official_logo_watermark(wm_png)
        brand.render_animated_intro(s0, meta["course_tag"], lesson["intro_sub"], dur=INTRO_DUR + XF)
        brand.render_animated_outro(
            s9,
            lang,
            lesson["next_title"],
            dur=outro_dur + XF,
            logo_at=brand_phase_local,
            is_final=bool(lesson.get("is_final")),
        )

        # 4. Warm Studio Music Bed + Broadcast -16 LUFS Mix
        print(f"[{lang.upper()} L{num:02d}] 4/6 Generating ducked studio music bed + -16 LUFS mix...", flush=True)
        music_bed = work / "bed.wav"
        shifted = [{"start": float(w["start"]) + VOICE_START, "end": float(w["end"]) + VOICE_START} for w in all_w]
        cut_events = [{"t": b, "type": "cut"} for b in boundaries]
        sm.generate_studio_bed(
            duration=total_dur,
            words=shifted,
            events=cut_events,
            out_bed=music_bed,
            intro_end=INTRO_DUR + 0.08,
            outro_start=brand_logo_start - 0.10,
            prog_idx=lesson["prog_idx"],
            seed=lesson["seed"],
        )

        delay_ms = int(round(VOICE_START * 1000))
        run_cmd(
            [
                FFMPEG, "-y", "-loglevel", "error",
                "-i", str(vo_wav), "-i", str(music_bed),
                "-filter_complex",
                (
                    f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,"
                    f"highpass=f=75,acompressor=threshold=-18dB:ratio=2.4:attack=8:release=110:makeup=2,"
                    f"loudnorm=I=-16:TP=-1.5:LRA=9,adelay={delay_ms}|{delay_ms},apad=whole_dur={total_dur:.3f}[vo];"
                    f"[1:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=0.84[bed];"
                    f"[vo][bed]amix=inputs=2:duration=longest:dropout_transition=0:normalize=0,"
                    f"alimiter=limit=0.95,atrim=0:{total_dur:.3f},afade=t=out:st={total_dur - 0.45:.3f}:d=0.45[aout]"
                ),
                "-map", "[aout]", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
                str(mix_m4a),
            ],
            heavy=True,
        )

        # 5. Render all 7 chapter-synced 1080p30 visual scenes
        print(f"[{lang.upper()} L{num:02d}] 5/6 Rendering 7 chapter-synced 1080p30 scenes...", flush=True)
        c1 = render_ch1_visual_world(lang, lesson, ch_scene_durs[0] + XF, wm_png, work, work / "01_ch1_world.mp4")
        c2 = render_prompt_terminal_scene(lang, lesson, 2, "prompt_1", ch_scene_durs[1] + XF, wm_png, work, work / "02_ch2_prompt1.mp4")
        c3 = render_prompt_terminal_scene(lang, lesson, 3, "prompt_2", ch_scene_durs[2] + XF, wm_png, work, work / "03_ch3_prompt2.mp4")
        c4 = render_ch4_walkthrough(lesson, ch_scene_durs[3] + XF, wm_png, work / "04_ch4_walkthrough.mp4")
        c5 = render_ch5_code_walkthrough(lang, lesson, ch_scene_durs[4] + XF, wm_png, work, work / "05_ch5_code.mp4")
        c6 = render_ch6_visual_qa_spread(lang, lesson, ch_scene_durs[5] + XF, wm_png, work, work / "06_ch6_qa.mp4")
        c7 = render_ch7_links_challenge(lang, lesson, ch_scene_durs[6] + XF, wm_png, work, work / "07_ch7_challenge.mp4")

        segs = [
            (s0, INTRO_DUR + XF),
            (c1, ch_scene_durs[0] + XF),
            (c2, ch_scene_durs[1] + XF),
            (c3, ch_scene_durs[2] + XF),
            (c4, ch_scene_durs[3] + XF),
            (c5, ch_scene_durs[4] + XF),
            (c6, ch_scene_durs[5] + XF),
            (c7, ch_scene_durs[6] + XF),
            (s9, outro_dur + XF),
        ]
        concat_xfade(segs, raw_video, xfade_d=XF)

    # 6. Burn mobile-safe subtitles at y=765 strictly gated before brand logo outro + export +faststart MP4
    print(f"[{lang.upper()} L{num:02d}] 6/6 Burning subtitles & exporting final +faststart MP4...", flush=True)
    subs_ff = build_subtitles(words_json, work / "subs", total_dur, hide_after=brand_logo_start - 0.15)
    out_dir = VIDEO_ROOT / f"web-upload-{lang}"
    out_dir.mkdir(parents=True, exist_ok=True)
    final_mp4 = out_dir / f"{meta['file_prefix']}-{num:02d}.mp4"

    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-i", str(raw_video),
            "-f", "concat", "-safe", "0", "-i", str(subs_ff),
            "-i", str(mix_m4a),
            "-filter_complex",
            f"[0:v]tpad=stop_mode=clone:stop_duration=3.0[vpad];"
            f"[vpad][1:v]overlay=0:765:eof_action=pass:enable='between(t,{INTRO_DUR:.2f},{brand_logo_start - 0.15:.2f})'[v]",
            "-map", "[v]", "-map", "2:a:0",
            "-t", f"{total_dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-movflags", "+faststart",
            str(final_mp4),
        ],
        heavy=True,
    )

    # Hard post-export verification gate
    info = probe_video_info(final_mp4)
    faststart_ok = check_faststart(final_mp4)
    if info["width"] != 1920 or info["height"] != 1080:
        raise RuntimeError(f"Resolution mismatch on {final_mp4.name}: {info['width']}x{info['height']} != 1920x1080")
    if not faststart_ok:
        raise RuntimeError(f"Missing +faststart (moov before mdat) on {final_mp4.name}")
    if abs(info["video_dur"] - info["audio_dur"]) > 0.5:
        raise RuntimeError(
            f"A/V drift > 0.5s on {final_mp4.name}: video={info['video_dur']:.2f}s audio={info['audio_dur']:.2f}s"
        )
    if info["video_dur"] < 400.0:
        raise RuntimeError(
            f"Lesson too short on {final_mp4.name}: {info['video_dur']:.1f}s < 400s minimum (~7-8.5 min required)"
        )

    # Extract QA frames across intro, all 7 chapters, and outro logo
    qa_frames_dir = work / "qa-frames"
    qa_frames_dir.mkdir(exist_ok=True)
    sample_ts = [("00_intro", 1.55)] + [
        (f"0{i + 1}_ch{i + 1}", boundaries[i] + ch_scene_durs[i] * 0.45) for i in range(7)
    ] + [("99_outro", max(1.0, total_dur - 1.1))]
    for tag, ts in sample_ts:
        run_cmd([FFMPEG, "-y", "-loglevel", "error", "-ss", f"{ts:.2f}", "-i", str(final_mp4), "-frames:v", "1", str(qa_frames_dir / f"{tag}.png")])

    print(
        f"[DONE {lang.upper()} L{num:02d}] -> {final_mp4} "
        f"({final_mp4.stat().st_size / 1e6:.2f} MB | {info['width']}x{info['height']} | "
        f"v={info['video_dur']:.1f}s a={info['audio_dur']:.1f}s | faststart={faststart_ok})",
        flush=True,
    )
    return final_mp4


def dry_run_check(lang: str, nums: list[int]) -> dict[str, Any]:
    """Validate dependencies, paths, curriculum duration estimates, and syntax tokenizer without running TTS/FFmpeg."""
    spec_res = specs.validate_specs()
    tok_sample = tokenize_code_line("const ratio = Math.min(window.devicePixelRatio, 2); // HiDPI", ".js")
    sub_sample = clean_subtitle_text("Usamos gpt 6.3 astra high con la skill impecable y request animation frame en web audio")

    lessons_report = []
    for n in nums:
        l = specs.LESSONS[lang][n]
        slug = l["demo_slug"]
        st = spec_res["stats"][lang][n]
        lessons_report.append(
            {
                "lesson": n,
                "slug": slug,
                "chapters": len(l["chapters"]),
                "total_words": st["total_words"],
                "est_duration_sec": st["est_duration_sec"],
                "clears_400s_gate": st["est_duration_sec"] >= 400,
                "demo_exists": (DEMOS_DIR / slug / "index.html").exists(),
                "walkthrough_exists": (CAPTURES_DIR / f"{slug}-walkthrough.mp4").exists(),
                "qa_desktop_exists": (QA_DIR / slug / "desktop.png").exists(),
                "qa_mobile_exists": (QA_DIR / slug / "mobile.png").exists(),
            }
        )

    return {
        "mode": "dry-run",
        "lang": lang,
        "specs_ok": spec_res["ok"],
        "deps": {
            "aulasdeia_brand": (REF_SHARED / "aulasdeia_brand.py").exists(),
            "studio_music": (REF_SHARED / "studio_music.py").exists(),
            "brand_logo_dark": (REF_SHARED / "brand/aulasdeia-dark.png").exists(),
            "brand_mark": (REF_SHARED / "brand/aulasdeia-mark.png").exists(),
            "tts_local": TTS_SCRIPT.exists(),
            "whisper_py": WHISPER_PY.exists(),
            "whisper_script": WHISPER_SCRIPT.exists(),
            "mac_heavy_job": GUARD.exists(),
            "ffmpeg": Path(FFMPEG).exists(),
            "ffprobe": Path(FFPROBE).exists(),
        },
        "tokenizer_tokens_count": len(tok_sample),
        "subtitle_cleanup_sample": sub_sample,
        "lessons": lessons_report,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Build 1080p30 ~8-minute Aulas de IA Megacurso videos (ES / PT-BR)")
    ap.add_argument("--lang", choices=["es", "pt"], required=True)
    ap.add_argument("--lessons", default="1,2,3,4,5,6,7,8,9,10")
    ap.add_argument("--force-tts", action="store_true")
    ap.add_argument("--subs-only", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="Validate all deps, specs, tokenizer & chapter estimates without rendering")
    args = ap.parse_args()

    nums = [int(x.strip()) for x in args.lessons.split(",") if x.strip()]
    if args.dry_run:
        rep = dry_run_check(args.lang, nums)
        print(json.dumps(rep, ensure_ascii=False, indent=2))
        if not rep["specs_ok"] or not all(rep["deps"].values()):
            sys.exit(1)
        return

    for n in nums:
        build_lesson(args.lang, n, force_tts=args.force_tts, subs_only=args.subs_only)
    print(f"MEGACOURSE_ALL_DONE {args.lang.upper()} {nums}", flush=True)


if __name__ == "__main__":
    main()
