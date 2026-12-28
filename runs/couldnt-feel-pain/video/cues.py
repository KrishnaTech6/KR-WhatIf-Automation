"""Sound for this video: a handful of hits that land with the picture, and quiet beds under the drawn scenes.
The engine adds the score, chapter impacts, end hits and the hard silence before the twist."""
from krwi import sfx as X
from krwi.timeline import T, at, B, E  # noqa: F401

HK, TOE, TEA, D3, M6 = "hook", "one_second_in", "minute_ten", "day_three", "month_six"


def HITS():
    return [
        (T(TOE, "toe") + 0.12, X.impact(4, 0.6), 0.55),                 # THUD
        (T(TOE, "rats") - 0.35, X.skitter(1.3), 0.35),                  # the rat runs in
        (T(TEA, "never") - 0.02, X.stamp_hit(), 0.55),                  # NO PAIN
        (T(D3, "stops") - 0.02, X.stamp_hit(), 0.7),                    # STOP
        (T(M6, "myth") - 0.02, X.stamp_hit(), 0.7),                     # MYTH
        (T(M6, "rats") - 0.7, X.skitter(1.5), 0.4),                     # the ward
    ]


def AMB():
    return [
        ("fire", 0.0, T(HK, "its") - 0.2, 0.8),
        ("room", T(TEA, "you") - 0.2, T(TEA, "and") - 0.2, 0.4),
        ("fire", T(D3, "northern"), T(D3, "stabbed"), 0.5),
        ("wind", T(D3, "around") - 0.3, T(D3, "relatives") - 0.5, 0.6),
        ("wind", T(M6, "night") - 0.3, T(M6, "slept") + 1.9, 0.35),
    ]
