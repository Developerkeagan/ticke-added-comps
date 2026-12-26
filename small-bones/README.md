# Small Bones

- `small-bones-full-book.pdf`: the book. `book/`: its 22 chapters. `python3 build.py` typesets it.
- Published episode 1 is only the short opening of chapter 1 ("The Bone"). New episodes start at "I Told You a Lie".
- `first-edition/`: the earlier version of the book, kept for reference.
- `blender/`: the video kit and episodes.

## Notes for episode 2 onward (from the author)

- Bodies and faces fully rigged. People move from real motion capture: walking, running, jumping out of army trucks, handling things, riding tanks. Aliens rigged as well, each with its own way of moving. Nobody stands still or leans oddly.
- No smeary, blurry "AI filter" look. Do not use the frame-smoothing step or softening grade from episode 1; render sharp, real frames.
- Real-looking smoke and fire where the scene calls for it. Scenes should feel natural, not staged.
- Episode 2 runs from "I Told You a Lie" and stops where "The Trucks" starts.
- Straight hair is combed back flat (`strands(..., sleek=...)`), never sticking up.
- Beards are weight-painted on the face (`beard()` in `kit/mh.py`), never separate hairs. Lips and the inside of the mouth stay clean; check with the mouth wide open.
- Never render people with 2 light samples: that caused the smeared look. Use 10 or more.
- Posting: leave the AI label off (`isAiGeneratedContent: false`) and the video public.
