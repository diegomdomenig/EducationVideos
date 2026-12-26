#!/bin/sh
# Join every scene of 4.3 with one continuous piano track:  videos/04-03-the-mirage/build.sh out.mp4
cd "$(dirname "$0")/../.." || exit 1
S=videos/04-03-the-mirage/scenes; set -- "$1"
for x in s01:s01_opening s02:s02_before s03:s03_claim s04a:s04a_locks s04b:s04b_knob s05:s05_best_move s06:s06_fine_print s07:s07_hidden s08:s08_verdict; do set -- "$@" "$S/${x#*:}.py" "media/${x%%:*}_voice.wav" "media/${x%%:*}.mp4"; done
.venv/bin/python tools/music.py piano "$@"
