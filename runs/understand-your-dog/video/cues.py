"""Sound for this video. The engine already adds: whooshes on transitions, riser + impact into chapter cards,
logo and end hits, hard silence before the HARD_CUT_BEFORE beat, and a score chosen from each beat's mood.
Add only what's specific to this story: a sound on every visible hit, and ambience beds per scene."""
from krwi import sfx as X  # pop(pitch), tick(), whoosh(d, seed), riser(d, seed), impact(seed, big), thunder(seed),
from krwi.timeline import T, at, B, E  # noqa: F401   match_flare(), heartbeat(), buzz(d), skitter(d), stamp_hit(),
                                       #               click(), chime(freq), glitch()


def HITS():
    return [
        (T("hook", "sentence"), X.chime(880), 0.35),
        (T("one_pm", "faster"), X.stamp_hit(), 0.45),
        (T("five_pm", "stranger"), X.click(), 0.5),
        (T("eight_pm", "ninetyfour"), X.impact(2, 0.5), 0.45),
        (T("the_machine", "nobody"), X.stamp_hit(), 0.5),
        (T("the_twist", "whole"), X.chime(660), 0.3),
        (T("eleven_pm", "home"), X.chime(520), 0.25),
        (T("eleven_pm", "boss"), X.buzz(0.6), 0.35),
    ]


def AMB():
    return [
        ("room", B("seven_am"), T("seven_am", "strange"), 0.35),
        ("wind", T("seven_am", "strange"), T("seven_am", "barks"), 0.3),
        ("room", B("eleven_pm"), E("eleven_pm"), 0.3),
    ]
