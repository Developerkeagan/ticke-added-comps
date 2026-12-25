#!/bin/bash
# finish.sh <part dir> : frames + mix -> part-NN.mp4 next to the part folder. Every part uses these same settings so they can be joined.
set -e; d=${1%/}
ffmpeg -y -loglevel error -framerate 30 -i "$d/build/frames/f%05d.jpg" -i "$d/build/mix.wav" -c:v libx264 -preset medium -crf 22 -maxrate 3M -bufsize 6M -pix_fmt yuv420p -g 60 -video_track_timescale 30000 -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart "$d.mp4"
ls -lh "$d.mp4"
