#!/bin/sh
# Quick look: tools/draft.sh scene.py Class "3 9 14 ..."  -> media/<video>/look_<Class>.png, a sheet of frames at those seconds
cd "$(dirname "$0")/.." || exit 1
[ -n "$IN_QUEUE" ] || exec .venv/bin/python tools/slot.py light tools/draft.sh "$@"     # wait for a turn
P=media/$(basename "$(dirname "$(dirname "$1")")"); mkdir -p "$P"      # this video's own working files
C=$HOME/Library/Caches/EducationVideos/$(basename "$P"); M=$P/draft_$2; mkdir -p "$C"      # own folder per scene; kept outside Documents, or iCloud uploads every working file
[ -L "$M" ] || { [ -d "$M" ] && mv "$M" "$C/draft_$2.old.$$"; mkdir -p "$C/draft_$2"; ln -s "$C/draft_$2" "$M"; }
.venv/bin/manim render -r 854,480 --fps 10 --disable_caching -v ERROR --progress_bar none --media_dir "$M" "$1" "$2" > "$P/$2.log" 2>&1 || { tail -12 "$P/$2.log"; exit 1; }
grep -E "late|animations" "$P/$2.log"
V=$(find "$M/videos/" -name "$2.mp4" -path "*480p10*" | head -1); D=$(mktemp -d); i=100
for t in $3; do i=$((i+1)); ffmpeg -v error -y -ss "$t" -i "$V" -frames:v 1 "$D/$i.png" & done; wait
ffmpeg -v error -y -pattern_type glob -i "$D/*.png" -vf "tile=3x5:padding=6:color=gray" -frames:v 1 "$P/look_$2.png"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$V"; tools/empty.sh "$V"
