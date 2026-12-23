# instagram

Code-rendered animated reels (9:16, 60 fps).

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
