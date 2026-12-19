#!/bin/bash
# Joins the logo sting and the film: h = sting first (YouTube), v = sting last (TikTok/Shorts). Usage: assemble.sh h|v
set -e; cd "$(dirname "$0")/.."; F=$1; X=0.4; FD=76.84; SD=3.2
if [ "$F" = h ]; then
  IN="-i out/sting_h.mp4 -i out/video_h.mp4 -i out/sting.wav -i out/mix.wav"; OFF=$(echo "$SD-$X" | bc); OUT=out/exacthook-explainer-youtube-16x9.mp4
else
  IN="-i out/video_v.mp4 -i out/sting_v.mp4 -i out/mix.wav -i out/sting.wav"; OFF=$(echo "$FD-$X" | bc); OUT=out/exacthook-explainer-tiktok-shorts-9x16.mp4
fi
V="[0:v]fps=30,format=yuv420p,settb=1/30[a];[1:v]fps=30,format=yuv420p,settb=1/30[b];[a][b]xfade=transition=fade:duration=$X:offset=$OFF[v]"
A="[2:a]aresample=48000[x];[3:a]aresample=48000[y];[x][y]acrossfade=d=$X"
M=$(ffmpeg -hide_banner $IN -filter_complex "$A,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$M" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
LN="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true"
ffmpeg -y -hide_banner -loglevel error $IN -filter_complex "$V;$A,$LN,aresample=48000[a]" -map "[v]" -map "[a]" \
  -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
echo "$OUT"; ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
