# Reel Calendar 2027

A clickable content calendar for @itsnanouu: 287 short Instagram reels from Feb 1 to Dec 31, 2027, 6 a week with Sundays free: WFH Routine Monday, Cozy WFH Tuesday, Code Wednesday, WFH Thursday, Keyboard Friday and Coding for Kids Saturday.

Each day has the idea, a shot list with camera placement for every shot, music, voiceover, on-screen text, caption and 4 hashtags.

- `index.html` – the calendar page
- `plan.json` – all reel data (also embedded in `index.html` by the build)
- `generator/` – Python files the data is built from. Edit `d1.py`–`d4.py` (Mon, Wed, Fri; the old Sunday briefs there are skipped), `mon1.py`–`mon2.py` (WFH Routine Monday, Mar–Dec; these replace the Monday briefs in d1–d4), `x1.py`–`x4.py` (WFH Thursday), `kids1.py`–`kids2.py` (Coding for Kids Saturday), `cozy1.py`–`cozy2.py` (Cozy WFH Tuesday), `cam/*.json` (camera position per shot, codes in `camera.py`) or `patches.py`, then run `cd generator && python3 build.py` to rebuild `plan.json`. The build sets main reels to 15 s and makes on-screen text lowercase with no emoji.
