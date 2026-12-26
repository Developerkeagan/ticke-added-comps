#!/bin/bash
# still.sh out-dir spp shot[:u] ...   two at a time
S=SCRATCH;O=$1;P=$2;shift 2;mkdir -p $O
printf '%s\n' "$@" | SB_OUT=$O SB_SIZE=1920x1080 xargs -P${J:-3} -I{} bash -c 'q={};s=${q%%:*};u=${q#*:};[ "$u" = "$q" ] && u=.5;cd /home/user/ticke-added-comps/small-bones/blender/kit;PYTHONPATH=. '$S'/bl/bin/python film.py ../episodes/02/shots.py $s still $u '$P' > '$O'/$s.log 2>&1;grep -E "Error|^still|line [0-9]+, in a|line [0-9]+, in [ab]" '$O'/$s.log | tail -3 | sed "s/^/$s /"'
