"""Sound for this video. The engine already adds: whooshes on transitions, riser + impact into chapter cards,
logo and end hits, hard silence before the HARD_CUT_BEFORE beat, and a score chosen from each beat's mood.
Add only what's specific to this story: a sound on every visible hit, and ambience beds per scene."""
from krwi import sfx as X  # pop(pitch), tick(), whoosh(d, seed), riser(d, seed), impact(seed, big), thunder(seed),
from krwi.timeline import T, at, B, E  # noqa: F401   match_flare(), heartbeat(), buzz(d), skitter(d), stamp_hit(),
                                       #               click(), chime(freq), glitch()


def HITS():
    """The chapter cards sit on footage (not the engine's card()), so their soft impacts are added here."""
    return [(B(b) - 0.55, X.impact(i + 3, 0.45), 0.3) for i, b in enumerate(("hour_one", "day_one", "week_one", "week_two", "month_one"))]


def AMB():
    return [
        # (kind in swamp | rain | fire | wind | room, start, end, gain)
        # ("room", B("payoff"), E("payoff"), 0.5),
    ]
