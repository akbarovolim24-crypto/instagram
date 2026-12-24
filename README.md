# instagram

Animated reels (9:16). Older ones are fully code-rendered; newer ones combine short AI-generated clips with code-rendered motion, numbers and sound.

## reels/hearts-real-speed

"Whose heart beats faster?" — five hearts beating at their real tempo.

- `scene.html` — the animation (HTML canvas, `draw(t)` renders any moment in time)
- `render.js` — renders frames with Playwright: `node render.js <outdir> 60 <from> <to> 1`
- `audio.py` — synthesizes the heartbeat soundtrack to `audio.wav`
- `voice_ru.mp3` — Russian voiceover; `caption_ru.txt` — post caption with sources
- `hearts_real_speed_v2.mp4` — rendered result with Russian voiceover (34 s, 1080×1920)

Build:

```sh
mkdir frames && node render.js frames 60 0 2040 1
python3 audio.py
ffmpeg -framerate 60 -i frames/f%05d.jpg -i audio.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k out.mp4
```

## reels/hearts-assembly

"Whose heart beats faster?" — five photoreal hearts assemble from an exploded view, slide into a side column and beat at their real tempo (38.6 s, 1080×1920, 30 fps, Russian voiceover, English subtitles).

- `clips/` — 5-second assembly clips (image-to-video from an exploded-view still, one per heart)
- `scene.html` — the composite: clip stage, flying thumbnails, real-tempo pulse, numbers, final table
- `crops.py` — finds the assembled heart in each clip's last frame for the round thumbnails
- `audio.py` — synthesizes whooshes, lock impacts and the heartbeats
- `build.sh` — runs the whole build

## reels/antibiotic-vs-bacteria

An antibiotic capsule assembles from an exploded view, then its molecules break bacterial cell walls (9.7 s, 1080×1920, 30 fps, Russian voiceover, English subtitles).

- `clips/` — the two 5-second AI-generated clips
- `audio.py` — synthesized soundtrack
- `build.sh` — joins the clips with a cross-fade and adds the sound
