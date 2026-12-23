"""Short + Reel for 'What If Every Mother in India Went on Strike?' (collage, native 9:16, standard captions).
Short = the shock (Iceland, sausages). Reel = the feeling (the job advert)."""
from krwi.vertical import scene, native, vclip, vbig, vcount, vstack, vbg  # noqa: F401
from krwi.timeline import T as MT, at as MAT, B as MB, E as ME  # noqa: F401
from art import *  # noqa: F401,F403
from krwi.style import type_font
from people import *  # noqa: F401,F403

VW, VH = 1080, 1920
HOOK = {"short": "MUMS QUIT FOR A DAY", "reel": "YOU'D QUIT IN A DAY"}
SUB = {"short": "", "reel": ""}
FIX = {"ninety": "90", "percent": "%", "nineteen": "1975", "seventyfive": "", "twenty": "2026", "twentysix": "", "five": "5"}
CAPTIONS = "standard"


def vhl(text, when, y=300, size=58, seed=3, rot=-2, x=VW / 2, ink=INK):
    def f(c, t, t0):
        p = span(t, when, when + 0.45)
        if p > 0:
            dx, dy, a = jit("vh" + text[:6], t)
            headline(c, text, x + dx, y + dy, size, p, seed=seed, rot=rot, ink=ink)
    return f


def vlayer(*fns):
    def f(c, t, t0):
        for g in fns:
            g(c, t, t0)
    f.kind = getattr(fns[0], "kind", None); f.clip = getattr(fns[0], "clip", None)
    return f


def vdim(a=0.35):
    return lambda c, t, t0: c.drawRect(skia.Rect(0, 0, VW, VH), paint("#000000", a))


def vroom(c, t, wall="#D9C39A", floor="#A97F4F", y=1180):
    collage_bg(c, t, W=VW, H=VH)
    c.drawRect(skia.Rect(0, 0, VW, y), paint(wall))
    halftone(c, skia.Path().addRect(skia.Rect(0, 0, VW, y)), "#8A6A3A", 0.12, step=26)
    c.drawRect(skia.Rect(0, y, VW, VH), paint(floor)); c.drawRect(skia.Rect(0, y - 12, VW, y + 8), paint("#6B3F1D"))


def vliving(c, t):
    c.save(); c.scale(1.42, 1.42); c.translate(-560, 0); living(c, t); c.restore()
    c.drawRect(skia.Rect(0, 1530, VW, VH), paint("#8A4F32"))


def v_father(c, t, t0):
    """Frame 0 of the Short: dinner is burning, dad has a sausage on a fork and no idea; mum's on the sofa, ON STRIKE."""
    vliving(c, t)
    mum_seated(c, t, x=655, y=1270, s=0.7, look=(0, 0.5), mouth="smirk")
    cutout(c, lambda k: (k.drawRect(skia.Rect(620, 640, 1060, 668), paint("#6B3820")), k.drawRect(skia.Rect(680, 668, 700, 720), paint("#6B3820")), k.drawRect(skia.Rect(980, 668, 1000, 720), paint("#6B3820"))), border=4)
    cooker(c, 800, 640, 0.5, t, steam=1.0, burnt=1.0, key="vck")
    dad(c, 230, 1290, 1.04, t, arms=("ask", "up"), look=(0.5, -0.2), mouth="shout")
    dx, dy, _ = jit("vs", t, 3)
    fx, fy = 230 + (112 + 92) * 1.04, 1290 - 700 * 1.04
    c.drawLine(fx, fy + 20, fx + 14, fy - 90, paint("#8F959C", stroke=13))
    cutout(c, lambda k: sausage(k, fx + 18 + dx, fy - 120 + dy, 1.25, -14), border=5, shadow=(5, 9))


def crowd(c, t, gone=0.0):
    """Icelandic women below the captions; gone 0..1 = they walk out of frame."""
    for i in range(6):
        g = ease(clamp(gone * 1.3 - (5 - i) * 0.06))
        person(c, 110 + i * 172 + g * 1300, 1880 - abs(math.sin(t * 5 + i)) * 14 * (1 if gone else 0.6), 1.15, t, key=f"cr{i}", i=i, female=True, skin=["#F1CDB2", "#EBC0A0", "#F4D6BF"][i % 3], hair_c=["#C99A55", "#7A4A28", "#A5522E", "#E0BE7C"][i % 4])


def v_map(vt):
    def f(c, t, t0):
        outline_map(c, "ISL", 540, 700, 72, "#7FB3C8", t, "vis")
        headline(c, "ICELAND, 1975", VW / 2, 320, 76, span(t, t0, t0 + 0.4), seed=7)
    return f


def v_dayoff(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        td = vt.T("called")
        crowd(c, t)
        cutout(c, lambda k: (k.drawRect(skia.Rect(110, 480, 970, 830), paint("#F7F3EA")), k.drawRect(skia.Rect(525, 830, 555, 1240), paint("#8B6B3A"))), border=8)
        if t < td:
            type_text(c, "STRIKE", 540, 655, 190, 1.0, color=RED_INK)
            stamp(c, 720, 960, "YOU'RE FIRED", span(t, vt.T("fired") - 0.1, vt.T("fired") + 0.15), color="coral", rot=-10)
        else:
            type_text(c, "DAY OFF", 540, 655, 180, 1.0, color="#1D6F5C")
            stamp(c, 720, 960, "ALLOWED", span(t, td + 0.1, td + 0.3), color="teal", rot=-8)
    return f


def v_left(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        crowd(c, t, gone=span(t, t0 + 0.4, vt.T("kids") + 0.9))
        for i, (lab, w) in enumerate([("THE OFFICE", "office"), ("THE COOKING", "cooking"), ("THE KIDS", "kids")]):
            p = span(t, vt.T(w) - 0.1, vt.T(w) + 0.25)
            if p > 0:
                y = 420 + i * 300
                index_card(c, 540, y, 760, 230, rot=[-3, 2, -2][i], seed=70 + i); type_text(c, lab, 540, y + 14, 84, p)
                marker_line(c, [(200, y + 26), (890, y + 2)], span(t, vt.T(w) + 0.25, vt.T(w) + 0.55), width=16)
    return f


def v_towel(vt):
    def f(c, t, t0):
        tf = vt.T("find")
        vliving(c, t)
        lo = ease(span(t, tf - 0.25, tf + 0.1))
        c.save(); c.translate(-40, 290); c.scale(0.95, 0.95)
        bathdoor(c, t); son_door(c, t, mouth="shout" if t < tf - 0.1 else "shock"); door_leaf(c, t); c.restore()
        mum_seated(c, t, x=715, y=1270, s=0.6, lower=lo, look=(-0.9 * lo, 0.5 - 0.4 * lo), mouth="talk" if lo > 0.5 else "flat")
        if t < tf - 0.1:
            bubble(c, "MUMMY!|WHERE'S MY TOWEL?", 600, 270, 58, span(t, vt.T("mummy") - 0.1, vt.T("mummy") + 0.2), tail=(-190, 200))
        else:
            bubble(c, "FIND IT YOURSELF.|I'M ON STRIKE.", 690, 400, 54, span(t, tf - 0.1, tf + 0.2), tail=(90, 300))
    return f


def v_india(vt):
    def f(c, t, t0):
        collage_bg(c, t, W=VW, H=VH)
        P = india_map(c, 560, 780, 26)
        for i, (lo, la) in enumerate([(77.2, 28.6), (72.9, 19.1), (88.3, 22.6), (80.2, 13.1), (75.8, 26.9), (80.9, 26.8), (85.1, 25.6), (78.5, 17.4), (72.6, 23.0), (91.7, 26.1), (74.9, 31.6), (79.1, 21.1), (76.3, 10.0)]):
            q = back_out(span(t, t0 + i * 0.08, t0 + 0.25 + i * 0.08))
            if q > 0:
                x, y = P(lo, la); c.save(); c.translate(x, y + 26); c.scale(q, q); mother_sofa(c, 0, 0, 0.16, t, key=f"vi{i}", sign=False); c.restore()
        headline(c, "EVERY HOUSE. SAME MORNING.", VW / 2, 250, 52, span(t, t0, t0 + 0.5), seed=12)
    return f


ROWS = [("HOURS", "Every day", "every"), ("NIGHTS", "A lot of them", "nights"), ("WEEKLY OFF", "None", "sunday"), ("SICK LEAVE", "None", "sick")]


def v_advert(vt, hook=False):
    """The job advert. hook = frame 0: the finished advert with a big zero."""
    def f(c, t, t0):
        vliving(c, t)
        ws = vt.T("sunday")
        mum_seated(c, t, x=500, y=1905, s=0.7, sign=hook, lower=0 if hook else ease(span(t, ws - 0.2, ws + 0.1)), look=(0, 0.4) if hook or t < ws - 0.2 else (0.1, -0.9), mouth="flat" if hook else "smirk")
        dx, dy, _ = jit("vad", t, 1.5)
        c.save(); c.translate(dx, dy)
        cutout(c, lambda k: (k.drawRRect(rr(90, 210, 990, 1200, 26), paint("#FFFFFF")), k.drawRect(skia.Rect(90, 210, 990, 340), paint("#2F5D8A"))), border=8, shadow=(8, 12))
        type_text(c, "HIRING: MOTHER", 540, 275, 72, 1.0, color="#FFFFFF")
        for i, (a, b, w) in enumerate(ROWS):
            p = 1.0 if hook else span(t, vt.T(w) - 0.1, vt.T(w) + 0.35)
            y = 430 + i * 118
            if p > 0:
                type_text(c, a, 150, y, 38, 1.0, color="#6F675C", align="left"); type_text(c, b, 500, y, 50, p, align="left")
            c.drawLine(140, y + 56, 940, y + 56, paint(INK, 0.15, stroke=3))
        ps = 1.0 if hook else 0.0
        if ps:
            type_text(c, "SALARY", 150, 960, 44, 1.0, color="#6F675C", align="left"); type_text(c, "₹0", 500, 960, 170, 1.0, color=RED_INK, align="left")
            marker_circle(c, 600, 960, 180, 110, 1.0)
            c.drawRRect(rr(150, 1080, 480, 1160, 40), paint("#81B29A")); type_text(c, "APPLY NOW", 315, 1120, 36, 1.0, color="#FFFFFF")
            type_text(c, "0 applicants", 520, 1120, 36, 1.0, align="left", color="#6F675C")
        c.restore()
    return f


def v_wake(c, t, t0):
    wake_scene(c, t, VW, VH, z=0.76, cx=520, gy=1240)
    bubble(c, "GET UP! IT'S|9 O'CLOCK!", 540, 310, 78, span(t, t0 + 0.1, t0 + 0.3), tail=(190, 190), ink=RED_INK)


def v_nosalary(vt):
    def f(c, t, t0):
        v_advert(vt, hook=False)(c, t, t0) if False else None
        vliving(c, t)
        dad(c, 290, 2270, 0.95, t, arms=("ask", "down"), look=(0.4, -0.8), mouth="shock" if t > vt.T("isnt") else "shut")
        cutout(c, lambda k: k.drawRRect(rr(90, 330, 990, 1080, 26), paint("#FFFFFF")), border=8, shadow=(8, 12))
        type_text(c, "SALARY", 540, 450, 80, 1.0, color="#6F675C")
        type_text(c, "₹0", 540, 680, 330, span(t, vt.T("isnt") - 0.15, vt.T("isnt") + 0.1), color=RED_INK)
        stamp(c, 540, 940, "SCAM?", span(t, vt.T("scam") - 0.1, vt.T("scam") + 0.15), color="coral", rot=-8)
        kr_cutout(c, lambda k: draw_kr(k, 890, 1190, 0.6, "shocked" if t > vt.T("isnt") else "curious", t))
    return f


def v_price(vt):
    def f(c, t, t0):
        q = ease_out(span(t, t0, t0 + 0.4))
        c.save(); c.translate(540, 830 + (1 - q) * 500)
        index_card(c, 0, 0, 800, 430, rot=-3, seed=33)
        type_text(c, "SUPREME COURT, 2026", 0, -80, 54, 1.0); type_text(c, "₹ ? ? , ? ? ?", 0, 60, 110, 1.0, color=RED_INK); c.restore()
        headline(c, "FULL VIDEO ON YOUTUBE", 540, 1160, 54, span(t, vt.T("full") - 0.1, vt.T("full") + 0.4), seed=8, rot=2)
    return f


def plan_short(vt):
    return [
        native(0.0, v_father),
        native(vt.T("this") - 0.2, vlayer(vclip("reykjavik", start=17.0, focus=0.55), vdim(0.2), v_map(vt))),
        native(vt.T("you") - 0.2, v_dayoff(vt)),
        native(vt.T("office") - 0.4, v_left(vt)),
        native(vt.T("so", 2) - 0.2, vlayer(vclip("father_work", start=0.5, focus=0.55), vhl("BRING YOUR KID TO WORK", vt.T("children"), y=280, size=56))),
        native(vt.T("people") - 0.2, vlayer(vclip("radio", start=7.0, focus=0.55), vhl("\"...and now the news...\"", vt.T("news"), y=280, size=50), vhl("PAPA! PAPA!", vt.T("hearing"), y=1080, size=84, seed=9, rot=4, ink=RED_INK))),
        native(vt.T("and", 2) - 0.2, vlayer(vclip("rvk_dusk", start=1.0, focus=0.4), vhl("THAT EVENING...", vt.T("evening"), y=280, size=60))),
        native(vt.T("sausages") - 0.25, vlayer(vclip("sausages", start=1.0, focus=0.5), vhl("SOLD OUT", vt.T("ran") - 0.2, y=1040, size=130, seed=9, rot=4, ink=RED_INK))),
        native(vt.T("now") - 0.2, v_towel(vt)),
        native(vt.T("every") - 0.2, v_india(vt)),
        native(vt.T("what", 2) - 0.2, vlayer(vclip("kids_run", start=1.0, focus=0.5), vhl("DAY 3?", vt.T("day", 3), y=300, size=110), vhl("FULL VIDEO ON THE CHANNEL", vt.T("full"), y=1080, size=52, seed=8, rot=2))),
    ]


def plan_reel(vt):
    return [
        native(0.0, v_advert(vt, hook=True)),
        native(vt.T("imagine") - 0.2, v_advert(vt)),
        native(vt.T("you", 3) - 0.2 if False else vt.T("cook") - 0.35, vlayer(vclip("mum_cook_v", start=1.0), vhl("COOK", vt.T("cook"), y=280, size=90))),
        native(vt.T("wake") - 0.1, v_wake),
        native(vt.T("sit") - 0.3, vlayer(lambda c, t, t0: fever_scene(c, t, 580, 1180, 0.95, VW, VH), vhl("NIGHT NURSE", vt.T("sit"), y=280, size=80))),
        native(vt.T("only") - 0.3, vlayer(vclip("towel", start=0.5, focus=0.3), vhl("TOWEL FINDER", vt.T("towels") - 0.5, y=280, size=80))),
        native(vt.T("for") - 0.2, vlayer(vclip("roll_dough", start=1.0, focus=0.45), vhl("NEARLY 5 HOURS A DAY", vt.T("nearly"), y=280, size=66), vhl("Time Use Survey 2024", vt.T("nearly") + 0.4, y=390, size=32, seed=6, rot=0))),
        native(vt.T("and", 4) - 0.2 if False else vt.T("scroll") - 0.6, v_nosalary(vt)),
        native(vt.T("mothers", 2) - 0.4, vlayer(vclip("mum_son_v", start=1.0), vhl("SHE'S BEEN DOING IT FOR YEARS", vt.T("years"), y=1100, size=46))),
        native(vt.T("in", 5) - 0.2 if False else vt.T("twenty") - 0.4, vlayer(vclip("woman_trad", start=2.0, focus=0.5, rate=0.45), vdim(0.35), v_price(vt))),
        native(vt.T("so") - 0.2, vlayer(vclip("mum_cook_v", start=4.0), vhl("WHAT WOULD YOU PAY HER?", vt.T("pay"), y=280, size=60))),
    ]
