"""14.2, scene 3: two lessons are two paths. The way to the second leads off the first."""
from kit import *

T = dict(a1=0.4, b1=14.4, c1=25.9, d1=33.7, e1=45.8)
END = 56.4
MUSIC = [(0, .4), (22, .6), (31, .35)]
sid = "s03_paths"; w = clock(sid, T)
CALC = T_("our own calculation, two numbers"); L1, L2, QM = Word("lesson one: the metal", 52, CREAM), Word("lesson two: opening time", 52, CREAM), Word("?", 110, CREAM)
LOST, HALF, CATA, YEAR = Word("lost", 44, CREAM), Word("about half is lost", 60, CREAM), Word("catastrophic forgetting", 76, CREAM), T_("McCloskey & Cohen 1989"); TWO, FOUR, SOFTLY = Word("2 weights", 64, CREAM), Word("4,000,000,000 weights", 56, CREAM), Word("nobody deleted it", 60, CREAM)

def ticks(c, t, a, z=1.):
    """Places where lesson one's answer is right come up one after another."""
    for i, x in enumerate(np.linspace(-10, 16, 14)): q = ease(a + .13 * i, a + .13 * i + .25, t); X, Y = mp(*P1(x)); q > .01 and (disc(c, X, Y, .26 * q * z, "#FFF9EC"), tick(c, X - .02, Y - .01, .28 * z, q, "#3F7A50", .26))
def lesson1(m, c, t):
    a = w("a1", "whole", d=-.3); p = w("a1", "drawn", d=-.2); s = w("a1", "steps", d=-.3); e = w("a1", "stops", d=.1); q = ease(1.2, 3.2, t); v = ease(s - .4, s + 1.5, t)
    f = float(np.interp(t, [s, e], [0, 1])); over = lambda c: ticks(c, t, a, 1 - ease(e - 1, e, t))
    themap(m, c, t, (lerp(-3.6, -.8, q) - .5 * v, lerp(1.4, .5, q) + .0 * v, lerp(1.9, 1.06, q) + .10 * v), ease(p, p + 1.4, t), 0, walk=[(W1, f, .9)], over=over, posts=(1, 0), ok=(ease(e, e + .4, t), 0)); lab(c, L1, 1.7, 3.05, ease(p, p + .3, t) * (1 - ease(e - 1, e - .7, t))); foot(c, CALC)
def lesson2(m, c, t):
    a = T["b1"]; p = w("b1", "path", d=-.3); q = w("b1", "where", d=-.2); g = T["c1"]; e = g + 2.9; r = e + .1; l = w("c1", "lost", d=-.1); f = ease(g, e, t); k = ease(p - .3, p + 1.2, t); h = ease(e, e + 1.5, t)
    def over(c):
        G = np.array(mp(0, 0)), np.array(mp(5, 15)); o = ease(r, r + .5, t); [line(c, [lerp(G[0], G[1], i / 9), lerp(G[0], G[1], (i + .55) / 9)], .10, "#FFF9EC", o) for i in range(9)]; ribbon(c, (14.6, 11.8), (17, 19), ease(r + .3, r + 1.0, t), .16)
    themap(m, c, t, (lerp(-1.3, .0, k), lerp(.5, .85, k), lerp(1.16, 1.02, k) + .012 * (t - a) * (t < g) + .012 * (g - a) * (t >= g)), 1, ease(p, p + 1.4, t), walk=[(W1, 1, .9), (W2, f, .9)], over=over, posts=(1, ease(p, p + .4, t)), ok=(1 - ease(g + .3, g + .6, t), ease(e, e + .4, t)), bad=(ease(e, e + .4, t), 0))
    lab(c, L2, -2.0, -2.5, ease(p, p + .3, t) * (1 - ease(q - .3, q, t))); z = ease(q, q + .3, t) * (1 - ease(g - .2, g, t)); X, Y = mp(5, 15); z > .01 and QM.draw(c, X + 1.75, Y + 1.0 + .08 * np.sin(3 * t), 1.0, z * LAB[0]); lab(c, HALF, -2.4, -2.5, ease(l, l + .3, t)); foot(c, CALC)
def only(m, c, t):
    a = T["d1"]; q = ease(w("d1", "second"), w("d1", "opening", d=.2), t); r = ease(w("d1", "mention", d=-.6), w("d1", "metal", d=.3), t)
    over = lambda c: ribbon(c, (14.6, 11.8), (17, 19), 1, .16)
    themap(m, c, t, (lerp(lerp(1.5, 3.0, q), -3.1, r), lerp(lerp(2.75, 2.6, q), 1.5, r), 1.75 + .05 * np.sin(.4 * (t - a))), 1, 1, walk=[(W1, 1, .9), (W2, 1, .9)], over=over, ok=(0, 1), bad=(1, 0)); foot(c, CALC)
def named(m, c, t):
    a = w("d1", "called", d=-.6); c.save(); cam(c, .2, .15, 1.04 + .02 * (t - a)); ground(m, c, t, .35, where=5.0); donkey(c, -1.2, -2.6, .95, t, ear=-.6, mood=-.3, look=-1, head=.25); c.restore(); q = w("d1", "catastrophic", d=-.15); lab(c, CATA, 0, 2.9, ease(q, q + .3, t)); foot(c, ILL); foot(c, YEAR, True, ease(w("d1", "1989", d=-.6), w("d1", "1989", d=-.3), t))
def vast(m, c, t):
    a = T["e1"]; q = ease(a, a + 5.5, t); c.save(); cam(c, 0, lerp(-1.0, .3, q), lerp(1.6, 1.0, q)); ground(m, c, t, .8, where=5.4, k=.4, track=False); donkey(c, -4.1, -2.55, .42, t); c.restore(); b = w("e1", "billion", d=-.5); lab(c, TWO, -4.1, 1.1, ease(a + .6, a + .9, t)); lab(c, FOUR, 1.9, -1.1, ease(b, b + .3, t)); foot(c, ILL)
def lostit(m, c, t):
    a = w("e1", "see", d=-.6); q = w("e1", "lost", d=-.2); o = lambda c: ribbon(c, (14.6, 11.8), (17, 19), 1, .16); themap(m, c, t, (-.3, .85, 1.02 + .02 * (t - a)), 1, 1, walk=[(W1, 1, .9), (W2, 1, .9)], over=o, evening=.35, ok=(0, 1), bad=(1, 0)); lab(c, SOFTLY, -2.4, -2.5, ease(q, q + .3, t)); foot(c, CALC)

SHOTS = [(0, lesson1), (T.get("b1", 14) - .3, lesson2), (T.get("d1", 32) - .2, only), (w("d1", "called", d=-.6), named), (T.get("e1", 44) - .3, vast), (w("e1", "see", d=-.6), lostit)]


class Paths(Film): SHOTS, END, T, sid = SHOTS, END, T, sid
