# Reel Calendar 2027

A clickable content calendar for @itsnanouu: 334 short Instagram reels, one for every day from Feb 1 to Dec 31, 2027: 4 main reels a week (WFH Monday, Code Wednesday, Keyboard Friday, Cozy Sunday) plus 3 bonus reels (Desk DIY Tuesday, Desk Kitchen Thursday, Trend Saturday).

Each day has the idea, a shot list, music, voiceover, on-screen text, caption and 4 hashtags.

- `index.html` – the calendar page
- `plan.json` – all reel data
- `generator/` – Python files the data is built from. Edit `d1.py`–`d4.py` (main reels), `x1.py`–`x4.py` (bonus reels) or `patches.py`, then run `cd generator && python3 build.py` to rebuild `plan.json`.
