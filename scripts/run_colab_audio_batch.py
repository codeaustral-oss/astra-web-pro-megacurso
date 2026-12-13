#!/opt/homebrew/opt/python@3.13/bin/python3.13
"""
Host orchestrator: offloads all 10 lessons (70 chapters) of Qwen3-TTS + Faster-Whisper large-v3-turbo
for one language (es or pt) onto a Google Colab GPU, downloads lossless FLAC + Whisper JSONs,
converts to 48kHz stereo vo-<lang>.wav directly inside course-video/build/<lang>-l<NN>/,
and tears down the Colab session automatically.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from pathlib import Path

PROJECT_ROOT = Path("/Users/gerardo/Projects/astra-web-pro-megacurso")
VIDEO_ROOT = PROJECT_ROOT / "course-video"
BUILD_ROOT = VIDEO_ROOT / "build"
COLAB = "/Users/gerardo/.local/bin/colab"
FFMPEG = "/opt/homebrew/bin/ffmpeg"
REF_DIR = Path("/Users/gerardo/.gemini/antigravity/brain/0a32f0c9-40f1-42e5-8b58-2e6379c69fe4/scratch/revoice")
LEXICON_DIR = Path("/Users/gerardo/Projects/course-studio/mac")

sys.path.insert(0, str(VIDEO_ROOT))
import course_specs_mega as specs

REF_TEXTS = {
    "es": "Hola, soy Gerardo Salazar. En Cursalo dos mil veintisiete aprenderás con claridad, práctica en simuladores tres D y criterio técnico real.",
    "pt": "Olá, eu sou Gerardo Salazar. Na Cursalo dois mil e vinte e sete você aprende com clareza, prática em simuladores três D e critério técnico real.",
}

EXTRA_ES = [
    (r"\bGPT-6\.3\b", "yi pi tí seis punto tres"),
    (r"\bGPT\b", "yi pi tí"),
    (r"\bHTML5\b", "hache te eme ele cinco"),
    (r"\bHTML\b", "hache te eme ele"),
    (r"\bCSS\b", "ce ese ese"),
    (r"\bSVG\b", "ese ve ge"),
    (r"\bGPU\b", "ge pe u"),
    (r"\bOLED\b", "oled"),
    (r"\bOHLC\b", "o hache ele ce"),
    (r"\bARIA\b", "aria"),
    (r"\bCodex\b", "Códex"),
    (r"\bPlaywright\b", "Pléirait"),
    (r"\bCmd\+K\b", "Comando K"),
    (r"\bCtrl\+K\b", "Control K"),
    (r"\bIA\b", "i a"),
    (r"\bprompts\b", "prómpts"),
    (r"\bprompt\b", "prómpt"),
]

EXTRA_PT = [
    (r"\bGPT-6\.3\b", "Gê Pê Tê seis ponto três"),
    (r"\bGPT\b", "Gê Pê Tê"),
    (r"\bHTML5\b", "agá tê eme ele cinco"),
    (r"\bHTML\b", "agá tê eme ele"),
    (r"\bCSS\b", "cê esse esse"),
    (r"\bSVG\b", "esse vê gê"),
    (r"\bGPU\b", "gê pê u"),
    (r"\bOHLC\b", "ó agá ele cê"),
    (r"\bCodex\b", "Códex"),
    (r"\bCmd\+K\b", "Comando K"),
    (r"\bCtrl\+K\b", "Control K"),
    (r"\bIA\b", "i á"),
]


def normalize_spoken(text: str, lang: str) -> str:
    out = text
    if lang == "es" and (LEXICON_DIR / "lexicon_es.py").exists():
        sys.path.insert(0, str(LEXICON_DIR))
        try:
            from lexicon_es import speakable  # type: ignore

            out = speakable(out)
        except Exception:
            pass
    rules = EXTRA_ES if lang == "es" else EXTRA_PT
    for pat, rep in rules:
        out = re.sub(pat, rep, out)
    return out


def sh(cmd: list[str], check: bool = True) -> str:
    res = subprocess.run(cmd, capture_output=True, text=True)
    if check and res.returncode != 0:
        raise RuntimeError(f"CMD failed ({res.returncode}): {' '.join(cmd)}\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}")
    return res.stdout.strip()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=["es", "pt"])
    ap.add_argument("--gpu", default="G4", help="Colab GPU variant: G4, L4, A100, T4")
    ap.add_argument("--lessons", default="1,2,3,4,5,6,7,8,9,10")
    ap.add_argument("--batch-size", type=int, default=24)
    args = ap.parse_args()

    lang = args.lang
    nums = [int(x.strip()) for x in args.lessons.split(",") if x.strip()]
    session = f"mega-{lang}-{int(time.time()) % 10000}"

    work = VIDEO_ROOT / "colab-audio" / lang
    work.mkdir(parents=True, exist_ok=True)

    # Export chapters JSON
    payload = []
    for n in nums:
        l = specs.LESSONS[lang][n]
        payload.append(
            {
                "num": n,
                "demo_slug": l["demo_slug"],
                "chapters": [
                    {
                        "id": ch["id"],
                        "label": ch["label"],
                        "spoken_text": normalize_spoken(ch["text"], lang),
                    }
                    for ch in l["chapters"]
                ],
            }
        )
    ch_json = work / f"chapters_{lang}.json"
    ch_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    ref_wav = REF_DIR / f"ref-{lang}.wav"
    if not ref_wav.exists():
        raise FileNotFoundError(f"Missing ref WAV: {ref_wav}")

    worker_script = PROJECT_ROOT / "scripts/colab_megacourse_audio.py"
    print(f"[{lang}] Creating Colab {args.gpu} session: {session} ({len(nums)} lessons)...", flush=True)

    gpu_candidates = [g.strip() for g in args.gpu.split(",") if g.strip()]
    allocated_gpu = None
    last_err = None
    try:
        for gpu_try in gpu_candidates:
            print(f"[{lang}] Trying Colab {gpu_try} session: {session} ({len(nums)} lessons)...", flush=True)
            try:
                sh([COLAB, "--auth", "adc", "new", "-s", session, "--gpu", gpu_try])
                allocated_gpu = gpu_try
                break
            except Exception as exc:
                last_err = exc
                print(f"[{lang}] {gpu_try} unavailable ({str(exc).splitlines()[-1] if str(exc) else exc}); trying next GPU...", flush=True)
        if not allocated_gpu:
            raise RuntimeError(f"Could not allocate any GPU from {gpu_candidates}: {last_err}")
        print(f"[{lang}] Allocated {allocated_gpu}! Uploading worker + chapters + ref-{lang}.wav...", flush=True)
        sh([COLAB, "--auth", "adc", "upload", "-s", session, str(worker_script), "/content/colab_megacourse_audio.py"])
        sh([COLAB, "--auth", "adc", "upload", "-s", session, str(ch_json), f"/content/chapters_{lang}.json"])
        sh([COLAB, "--auth", "adc", "upload", "-s", session, str(ref_wav), f"/content/ref-{lang}.wav"])

        remote_code = f"""
import glob, os, site, subprocess, sys
subprocess.run(
    [sys.executable, "-m", "pip", "install", "-q", "qwen-tts", "soundfile", "scipy", "faster-whisper", "nvidia-cublas-cu12", "nvidia-cudnn-cu12"],
    check=True,
)
lib_dirs = []
for sp in site.getsitepackages():
    lib_dirs.extend(glob.glob(os.path.join(sp, "nvidia", "*", "lib")))
env = os.environ.copy()
env["LD_LIBRARY_PATH"] = ":".join(lib_dirs + [env.get("LD_LIBRARY_PATH", "")])
env["PYTORCH_CUDA_ALLOC_CONF"] = "expandable_segments:True"
cmd = [
    sys.executable, "-u", "/content/colab_megacourse_audio.py",
    "--lang", {lang!r},
    "--chapters-json", "/content/chapters_{lang}.json",
    "--ref-wav", "/content/ref-{lang}.wav",
    "--ref-text", {REF_TEXTS[lang]!r},
    "--out-tar", "/content/mega_audio_{lang}.tar.gz",
    "--dl-dir", "/content/dl_{lang}",
    "--batch-size", {str(args.batch_size)!r},
]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, env=env)
for line in p.stdout:
    print(line, end="", flush=True)
rc = p.wait()
if rc != 0:
    raise SystemExit(rc)
"""
        runner_py = work / f"runner_{lang}.py"
        runner_py.write_text(remote_code.strip() + "\n", encoding="utf-8")

        print(f"[{lang}] Executing Qwen3-TTS + Faster-Whisper on Colab {args.gpu}...", flush=True)
        # Stream live output with --timeout 0 (long GPU run)
        subprocess.run(
            [COLAB, "--auth", "adc", "exec", "-s", session, "--timeout", "0", "-f", str(runner_py)],
            check=True,
        )

        # List split tar parts and download each
        list_py = work / f"list_parts_{lang}.py"
        list_py.write_text(f"import glob\nprint('\\n'.join(sorted(glob.glob('/content/dl_{lang}/part_*'))))\n", encoding="utf-8")
        parts_txt = sh(
            [
                COLAB, "--auth", "adc", "exec", "-s", session, "-f", str(list_py),
            ]
        )
        parts = [ln.strip() for ln in parts_txt.splitlines() if ln.strip().startswith("/content/")]
        print(f"[{lang}] Downloading {len(parts)} tar chunks...", flush=True)
        dl_local = work / "dl"
        dl_local.mkdir(parents=True, exist_ok=True)
        for old in dl_local.glob("part_*"):
            old.unlink()
        for rp in parts:
            lp = dl_local / Path(rp).name
            sh([COLAB, "--auth", "adc", "download", "-s", session, rp, str(lp)])

        # Reassemble tar.gz and extract directly into BUILD_ROOT
        combined = work / f"mega_audio_{lang}.tar.gz"
        with combined.open("wb") as out_f:
            for lp in sorted(dl_local.glob("part_*")):
                out_f.write(lp.read_bytes())

        ext_dir = work / "extracted"
        ext_dir.mkdir(parents=True, exist_ok=True)
        subprocess.run(["tar", "-xzf", str(combined), "-C", str(ext_dir)], check=True)

        # Copy into course-video/build/<lang>-l<NN>/ and decode FLAC -> 48kHz stereo WAV
        for n in nums:
            src_d = ext_dir / f"{lang}-l{n:02d}"
            dst_d = BUILD_ROOT / f"{lang}-l{n:02d}"
            dst_d.mkdir(parents=True, exist_ok=True)
            flac = src_d / f"vo-{lang}.flac"
            wav = dst_d / f"vo-{lang}.wav"
            subprocess.run(
                [FFMPEG, "-y", "-loglevel", "error", "-i", str(flac), "-ar", "48000", "-ac", "2", "-c:a", "pcm_s16le", str(wav)],
                check=True,
            )
            (dst_d / "chapters_timeline.json").write_text((src_d / "chapters_timeline.json").read_text(encoding="utf-8"), encoding="utf-8")
            (dst_d / f"vo-{lang}.words.json").write_text((src_d / f"vo-{lang}.words.json").read_text(encoding="utf-8"), encoding="utf-8")
            print(f"[{lang}] Ready local: {dst_d.name} (vo-{lang}.wav={wav.stat().st_size/1e6:.1f}MB)", flush=True)

        print(f"COLAB_BATCH_COMPLETE {lang.upper()} {nums}", flush=True)
    finally:
        print(f"[{lang}] Stopping Colab session {session}...", flush=True)
        subprocess.run([COLAB, "--auth", "adc", "stop", "-s", session], check=False)


if __name__ == "__main__":
    main()
