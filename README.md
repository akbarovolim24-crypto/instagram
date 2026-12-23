# instagram

Code-rendered animated reels (9:16, 60 fps).

## reels/hearts-real-speed

"Whose heart beats faster?" — five hearts beating at their real tempo.

- `scene.html` — the animation (HTML canvas, `draw(t)` renders any moment in time)
- `render.js` — renders frames with Playwright: `node render.js <outdir> 60 <from> <to> 1`
- `audio.py` — synthesizes the heartbeat soundtrack to `audio.wav`
- `hearts_real_speed_v1.mp4` — first render, no voice (32 s, 1080×1920)
- `voice_RU.mp3` + `mix.sh` — Russian voiceover and the mix script (`./mix.sh voice_RU.mp3 frames out.mp4`)
- `hearts_real_speed_v2_ru_voice.mp4` — current version with Russian voiceover
- `caption_RU.txt`, `cover_hearts_RU.jpg` — caption with sources and the cover frame

Build:

```sh
mkdir frames && node render.js frames 60 0 1920 1
python3 audio.py
ffmpeg -framerate 60 -i frames/f%05d.jpg -i audio.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k out.mp4
```
