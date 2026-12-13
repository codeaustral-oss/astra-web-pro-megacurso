#!/usr/bin/env python3
"""
Colab GPU Batch Qwen3-TTS (Gerardo cloned voice) + Faster-Whisper large-v3-turbo
for Aulas de IA Megacurso (10 lessons x 7 chapters = ~80 min audio per language).

Outputs per lesson (inside /content/out_<lang>/<lang>-l<NN>/):
  - vo-<lang>.flac         (48kHz stereo lossless stitched 7-chapter narration with 0.45s breaths)
  - chapters_timeline.json (exact chapter start/end timestamps shifted by VOICE_START=2.95s)
  - vo-<lang>.words.json   (Faster-Whisper word-level timestamps JSON compatible with build_megacourse.py)
"""
from __future__ import annotations

import argparse
import gc
import json
import re
import subprocess
import sys
import tarfile
import time
from pathlib import Path


VOICE_START = 2.95
BREATH_GAP = 0.52
SENT_GAP = 0.22


def ensure_deps() -> None:
    import importlib.util

    pkgs = []
    if importlib.util.find_spec("qwen_tts") is None:
        pkgs.append("qwen-tts")
    if importlib.util.find_spec("soundfile") is None:
        pkgs.append("soundfile")
    if importlib.util.find_spec("scipy") is None:
        pkgs.append("scipy")
    if importlib.util.find_spec("faster_whisper") is None:
        pkgs.extend(["faster-whisper", "nvidia-cublas-cu12", "nvidia-cudnn-cu12"])
    if pkgs:
        print(f"[setup] pip installing: {pkgs}", flush=True)
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", *pkgs], check=True)


def split_into_chunks(text: str, max_words: int = 38) -> list[str]:
    """Split a ~160-word chapter into natural sentence-bounded chunks (~20-38 words each)."""
    text = re.sub(r"\s+", " ", text.strip())
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    chunks: list[str] = []
    cur = ""
    for s in sents:
        s_words = s.split()
        # If a single sentence is huge (>48 words), split gently at comma/semicolon near middle
        if len(s_words) > 48:
            if cur:
                chunks.append(cur)
                cur = ""
            parts = re.split(r"(?<=[,;:])\s+", s)
            sub = ""
            for pt in parts:
                if sub and len((sub + " " + pt).split()) > max_words:
                    chunks.append(sub)
                    sub = pt
                else:
                    sub = f"{sub} {pt}".strip()
            if sub:
                chunks.append(sub)
            continue

        cand = f"{cur} {s}".strip()
        if cur and len(cand.split()) > max_words:
            chunks.append(cur)
            cur = s
        else:
            cur = cand
    if cur:
        chunks.append(cur)
    return chunks


def trim_silence(arr, sr: int, thresh: float = 0.006):
    import numpy as np

    if len(arr) == 0:
        return arr
    idx = np.where(np.abs(arr) > thresh)[0]
    if len(idx) == 0:
        return arr[: min(len(arr), int(sr * 0.1))]
    pad = int(sr * 0.045)
    return arr[max(0, int(idx[0]) - pad) : min(len(arr), int(idx[-1]) + pad)]


def apply_fade(arr, sr: int, fade_sec: float = 0.015):
    import numpy as np

    n = int(sr * fade_sec)
    if len(arr) > 2 * n and n > 0:
        ramp = np.linspace(0.0, 1.0, n, dtype=np.float32)
        arr = arr.copy()
        arr[:n] *= ramp
        arr[-n:] *= ramp[::-1]
    return arr


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--lang", required=True, choices=["es", "pt"])
    ap.add_argument("--chapters-json", required=True)
    ap.add_argument("--ref-wav", required=True)
    ap.add_argument("--ref-text", required=True)
    ap.add_argument("--out-tar", required=True)
    ap.add_argument("--dl-dir", required=True)
    ap.add_argument("--batch-size", type=int, default=24)
    args = ap.parse_args()

    t0 = time.time()
    ensure_deps()

    import numpy as np
    import soundfile as sf
    import torch
    from qwen_tts import Qwen3TTSModel

    lessons = json.loads(Path(args.chapters_json).read_text(encoding="utf-8"))
    out_root = Path(f"/content/out_{args.lang}")
    out_root.mkdir(parents=True, exist_ok=True)

    gpu_name = torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU"
    vram_gb = (torch.cuda.get_device_properties(0).total_memory / (1024**3)) if torch.cuda.is_available() else 0.0
    safe_bs = min(args.batch_size, 28 if vram_gb >= 38 else (16 if vram_gb >= 20 else 6))
    print(f"[{args.lang}] GPU={gpu_name} ({vram_gb:.1f}GB) | {len(lessons)} lessons | bs={safe_bs}", flush=True)

    lang_full = "Spanish" if args.lang == "es" else "Portuguese"
    use_dtype = torch.bfloat16 if (torch.cuda.is_available() and torch.cuda.is_bf16_supported()) else torch.float16
    model = Qwen3TTSModel.from_pretrained(
        "Qwen/Qwen3-TTS-12Hz-1.7B-Base",
        device_map="cuda:0",
        dtype=use_dtype,
        attn_implementation="sdpa",
    )
    raw_prompt = model.create_voice_clone_prompt(ref_audio=args.ref_wav, ref_text=args.ref_text)

    def gen_batch(texts: list[str], max_tok: int = 340, rep_pen: float = 1.12, temp: float = 0.46):
        vp = [raw_prompt[0]] * len(texts) if isinstance(raw_prompt, list) else raw_prompt
        oom_err = None
        try:
            with torch.inference_mode():
                return model.generate_voice_clone(
                    text=texts,
                    language=[lang_full] * len(texts),
                    voice_clone_prompt=vp,
                    max_new_tokens=max_tok,
                    temperature=temp,
                    top_p=0.90,
                    repetition_penalty=rep_pen,
                )
        except Exception as exc:
            if len(texts) == 1:
                raise
            oom_err = str(exc).splitlines()[0]
        # Free traceback frame & CUDA cache OUTSIDE except block before splitting
        print(f"  [warn] batch {len(texts)} split retry: {oom_err}", flush=True)
        gc.collect()
        torch.cuda.empty_cache()
        mid = len(texts) // 2
        w1, sr1 = gen_batch(texts[:mid], max_tok=max_tok, rep_pen=rep_pen, temp=temp)
        gc.collect()
        torch.cuda.empty_cache()
        w2, sr2 = gen_batch(texts[mid:], max_tok=max_tok, rep_pen=rep_pen, temp=temp)
        return list(w1) + list(w2), sr1

    # Flatten every sentence chunk across all lessons so GPU batching runs at max utilization!
    jobs: list[dict] = []
    for l_idx, lesson in enumerate(lessons):
        for c_idx, ch in enumerate(lesson["chapters"]):
            chunks = split_into_chunks(ch["spoken_text"], max_words=38)
            for k_idx, txt in enumerate(chunks):
                jobs.append(
                    {
                        "l_idx": l_idx,
                        "num": lesson["num"],
                        "c_idx": c_idx,
                        "k_idx": k_idx,
                        "text": txt,
                        "words": len(txt.split()),
                    }
                )

    print(f"[{args.lang}] Total sentence chunks to synthesize: {len(jobs)}", flush=True)
    tts_sr = 24000
    all_wavs: list[np.ndarray] = []
    bs = max(1, safe_bs)
    for b0 in range(0, len(jobs), bs):
        batch = jobs[b0 : b0 + bs]
        wavs, tts_sr = gen_batch([j["text"] for j in batch], max_tok=340, rep_pen=1.12, temp=0.46)
        gc.collect()
        torch.cuda.empty_cache()
        for j, w in zip(batch, wavs):
            arr = np.asarray(w, dtype=np.float32)
            if arr.ndim > 1:
                arr = arr.mean(axis=1)
            arr = trim_silence(arr, tts_sr)
            dur = len(arr) / tts_sr
            wc = max(1, j["words"])
            max_ok = max(6.5, wc / 1.35 + 2.5)
            min_ok = max(1.0, wc / 5.2)

            if dur > max_ok:
                # Runaway tail guard
                tight = max(60, min(300, int((wc / 2.0 + 3.0) * 12.5)))
                rw, _ = gen_batch([j["text"]], max_tok=tight, rep_pen=1.18, temp=0.42)
                arr2 = np.asarray(rw[0], dtype=np.float32)
                if arr2.ndim > 1:
                    arr2 = arr2.mean(axis=1)
                arr2 = trim_silence(arr2, tts_sr)
                if len(arr2) > 200 and len(arr2) < len(arr):
                    arr = arr2
                hard_cap = int(max_ok * 1.25 * tts_sr)
                if len(arr) > hard_cap:
                    arr = arr[:hard_cap]
            elif dur < min_ok:
                # Early EOS truncation guard
                rw, _ = gen_batch([j["text"]], max_tok=380, rep_pen=1.08, temp=0.52)
                arr2 = np.asarray(rw[0], dtype=np.float32)
                if arr2.ndim > 1:
                    arr2 = arr2.mean(axis=1)
                arr2 = trim_silence(arr2, tts_sr)
                if len(arr2) > len(arr):
                    arr = arr2
            all_wavs.append(apply_fade(arr, tts_sr))
        done_n = min(len(jobs), b0 + bs)
        print(f"[{args.lang}] TTS {done_n:03d}/{len(jobs)} chunks [{(time.time()-t0)/60:.1f}m]", flush=True)

    # Free Qwen3-TTS GPU VRAM before Faster-Whisper
    del model
    del raw_prompt
    gc.collect()
    torch.cuda.empty_cache()

    # Stitch sentence chunks -> 7 chapters -> vo-<lang>.flac + chapters_timeline.json
    grouped: dict[tuple[int, int], list[np.ndarray]] = {}
    for j, arr in zip(jobs, all_wavs):
        grouped.setdefault((j["l_idx"], j["c_idx"]), []).append(arr)

    sent_gap = np.zeros(int(tts_sr * SENT_GAP), dtype=np.float32)
    breath_gap = np.zeros(int(tts_sr * BREATH_GAP), dtype=np.float32)
    flac_paths: list[tuple[dict, Path, Path]] = []

    for l_idx, lesson in enumerate(lessons):
        num = lesson["num"]
        ldir = out_root / f"{args.lang}-l{num:02d}"
        ldir.mkdir(parents=True, exist_ok=True)

        timeline = []
        lesson_parts: list[np.ndarray] = []
        cursor = VOICE_START
        for c_idx, ch in enumerate(lesson["chapters"]):
            c_arrs = grouped[(l_idx, c_idx)]
            ch_pieces: list[np.ndarray] = []
            for ki, a in enumerate(c_arrs):
                ch_pieces.append(a)
                if ki < len(c_arrs) - 1:
                    ch_pieces.append(sent_gap)
            ch_wav = np.concatenate(ch_pieces)
            ch_dur = len(ch_wav) / tts_sr
            timeline.append(
                {
                    "index": c_idx + 1,
                    "id": ch["id"],
                    "label": ch["label"],
                    "start": round(cursor, 3),
                    "end": round(cursor + ch_dur, 3),
                    "dur": round(ch_dur, 3),
                }
            )
            lesson_parts.append(ch_wav)
            cursor += ch_dur
            if c_idx < len(lesson["chapters"]) - 1:
                lesson_parts.append(breath_gap)
                cursor += BREATH_GAP

        full_wav = np.clip(np.concatenate(lesson_parts), -0.98, 0.98)
        tmp_wav = ldir / f"tmp_{args.lang}.wav"
        out_flac = ldir / f"vo-{args.lang}.flac"
        sf.write(str(tmp_wav), full_wav, tts_sr)
        subprocess.run(
            [
                "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
                "-i", str(tmp_wav),
                "-ar", "48000", "-ac", "2", "-c:a", "flac", "-compression_level", "5",
                str(out_flac),
            ],
            check=True,
        )
        tmp_wav.unlink(missing_ok=True)
        (ldir / "chapters_timeline.json").write_text(json.dumps(timeline, ensure_ascii=False, indent=2), encoding="utf-8")
        flac_paths.append((lesson, ldir, out_flac))
        print(
            f"[{args.lang}] Stitched L{num:02d}: {len(full_wav)/tts_sr:.1f}s ({len(full_wav)/tts_sr/60:.2f}m) -> {out_flac.stat().st_size/1e6:.1f}MB",
            flush=True,
        )

    # Faster-Whisper large-v3-turbo word timestamps on CUDA GPU (with safe CPU fallback so TTS work is NEVER lost)
    print(f"[{args.lang}] Loading faster-whisper-large-v3-turbo on CUDA...", flush=True)
    from faster_whisper import WhisperModel

    def decode_16k(path: Path) -> np.ndarray:
        raw = subprocess.check_output(
            [
                "ffmpeg", "-v", "error", "-i", str(path),
                "-f", "f32le", "-acodec", "pcm_f32le", "-ac", "1", "-ar", "16000", "pipe:1",
            ]
        )
        return np.frombuffer(raw, dtype=np.float32)

    try:
        wmodel = WhisperModel("deepdml/faster-whisper-large-v3-turbo-ct2", device="cuda", compute_type="float16")
        # Quick smoke test on 1s audio to verify libcublas/cudnn before iterating
        _smoke = np.zeros(16000, dtype=np.float32)
        list(wmodel.transcribe(_smoke, language=args.lang, beam_size=1)[0])
        print(f"[{args.lang}] CUDA Faster-Whisper verified OK!", flush=True)
    except Exception as exc:
        print(f"[{args.lang}] [warn] CUDA Faster-Whisper unavailable ({exc}); falling back to CPU small int8!", flush=True)
        wmodel = WhisperModel("small", device="cpu", compute_type="int8")

    for lesson, ldir, out_flac in flac_paths:
        num = lesson["num"]
        audio16 = decode_16k(out_flac)
        segs_iter, info = wmodel.transcribe(
            audio16,
            language=args.lang,
            vad_filter=False,
            beam_size=2,
            word_timestamps=True,
        )
        segs_out = []
        total_w = 0
        for s in segs_iter:
            wlist = []
            if s.words:
                for w in s.words:
                    if w.word and w.word.strip():
                        wlist.append(
                            {
                                "start": round(float(w.start), 3),
                                "end": round(float(w.end), 3),
                                "word": w.word,
                            }
                        )
            segs_out.append(
                {
                    "start": round(float(s.start), 3),
                    "end": round(float(s.end), 3),
                    "text": s.text.strip(),
                    "words": wlist,
                }
            )
            total_w += len(wlist)
        wjson = ldir / f"vo-{args.lang}.words.json"
        wjson.write_text(
            json.dumps({"language": args.lang, "segments": segs_out}, ensure_ascii=False),
            encoding="utf-8",
        )
        print(f"[{args.lang}] Whisper L{num:02d}: {len(segs_out)} segs, {total_w} words [{(time.time()-t0)/60:.1f}m]", flush=True)

    # Pack tar.gz + split into 15MB chunks for rock-solid Colab download
    out_tar = Path(args.out_tar)
    with tarfile.open(out_tar, "w:gz") as tf:
        for f in sorted(out_root.rglob("*")):
            if f.is_file():
                tf.add(f, arcname=str(f.relative_to(out_root)))
    dl_dir = Path(args.dl_dir)
    dl_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(f"rm -f {dl_dir}/* && split -b 15m {out_tar} {dl_dir}/part_ && ls -lh {dl_dir}", shell=True, check=True)
    print(
        f"MEGA_AUDIO_DONE {args.lang} ({len(lessons)} lessons, {out_tar.stat().st_size/1048576:.1f}MB) in {(time.time()-t0)/60:.1f}m",
        flush=True,
    )


if __name__ == "__main__":
    main()
