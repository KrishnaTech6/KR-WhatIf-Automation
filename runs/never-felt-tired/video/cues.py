"""Sound for this video. The engine adds chapter impacts, end hits, the hard silence and the score.
Only what this story needs on top (minimal SFX: about one every 30 s at most)."""
from krwi import sfx as X
from krwi.timeline import T, at, B, E  # noqa: F401


def HITS():
    return [
        (0.92, X.buzz(0.7), 0.35),                                   # the phone buzzing on the fridge shelf
        (T("hook", "dozed"), X.glitch(), 0.30),                      # a patch of the brain goes dark
        (T("night_one", "silly"), X.click(), 0.6),                   # SEND
        (T("night_three", "ninetyhour") - 0.1, X.stamp_hit(), 0.45),
        (T("night_five", "eight", 2), X.impact(5, 0.5), 0.35),
        (T("night_eleven", "missed"), X.stamp_hit(), 0.45),
        (T("home", "bed"), X.click(), 0.6),                          # the lamp goes off
    ]


def AMB():
    return [
        ("room", 0.0, E("hook"), 0.5),
        ("wind", T("home", "for"), T("home", "then"), 0.4),
    ]
