# Small Bones: the videos

Landscape 1920x1080, 30 fps. A YouTube playlist called **Small Bones**; every episode has its own name.

    episodes/01-the-grave-on-mars/full.mp4      the episode (6:18), ready to post
    episodes/01-the-grave-on-mars/full/         its narration, timing, shots and sound
    episodes/01-the-grave-on-mars/short.mp4     the first 2-minute cut (older synthesised sound)
    episodes/01-the-grave-on-mars/youtube.md    title, description, hashtags; thumbnail.jpg beside it
    kit/                                        the reusable cast, aliens, ships and places
    sounds/                                     real music and recorded effects, all public domain (CREDITS.md)
    tools/                                      voice, render, score, finish

| Episode | Story | Ends on |
|---|---|---|
| 1. The Grave on Mars | Oorin on Mars, Dot's grave, the rover, the bones, the vote, the 61 races, the secret machine | The machine wakes up, cut to black |

Episodes end on a tense scene and about a second of black, never on-screen hook text.

## Make a new episode

1. Copy an episode's `full` folder and write the narration in `script.json` (voice `am_puck`, speed .95).
   Hard names go in `"say"` (e.g. `"Oorin":"Orinn"`): the voice uses the second spelling, captions keep the first.
2. `python3 ../../story-kit/tools/voice.py <folder> <kokoro model dir>`
3. Write the scenes in `shots.js`, and `audio.py` for music and effects:
   `p.track(name, from, to, offset, dB)` lays a piece of music, `p.sfx(name, time, dB, ...)` plays a recording, `p.bed(name, from, to, dB)` loops a background. See `tools/score.py`.
4. `node tools/render.cjs <folder> --out <dir> --times 3,10,25` for test stills.
5. `node tools/render.cjs <folder> --out <folder>/build/frames --fps 30`, `python3 <folder>/audio.py`, `tools/finish.sh <folder>`

## What is in the kit

- `cast.js`: `LP.cast('wanjiru' | 'gil' | 'director' | 'ilse' | 'reyes' | 'tunde' | 'odrun' | 'odrunSuit' | 'tessim')`, plus `LP.extra(i)` people, `LP.worker(i)` hi-vis crew, `LP.watcher(i)` Oorin in observation robes, `LP.delegate(i)` council aliens
- `aliens.js`: Skarn (battle armour or cloak), Hask, Dot, Dot's bones, the Oorin and Skarn ships, the rover
- `worlds.js`: Earth (day or night), Mars, `LP.place.` canyon, outpost, pyramid, war, control, lab, city, meeting, council, skarnHall, hangar, and `LP.machine()`

- `worlds2.js`: sailing ships at sea, sliced loaf, glyph tablet, newspapers, desert landing, power meter, building, bone lattice tunnel, growing dish, Lagos street, council station, microscope, glowing jar

Land shapes come from Natural Earth (public domain). Music and effects: see `sounds/CREDITS.md`.
