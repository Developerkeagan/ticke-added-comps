# Episode 2: where it stopped (26 December 2026)

Paused because the user asked, to save tokens. Do not restart until they say so.

**Done:** story, voice, all 87 scenes built and checked, soundtrack script, captions, YouTube text (`youtube.md`).
**Rendered:** 218 of about 5,150 frames (a01-a06, only a03 complete), in `saved/frames/`. Measured about 100 s a frame, four at a time: about 40 hours left.

## To carry on
1. If the machine is new: get Blender's Python module (bpy 5.3.1) and the assets again with `tools/fetch.py` and `tools/models.json`.
2. Copy `saved/frames/` to a working folder F outside the repo.
3. `SB_PY=<python with bpy> tools/render.sh F` - finished frames are skipped, so start it again whenever it stops. Do not run tests beside it: four scenes use most of 16 GB.
4. Look at each scene as it finishes. Not yet seen at full size: everything after a06.
5. `tools/inbetween.py episodes/02 F M 2` (needs opencv-python-headless): takes the calm scenes from 12 to 24 a second.
6. `tools/plain.py episodes/02 F W 4 M` makes W/picture.mp4. Then `episodes/02/mix.py`, captions (`tools/caps.py`), a thumbnail, and one file under 100 MB.
7. Check: about -14 LUFS, no black or frozen stretches, words match the captions. The mix has not been listened to against the picture yet.
8. Remove `saved/`, commit, push, then post with Metricool.

## Posting rules from the user
Public, not for kids, AI label OFF, good hashtags, landscape video, then remind them to add it to the playlist. Post as soon as it is ready.
The episode stops before "The Trucks". No blur, no filter look, natural legs, nothing out of place.
