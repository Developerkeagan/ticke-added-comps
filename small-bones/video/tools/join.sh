#!/bin/bash
# join.sh <episode dir> : joins part-01.mp4, part-02.mp4 ... in order into full-episode.mp4 (no quality loss)
set -e; d=$(cd "${1%/}" && pwd); l=$(mktemp)
for f in "$d"/part-[0-9][0-9].mp4; do echo "file '$f'" >> "$l"; echo "+ $(basename "$f")"; done
ffmpeg -y -loglevel error -f concat -safe 0 -i "$l" -c copy -movflags +faststart "$d/full-episode.mp4"; rm "$l"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$d/full-episode.mp4"
