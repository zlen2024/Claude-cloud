"""Generate resumable, per-scene Gemini Malay voice tracks."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import base64
import json
import os
from pathlib import Path
import re
import time
import urllib.error
import urllib.request
import wave

ROOT = Path(__file__).resolve().parent
DEST = ROOT.parent / "voice"
VOICE = "Achird"
MODELS = ("gemini-3.1-flash-tts-preview", "gemini-3.8-flash-tts",
          "gemini-2.5-flash-preview-tts", "gemini-2.5-pro-preview-tts")
KEYS = [os.environ[k] for k in ("GEMINI_API_KEY", "GEMINI_API_KEY2") if os.getenv(k)]
PROMPT = (
    "Baca bahagian NARASI sahaja. Bahasa Melayu Malaysia yang natural dan mesra, "
    "seperti pengajar Malaysia bercakap kepada orang awam. Tempo sederhana, suara jelas, "
    "berhenti seketika di hujung ayat. Sebut istilah English teknikal dengan jelas. "
    "Sebut I C, R T L, D R C, L V S dan F S M sebagai huruf. "
    "Jangan baca sebarang arahan, tambah ayat, muzik atau kesan bunyi.\nNARASI:\n"
)

def scenes():
    for p in sorted(ROOT.glob("ep*.txt")):
        for block in p.read_text().strip().split("\n\n"):
            meta, narration = block.split("\n", 1)
            yield meta.split("|", 1)[0], narration.replace("\n", " ")

def synthesize(task):
    index, (slug, narration) = task
    target = DEST / f"{slug}.wav"
    if target.exists():
        return
    if not KEYS:
        raise RuntimeError("No Gemini credentials in environment")
    attempts = []
    for round_no in range(3):
        for model in MODELS:
            for key_offset in range(len(KEYS)):
                key = KEYS[(index + key_offset) % len(KEYS)]
                endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
                data = {"contents":[{"parts":[{"text":PROMPT+narration}]}],
                        "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{
                            "voiceConfig":{"prebuiltVoiceConfig":{"voiceName":VOICE}}}}}
                req = urllib.request.Request(endpoint, json.dumps(data).encode(),
                    {"Content-Type":"application/json","x-goog-api-key":key}, method="POST")
                try:
                    with urllib.request.urlopen(req, timeout=150) as resp:
                        answer = json.load(resp)
                    parts = answer["candidates"][0]["content"]["parts"]
                    part = next(p["inlineData"] for p in parts if "inlineData" in p)
                    pcm = base64.b64decode(part["data"])
                    mime = part.get("mimeType", "")
                    matches = re.search(r"rate=(\d+)", mime)
                    rate = int(matches.group(1)) if matches else 24000
                    temp = target.with_suffix(".tmp")
                    with wave.open(str(temp), "wb") as f:
                        f.setparams((1, 2, rate, 0, "NONE", "not compressed"))
                        f.writeframes(pcm)
                    temp.replace(target)
                    print(slug, model, f"{len(pcm)/2/rate:.1f}s", flush=True)
                    return
                except urllib.error.HTTPError as error:
                    attempts.append(f"{model}:{error.code}")
                except (OSError, KeyError, IndexError, StopIteration) as error:
                    attempts.append(f"{model}:{type(error).__name__}")
        time.sleep(7 * (round_no + 1))
    raise RuntimeError(f"{slug} Gemini failed: {', '.join(attempts)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--prefix", default="")
    parser.add_argument("--workers", default=4, type=int)
    a = parser.parse_args()
    DEST.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=a.workers) as pool:
        list(pool.map(synthesize, enumerate((s, t) for s,t in scenes() if s.startswith(a.prefix))))
