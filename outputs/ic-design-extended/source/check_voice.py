"""Transcribe existing Malay clips locally, without sending audio to an API."""
import argparse
from pathlib import Path
import json
import subprocess

import numpy as np

from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--model", required=True, type=Path, help="Path to an installed multilingual Whisper model")
parser.add_argument("--input", type=Path, default=ROOT / "voice")
parser.add_argument("--output", type=Path, required=True)
parser.add_argument("--threads", type=int, default=3)
args = parser.parse_args()
args.output.mkdir(parents=True, exist_ok=True)
model = WhisperModel(str(args.model.resolve()), device="cpu", compute_type="int8",
                     cpu_threads=args.threads, local_files_only=True)
for clip in sorted(args.input.glob("*.wav")):
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", str(clip), "-ac", "1",
         "-ar", "16000", "-f", "f32le", "-"]
    )
    samples = np.frombuffer(raw, dtype=np.float32)
    segments, _ = model.transcribe(samples, language="ms", beam_size=5,
                                   word_timestamps=True, condition_on_previous_text=False,
                                   vad_filter=True)
    records = [{"start":s.start, "end":s.end, "text":s.text.strip(),
                "words":[{"start":w.start,"end":w.end,"text":w.word} for w in (s.words or [])]}
               for s in segments]
    (args.output / f"{clip.stem}.json").write_text(json.dumps(records, ensure_ascii=False, indent=2))
    for s in records:
        print(f"{clip.stem} {s['start']:6.2f}–{s['end']:6.2f} {s['text']}", flush=True)
