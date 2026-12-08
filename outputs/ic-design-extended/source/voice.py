"""Request only explicitly selected TTS clips. Output must be reviewed before assembly."""
import argparse
import base64
import json
import os
from pathlib import Path
import re
import urllib.request
import wave

ROOT = Path(__file__).resolve().parent
DEST = ROOT.parent / "voice"
VOICE = "Achird"
DEFAULT_MODEL = "gemini-3.1-flash-tts-preview"
ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models"

def scenes():
    for path in sorted(ROOT.glob("ep*.txt")):
        for block in path.read_text().strip().split("\n\n"):
            meta, narration = block.split("\n", 1)
            yield meta.split("|", 1)[0], " ".join(narration.split())

def synthesize(slug, narration, model, key):
    target = DEST / f"{slug}.wav"
    if target.exists():
        raise FileExistsError(f"{target} already exists; keep the original and clear the destination explicitly.")
    # The only speakable input is the narration itself.
    data = {"contents":[{"parts":[{"text":narration}]}],
            "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{
                "voiceConfig":{"prebuiltVoiceConfig":{"voiceName":VOICE}}}}}
    req = urllib.request.Request(f"{ENDPOINT}/{model}:generateContent", json.dumps(data).encode(),
                                {"Content-Type":"application/json","x-goog-api-key":key}, method="POST")
    with urllib.request.urlopen(req, timeout=150) as response:
        answer = json.load(response)
    part = next(item["inlineData"] for item in answer["candidates"][0]["content"]["parts"] if "inlineData" in item)
    mime = part.get("mimeType", "")
    if "L16" not in mime.upper():
        raise ValueError(f"{slug}: unsupported audio format {mime}")
    matches = re.search(r"rate=(\d+)", mime)
    rate = int(matches.group(1)) if matches else 24000
    pcm = base64.b64decode(part["data"], validate=True)
    if not pcm or len(pcm) % 2:
        raise ValueError(f"{slug}: invalid 16-bit PCM")
    temp = target.with_suffix(".tmp")
    with wave.open(str(temp), "wb") as out:
        out.setparams((1, 2, rate, 0, "NONE", "not compressed"))
        out.writeframes(pcm)
    temp.replace(target)
    print(f"{slug}: {len(pcm)/2/rate:.1f} s; awaiting review")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scenes", nargs="+", help="Exact scene IDs to check or generate")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--generate", action="store_true", help="Actually call Gemini once per requested clip")
    parser.add_argument("--max-calls", type=int, default=1, help="Maximum paid calls in this invocation")
    args = parser.parse_args()
    available = dict(scenes())
    requested = list(dict.fromkeys(args.scenes))
    unknown = [slug for slug in requested if slug not in available]
    if unknown:
        parser.error("Unknown scenes: " + ", ".join(unknown))
    pending = [slug for slug in requested if not (DEST / f"{slug}.wav").exists()]
    print(f"Existing clips kept: {len(requested) - len(pending)}; new requests: {len(pending)}")
    for slug in pending:
        print(f"{slug}: {available[slug]}")
    if not args.generate or not pending:
        raise SystemExit(0)
    if not 1 <= len(pending) <= args.max_calls:
        parser.error("The requested clips exceed --max-calls")
    key = os.getenv("GEMINI_API_KEY")
    if not key:
        parser.error("GEMINI_API_KEY is unavailable")
    if not re.fullmatch(r"gemini-[a-zA-Z0-9.-]+", args.model):
        parser.error("Expected a Gemini model ID")
    DEST.mkdir(exist_ok=True)
    for slug in pending:
        synthesize(slug, available[slug], args.model, key)
