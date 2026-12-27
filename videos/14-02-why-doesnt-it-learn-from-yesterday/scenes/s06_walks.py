"""14.2, scene 6: a donkey that walks for the crowd, and one that walks while it reads."""
from kit import *

T = dict(a1=0.5, b1=20.0, c1=37.8)
END = 45.3
MUSIC = [(0, .4), (20, .35), (38, .25)]
sid = "s06_walks"; w = clock(sid, T)
CUR, FIVE = T_("said by the maker · Cursor, March 2026"), Word("as often as every 5 hours", 54, CREAM); CROWD = Word("one donkey for everybody", 56, CREAM); EIGHT = Word("Open from 8", 62, "#33503F")
TAN, FAST, WORSE, BACK = T_("Tandon et al. 2025 · research"), Word("faster", 60, CREAM), Word("misses single details", 56, CREAM), Word("back to the old spot", 60, CREAM); STEP = Word("reading moves the weights a little", 52, CREAM)
NONE, ASOF = Word("I haven't found one", 72, CREAM), T_("our own search, December 2026")

def crowd(m, c, t):
    a = w("a1", "reactions", d=-.6); q = clip((t - a) / 6.5); n = q * 5; st = np.floor(n) + ease(.1, .8, n % 1); g = w("a1", "five", d=-.7); o = w("a1", "one", 2, d=-.3); mi = w("a1", "works", d=-.4); c.save(); cam(c, lerp(0, .4, ease(0, 8, t)), .05, 1.02 + .006 * t); ground(m, c, t, .15, where=5.3); x = lerp(-3.6, 2.2, st / 5); walk = q > 0 and q < 1 and .1 < n % 1 < .8
    [person(c, X, .12 + .12 * (i % 2), .64, [KID[0], TEACHER, SAILOR, APP2, BAKER, KID[2], LADY][i], t + i, ((-.75, -1.55), (.9, .25 + .1 * np.sin(4 * t + i))) if i % 2 else ((-.9, .25 + .1 * np.sin(4 * t + i)), (.75, -1.55)), legs=True) for i, X in enumerate((-5.6, -3.9, -2.2, -.5, 1.2, 2.9, 4.6))]
    donkey(c, x, -3.25, .68, t, 5 * st, 1. if walk else 0.)
    for i in range(12): p = ((t - a + 2.0) * .42 + i * .37) % 2.2; X = -6 + 1.7 * (i % 7) + .3 * np.sin(5 * i); thumb(c, X + .8 * p * np.sign(x - X), 1.45 + .8 * p - .6 * p * p, .48, clip(3 * p) * clip(3 * (1.6 - p)) * (t > a - 1.5), i % 4 != 1)
    c.restore()
    e = ease(g, g + .3, t) * (1 - ease(o - .4, o - .1, t))
    if e > .01: dial(c, -5.2, 2.8, .82, 1 + 5 * clip((t - g) / 1.8), e * LAB[0]); lab(c, FIVE, .9, 2.9, e)
    lab(c, CROWD, 0, 2.95, ease(o, o + .3, t)); foot(c, ILL); foot(c, CUR, True, ease(w("a1", "march"), w("a1", "march", d=.3), t))
def mydoor(m, c, t):
    a = w("a1", "wouldnt", d=-.4); c.save(); cam(c, -1.0, -.1, 1.08 + .03 * (t - a)); wall(m, c, t, .25); donkey(c, 2.6, -3.2, .98, t, face=-1, ear=-.5, look=1); c.restore(); enamel(c, EIGHT, -.4, 2.75, .95); foot(c, ILL)
def reading(m, c, t):
    a = T["b1"]; st, en, s25, f1, d_, b0 = w("b1", "take", d=-.2), w("b1", "ends"), w("b1", "2025", d=-.4), w("b1", "faster", d=-.2), w("b1", "worse", d=-.3), w("b1", "starts", d=-.7); go = (t - a) * 1.0; q = clip((t - st) / (b0 - st - .3)); back = ease(b0, b0 + 1.7, t); c.save(); cam(c, 0, .05, 1.02 + .004 * (t - a)); ground(m, c, t, .25, where=5.2, x=1.5 * q * (1 - back))
    box(c, 0, .62, 17, 2.35, .05, "#5A2E2E", .25); box(c, 0, .75, 17, 2.35, .05, "#FFF6E0"); r = np.random.default_rng(3)
    for i in range(40):
        X = i * .95 - 1.35 * (t - a) - 7.5 + 0; wd = [r.uniform(.4, .8) for _ in range(4)]
        if -8.5 < X < 8.5: [line(c, [(X, 1.45 - .46 * j), (X + wd[j] * .85, 1.45 - .46 * j)], .12, ("#B79A86", "#C9A98A", "#A98C7A")[(i + j) % 3]) for j in range(4)]
    bx = lerp(7.6, -7.6, clip((t - d_ + 1.0) / 4.5)); near = np.exp(-(bx / 1.6) ** 2)
    if d_ - 1.0 < t < d_ + 3.5: box(c, bx, .99, 1.3, .44, .1, None, 1, edge=RED, ew=.07); line(c, [(bx - .42, .99), (bx + .42, .99)], .14, "#8E3B4A")
    x = lerp(-4.6, 2.6, q) if t < b0 else lerp(2.6, -4.6, back); step = 7 * (q if t < b0 else 1 + back); mv = (0 < q < 1) or (0 < back < 1)
    [disc(c, lerp(-4.6, 2.6, (i + .5) / 14) + .1, -3.02 + .09 * (i % 2), .07, "#6B4A38", .75) for i in range(14) if q > (i + .5) / 14]; donkey(c, x, -3.0, .80, t, step * 2.2, .8 if mv else 0., -1 if t > b0 and back < 1 else 1, look=.8, head=-.35); c.restore()
    lab(c, STEP, 0, 3.05, ease(st + .6, st + .9, t) * (1 - ease(s25 - .4, s25 - .1, t))); lab(c, FAST, 0, 3.05, ease(f1, f1 + .3, t) * (1 - ease(d_ - .4, d_ - .1, t))); lab(c, WORSE, 0, 3.05, ease(d_, d_ + .3, t) * (1 - ease(b0 - .3, b0, t))); lab(c, BACK, 0, 3.05, ease(b0 + .2, b0 + .5, t)); foot(c, ILL); foot(c, TAN, True, ease(s25, s25 + .3, t))
def looking(m, c, t):
    a = T["c1"]; g = w("c1", "havent", d=-.2); x = lerp(-6.2, 5.6, ease(a - .3, a + 5.2, t)); c.save(); cam(c, .1 * (t - a), -.3, 1.05); ground(m, c, t, 1., where=0, trees=False, k=.6); [donkey(c, X, -2.7, .72, t + 2 * i, hat=i % 2 == 0, look=.5, ear=(.3, -.7, .1)[i]) for i, X in enumerate((-4.9, -.6, 3.7))]; [daisies(c, X, -2.76, t, .72) for X in (-4.9, -.6, 3.7)]; rect(c, 0, 0, 17, 10, "#3A1838", .25); lantern(c, x, .4 + .15 * np.sin(2 * t), 1.1, t); c.restore(); lab(c, NONE, 0, 2.9, ease(g, g + .3, t)); foot(c, ILL); foot(c, ASOF, True, ease(w("c1", "2026", d=-.4), w("c1", "2026", d=-.1), t))

SHOTS = [(0, crowd), (w("a1", "wouldnt", d=-.4), mydoor), (T.get("b1", 20) - .3, reading), (T.get("c1", 38) - .3, looking)]


class Walks(Film): SHOTS, END, T, sid = SHOTS, END, T, sid
