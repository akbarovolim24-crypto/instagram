#!/bin/bash
# Full build: clip frames -> heart crops -> composite frames -> soundtrack -> mp4
set -e
for k in whale elephant human hummingbird shrew; do ./extract.sh clips/$k.mp4 $k; done
python3 crops.py
rm -rf frames && mkdir frames
node render.js frames 30 0 1158
python3 audio.py
# Russian voiceover: cut the single take into phrases and place each one where its heart appears
V="[1:a]asplit=8[v0][v1][v2][v3][v4][v5][v6][v7]"; M=""; i=0
for seg in "0 1.85 0.3" "1.95 5.2 2.15" "5.22 7.3 6.9" "7.3 9.32 11.8" "9.38 11.97 16.7" "11.98 17.22 21.1" "17.3 26.06 26.5" "26.1 29.15 35.4"; do
  set -- $seg; ms=$(python3 -c "print(int($3*1000))")
  V="$V;[v$i]atrim=$1:$2,asetpts=PTS-STARTPTS,afade=t=in:d=0.02,adelay=$ms[s$i]"; M="$M[s$i]"; i=$((i+1))
done
ffmpeg -v error -y -i audio.wav -i voice_ru.mp3 -filter_complex \
  "$V;[0:a]volume=0.5[bed];[bed]$M amix=inputs=9:normalize=0:duration=first,alimiter=limit=0.95[a]" -map "[a]" mix.wav
ffmpeg -v error -y -framerate 30 -i frames/f%05d.jpg -i mix.wav -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest -movflags +faststart hearts_assembly_v2.mp4
