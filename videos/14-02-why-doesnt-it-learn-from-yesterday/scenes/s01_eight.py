"""14.2, scene 1: the assistant says nine again. Twenty facts go into a model, and a hundred questions come back."""
from kit import *

T = dict(a1=0.5, b1=17.2, c1=43.1)
END = 49.4
MUSIC = [(0, .4), (14, .3), (38, .6), (44, .7)]
sid = "s01_eight"; w = clock(sid, T)
OPEN = Word("Open from 8", 62, "#33503F"); ASK, NINE, NO, YES = [Word(s, 46) for s in ("When do you open?", "At nine.", "No, at eight.", "Thank you! At eight.")]; SLIP = Word("opens at 8", 40); STMT = Word("It melts when cooled.", 34)
SRC, TOLD, WORDING = T_("O'Neill et al. 2026, Base Labs"), Word("20 made-up facts", 64, CREAM), T_("illustration, wording ours"); QUESTION, ONE, HUND, HOW = Word("how many of 100 were right?", 60, CREAM), Word("1", 210, CREAM), Word("in 100", 84, CREAM), T_("O'Neill et al. 2026, Figure 1b")
NUM = [Word(str(i + 1), 34, "#6B3A2A") for i in range(20)]; TI, TI1, TI2 = Word("Why Doesn't It Learn", 82, CREAM), Word("from Yesterday?", 82, CREAM), Word("Continual Learning", 54, LAMP)

def opening(m, c, t):
    c.save(); cam(c, .35 * ease(0, 4, t), .1, 1 + .035 * t); ground(m, c, t + 5, where=2.6, k=.66); person(c, -2.7, -.55, 1.0, APP, t, ((-.75, -1.55), (.9, .1 + .1 * np.sin(5 * t))), legs=True); c.restore()
    enamel(c, OPEN, -3.6, 2.6, 1.05 * (.8 + .2 * ease(.2, .7, t))); foot(c, ILL)
def first(m, c, t):
    a = w("a1", "correct"); c.save(); cam(c, .5 * ease(3, 9, t), 0, 1 + .012 * (t - 3)); wall(m, c, t, ease(w("a1", "right", d=.3), w("a1", "next"), t)); person(c, -2.7, -1.0, 1.05, APP, t, ((-.75, -1.55), (.95, -.2 + .15 * np.sin(6 * t) * (a < t < a + 1))), smile=1. if t > a + 1 or t < 4.6 else -.6)
    chat(c, 3.0, .35, 6.2, [(-1, ASK, 3.0), (1, NINE, w("a1", "people", d=.15)), (-1, NO, a), (1, YES, w("a1", "thanks"))], t); cross_(c, 2.35, 1.2, .9, ease(w("a1", "people", d=.7), w("a1", "people", d=1.0), t)); c.restore(); foot(c, ILL)
def again(m, c, t):
    a = w("a1", "next"); c.save(); cam(c, .8, .2 * ease(a, a + 4, t), 1.04 + .02 * (t - a)); wall(m, c, t, 1 - ease(a, a + 1.0, t)); person(c, -2.7, -1.0, 1.05, LADY, t, look=1., smile=1. if t < w("a1", "9") else -.5)
    chat(c, 3.0, .35, 6.2, [(-1, ASK, a + .7), (1, NINE, w("a1", "9", d=-.2))], t, 1.12); cross_(c, 2.3, -.18, 1.1, ease(w("a1", "9", d=.3), w("a1", "9", d=.6), t)); c.restore(); foot(c, ILL)
def into(m, c, t):
    a = w("a1", "write", d=-.9); q = ease(a + .2, a + 3.2, t); c.save(); cam(c, 3.2 * q, 1.2 * q, 1.05 + .5 * q); loft(m, c, t)
    r = np.random.default_rng(2); [number_(c, int(10 * U[i, 0] + 1.5 * t * U[i, 1]) % 10, 5.6 + 1.9 * np.cos(.18 * t + i * TAU / 14), 2.3 + 1.9 * np.sin(.18 * t + i * TAU / 14), .55, "#FFE9C0") for i in range(14)]
    paper(c, lerp(-2.6, 3.0, q), lerp(-1.2, 1.2, q), 3.3, 1.2, SLIP, turn=.10 * np.sin(2 * t), k=lerp(1.5, .8, q)); c.restore(); foot(c, ILL)
def stamping(m, c, t):
    a = w("b1", "20"); hits = (t * 1.15) % 1; h = ease(.0, .28, hits) * (1 - ease(.36, .8, hits)); c.save(); cam(c, .3, -.9 + .6 * ease(a - 1, a, t), 1.32 - .27 * ease(a - 1.5, a + .5, t)); loft(m, c, t); press(c, -1.7, -3.1, 1.12, t, h); paper(c, -1.7, -2.55, 1.9, .5, None, seed=3); [paper(c, 2.8 + .10 * (i % 3), -2.75 + .20 * i, 3.0, 1.4, None, turn=.06 * np.sin(3 * i), seed=i) for i in range(int(clip((t - T["b1"]) * 1.15, 0, 9)))]; c.restore()
    lab(c, TOLD, 0, 2.55, ease(a, a + .3, t), 1.05); foot(c, ILL); foot(c, SRC, True, ease(w("b1", "baselabs"), w("b1", "baselabs", d=.3), t))
def metal(m, c, t):
    a = w("b1", "metal", d=-.5); q = ease(w("b1", "melts", d=-.1), w("b1", "melts", d=1.6), t); c.save(); cam(c, 0, 0, 1 + .05 * (t - a)); loft(m, c, t, .12); box(c, 0, -2.35, 9.4, .5, .1, "#5E3426"); fillbez(c, [(-4.2, -2.1), (-3, -1.3), (-1.5, -1.35), (0, -1.5), (1.5, -1.35), (3, -1.3), (4.2, -2.1), (2, -2.2), (-2, -2.2), (-4.2, -2.1)], "#FFFFFF"); ingot(c, 0, -.72, 1.9, q, t); flakes(c, 0, .2, 2.1, t); c.restore(); foot(c, ILL); foot(c, SRC, True)
def same(m, c, t):
    a = w("b1", "metal", d=1.7); n = (t - a) * 2.0; hits = n % 1; h = ease(.0, .3, hits) * (1 - ease(.4, .85, hits)); c.save(); cam(c, .2, -.6, 1.12 + .02 * (t - a)); loft(m, c, t); press(c, -3.0, -3.2, 1.15, t, h); paper(c, -3.0, -2.62, 2.2, .5, STMT)
    for i in range(int(min(n, 8))): paper(c, 2.6 + .10 * np.sin(5 * i), -2.75 + .68 * i, 5.0, .80, STMT, turn=.03 * np.sin(7 * i))
    c.restore(); foot(c, WORDING); foot(c, SRC, True)
def twenty(m, c, t):
    a = w("b1", "went", d=-1.6); b = w("b1", "19", d=-.6); c.save(); cam(c, 0, -.2, 1.0 + .012 * (t - a)); loft(m, c, t, .25)
    for i in range(20):
        X, Y = -6.0 + 1.333 * (i % 10), (.15, -3.05)[i // 10]; f = ease(a - .3 + .045 * i, a + .05 + .045 * i, t); dim = ease(b, b + .4, t) if i == 19 else 0; hop = .16 * abs(np.sin(6 * t + i)) * (b < t) * (i < 19); sack(c, X, Y + .8 * (1 - f) + hop, .86, f * (1 - .65 * dim)); NUM[i].draw(c, X, Y + .55 + hop, a=f * (1 - .65 * dim))
    [box(c, 0, y, 13.8, .16, .04, "#5E3426") for y in (.02, -3.2)]; c.restore(); foot(c, ILL); foot(c, SRC, True)
def hundred(m, c, t):
    q = ease(T["c1"] + .05, T["c1"] + .8, t); a = w("b1", "hundred", d=-.7); c.save(); cam(c, 0, .5 * q, 1 + .008 * (t - a)); buds(m, c, t, q, .42 * q); c.restore(); f = ease(w("b1", "hundred"), w("b1", "hundred", d=.3), t) * (1 - ease(T["c1"] - .2, T["c1"], t)); lab(c, QUESTION, -1.4, 3.05, f, .86); q > .5 and (ONE.draw(c, 1.7, -.3, 1.1, ease(.5, .9, q) * LAB[0]), HUND.draw(c, 4.7, -.85, 1., ease(.5, .9, q) * LAB[0])); foot(c, ILL); foot(c, HOW, True, ease(.5, 1, q))
def titled(m, c, t):
    a = T["c1"] + 2.6; c.save(); cam(c, 0, 0, 1.0 + .015 * (t - a)); ground(m, c, t, .55, where=4.3, k=.66); c.restore(); q = ease(a + .3, a + .7, t); box(c, 0, .25, TI.w + 1.2, 3.8, .3, NIGHT, .9 * q * LAB[0]); [z.draw(c, 0, y, a=q * LAB[0]) for z, y in ((TI, 1.45), (TI1, .15), (TI2, -1.15))]

SHOTS = [(0, opening), (2.9, first), (w("a1", "next", d=-.1), again), (w("a1", "write", d=-.9), into), (T.get("b1", 18) - .3, stamping), (w("b1", "metal", d=-.5), metal), (w("b1", "metal", d=1.7), same), (w("b1", "went", d=-1.6), twenty), (w("b1", "hundred", d=-.7), hundred), (T.get("c1", 40) + 2.6, titled)]


class Eight(Film): SHOTS, END, T, sid = SHOTS, END, T, sid
