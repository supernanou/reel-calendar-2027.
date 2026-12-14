# Reel Calendar 2027

A clickable content calendar for @itsnanouu: 334 short Instagram reels, one for every day from Feb 1 to Dec 31, 2027: 4 main reels a week (WFH Monday, Code Wednesday, Keyboard Friday, Cozy Sunday) plus 3 bonus reels (Desk DIY Tuesday, WFH Thursday, Trend Saturday).

Each day has the idea, a shot list with camera placement for every shot, music, voiceover, on-screen text, caption and 4 hashtags.

- `index.html` – the calendar page
- `plan.json` – all reel data (also embedded in `index.html` by the build)
- `generator/` – Python files the data is built from. Edit `d1.py`–`d4.py` (main reels), `x1.py`–`x4.py` (bonus reels), `cam/*.json` (camera position per shot, codes in `camera.py`) or `patches.py`, then run `cd generator && python3 build.py` to rebuild `plan.json`.
