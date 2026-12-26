#!/bin/sh
# Lists stretches of 1.5 s or longer in which the screen is empty, or holds only small print:  tools/empty.sh video.mp4
# A planned moment of darkness is fine. Otherwise put something on screen.
ffmpeg -hide_banner -i "$1" -vf "scale=320:-2,blackdetect=d=1.5:pix_th=0.10" -an -f null - 2>&1 | tr '\r' '\n' | sed -n 's/.*black_start:\([0-9.]*\) black_end:\([0-9.]*\).*/\1 \2/p' |
  awk '{ printf "  EMPTY SCREEN from %d:%04.1f for %.1f s\n", $1 / 60, $1 % 60, $2 - $1 }'
