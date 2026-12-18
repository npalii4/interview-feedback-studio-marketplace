#!/usr/bin/env python3
"""Transcribe an interview recording into a timestamped transcript.

Usage:
    python3 transcribe.py <recording> [--out transcript.md] [--model small] [--language en]

Tries, in order:
  1. openai-whisper  (pip install openai-whisper)   -> `whisper` Python package
  2. faster-whisper  (pip install faster-whisper)
  3. whisper.cpp CLI (`whisper-cli` on PATH, model via $WHISPER_CPP_MODEL)

All run locally: the recording never leaves the machine.
Needs ffmpeg for audio/video decoding (macOS: `brew install ffmpeg`).

Output is Markdown with [hh:mm:ss] timestamps per segment. Speaker labels are
NOT inferred here; the interview-analysis skill assigns Interviewer / Candidate
from the content of the conversation and flags any uncertain turns.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile


def ts(seconds: float) -> str:
    s = int(seconds)
    return f"{s // 3600:02d}:{(s % 3600) // 60:02d}:{s % 60:02d}"


def need_ffmpeg() -> None:
    if not shutil.which("ffmpeg"):
        sys.exit(
            "ffmpeg not found. Install it first (macOS: `brew install ffmpeg`, "
            "Ubuntu: `sudo apt install ffmpeg`), or provide a transcript instead."
        )


def with_openai_whisper(path, model, language):
    import whisper  # type: ignore

    m = whisper.load_model(model)
    r = m.transcribe(path, language=language, verbose=False)
    return [(seg["start"], seg["end"], seg["text"].strip()) for seg in r["segments"]]


def with_faster_whisper(path, model, language):
    from faster_whisper import WhisperModel  # type: ignore

    m = WhisperModel(model, compute_type="int8")
    segs, _ = m.transcribe(path, language=language, vad_filter=True)
    return [(s.start, s.end, s.text.strip()) for s in segs]


def with_whisper_cpp(path, model, language):
    exe = shutil.which("whisper-cli") or shutil.which("whisper-cpp")
    model_path = os.environ.get("WHISPER_CPP_MODEL")
    if not exe or not model_path:
        raise RuntimeError("whisper.cpp needs `whisper-cli` on PATH and $WHISPER_CPP_MODEL set")
    with tempfile.TemporaryDirectory() as d:
        wav = os.path.join(d, "audio.wav")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", path,
                        "-ar", "16000", "-ac", "1", wav], check=True)
        base = os.path.join(d, "out")
        cmd = [exe, "-m", model_path, "-f", wav, "-oj", "-of", base]
        if language:
            cmd += ["-l", language]
        subprocess.run(cmd, check=True, capture_output=True)
        with open(base + ".json", encoding="utf-8") as f:
            data = json.load(f)
    out = []
    for seg in data.get("transcription", []):
        off = seg.get("offsets", {})
        out.append((off.get("from", 0) / 1000, off.get("to", 0) / 1000, seg.get("text", "").strip()))
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("recording")
    ap.add_argument("--out", help="output .md path (default: <recording>.transcript.md)")
    ap.add_argument("--model", default="small", help="whisper model size: tiny/base/small/medium/large-v3")
    ap.add_argument("--language", default=None, help="ISO code, e.g. en, uk; default auto-detect")
    a = ap.parse_args()

    if not os.path.isfile(a.recording):
        sys.exit(f"File not found: {a.recording}")
    need_ffmpeg()

    errors = []
    segments = None
    for name, fn in (("openai-whisper", with_openai_whisper),
                     ("faster-whisper", with_faster_whisper),
                     ("whisper.cpp", with_whisper_cpp)):
        try:
            segments = fn(a.recording, a.model, a.language)
            engine = name
            break
        except ImportError:
            errors.append(f"{name}: not installed")
        except Exception as e:  # noqa: BLE001
            errors.append(f"{name}: {e}")
    if segments is None:
        sys.exit("No transcription engine worked:\n  " + "\n  ".join(errors) +
                 "\nInstall one, e.g. `pip install faster-whisper`, or provide a transcript.")

    out = a.out or os.path.splitext(a.recording)[0] + ".transcript.md"
    duration = segments[-1][1] if segments else 0
    with open(out, "w", encoding="utf-8") as f:
        f.write(f"# Transcript: {os.path.basename(a.recording)}\n\n")
        f.write(f"- Engine: {engine} ({a.model})\n- Duration: {ts(duration)}\n")
        f.write("- Speakers: not labelled (assigned during analysis)\n\n---\n\n")
        for start, _end, text in segments:
            if text:
                f.write(f"[{ts(start)}] {text}\n")
    print(out)


if __name__ == "__main__":
    main()
