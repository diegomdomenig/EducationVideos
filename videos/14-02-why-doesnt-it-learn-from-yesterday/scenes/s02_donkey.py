"""14.2, scene 2: where the donkey stands is the model, and talking to it doesn't move its feet."""
from kit import *

T = dict(a1=0.5, b1=20.4, c1=37.7)
END = 53.3
MUSIC = [(0, .5), (20, .3), (37, .35)]
sid = "s02_donkey"; w = clock(sid, T)
STAND, RULE1, RULE2, BILL = Word("where it stands = the model", 58, CREAM), Word("one weight", 42, CREAM), Word("another weight", 42, CREAM), Word("a real model: billions of weights", 56, CREAM)
SAY = [Word(s, 60) for s in ("At seven.", "At noon.")]; LEARN = Word("learning = walking", 58, CREAM)
TELL, POLITE = Word("We open at eight!", 50), Word("Thank you! At eight.", 50); FIX, HELPS = Word("released: its weights stay as they are", 46, CREAM), Word("one of them helps me make these films", 46, CREAM); DOC = T_("Anthropic, model documentation, December 2026")
MIA, OLD, NEW = Word("Mia: no nuts", 50), Word("opens at 9", 50), Word("opens at 8", 50); SAME = Word("a note, not a lesson", 58, CREAM)
WANDER = np.array([(-2, 3), (2, 4), (6, 4), (13, 4), (13, 13)] + [(10.8, 10), (13, 7), (10.8, 4)], float)
LEN = np.r_[0, np.cumsum(np.hypot(*np.diff(WANDER, axis=0).T))]

def arrives(m, c, t):
    q = clip((t - .1) / 3.4); c.save(); cam(c, .5 * ease(2, 6, t), .1, 1.0 + .012 * t); ground(m, c, t, where=4.6); donkey(c, lerp(-7.6, -1.0, q), -2.6, .98, t, 9 * q * 2.4, 1 - ease(3.3, 3.6, t), head=.15 - .15 * ease(3.5, 4.2, t)); c.restore(); lab(c, STAND, 0, 3.05, ease(w("a1", "place"), w("a1", "place", d=.3), t)); foot(c, ILL)
def rulers(m, c, t):
    a = w("a1", "right", d=-.6); up = w("a1", "up", d=-.3); st = w("a1", "step", d=-.3)
    f = np.interp(t, [a, a + 1.7, up, up + 1.6, st, st + 1.2, st + 1.9, st + 3.1, st + 3.8, st + 5.0], np.r_[LEN[1], LEN[3], LEN[3], LEN[4], LEN[4], LEN[5], LEN[5], LEN[6], LEN[6], LEN[7]]); x, y = np.interp(f, LEN, WANDER[:, 0]), np.interp(f, LEN, WANDER[:, 1])
    go = any(p <= t <= q for p, q in ((a, a + 1.7), (up, up + 1.6), (st, st + 1.2), (st + 1.9, st + 3.1), (st + 3.8, st + 5.0))); dx = np.interp(f + .1, LEN, WANDER[:, 0]) - x
    themap(m, c, t, (0, .5, 1.), 0, 0, hide=True, posts=(0, 0)); X, Y = mp(x, y); Y -= .5
    for (cx, cy, W_, H) in ((-.4, -3.0, 12.0, .55), (-6.35, .55, .55, 6.4)): box(c, cx + .05, cy - .07, W_, H, .1, "#3A1838", .5); box(c, cx, cy, W_, H, .1, "#F0D9A8")
    [line(c, [(u, -2.75), (u, -2.93 - .1 * (i % 5 == 0))], .035, "#7A4E3C") for i, u in enumerate(np.arange(-6.2, 5.5, .3))]; [line(c, [(-6.1, v), (-6.28 - .1 * (i % 5 == 0), v)], .035, "#7A4E3C") for i, v in enumerate(np.arange(-2.5, 3.7, .3))]
    g1, g2 = ease(a, a + .4, t), ease(up, up + .4, t); line(c, [(X, Y), (X, -2.72)], .07, "#FFF6E0", g1); line(c, [(X, Y + .1), (-6.07, Y + .1)], .07, "#FFF6E0", g2); poly(c, [(X, -2.72), (X - .2, -3.1), (X + .2, -3.1)], "#8E3B4A", g1); poly(c, [(-6.07, Y + .1), (-6.45, Y + .3), (-6.45, Y - .1)], "#8E3B4A", g2)
    donkey(c, X, Y, .52, t, f * 3.2, 1. if go else 0., -1 if go and dx < -1e-6 else 1)
    b = w("a1", "billions", d=-.1); lab(c, RULE1, 3.6, -2.05, g1 * (1 - ease(b - .3, b, t))); lab(c, RULE2, -3.7, 3.25, g2 * (1 - ease(b - .3, b, t))); lab(c, BILL, -.2, -1.6, ease(b, b + .3, t) * (1 - ease(st - .4, st - .1, t)))
    n = int(t > st + 2.0); t > st + .2 and t < w("a1", "learning", d=-.3) and bubble(c, X - 4.1, Y + 1.75, 4.5, 1.35, [SAY[n]], LAB[0], tail=1); g = w("a1", "learning", d=-.1); lab(c, LEARN, .3, 3.1, ease(g, g + .3, t)); foot(c, ILL)
def feet(m, c, t):
    a = T["b1"]; q = ease(w("b1", "single", d=-1.2), w("b1", "single", d=.9), t) * (1 - ease(w("b1", "helps", d=-1.6), w("b1", "helps", d=.2), t)); c.save(); cam(c, lerp(.3, -.55, q), lerp(.1, -1.75, q), lerp(1.02, 2.15, q) + .01 * (t - a)); ground(m, c, t, where=5.2)
    person(c, 4.0, -.75, 1.12, APP, t, ((-1.1, -.35 + .2 * np.sin(4 * t) * (t < a + 4)), (.75, -1.55)), look=-1, legs=True); donkey(c, -1.2, -2.6, .98, t, ear=.8 * ease(w("b1", "listens"), w("b1", "listens", d=.3), t), talk=abs(np.sin(9 * t)) * (w("b1", "answers", d=-.2) < t < w("b1", "answers", d=1.3)), wag=1); daisies(c, -1.3, -2.68, t, 1., .15 + .85 * ease(w("b1", "single"), w("b1", "single", d=2.5), t)); c.restore()
    z = 1 - ease(w("b1", "single", d=-1.4), w("b1", "single", d=-1.), t); bubble(c, 3.6, 2.75, 5.4, 1.1, [TELL], ease(a + .9, a + 1.2, t) * z * LAB[0], tail=1); bubble(c, -2.9, 2.95, 6.2, 1.1, [POLITE], ease(w("b1", "answers", d=-.2), w("b1", "answers", d=.1), t) * z * LAB[0], tail=1)
    v = w("b1", "version", d=-.2); h = w("b1", "helps", d=-1.0); lab(c, FIX, 0, 3.05, ease(v, v + .3, t) * (1 - ease(h - .3, h, t))); lab(c, HELPS, 0, 3.05, ease(h, h + .3, t)); foot(c, ILL); foot(c, DOC, True, ease(w("b1", "weights"), w("b1", "weights", d=.3), t))
def note(m, c, t):
    a = T["c1"]; mi = w("c1", "mia", d=-.5); n = w("c1", "note", d=-.3); d_ = w("c1", "takes", d=-.9); up2 = w("c1", "right", d=-.3); e = w("c1", "learned", d=-.8); z = w("c1", "teach", d=-.6); c.save(); cam(c, .75 + .0 * ease(z, z + 1.6, t), -.15, 1.03 + .006 * (t - a) + .02 * ease(z, z + 1.6, t)); wall(m, c, t); box(c, 3.5, 2.85, 8.4, .22, .08, "#7A4E3C"); [disc(c, x, 2.78, .12, "#4A2E38") for x in (1.45, 5.2)]
    donkey(c, -3.1, -3.15, 1.0, t, look=1, head=-.1, talk=0); drop = ease(d_ + .5, d_ + 1.4, t); hook(c, 1.55, 2.75, MIA, t, ease(mi, mi + .3, t), .78); hook(c, 5.2, 2.75, OLD, t + 1, ease(n + .6, n + .9, t), .78, "#E9D3AC", drop); hook(c, 5.2, 2.75, NEW, t + 1, ease(d_ + 1.3, d_ + 1.6, t), .78); c.restore(); lab(c, SAME, 2.6, -2.95, ease(e, e + .3, t)); foot(c, ILL)

SHOTS = [(0, arrives), (w("a1", "right", d=-1.1), rulers), (T.get("b1", 20) - .3, feet), (T.get("c1", 38) - .3, note)]


class Donkey(Film): SHOTS, END, T, sid = SHOTS, END, T, sid
