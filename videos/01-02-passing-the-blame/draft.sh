#!/bin/sh
# Draft one scene of 1.2:  videos/01-02-passing-the-blame/draft.sh s02_nine Nine "3 9 ..."
cd "$(dirname "$0")/../.." || exit 1
tools/draft.sh videos/01-02-passing-the-blame/scenes/$1.py "$2" "$3"
