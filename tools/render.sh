#!/bin/sh
# Full-quality render: parts are rendered and finished in parallel, then joined and mixed with the narration.
#   tools/render.sh scene.py Class narration.wav out.mp4 "0,15 16,25 26,999" [fps]
cd "$(dirname "$0")/.." || exit 1
[ -n "$IN_QUEUE" ] || exec .venv/bin/python tools/slot.py full tools/render.sh "$@"     # wait for a turn
P=media/$(basename "$(dirname "$(dirname "$1")")"); mkdir -p "$P"      # this video's own working files
W=$HOME/Library/Caches/EducationVideos/$(basename "$P")/parts_$2; rm -rf "$W"; mkdir -p "$W"; n=0     # outside Documents, or iCloud uploads every working file
M=.venv/bin/manim; [ -z "$SHAPES" ] || M=".venv/bin/python tools/shapes.py"      # on a machine without our font: text comes from ready-made shapes
for r in $5; do n=$((n+1)); ( mkdir -p "$W/m$n"; [ -z "$SHAPES" ] || cp -R "$SHAPES/." "$W/m$n/"; $M render -r 1920,1080 --fps "${6:-30}" -n "$r" --disable_caching -v ERROR --progress_bar none --media_dir "$W/m$n" "$1" "$2" > "$W/$n.log" 2>&1
  f=$(find "$W/m$n/videos" -name "$2*.mp4" -not -path "*partial*" | head -1); [ -n "$f" ] && tools/finish.sh "$f" "$W/$n.mp4"; rm -rf "$W/m$n" ) & done; wait
for k in $(seq $n); do [ -f "$W/$k.mp4" ] || { cat "$W/$k.log" >&2; exit 1; }; echo "file '$k.mp4'"; done > "$W/list.txt"
[ "$3" != "-" ] || { ffmpeg -v error -y -f concat -safe 0 -i "$W/list.txt" -c copy -movflags +faststart "$4"; exit; }     # picture only, for tools/cloud.py
ffmpeg -v error -y -f concat -safe 0 -i "$W/list.txt" -i "$3" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart "$4"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$4"
# If the parts number the animations differently, one goes missing or appears twice where they meet.
P=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$4" | tr -d ,); A=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$3")
awk -v p="$P" -v a="$A" 'BEGIN { d = p - a; if (d < -.2 || d > .2) { printf "LENGTH MISMATCH: picture %.2fs, voice %.2fs\n", p, a; exit 1 } }'
