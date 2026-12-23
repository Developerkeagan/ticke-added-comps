# Story Kit
Reusable blocky 3D characters, monsters and places for vertical (1080x1920) story videos.

| File | What is in it |
|---|---|
| `kit/characters.js` | 15 ready-made characters (`KIT.CAST`), 16 hairstyles, clothing types, painted expressions, jointed animations |
| `kit/angel.js` | The Crying Angel statue: poses `dormant`, `watching`, `reach`, `lunge` |
| `kit/world.js` | Marrow Hill: field, town square, church; moods, rain, lightning, props |
| `kit/world_house.js` | Abandoned mansion garden, hall, landing, hospital ward, cellar; TV, letter, rock props |
| `kit/cinema.js` | Camera, film look, captions |
| `tools/voice.py` | Kokoro narration + word timing from `script.json` |
| `tools/render.cjs` | Renders frames with headless Chromium (Playwright) |
| `stories/crying_angels` | Script, shots and score for the Crying Angels video |
| `stories/showcase` | Contact shots of every character, angel pose and place |

## Use a character
```js
const c = KIT.cast('mara'); scene.add(c.root);
c.reset().at(x, y, z, facing); c.anim.walk(t); c.face('scared', {blink, ex, ey, talk}); c.look(yaw, pitch);
```
Animations: idle, walk, walkBack, run, sit, crouch, tremble, pull, hammer, photo, laugh, point, reach, shield.
New character: copy an entry in `KIT.CAST` and change `skin`, `hair:{style,color}`, `top:{type,color}`, `legs`, `shoes`.

## Make a video
```bash
pip install kokoro-onnx soundfile faster-whisper scipy   # models: kokoro-v1.0.onnx, voices-v1.0.bin
python3 tools/voice.py stories/NAME MODEL_DIR
python3 stories/NAME/audio.py
node tools/render.cjs stories/NAME --out frames --fps 30
ffmpeg -framerate 30 -i frames/f%05d.jpg -i stories/NAME/build/mix.wav -c:v libx264 -crf 21 -pix_fmt yuv420p -c:a aac -shortest out.mp4
```
`vendor/three.min.js` is three.js r149 (MIT, see `vendor/LICENSE`).
