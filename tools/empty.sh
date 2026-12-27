#!/bin/sh
# Lists stretches of 1.5 s or longer in which the screen is empty, or holds only small print:  tools/empty.sh video.mp4
# A planned moment of darkness is fine. Otherwise put something on screen.
# The answer is kept for as long as the file stays the same, because decoding a whole film takes a lot of processor time.
C="$HOME/Library/Caches/EducationVideos/empty"; mkdir -p "$C"; [ -f "$1" ] || { echo "no such file: $1"; exit 1; }
K="$C/$(basename "$1")-$(stat -f '%z-%Fm' "$1")"; [ -f "$K" ] && { cat "$K"; exit; }
T=$(mktemp "$C/tmp.XXXXXX"); ffmpeg -hide_banner -i "$1" -vf "scale=320:-2,blackdetect=d=1.5:pix_th=0.10" -an -f null - > "$T.log" 2>&1; R=$?
tr '\r' '\n' < "$T.log" | sed -n 's/.*black_start:\([0-9.]*\) black_end:\([0-9.]*\).*/\1 \2/p' |
  awk '{ printf "  EMPTY SCREEN from %d:%04.1f for %.1f s\n", $1 / 60, $1 % 60, $2 - $1 }' > "$T"
cat "$T"; rm -f "$T.log"
if [ $R = 0 ]; then mv "$T" "$K"; else rm -f "$T"; echo "empty.sh could not read all of $1"; exit 1; fi
