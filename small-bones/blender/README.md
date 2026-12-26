# Small Bones: the Blender kit

The new look, from Episode 2 on. Still low poly, but sculpted bodies with seamless joints, simulated cloth, bevelled hard surfaces and real light. Everything is built by code, so any model can be changed and rebuilt.

| File | What it holds |
|---|---|
| `kit/sb.py` | Tools: sculpting (`Clay`), cloth, bevelled plates, materials, lights, camera, render |
| `kit/races.py` | Watchers (Oorin), Skarn, Bruul, Orn, Teth, Hask, Tessim's people, the crystal choir |
| `kit/ships.py` | Skarn fleet: `closedhand`, `talon`, `hornbreaker`, `broodbarge` |
| `kit/worlds3.py` | Earth (same land map as Episode 1), the machine, scaffolding, workers |
| `build.py` | Builds a model once and saves it in `lib/` |
| `scenes.py` | Staged shots |
| `cloth_test.py` | The watcher turning with every garment simulated live |

```
python3 -m venv env && env/bin/pip install bpy==5.3.1 scikit-image scipy pillow
env/bin/python build.py watcher skarn earth        # rebuild models
env/bin/python scenes.py skarn out.png 20 0.5      # shot, file, samples, size (1 = 1920x1080)
```

`bpy` 5.3.1 needs Python 3.13. Screenshots are in `shots/`.
