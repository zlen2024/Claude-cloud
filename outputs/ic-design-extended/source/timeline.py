"""Prepare media timeline, captions, and voice track for the debug sample."""
from array import array
from hashlib import sha256
from pathlib import Path
import json
import math
import re
import subprocess
import textwrap
import wave

ROOT = Path(__file__).resolve().parents[1]
RATE = 24000
FPS = 24
SAMPLES_PER_FRAME = RATE // FPS
EXTRA = {"S02": 7, "S04": 6, "S07": 6, "S08": 5, "S10": 6}

def reviewed_audio(ident, words, review):
    path = ROOT / "voice" / f"{ident}.wav"
    record = review.get(ident)
    if not record:
        raise ValueError(f"{ident}: semak transkrip dan julat narasi terlebih dahulu")
    if record["audio_sha256"] != sha256(path.read_bytes()).hexdigest():
        raise ValueError(f"{ident}: rakaman berubah selepas semakan")
    if record["script_sha256"] != sha256(" ".join(words.split()).encode()).hexdigest():
        raise ValueError(f"{ident}: skrip berubah selepas semakan")
    with wave.open(str(path), "rb") as voice:
        if (voice.getframerate(), voice.getnchannels(), voice.getsampwidth()) != (RATE, 1, 2):
            raise ValueError(f"{ident}: format WAV mesti mono PCM 16-bit, 24 kHz")
        start = round(record["start"] * RATE)
        end = round(record["end"] * RATE)
        if not 0 <= start < end <= voice.getnframes():
            raise ValueError(f"{ident}: julat rakaman tidak sah")
        voice.setpos(start)
        samples = array("h")
        samples.frombytes(voice.readframes(end - start))
    return samples

def plan():
    source = (ROOT / "source" / "ep-sampel.txt").read_text()
    review = json.loads((ROOT / "source" / "voice-review.json").read_text())
    entries = []
    for scene in re.split(r"\n\s*\n", source.strip()):
        key, words = scene.split("\n", 1)
        ident, _, _, title, subtitle = key.split("|")
        samples = reviewed_audio(ident, words, review)
        step = RATE // 50
        active = [i for i in range(0, len(samples)-step, step)
                  if sum(x*x for x in samples[i:i+step]) / step > 120**2]
        if not active:
            raise ValueError(f"{ident}: empty narration")
        a = max(0, active[0] - RATE//10)
        b = min(len(samples), active[-1] + RATE//4)
        samples = samples[a:b]
        target = max(12.0, len(words.split()) * 0.50)
        ratio = min(1.70, len(samples)/RATE/target)
        if ratio > 1.10:
            raw = subprocess.check_output(["ffmpeg", "-v", "error", "-f", "s16le", "-ar", str(RATE),
                "-ac", "1", "-i", "-", "-af", f"atempo={ratio:.4f}", "-f", "s16le", "-"], input=samples.tobytes())
            samples = array("h")
            samples.frombytes(raw)
        rms = math.sqrt(sum(s*s for s in samples)/len(samples))
        gain = min(3300/rms, 30000/max(abs(s) for s in samples), 3)
        samples = array("h", (round(x*gain) for x in samples))
        speech = len(samples)/RATE
        frames = math.ceil((speech + EXTRA.get(ident, 1.25))*FPS)
        entries.append((dict(id=ident, title=title, subtitle=subtitle, speech=speech, frames=frames, seconds=frames/FPS), words, samples))
    return entries

def stamp(time):
    ms = round(1000*time)
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def caption_cues(words, samples):
    """Use sentence length and nearby silence to place readable caption cues."""
    lines = []
    for sentence in re.split(r"(?<=[.!?])\s+", words):
        split = textwrap.wrap(sentence, width=40, break_long_words=False)
        lines.extend("\n".join(split[i:i+2]) for i in range(0,len(split),2))
    total = sum(len(x) for x in lines)
    speech = len(samples)/RATE
    step = RATE//40
    quiet = [i/RATE for i in range(0,len(samples)-step,step)
             if sum(x*x for x in samples[i:i+step])/step < 120**2]
    start = 0.0
    length = 0
    for i,line in enumerate(lines):
        length += len(line)
        target = speech*length/total
        if i == len(lines)-1:
            end = speech
        else:
            candidates = [q for q in quiet if abs(q-target)<.35 and q-start>.65]
            end = min(candidates,key=lambda q:abs(q-target),default=max(start+.15,target))
        yield start,end,line
        start = end

if __name__ == "__main__":
    entries = plan()
    dest = ROOT / "sample"
    captions = []
    time = 0.0
    with wave.open(str(dest/"narasi.wav"),"wb") as audio:
        audio.setparams((1,2,RATE,0,"NONE","not compressed"))
        for mark, words, samples in entries:
            audio.writeframesraw(samples.tobytes())
            audio.writeframesraw(bytes(2*(mark["frames"]*SAMPLES_PER_FRAME-len(samples))))
            for start,end,line in caption_cues(words,samples):
                captions.append(f"{len(captions)+1}\n{stamp(time+start)} --> {stamp(time+end)}\n{line}\n")
            time += mark["seconds"]
    (dest/"timeline.json").write_text(json.dumps([e[0] for e in entries],indent=2,ensure_ascii=False))
    (dest/"Sampel-Debug-15-plus-1.srt").write_text("\n".join(captions))
    print(f"{len(entries)} scenes, {time:.2f} s, {len(captions)} captions")
