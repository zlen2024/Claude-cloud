#!/usr/bin/env bash
# Rebuild the reviewed sample from existing audio. This script never calls Gemini.
set -euo pipefail
cd "$(dirname "$0")/.."
temp_dir="$(mktemp -d)"
trap 'rm -r "$temp_dir"' EXIT

python3 source/timeline.py
"${MANIM:-manim}" --resolution 1920,1080 --fps 24 --media_dir "$temp_dir" \
    -o Debug-Video source/debug_scene.py DebugSample

video="$temp_dir/videos/debug_scene/1080p24/Debug-Video.mp4"
ffmpeg -hide_banner -loglevel error -y \
    -i "$video" -i sample/narasi.wav -i sample/Sampel-Debug-15-plus-1.srt \
    -map 0:v -map 1:a -map 2:s -c:v copy -c:a aac -b:a 144k \
    -c:s mov_text -metadata:s:a:0 language=msa -metadata:s:s:0 language=msa \
    -movflags +faststart "$temp_dir/final.mp4"
python3 - "$temp_dir/final.mp4" <<'PY'
import json
from pathlib import Path
import subprocess
import sys
meta = json.loads(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", sys.argv[1]]
))
streams = {stream["codec_type"]: stream for stream in meta["streams"]}
expected = sum(scene["seconds"] for scene in json.loads(Path("sample/timeline.json").read_text()))
assert streams["video"]["width"] == 1920 and streams["video"]["height"] == 1080
assert all(streams[k]["tags"]["language"] == "msa" for k in ("audio", "subtitle"))
for kind in ("video", "audio"):
    assert abs(float(streams[kind]["duration"]) - expected) < .25, (kind, streams[kind]["duration"], expected)
print(f"1080p · audio dan sari kata Melayu · {expected:.2f} s")
PY
mv "$temp_dir/final.mp4" sample/Sampel-Debug-15-plus-1.mp4
