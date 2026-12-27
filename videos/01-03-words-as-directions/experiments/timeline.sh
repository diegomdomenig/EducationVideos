#!/bin/sh
# Pauses between the spoken lines of every scene. Writes T and END into the scenes:  videos/01-03-words-as-directions/experiments/timeline.sh [scene]
cd "$(dirname "$0")/../../.." || exit 1
S=videos/01-03-words-as-directions/scenes; V=media/voice/01-03-words-as-directions
t() { [ -f $S/$1.py ] || return; [ -n "$ONLY" ] && [ "$ONLY" != "$1" ] || .venv/bin/python tools/timeline.py $S/$1.py $V/$1-voxtral "$2" "$3"; }; ONLY=$1
t s01_card "a1=.7 b1=.8 c1=2.6 d1=3.2 e1=.7" 4.2
t s02_strangers "a1=.5 b1=.7 c1=.7 d1=.7 e1=.7" 1.6
t s03_row "a1=.5 b1=.7 c1=.7 d1=.7" 1.2
t s04_shadow "a1=.4 b1=.6 c1=2.0 d1=.7 e1=.8 e3=.5" 1.8
t s05_tug "a1=.5 b1=.6 c1=.6 d1=.6 e1=2.6 f1=6.0" 1.8
t s06_pounced "a1=.5 b1=3.2 b2=.7 c1=1.0 d1=1.0" 1.6
t s07_turn "a1=.4" 1.8
t s08_curve "a1=.4 b1=3.2 c1=.8 d1=5.2" 2.4
t s09_flat "a1=.4 b1=2.3" 1.4
t s10_limits "a1=.4 b1=.7 c1=.9 d1=.9" 5.2
