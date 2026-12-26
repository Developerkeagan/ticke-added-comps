#!/bin/sh
# finish.sh <picture.mp4> <mix.wav> <captions.ass> <out.mp4> [total kbit/s] : captions + sound + two-pass 1080p. Keep it under 100 MB (GitHub's limit): 1220 fits ten minutes.
set -e; P=$1; M=$2; C=$3; O=$4; K=${5:-1220}; A=128; V=$((K-A)); L=$O.pass
I=$(ffmpeg -hide_banner -nostats -i "$M" -af ebur128 -f null - 2>&1 | awk '/I:/{v=$2}END{print v}'); G=$(awk "BEGIN{print -14-($I)}")   # one steady gain to -14 LUFS, limiter only for the peaks
X="-vf ass=$C -c:v libx264 -preset slow -b:v ${V}k -maxrate 6M -bufsize 12M -pix_fmt yuv420p -passlogfile $L"
ffmpeg -y -loglevel error -i "$P" $X -pass 1 -an -f null /dev/null
ffmpeg -y -loglevel error -i "$P" -i "$M" $X -pass 2 -map 0:v -map 1:a -af "volume=${G}dB,aresample=192000,alimiter=limit=.82:level=false:attack=3:release=80,aresample=48000" -c:a aac -b:a ${A}k -shortest -movflags +faststart "$O"
rm -f "$L"*
