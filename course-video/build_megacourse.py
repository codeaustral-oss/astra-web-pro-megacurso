#!/opt/homebrew/opt/python@3.13/bin/python3.13
"""
100% REAL-FOOTAGE Broadcast 1080p30 Course Video Pipeline for Aulas de IA Megacurso:
"Diseño Web y Productos Pro con GPT-6.3 Astra High" (10 lessons ES + 10 lessons PT-BR, ~8 min each).

ZERO static PIL slide decks, ZERO fake terminals, ZERO fake browser chrome.
Every single second between the Official Animated Aulas de IA Intro and Outro is 100% REAL
recorded 1080p30 Chrome / GitHub / Dark-Mode Codex Desktop video footage + official corner badge
+ zero-drift mobile-safe cinema subtitles (y=765, strictly gated before Outro logo):

- Intro (2.80s): Official Animated Aulas de IA Logo Intro (aulasdeia_brand.py)
- Ch 1: Full-screen REAL Chrome Hero & First Scroll (`captures/<slug>-walkthrough.mp4`, 0%..40%)
- Ch 2: 100% REAL Dark-Mode Codex Desktop Turn 1 (`real-codex-captures/{lang}-l{NN}-raw.mp4`)
- Ch 3: 100% REAL Dark-Mode Codex Desktop Turn 2 (`real-codex-captures/{lang}-l{NN}-raw.mp4`)
- Ch 4: Full-screen REAL Chrome Interactive Walkthrough (`captures/<slug>-walkthrough.mp4`, 20%..100%)
- Ch 5: Full-screen REAL Chrome browsing actual source code on GitHub Dark Mode (`captures/<slug>-github-code.mp4`)
- Ch 6A (52%): 100% REAL Dark-Mode Codex Desktop Turn 3 (`impeccable` critique + audit table)
- Ch 6B (48%): Full-screen REAL Live Dual-Viewport Desktop 1440px + Mobile 390px Chrome (`captures/<slug>-mobile-qa.mp4`)
- Ch 7: Full-screen REAL Chrome Showcase Hub + Public GitHub Repo + `impeccable` SKILL.md (`captures/<slug>-repo-live.mp4`)
- Outro: Official Animated Aulas de IA Bridge ("En la próxima clase / Na próxima aula") -> Logo
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path
from typing import Any

from PIL import Image, ImageDraw, ImageFont

PROJECT_ROOT = Path("/Users/gerardo/Projects/astra-web-pro-megacurso")
DEMOS_DIR = PROJECT_ROOT / "demos"
VIDEO_ROOT = PROJECT_ROOT / "course-video"
CAPTURES_DIR = VIDEO_ROOT / "captures"
REAL_CODEX_DIR = VIDEO_ROOT / "real-codex-captures"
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
    (r"\bskills\s+barra\s+impec[aá](?:ble|vel)\s+barra\s+skill\.?md\b", "skills/impeccable/SKILL.md"),
    (r"\b(?:[Ss]kill\s*[.,]?\s*p?md|SKL-MD|skill\s+punto\s+md|skill\s+ponto\s+md)\b", "SKILL.md"),
    (r"\b(?:de\s+zin|zin|esin|dsin|dsien|deesin|desezim|desin|deicin|thesame|thesign|cain|dsm|sign)\s*\.\s*md\b", "DESIGN.md"),
    (r"\b[sd]ein\s*\.?\s*md\b", "DESIGN.md"),
    (r"\b(?:design\s+punto\s+md|design\s+ponto\s+md|design\s*[.,]?\s*md)\b", "DESIGN.md"),
    (r"\b(?:codostral\s*os\s*barra|codostralos\s+barra|codostral\s+os\s+barra|codostral\s+barra)\b", "codeaustral-oss/"),
    (r"\b(?:codostralossys|codostralos|codostral\s*os|codostral)\b", "codeaustral-oss"),
    (r"\bastra\s*web\s*pro\s*megacurso\b", "astra-web-pro-megacurso"),
    (r"\bdemos\s+barra\s+astra\s*web\s*pro\s+barra\b", "demos/astra-web-pro/"),
    (r"\badapte\s+la\s+skill\b", "adapt de la skill"),
    (r"\b[Aa][Dd][Aa][Pp]\b", "adapt"),
    (r"\b(?:Inoki|hinoki)\b", "Hinoki"),
    (r"\bTactile\s*Sync\b", "Tactile Synth"),
    (r"\bEther\s*Drift\b", "Aether Drift"),
    (r"\belix\s*bio\b", "Helix Bio"),
    (r"\bTerma\s+Patagonia\b", "Termas Patagonia"),
    (r"\bMonoli(?:t|ds?)\s+Drop\b", "Monolith Drop"),
    (r"\b(?:Kinetic|Kinect)\s+OS\b", "Kinetik OS"),
    (r"\.demo\s*\.astrawebpro\s*\.?", "/demos/astra-web-pro/"),
    (r"(medios\s+)Preferred\b", r"\1prefers"),
    (r"\ben\s+el\s+UD\b", "en el HUD"),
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
    full = (["python3", str(GUARD), "run", "--"] + cmd) if heavy else cmd
    subprocess.run(full, check=True)


def font_sans(size: int) -> ImageFont.FreeTypeFont:
    try:
        return ImageFont.truetype(FONT_SANS, size)
    except Exception:
        return ImageFont.load_default()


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


# ---------------------------------------------------------------------------
# Audio Synthesis (7 chapters stitched with 0.45s natural breaths) + Whisper
# ---------------------------------------------------------------------------
def synthesize_and_stitch_chapters(lang: str, lesson: dict[str, Any], work: Path, force_tts: bool = False) -> tuple[Path, list[dict[str, Any]]]:
    """Synthesize each of the 7 chapters separately via Qwen3-TTS (or reuse pre-synthesized GPU audio) and stitch with 0.45s breaths."""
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

    breath_wav = ch_dir / "breath_045.wav"
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
            "-t", f"{BREATH_GAP:.3f}",
            "-c:a", "pcm_s16le",
            str(breath_wav),
        ],
        heavy=False,
    )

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
# 100% REAL VIDEO FOOTAGE Splicers (Chrome Walkthrough, GitHub, Mobile QA, Codex)
# ---------------------------------------------------------------------------
def _assert_exact_duration(path: Path, target_dur: float, label: str, tol: float = 0.05) -> float:
    actual = probe_duration(path)
    if abs(actual - target_dur) > tol:
        raise RuntimeError(
            f"Duration drift on {label} ({path.name}): actual={actual:.3f}s vs target={target_dur:.3f}s (tol={tol:.2f}s)"
        )
    return actual


def cut_and_fit_codex(src: Path, start: float, end: float, target_dur: float, wm_png: Path, dst: Path) -> Path:
    """Bulletproof CFR trim + speed-fit + tpad clone safety for VFR winrec Codex Desktop captures."""
    if not src.exists():
        raise FileNotFoundError(f"Missing real video capture: {src}")
    raw_dur = max(1.0, probe_duration(src))
    s = max(0.0, min(start, max(0.0, raw_dur - 1.5)))
    e = max(s + 1.0, min(end, raw_dur))
    src_span = max(0.5, e - s)
    pts_factor = target_dur / src_span
    fc = (
        f"[0:v]fps={FPS},trim=start={s:.3f}:end={e:.3f},setpts=(PTS-STARTPTS)*{pts_factor:.5f},"
        f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=decrease,"
        f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=#171717,setsar=1,"
        f"tpad=stop_mode=clone:stop_duration=4.0,trim=duration={target_dur:.3f},setpts=PTS-STARTPTS,format=yuv420p[bg];"
        f"[bg][1:v]overlay=0:0:shortest=1[v]"
    )
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-i", str(src),
            "-loop", "1", "-framerate", str(FPS), "-t", f"{target_dur:.3f}", "-i", str(wm_png),
            "-filter_complex", fc, "-map", "[v]", "-an",
            "-t", f"{target_dur:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        heavy=True,
    )
    _assert_exact_duration(dst, target_dur, dst.name)
    return dst


def cut_and_fit_video(
    src: Path,
    start_frac: float,
    end_frac: float,
    target_dur: float,
    wm_png: Path,
    dst: Path,
    pad_color: str = "#0d1117",
) -> Path:
    """Trim [start_frac..end_frac] of any 100% real recorded Chrome/GitHub MP4 to exact target_dur (±0.05s) + wm_png."""
    if not src.exists():
        raise FileNotFoundError(
            f"Missing REAL Chrome/GitHub video capture: {src}. "
            f"Record real footage before rendering (static PIL slides are forbidden)."
        )
    raw_dur = max(1.0, probe_duration(src))
    sf = max(0.0, min(0.95, start_frac))
    ef = max(sf + 0.05, min(1.0, end_frac))
    s = raw_dur * sf
    e = raw_dur * ef
    src_span = max(0.5, e - s)
    pts_factor = target_dur / src_span
    fc = (
        f"[0:v]fps={FPS},trim=start={s:.3f}:end={e:.3f},setpts=(PTS-STARTPTS)*{pts_factor:.5f},"
        f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=decrease,"
        f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color={pad_color},setsar=1,"
        f"tpad=stop_mode=clone:stop_duration=4.0,trim=duration={target_dur:.3f},setpts=PTS-STARTPTS,format=yuv420p[bg];"
        f"[bg][1:v]overlay=0:0:shortest=1[v]"
    )
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-i", str(src),
            "-loop", "1", "-framerate", str(FPS), "-t", f"{target_dur:.3f}", "-i", str(wm_png),
            "-filter_complex", fc, "-map", "[v]", "-an",
            "-t", f"{target_dur:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        heavy=True,
    )
    _assert_exact_duration(dst, target_dur, dst.name)
    return dst


def _normalize_exact_duration(src: Path, target_dur: float, dst: Path) -> Path:
    """Lock any crossfaded composite clip to exact target_dur (±0.03s) via tpad+trim so drift NEVER accumulates."""
    actual = probe_duration(src)
    if abs(actual - target_dur) <= 0.03:
        if src != dst:
            shutil.copy2(src, dst)
        return dst
    run_cmd(
        [
            FFMPEG, "-y", "-loglevel", "error",
            "-i", str(src),
            "-vf", f"fps={FPS},tpad=stop_mode=clone:stop_duration=2.0,trim=duration={target_dur:.3f},setpts=PTS-STARTPTS,format=yuv420p",
            "-an", "-t", f"{target_dur:.3f}",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
            str(dst),
        ],
        heavy=True,
    )
    _assert_exact_duration(dst, target_dur, dst.name, tol=0.05)
    return dst


def render_real_codex_turn(
    lang: str,
    num: int,
    turn_idx: int,
    dur: float,
    wm_png: Path,
    work: Path,
    dst: Path,
) -> Path:
    """Smart-edit 100% REAL Dark-Mode Codex Desktop (GPT-6.3 Astra High) VM recordings using timeline.json.

    Skips silent AI thinking pauses by crossfading Window A (char-by-char typing + Submit click)
    into Window B (real GPT-6.3 Astra High output + golden CUA pointer review), then locks exact `dur` (±0.05s).
    NEVER falls back to any fake/mock terminal!
    """
    raw_src = REAL_CODEX_DIR / f"{lang}-l{num:02d}-raw.mp4"
    tl_json = REAL_CODEX_DIR / f"{lang}-l{num:02d}-timeline.json"
    if not raw_src.exists():
        raise FileNotFoundError(
            f"Missing REAL Codex Desktop capture: {raw_src}. "
            f"Record the isolated VM Codex Desktop session before rendering (fake terminals are forbidden)."
        )

    src_dur = max(2.0, probe_duration(raw_src))
    ev_map: dict[str, float] = {}
    if tl_json.exists():
        raw_tl = json.loads(tl_json.read_text(encoding="utf-8"))
        for ev in raw_tl.get("events", []):
            ev_map[str(ev["event"])] = float(ev["t"])

    stop_t = min(src_dur, ev_map.get("stop", src_dur))

    if turn_idx == 1:
        wa_s = 0.3
        wa_e = min(stop_t - 0.5, ev_map.get("wait_p1_start", src_dur * 0.20) + 2.8)
        wb_s = max(wa_e + 0.1, ev_map.get("review_p1_start", src_dur * 0.28) - 1.2)
        wb_e = min(stop_t - 0.2, ev_map.get("review_p1_done", src_dur * 0.36) + 0.5)
        frac_a, frac_b = 0.58, 0.42
    elif turn_idx == 2:
        wa_s = max(0.3, ev_map.get("focus_composer_2", src_dur * 0.36) - 0.5)
        wa_e = min(stop_t - 0.5, ev_map.get("wait_p2_start", src_dur * 0.54) + 2.8)
        wb_s = max(wa_e + 0.1, ev_map.get("review_p2_start", src_dur * 0.60) - 1.2)
        wb_e = min(stop_t - 0.2, ev_map.get("review_p2_done", src_dur * 0.68) + 0.5)
        frac_a, frac_b = 0.55, 0.45
    elif turn_idx == 3:
        has_p3 = any(k in ev_map for k in ("focus_composer_3", "type_p3_start", "wait_p3_start", "review_p3_start"))
        if not has_p3:
            fb_s = max(0.3, ev_map.get("review_p2_start", src_dur * 0.66))
            fb_e = max(fb_s + 1.5, stop_t - 0.3)
            return cut_and_fit_codex(raw_src, fb_s, fb_e, dur, wm_png, dst)
        wa_s = max(0.3, ev_map.get("focus_composer_3", ev_map.get("type_p3_start", src_dur * 0.68)) - 0.5)
        wa_e = min(stop_t - 0.5, ev_map.get("wait_p3_start", src_dur * 0.82) + 2.5)
        wb_s = max(wa_e + 0.1, ev_map.get("review_p3_start", src_dur * 0.88) - 1.0)
        wb_e = max(wb_s + 1.2, stop_t - 0.3)
        frac_a, frac_b = 0.52, 0.48
    else:
        raise ValueError(f"Unsupported Codex turn_idx={turn_idx}; expected 1, 2, or 3")

    valid_a = wa_e > wa_s + 1.0
    valid_b = wb_e > wb_s + 1.0

    if valid_a and valid_b:
        dur_a = max(2.0, round(dur * frac_a + XF, 3))
        dur_b = max(2.0, round(dur - (dur_a - XF), 3))
        seg_a = work / f"codex_t{turn_idx}_a.mp4"
        seg_b = work / f"codex_t{turn_idx}_b.mp4"
        raw_joined = work / f"codex_t{turn_idx}_joined.mp4"
        cut_and_fit_codex(raw_src, wa_s, wa_e, dur_a, wm_png, seg_a)
        cut_and_fit_codex(raw_src, wb_s, wb_e, dur_b, wm_png, seg_b)
        concat_xfade([(seg_a, dur_a), (seg_b, dur_b)], raw_joined, xfade_d=XF)
        return _normalize_exact_duration(raw_joined, dur, dst)

    if valid_a:
        return cut_and_fit_codex(raw_src, wa_s, wa_e, dur, wm_png, dst)
    if valid_b:
        return cut_and_fit_codex(raw_src, wb_s, wb_e, dur, wm_png, dst)
    return cut_and_fit_codex(raw_src, 0.3, max(2.0, stop_t - 0.3), dur, wm_png, dst)


def concat_xfade(
    segs: list[tuple[Path, float]],
    dst: Path,
    xfade_d: float = XF,
    expected_starts: list[tuple[str, float]] | None = None,
) -> list[tuple[str, float]]:
    """Crossfade segments using ACTUAL probed durations and verify exact chapter start alignment (<=0.10s drift)."""
    if len(segs) == 1:
        shutil.copy2(segs[0][0], dst)
        return [(segs[0][0].name, 0.0)]

    actual = [(p, max(0.6, probe_duration(p))) for p, _ in segs]
    cmd = [FFMPEG, "-y", "-loglevel", "error"]
    for p, _ in actual:
        cmd += ["-i", str(p)]

    fc_parts = []
    cur = "[0:v]"
    acc = actual[0][1]
    actual_starts: list[tuple[str, float]] = [(actual[0][0].name, 0.0)]

    for i in range(1, len(actual)):
        out_label = f"[v{i}]" if i < len(actual) - 1 else "[vout]"
        xd = min(xfade_d, actual[i][1] * 0.35, acc * 0.35)
        offset = max(0.05, acc - xd)
        actual_starts.append((actual[i][0].name, round(offset, 3)))
        fc_parts.append(f"{cur}[{i}:v]xfade=transition=fade:duration={xd:.3f}:offset={offset:.3f}{out_label}")
        cur = out_label
        acc = offset + actual[i][1]

    if expected_starts is not None:
        assert len(expected_starts) == len(actual_starts), "expected_starts length mismatch"
        print("  [SYNC AUDIT] Segment actual_start vs expected_start:", flush=True)
        for (lbl, exp_t), (fname, act_t) in zip(expected_starts, actual_starts):
            drift = act_t - exp_t
            print(f"    {lbl:14s} ({fname:24s}): actual={act_t:7.3f}s  expected={exp_t:7.3f}s  drift={drift:+.3f}s", flush=True)
            if abs(drift) > 0.10:
                raise RuntimeError(f"Chapter sync drift > 0.10s at {lbl}: actual={act_t:.3f}s vs expected={exp_t:.3f}s")

    cmd += [
        "-filter_complex", ";".join(fc_parts), "-map", "[vout]", "-an",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
        str(dst),
    ]
    run_cmd(cmd, heavy=True)
    return actual_starts


# ---------------------------------------------------------------------------
# ZERO-DRIFT Mobile-Safe Cinema Subtitles (y=765, gated strictly before Outro)
# ---------------------------------------------------------------------------
def build_subtitles(words_json: Path, subs_dir: Path, total_dur: float, hide_after: float) -> Path:
    """Build zero-drift ffconcat cinema subtitles at y=765 strictly locked to absolute wall clock (±0.002s)."""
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
    emitted_sum = 0.0

    for idx, (s, e, text) in enumerate(cues):
        raw_ts = max(0.0, s + VOICE_START)
        next_ts = (cues[idx + 1][0] + VOICE_START) if (idx + 1 < len(cues)) else hide_after
        actual_ts = max(cursor, raw_ts)
        te = min(hide_after, next_ts, e + VOICE_START + 0.12)

        if te <= actual_ts + 0.05:
            continue

        # Emit exact gap from `cursor` to `actual_ts` so ffconcat wall clock NEVER drifts!
        gap = actual_ts - cursor
        if gap > 0.002:
            lines.append(f"file '{blank}'")
            lines.append(f"duration {gap:.4f}")
            emitted_sum += gap
            cursor = actual_ts

        cue_dur = te - cursor
        if cue_dur <= 0.05:
            continue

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
        lines.append(f"duration {cue_dur:.4f}")
        emitted_sum += cue_dur
        cursor = te

    if cursor < total_dur:
        tail = max(0.05, total_dur - cursor)
        lines.append(f"file '{blank}'")
        lines.append(f"duration {tail:.4f}")
        emitted_sum += tail
        cursor += tail
    lines.append(f"file '{blank}'")

    if abs(emitted_sum - total_dur) >= 0.25 or abs(emitted_sum - cursor) >= 0.01:
        raise RuntimeError(
            f"Subtitle timeline drift assertion failed: emitted={emitted_sum:.4f}s cursor={cursor:.4f}s total={total_dur:.4f}s"
        )

    ff = subs_dir / "subs.ffconcat"
    ff.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return ff


def build_lesson(lang: str, num: int, force_tts: bool = False, subs_only: bool = False) -> Path:
    meta = specs.COURSE_META[lang]
    lesson = specs.LESSONS[lang][num]
    slug = lesson["demo_slug"]
    work = BUILD_ROOT / f"{lang}-l{num:02d}"
    work.mkdir(parents=True, exist_ok=True)

    # 1. Synthesize 7 chapters individually + stitch with 0.45s breaths (or reuse pre-built audio + timeline)
    print(f"[{lang.upper()} L{num:02d}] 1/6 Loading/synthesizing 7 narration chapters...", flush=True)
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

    # Exact chapter boundaries from chapters_timeline.json (Ch 1 starts at INTRO_DUR; Ch 2..7 at mid-breaths)
    boundaries = [INTRO_DUR]
    for i in range(6):
        mid = round((ch_tl[i]["end"] + ch_tl[i + 1]["start"]) / 2.0, 3)
        boundaries.append(mid)
    boundaries.append(outro_start)
    ch_scene_durs = [max(4.0, round(boundaries[i + 1] - boundaries[i], 3)) for i in range(7)]

    print(
        f"[{lang.upper()} L{num:02d}] Timeline: total={total_dur:.2f}s | boundaries={[round(b, 2) for b in boundaries]} | outro={outro_dur:.2f}s",
        flush=True,
    )

    raw_video = work / "video-raw.mp4"
    mix_m4a = work / "mix.m4a"
    if not (subs_only and raw_video.exists() and mix_m4a.exists()):
        # 3. Official Animated Aulas de IA Intro + Outro + Corner Logo Watermark
        print(f"[{lang.upper()} L{num:02d}] 3/6 Rendering Official Aulas de IA Intro/Outro/Watermark...", flush=True)
        s0_raw = work / "00_intro_raw.mp4"
        s0 = work / "00_intro.mp4"
        s9 = work / "99_outro.mp4"
        wm_png = work / "wm_logo.png"
        brand.render_official_logo_watermark(wm_png)
        brand.render_animated_intro(s0_raw, meta["course_tag"], lesson["intro_sub"], dur=INTRO_DUR + XF)
        _normalize_exact_duration(s0_raw, INTRO_DUR + XF, s0)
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

        # 5. Composite 100% REAL 1080p30 Video Footage across all 7 Chapters (ZERO static PIL slides!)
        print(f"[{lang.upper()} L{num:02d}] 5/6 Compositing 100% REAL 1080p30 video clips (Chrome + Codex + GitHub)...", flush=True)
        walkthrough_mp4 = CAPTURES_DIR / f"{slug}-walkthrough.mp4"
        github_code_mp4 = CAPTURES_DIR / f"{slug}-github-code.mp4"
        mobile_qa_mp4 = CAPTURES_DIR / f"{slug}-mobile-qa.mp4"
        repo_live_mp4 = CAPTURES_DIR / f"{slug}-repo-live.mp4"

        d1 = round(ch_scene_durs[0] + XF, 3)
        d2 = round(ch_scene_durs[1] + XF, 3)
        d3 = round(ch_scene_durs[2] + XF, 3)
        d4 = round(ch_scene_durs[3] + XF, 3)
        d5 = round(ch_scene_durs[4] + XF, 3)
        ch6a_net = round(ch_scene_durs[5] * 0.52, 3)
        ch6b_net = round(ch_scene_durs[5] - ch6a_net, 3)
        d6a = round(ch6a_net + XF, 3)
        d6b = round(ch6b_net + XF, 3)
        d7 = round(ch_scene_durs[6] + XF, 3)

        c1 = cut_and_fit_video(walkthrough_mp4, 0.00, 0.40, d1, wm_png, work / "01_ch1_hero.mp4")
        c2 = render_real_codex_turn(lang, num, 1, d2, wm_png, work, work / "02_ch2_codex_p1.mp4")
        c3 = render_real_codex_turn(lang, num, 2, d3, wm_png, work, work / "03_ch3_codex_p2.mp4")
        c4 = cut_and_fit_video(walkthrough_mp4, 0.20, 1.00, d4, wm_png, work / "04_ch4_walkthrough.mp4")
        c5 = cut_and_fit_video(github_code_mp4, 0.00, 1.00, d5, wm_png, work / "05_ch5_github_code.mp4")
        c6a = render_real_codex_turn(lang, num, 3, d6a, wm_png, work, work / "06a_ch6_codex_p3.mp4")
        c6b = cut_and_fit_video(mobile_qa_mp4, 0.00, 1.00, d6b, wm_png, work / "06b_ch6_mobile_qa.mp4")
        c7 = cut_and_fit_video(repo_live_mp4, 0.00, 1.00, d7, wm_png, work / "07_ch7_repo_live.mp4")

        segs = [
            (s0, INTRO_DUR + XF),
            (c1, d1),
            (c2, d2),
            (c3, d3),
            (c4, d4),
            (c5, d5),
            (c6a, d6a),
            (c6b, d6b),
            (c7, d7),
            (s9, outro_dur + XF),
        ]
        expected_starts = [
            ("Intro", 0.0),
            ("Ch 1 Hero", boundaries[0]),
            ("Ch 2 Codex P1", boundaries[1]),
            ("Ch 3 Codex P2", boundaries[2]),
            ("Ch 4 Chrome", boundaries[3]),
            ("Ch 5 GitHub", boundaries[4]),
            ("Ch 6A CodexP3", boundaries[5]),
            ("Ch 6B MobQA", round(boundaries[5] + ch6a_net, 3)),
            ("Ch 7 RepoLive", boundaries[6]),
            ("Outro", boundaries[7]),
        ]
        concat_xfade(segs, raw_video, xfade_d=XF, expected_starts=expected_starts)

    # 6. Burn ZERO-DRIFT mobile-safe subtitles at y=765 strictly gated before brand logo outro + export +faststart MP4
    print(f"[{lang.upper()} L{num:02d}] 6/6 Burning zero-drift subtitles & exporting final +faststart MP4...", flush=True)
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

    # Extract QA frames across intro, all 7 real-footage chapters (incl. 6A & 6B), and outro logo
    qa_frames_dir = work / "qa-frames"
    qa_frames_dir.mkdir(exist_ok=True)
    sample_ts = [
        ("00_intro", 1.55),
        ("01_ch1_hero", boundaries[0] + ch_scene_durs[0] * 0.45),
        ("02_ch2_codex_p1", boundaries[1] + ch_scene_durs[1] * 0.45),
        ("03_ch3_codex_p2", boundaries[2] + ch_scene_durs[2] * 0.45),
        ("04_ch4_walkthrough", boundaries[3] + ch_scene_durs[3] * 0.45),
        ("05_ch5_github_code", boundaries[4] + ch_scene_durs[4] * 0.45),
        ("06a_ch6_codex_p3", boundaries[5] + ch_scene_durs[5] * 0.25),
        ("06b_ch6_mobile_qa", boundaries[5] + ch_scene_durs[5] * 0.76),
        ("07_ch7_repo_live", boundaries[6] + ch_scene_durs[6] * 0.45),
        ("99_outro", max(1.0, total_dur - 1.1)),
    ]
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
    """Validate dependencies, paths, curriculum duration estimates, and real video capture readiness."""
    spec_res = specs.validate_specs()
    sub_sample = clean_subtitle_text("Usamos gpt 6.3 astra high con la skill impecable, sein.md y request animation frame en web audio")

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
                "github_code_exists": (CAPTURES_DIR / f"{slug}-github-code.mp4").exists(),
                "mobile_qa_exists": (CAPTURES_DIR / f"{slug}-mobile-qa.mp4").exists(),
                "repo_live_exists": (CAPTURES_DIR / f"{slug}-repo-live.mp4").exists(),
                "real_codex_exists": (REAL_CODEX_DIR / f"{lang}-l{n:02d}-raw.mp4").exists(),
                "real_codex_timeline_exists": (REAL_CODEX_DIR / f"{lang}-l{n:02d}-timeline.json").exists(),
            }
        )

    return {
        "mode": "dry-run",
        "lang": lang,
        "zero_static_pil_slides": True,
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
        "subtitle_cleanup_sample": sub_sample,
        "lessons": lessons_report,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="Build 100% real-footage 1080p30 ~8-minute Aulas de IA Megacurso videos (ES / PT-BR)")
    ap.add_argument("--lang", choices=["es", "pt"], required=True)
    ap.add_argument("--lessons", default="1,2,3,4,5,6,7,8,9,10")
    ap.add_argument("--force-tts", action="store_true")
    ap.add_argument("--subs-only", action="store_true")
    ap.add_argument("--dry-run", action="store_true", help="Validate all deps, specs & real video capture readiness without rendering")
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
