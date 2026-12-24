#!/bin/bash
# Joins the two AI-generated clips with a short cross-fade and adds the synthesized soundtrack.
set -e
python3 audio.py
ffmpeg -v error -y -i clips/capsule.mp4 -i clips/bacteria.mp4 -i audio.wav -filter_complex \
 "[0:v]fps=30,trim=0:4.95,setpts=PTS-STARTPTS[a];[1:v]fps=30,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.3:offset=4.65,fade=in:0:8,fade=out:st=9.35:d=0.35[v]" \
 -map "[v]" -map 2:a -t 9.7 -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart antibiotic_vs_bacteria_v1.mp4
