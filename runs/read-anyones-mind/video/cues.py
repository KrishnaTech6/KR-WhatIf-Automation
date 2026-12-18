"""Sound for this video. The engine already adds: whooshes on transitions, riser + impact into chapter cards,
logo and end hits, hard silence before the HARD_CUT_BEFORE beat, and a score chosen from each beat's mood.
Add only what's specific to this story: a sound on every visible hit, and ambience beds per scene."""
from krwi import sfx as X  # pop(pitch), tick(), whoosh(d, seed), riser(d, seed), impact(seed, big), thunder(seed),
from krwi.timeline import T, at, B, E  # noqa: F401   match_flare(), heartbeat(), buzz(d), skitter(d), stamp_hit(),
                                       #               click(), chime(freq), glitch()


def HITS():
    return [
        (T("minute_one", "study"), X.stamp_hit(), 0.5),
        (T("minute_one", "machine"), X.glitch(), 0.4),
        (T("day_one", "coin"), X.chime(880), 0.35),
        (T("twist", "unlock"), X.click(), 0.6),
        (T("twist", "twentynine"), X.impact(2, 0.6), 0.5),
        (T("day_one", "twenty"), X.stamp_hit(), 0.45),
        (T("twist", "wrote"), X.impact(3, 0.5), 0.4),
        (T("twist", "counting"), X.tick(), 0.5),
        (T("twist", "five"), X.whoosh(0.8, 4), 0.35),
        (T("back_on_the_train", "quiet"), X.chime(660), 0.3),
        (T("back_on_the_train", "animals"), X.impact(5, 0.5), 0.4),
    ]


def AMB():
    return [
        # (kind in swamp | rain | fire | wind | room, start, end, gain)
        ("room", B("minute_one"), T("minute_one", "deafening") + 1.0, 0.4),
        ("room", B("day_one"), E("day_one"), 0.3),
        ("room", T("back_on_the_train", "back") - 0.3, T("back_on_the_train", "quiet") + 0.4, 0.45),
    ]
