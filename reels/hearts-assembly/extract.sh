#!/bin/bash
# extract.sh <clip.mp4> <key> — 1.5x speed, 30 fps, 101 frames into src/<key>/
mkdir -p "src/$2" && ffmpeg -v error -y -i "$1" -vf "setpts=PTS/1.5,fps=30" -frames:v 101 -q:v 3 "src/$2/f%04d.jpg" && ls "src/$2" | wc -l
