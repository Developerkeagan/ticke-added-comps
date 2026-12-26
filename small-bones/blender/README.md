# Small Bones: the Blender kit

Lifelike films, built and rendered by code. Episode 1 is in `episodes/01`.

| File | What it holds |
|---|---|
| `kit/mh.py`, `kit/cast.py` | People (faces, clothes, posing) and the main cast: Oorin, Skarn, exosuit troopers |
| `kit/mars.py` | Mars ground that wheels press into, NASA's rover, the mountain with the hidden door, night country on Earth |
| `kit/sets.py` | Species, council room, Federation hall, Earth and planets, explosions, beams, swarms, dust, sparks, the fossil |
| `kit/film.py` | Shoots the episode: cameras, shot timing from the narration, resumable rendering |
| `episodes/01/shots.py` | Every shot, in order |
| `episodes/01/mix.py` | Music and sound, placed on the cuts |
| `tools/fetch.py` | Downloads the outside models and textures (several GB, so not in git) |
| `tools/cut.py`, `tools/tween.py` | In-between frames, glow, edge falloff, joining the shots |
| `tools/caps.py` | Captions timed to the words |
| `kit/sb.py`, `races.py`, `ships.py`, `worlds3.py`, `scenes.py` | The earlier hand-modelled look |

```
python3.13 -m venv env && env/bin/pip install bpy==5.3.1 numpy scipy pillow onnxruntime
env/bin/python tools/fetch.py assets && export SB_ASSETS=$PWD/assets SB_OUT=$PWD/out
env/bin/python kit/film.py episodes/01/shots.py j12 still 0.5 3     # one still: shot, moment 0..1, samples
env/bin/python kit/film.py episodes/01/shots.py j12                 # the whole shot (carries on if stopped)
env/bin/python tools/cut.py episodes/01/shots.py assets/rife/rife49.onnx out cut    # finished picture
```

Outside models are Creative Commons Attribution: keep `CREDITS.md` and name the artists wherever a film is posted.
