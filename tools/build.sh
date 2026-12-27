#!/bin/sh
# Join all scenes of a video, in order, with one continuous piano track:  tools/build.sh videos/01-01-guess-the-next-letter out.mp4
# Expects media/<video>/<scene>.mp4 and <scene>_voice.wav for every videos/<video>/scenes/sNN_name.py
cd "$(dirname "$0")/.." || exit 1
V=$1; O=$2; M=media/$(basename "$V"); set --
for s in "$V"/scenes/s[0-9]*.py; do k=$(basename "$s" .py); [ -f "$M/$k.mp4" ] && [ -f "$M/${k}_voice.wav" ] || { echo "missing: $k"; exit 1; }; set -- "$@" "$s" "$M/${k}_voice.wav" "$M/$k.mp4"; done
.venv/bin/python tools/music.py piano "$O" "$@"
tools/empty.sh "$O"
.venv/bin/python tools/icloud.py > /dev/null; true     # iCloud skips the working files
