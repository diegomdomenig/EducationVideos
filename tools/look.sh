#!/bin/sh
# Frames at chosen seconds from a clip that already exists, on one sheet:  tools/look.sh media/<video>/draft_s01_name.mp4 "3 9 14.5 ..." sheet.png [across]
D=$(mktemp -d); i=100
for t in $2; do i=$((i+1)); ffmpeg -v error -y -ss "$t" -i "$1" -frames:v 1 "$D/$i.png"; done
n=$((i-100)); a=${4:-3}; ffmpeg -v error -y -pattern_type glob -i "$D/*.png" -vf "tile=${a}x$(((n+a-1)/a)):padding=6:color=gray" -frames:v 1 "$3"; rm -rf "$D"
