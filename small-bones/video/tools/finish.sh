#!/bin/bash
# finish.sh <folder> [MB] : frames + mix -> <folder>.mp4, sized to stay under GitHub's 100 MB file limit (default target 92)
set -e; d=${1%/}; mb=${2:-92}; tmp=$(mktemp -d); n=$(soxi -D "$d/build/mix.wav" 2>/dev/null || ffprobe -v error -show_entries format=duration -of csv=p=0 "$d/build/mix.wav")
k=$(python3 -c "print(min(5000,int($mb*8000/$n-200)))"); in=(-framerate 30 -i "$d/build/frames/f%05d.jpg"); v=(-c:v libx264 -preset medium -b:v ${k}k -maxrate $((k*3))k -bufsize $((k*6))k -pix_fmt yuv420p -g 60 -passlogfile "$tmp/p")
ffmpeg -y -loglevel error "${in[@]}" "${v[@]}" -pass 1 -an -f null /dev/null
ffmpeg -y -loglevel error "${in[@]}" -i "$d/build/mix.wav" "${v[@]}" -pass 2 -c:a aac -b:a 192k -ar 44100 -shortest -movflags +faststart "$d.mp4"
rm -r "$tmp"; ls -lh "$d.mp4"
