#!/bin/bash
# After a video is finished, checked and pushed: delete its single scenes, drafts, sheets and text shapes.   tools/tidy.sh videos/01-05-the-map
# Keeps the film, the code and media/voice, from which everything can be made again. Refuses if one of them is missing or the sound can't be rebuilt exactly.
cd "$(dirname "$0")/.." || exit 1
v=$(basename "$1"); [ -n "$v" ] && [ -d "videos/$v/scenes" ] || { echo "no such video: $1"; exit 1; }
[ -s "media/finished/$v.mp4" ] || { echo "$v has no finished film, nothing deleted"; exit 1; }
[ -z "$(git status --short -- "videos/$v")" ] && [ -z "$(git log --oneline @{u}.. -- "videos/$v")" ] || { echo "$v has code that isn't pushed, nothing deleted"; exit 1; }
t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
for s in videos/"$v"/scenes/s[0-9]*.py; do k=$(basename "$s" .py)
  .venv/bin/python tools/mix.py "$s" "media/voice/$v/$k-voxtral" "$t/$k.wav" > /dev/null 2>&1 && cmp -s "$t/$k.wav" "media/$v/${k}_voice.wav" || { echo "the sound of $k can't be rebuilt exactly, nothing deleted"; exit 1; }
done
m=$(du -sm "media/$v" | cut -f1); find "media/$v" -mindepth 1 -delete; rm -rf "$HOME/Library/Caches/EducationVideos/$v"; echo "$v: $m MB freed"
