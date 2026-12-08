"""Build audio, approximate sentence captions and a frame-aligned timeline."""
from array import array
import argparse
import json
import math
from pathlib import Path
import re
import subprocess
import textwrap
import wave

ROOT = Path(__file__).resolve().parent.parent
RATE = 24000
FPS = 8
FRAME_SAMPLES = RATE // FPS
QUIZ = {"01-07", "02-03", "03-10", "04-03", "04-12"}

def pcm_for(path):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path),
                                  "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"])
    pcm = array("h")
    pcm.frombytes(raw)
    window = RATE // 50
    active = []
    for i in range(0, len(pcm) - window, window):
        power = sum(x*x for x in pcm[i:i+window]) / window
        if power > 110**2:
            active.append(i)
    if not active:
        raise ValueError(f"Silent narration: {path.name}")
    first, last = max(0, active[0] - RATE//7), min(len(pcm), active[-1] + RATE//4)
    pcm = pcm[first:last]
    peak = max(abs(x) for x in pcm)
    rms = math.sqrt(sum(x*x for x in pcm) / len(pcm))
    gain = min(3400/rms, 29200/peak, 3)
    return array("h", (round(s*gain) for s in pcm))

def timecode(t):
    ms = round(t*1000)
    hours, ms = divmod(ms,3600000)
    mins, ms = divmod(ms,60000)
    secs, ms = divmod(ms,1000)
    return f"{hours:02}:{mins:02}:{secs:02},{ms:03}"

def break_captions(narration, pcm):
    units = []
    for sentence in re.split(r"(?<=[.!?])\s+", narration):
        lines = textwrap.wrap(sentence, width=40, break_long_words=False)
        for i in range(0, len(lines), 2):
            units.append("\n".join(lines[i:i+2]))
    weights = [max(12,len(unit)) for unit in units]
    total = sum(weights)
    window = RATE//40
    seconds = len(pcm)/RATE
    pauses = []
    for offset in range(0,len(pcm)-window,window):
        power = sum(x*x for x in pcm[offset:offset+window])/window
        if power < 130**2:
            pauses.append((offset+window/2)/RATE)
    acc = 0
    first = 0
    for i, unit in enumerate(units):
        acc += weights[i]
        ideal = seconds * acc/total
        if i == len(units)-1:
            end = seconds
        else:
            nearby = [x for x in pauses if abs(x-ideal)<.36 and x-first>=.6]
            end = min(nearby, key=lambda x:abs(x-ideal)) if nearby else max(first + .15, ideal)
        yield first, end, unit
        first = end

def build(ep):
    render = ROOT / "renders"
    render.mkdir(exist_ok=True)
    clips = re.split(r"\n\s*\n", (ROOT/"source"/f"ep{ep}.txt").read_text().strip())
    captions = []
    frames = []
    elapsed = 0
    with wave.open(str(render/f"episode-{ep}.wav"),"wb") as out:
        out.setparams((1,2,RATE,0,"NONE","not compressed"))
        for blob in clips:
            head, narration = blob.split("\n",1)
            i = head.split("|",1)[0]
            pcm = pcm_for(ROOT/"voice"/f"{i}.wav")
            for t0,t1,content in break_captions(narration.replace("\n"," "),pcm):
                a,b = timecode(t0+elapsed/FPS),timecode(t1+elapsed/FPS)
                captions.append(f"{len(captions)+1}\n{a} --> {b}\n{content}\n")
            speech_frames = math.ceil(len(pcm)/FRAME_SAMPLES)
            duration = speech_frames + (3*FPS if i in QUIZ else 5)
            frames.append({"id":i,"frames":duration,"speechFrames":speech_frames})
            out.writeframesraw(pcm.tobytes())
            out.writeframesraw(bytes((duration*FRAME_SAMPLES-len(pcm))*2))
            elapsed += duration
    (render/f"episode-{ep}.json").write_text(json.dumps(frames))
    (ROOT/f"IC-Design-{ep}.srt").write_text("\n".join(captions))
    print(f"Episode {ep}: {elapsed/FPS:.1f}s, {len(captions)} cues", flush=True)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("episodes", nargs="*", default=["01","02","03","04"])
    args = parser.parse_args()
    for episode in args.episodes: build(episode)
