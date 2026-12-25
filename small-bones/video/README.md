# Small Bones: the videos

Landscape 1920x1080, 30 fps. Ten 2-minute parts make one full episode.

    season-01/episode-01/part-01.mp4      finished video, ready to post
    season-01/episode-01/part-01/         its narration, timing, shots and sound
    kit/                                  the reusable cast, aliens, ships and places
    tools/                                voice, render, sound, finish, join

| Part | Story covered | Ends on |
|---|---|---|
| 01 | Oorin on Mars, Dot's grave, the rover, the bones, the copies, the 61 races | The machine wakes up, cut to black |

Each part ends on a tense scene and about a second of black, never on-screen hook text, so parts can sit back to back.

## Join the parts into a YouTube episode

    tools/join.sh season-01/episode-01      -> full-episode.mp4

## Make a new part

1. Copy a part folder and write the narration in `script.json` (voice `am_puck`, speed .95).
   Hard names go in `"say"` (e.g. `"Oorin":"Orinn"`): the voice uses the second spelling, captions keep the first.
2. `python3 ../../story-kit/tools/voice.py <part dir> <kokoro model dir>`
3. Write the scenes in `shots.js`, and `audio.py` for score and effects (instruments are in `tools/sound.py`).
4. `node tools/render.cjs <part dir> --out <dir> --times 3,10,25` for test stills.
5. `node tools/render.cjs <part dir> --out <part dir>/build/frames --fps 30`, `python3 <part dir>/audio.py`, `tools/finish.sh <part dir>`

## What is in the kit

- `cast.js`: `LP.cast('wanjiru' | 'gil' | 'director' | 'ilse' | 'reyes' | 'tunde' | 'odrun' | 'odrunSuit' | 'tessim')`, plus `LP.extra(i)` people, `LP.worker(i)` hi-vis crew, `LP.watcher(i)` Oorin in observation robes, `LP.delegate(i)` council aliens
- `aliens.js`: Skarn (battle armour or cloak), Hask, Dot, Dot's bones, the Oorin and Skarn ships, the rover
- `worlds.js`: Earth (day or night), Mars, `LP.place.` canyon, outpost, pyramid, war, control, lab, city, meeting, council, skarnHall, hangar, and `LP.machine()`

Land shapes come from Natural Earth (public domain). Music and effects are original and synthesised in code.
