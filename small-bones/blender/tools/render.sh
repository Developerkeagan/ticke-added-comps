#!/bin/bash
# render.sh <frames dir> [shots...]   the whole episode, four shots at a time. Stop it and start it again whenever: finished frames are kept,
# a scene waits until there is memory for it, and anything that failed gets another go
export PY=${SB_PY:-python} H=$(cd "$(dirname "$0")/.." && pwd) EP=${EP:-02} SB_OUT=$1 SB_SIZE=${SB_SIZE:-1920x1080};shift;mkdir -p $SB_OUT/log $SB_OUT/done;cd $H/kit
Q=${@:-$(python3 -c "import json;print(*json.load(open('$H/episodes/$EP/cuts.json')))")}
one(){ [ -f $SB_OUT/done/$1 ] && return;sleep $((RANDOM%20));while [ $(awk '/MemAvailable/{print int($2/1000)}' /proc/meminfo) -lt 5200 ];do sleep 7;done
nice -n 5 $PY film.py ../episodes/$EP/shots.py $1 >> $SB_OUT/log/$1.log 2>&1 && touch $SB_OUT/done/$1 && echo "$1 done $(date +%H:%M)" || echo "$1 stopped"; }
export -f one;for pass in 1 2 3;do printf '%s\n' $Q | xargs -P${J:-4} -I{} bash -c 'one {}';done
