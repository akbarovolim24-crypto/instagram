#!/bin/bash
# Full build: clip frames -> heart crops -> composite frames -> soundtrack -> mp4
set -e
for k in whale elephant human hummingbird shrew; do ./extract.sh clips/$k.mp4 $k; done
python3 crops.py
rm -rf frames && mkdir frames
node render.js frames 30 0 1035
python3 audio.py
ffmpeg -v error -y -framerate 30 -i frames/f%05d.jpg -i audio.wav -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p \
  -c:a aac -b:a 192k -shortest -movflags +faststart hearts_assembly_v1.mp4
