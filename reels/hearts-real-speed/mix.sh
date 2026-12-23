#!/bin/sh
# Usage: mix.sh voice.mp3 frames_dir out.mp4  (needs audio.wav from audio.py)
# Places each voiceover sentence at its caption time and ducks the heartbeat bed under the voice.
ffmpeg -v error -y -i "$1" -i audio.wav -filter_complex "\
[0]atrim=0:4.36,asetpts=PTS-STARTPTS,adelay=150:all=1[a1];\
[0]atrim=4.36:7.72,asetpts=PTS-STARTPTS,atempo=1.12,adelay=4450:all=1[a2];\
[0]atrim=7.72:10.08,asetpts=PTS-STARTPTS,adelay=7300:all=1[a3];\
[0]atrim=10.08:11.76,asetpts=PTS-STARTPTS,adelay=9750:all=1[a4];\
[0]atrim=11.76:13.92,asetpts=PTS-STARTPTS,adelay=13100:all=1[a5];\
[0]atrim=13.92:19.34,asetpts=PTS-STARTPTS,adelay=17100:all=1[a6];\
[0]atrim=19.34:24.32,asetpts=PTS-STARTPTS,adelay=22500:all=1[a7];\
[0]atrim=24.32:27.72,asetpts=PTS-STARTPTS,adelay=28100:all=1[a8];\
[a1][a2][a3][a4][a5][a6][a7][a8]amix=inputs=8:normalize=0,apad=whole_dur=32,atrim=0:32,asplit[v][vs];\
[1]volume=0.55[bed];[bed][vs]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck];\
[v]volume=1.5[vv];[vv][duck]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]" -map "[out]" -ar 44100 mix.wav && \
ffmpeg -v error -y -framerate 60 -i "$2/f%05d.jpg" -i mix.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest "$3"
