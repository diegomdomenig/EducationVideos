#!/bin/sh
# Pauses between the spoken lines of every scene. Writes T and END into the scenes:  videos/01-03-words-as-directions/experiments/timeline.sh [scene]
cd "$(dirname "$0")/../../.." || exit 1
S=videos/01-03-words-as-directions/scenes; V=media/voice/01-03-words-as-directions
t() { [ -n "$ONLY" ] && [ "$ONLY" != "$1" ] || .venv/bin/python tools/timeline.py $S/$1.py $V/$1-voxtral "$2" "$3"; }; ONLY=$1
t s01_card "a1=.7 b1=.5 b4=.5 b5=1.3 c1=1.2 d1=.5 e1=3.2 e4=.4 f1=.7" 4.6
t s02_strangers "a1=.5 a4=.35 a5=.4 b1=.9 c1=.6 d1=.7 d2=.7 d3=.4 e1=.8" 1.6
t s03_places "a1=.5 b1=.6 c1=.7 d1=.5 d3=.5 e1=.6 e2=.5 f1=1.6 g1=1.7 g2=.4" 2.2
t s04a_machine "a1=.4 a5=.5 b1=.6 c1=.6 d1=.7 e1=.7" 1.2
t s04b_shadow "a1=.4 b1=.6 c1=.6 d1=2.0 d3=.5 e1=.6 f1=.6 f6=.6 g1=.7 h1=.6 h6=.7" 1.8
t s05_tug "a1=.6 b1=.6 c1=.6 d1=.6 e1=.6 e4=.5 f1=1.3 g1=.8 h1=5.6 i1=.7 j1=1.4" 1.6
t s06_curve "a1=.5 b1=.6 c1=3.2 c3=.5 d1=.7 e1=.7 e2=.3 f1=5.6 f3=.5" 4.2
t s07_ferret "a1=.4 b1=1.0 b4=.5 b5=.5 b6=.5 c1=.7 c3=.6 d1=.9" 1.6
t s08a_lists "a1=.5 a3=.5 a5=.6 b1=.8 c1=.7 d1=.7" 1.6
t s08b_shadows "a1=.4 b1=3.0 b3=1.2 c1=.8 c5=.8 d1=.7 e1=.7 f1=2.1" 1.6
t s09_limits "a1=.4 b1=.6 c1=.6 d1=.6 e1=.8 f1=.7 g1=1.0" 5.6
