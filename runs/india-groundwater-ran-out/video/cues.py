"""Sound for this video. The engine already adds: whooshes on transitions, riser + impact into chapter cards,
logo and end hits, hard silence before the HARD_CUT_BEFORE beat, and a score chosen from each beat's mood.
Add only what's specific to this story: a sound on every visible hit, and ambience beds per scene."""
from krwi import sfx as X  # pop(pitch), tick(), whoosh(d, seed), riser(d, seed), impact(seed, big), thunder(seed),
from krwi.timeline import T, at, B, E  # noqa: F401   match_flare(), heartbeat(), buzz(d), skitter(d), stamp_hit(),
                                       #               click(), chime(freq), glitch()


def HITS():
    return [
        (T("hook", "stops"), X.impact(1, 0.5), 0.4),
        (T("month_three", "eightyseven"), X.impact(2, 0.6), 0.4),
        (T("the_twist", "stops"), X.impact(3, 0.8), 0.5),
    ]


def AMB():
    return [
        ("rain", B("the_twist"), T("the_twist", "fine") + 0.4, 0.5),
        ("rain", T("the_rain", "evening") - 0.3, T("the_rain", "rajasthan") + 6.5, 0.7),
        ("rain", T("the_rain", "keep", 2) - 0.8, T("the_rain", "next", 2) - 0.2, 0.5),
    ]
