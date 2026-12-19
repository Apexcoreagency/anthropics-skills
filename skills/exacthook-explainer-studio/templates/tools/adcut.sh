#!/bin/bash
# 30-second 9:16 ad cut from the full vertical render: five voice lines + the logo at the end.
# Each jump is a whole number of beats (0.5 s at 120 BPM), so the music stays on the beat across cuts.
set -e; cd "$(dirname "$0")/.."
SEG=("0.3 4.0" "14.0 20.3" "37.3 43.2" "50.2 56.0667" "67.0667 72.7")   # hook · what we do · ad setup · real result · apply
for i in 1 2 3 4; do a=(${SEG[$((i-1))]}); b=(${SEG[$i]})
  python3 -c "import sys; d=$((0))+${b[0]}-${a[1]}; assert abs(d*2-round(d*2))<1e-6, 'cut $i is off the beat'"; done
FC=""; CAT=""; n=0
for s in "${SEG[@]}"; do set -- $s; L=$(echo "$2-$1" | bc)
  FC+="[0:v]trim=$1:$2,setpts=PTS-STARTPTS[v$n];[1:a]atrim=$1:$2,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=$(echo "$L-0.03" | bc):d=0.03[a$n];"
  CAT+="[v$n][a$n]"; n=$((n+1)); done
FC+="${CAT}concat=n=$n:v=1:a=1[fv][fa];[fv]fps=30,format=yuv420p,settb=1/30[fv2];[2:v]fps=30,format=yuv420p,settb=1/30[sv];"
TOT=$(python3 -c "print(sum(float(b)-float(a) for a,b in (s.split() for s in '''$(printf '%s\n' "${SEG[@]}")'''.splitlines())))")
OFF=$(echo "$TOT-0.4" | bc)
FC+="[fv2][sv]xfade=transition=fade:duration=0.4:offset=$OFF[v];[fa]aresample=48000[x];[3:a]aresample=48000[y];[x][y]acrossfade=d=0.4"
IN="-i out/video_v.mp4 -i out/mix.wav -i out/sting_v.mp4 -i out/sting.wav"; OUT=out/exacthook-ad-30s-9x16.mp4
M=$(ffmpeg -hide_banner $IN -filter_complex "$FC,loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[a]" -map "[v]" -map "[a]" -f null - 2>&1 | sed -n '/^{/,/^}/p')
g() { echo "$M" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
LN="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true"
ffmpeg -y -hide_banner -loglevel error $IN -filter_complex "$FC,$LN,aresample=48000[a]" -map "[v]" -map "[a]" \
  -c:v libx264 -preset slow -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
echo "$OUT"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):" | tail -2
