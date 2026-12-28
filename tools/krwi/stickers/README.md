# Paper stickers

Drawings from Google's Noto Emoji (https://github.com/googlefonts/noto-emoji, Apache License 2.0), modified:
rendered at 1000 px, warmed, given a halftone print screen and paper grain, skin tones matched to our characters.
Use them through `krwi/stickers.py`: `st(c, "foot", x, y, h, rot=..., flip=...)`.
Rebuild or add one: `npm i @iconify-json/noto`, edit the list in `make/export.js`, run it, then `make/prep.py OUT_DIR`.
