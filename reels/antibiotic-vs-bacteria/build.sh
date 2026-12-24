#!/bin/bash
# Joins the two AI-generated clips with a cross-fade, adds the synthesized bed, the Russian voiceover and English subtitles.
set -e
python3 audio.py
F=/usr/share/fonts/opentype/inter/Inter-SemiBold.otf
S="fontfile=$F:fontsize=42:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=18:x=(w-text_w)/2:y=1380"
ffmpeg -v error -y -i clips/capsule.mp4 -i clips/bacteria.mp4 -i audio.wav -i voice_ru.mp3 -filter_complex \
 "[0:v]fps=30,trim=0:4.95,setpts=PTS-STARTPTS[a];[1:v]fps=30,setpts=PTS-STARTPTS[b];[a][b]xfade=transition=fade:duration=0.3:offset=4.65,\
drawtext=$S:text='How does an antibiotic kill a bacterium?':enable='between(t,0.35,2.7)',\
drawtext=$S:text='It stops the cell from finishing its wall.':enable='between(t,2.8,5.5)',\
drawtext=$S:text='The wall weakens and the cell bursts from inside.':enable='between(t,5.6,9.2)',\
fade=in:0:8,fade=out:st=9.35:d=0.35[v];\
[2:a]volume=0.45[bed];[3:a]adelay=350[vo];[bed][vo]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[au]" \
 -map "[v]" -map "[au]" -t 9.7 -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart antibiotic_vs_bacteria_v2.mp4
