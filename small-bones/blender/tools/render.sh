#!/bin/bash
# render.sh <frames dir> [shots...]   the whole episode, four shots at a time; stop it and start it again whenever, finished frames are kept
S=${SB_PY:-python};H=$(cd "$(dirname "$0")/.." && pwd);export SB_OUT=$1 SB_SIZE=${SB_SIZE:-1920x1080};shift;mkdir -p $SB_OUT/log;cd $H/kit
Q=${@:-$(python3 -c "import json;print(*json.load(open('$H/episodes/02/cuts.json')))")}
printf '%s\n' $Q | xargs -P${J:-4} -I{} bash -c 'nice -n 5 '$S' film.py ../episodes/02/shots.py {} >> $SB_OUT/log/{}.log 2>&1 && echo {} done || echo {} FAILED'
