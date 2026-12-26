#!/bin/sh
# Frames from finished scenes: tools/frames.sh out.png "s03@13.5 s07@84 ..."  (reads media/<scene>.mp4, so write 01-01-guess-the-next-letter/s03_name@13.5)
cd "$(dirname "$0")/.." || exit 1
D=$(mktemp -d); i=100
for x in $2; do i=$((i+1)); ffmpeg -v error -y -ss "${x#*@}" -i "media/${x%@*}.mp4" -frames:v 1 -vf scale=960:-1 "$D/$i.png"; done
ffmpeg -v error -y -pattern_type glob -i "$D/*.png" -vf "tile=2x${3:-5}:padding=6:color=gray" -frames:v 1 "$1"
