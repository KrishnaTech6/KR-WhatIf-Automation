"""Short + Reel plans (engine: krwi.vertical; render: python3 tools/wi.py <slug> vertical short|reel).

Compose for 9:16 natively (Krishna, 13 Dec 2026): never a lazy crop of the 16:9 video.
  native(start, vclip("name", focus=0.4))      real footage filling the vertical frame (prefer portrait clips)
  native(start, vbig("LINE", "sub line"))      one big line in the safe zone
  native(start, vcount(0, 5000, until, label=...))
  native(start, vstack(vclip("a"), vcount(...)))   two things stacked
  native(start, my_vertical_hero)              a vertical redraw of a hero shot: def my_vertical_hero(c, t, t0): ...
  scene(start, main_time, cx, zoom)            old reframe of a main-video frame: only where it still reads (<= ~30%)
vt.T("word") = time of that word in the Short/Reel. Key content in y 200-1150; nothing in the bottom 20% / right 120 px.
Same style, same footage, same art as the main video, re-laid out for vertical.
"""
from krwi.vertical import scene, native, vclip, vbig, vcount, vstack, vbg  # noqa: F401
from krwi.timeline import T as MT, at as MAT, B as MB, E as ME  # noqa: F401  main-video times

HOOK = {"short": "HOOK TEXT", "reel": "HOOK TEXT"}       # frame-0 text, <= 6 words
SUB = {"short": "SUBLINE", "reel": "SUBLINE"}
FIX = {}                                                  # caption fixes: {"three": "3", "hundred": ""}
CAPTIONS = "standard"                                     # or "bold" (Style 2) only sometimes: brand/styles/README.md


def plan_short(vt):
    return [
        native(0.0, vclip("hook_clip")),                  # frame 0 = the hook visual, natively vertical
        # native(vt.T("because"), vbig("ONE LINE", "the sub line")),
    ]


def plan_reel(vt):
    return [
        native(0.0, vclip("hook_clip")),
    ]
