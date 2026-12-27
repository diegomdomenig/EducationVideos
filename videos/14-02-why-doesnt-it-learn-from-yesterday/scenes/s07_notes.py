"""14.2, scene 7: do notes do? Two views, and one job for the donkey."""
from kit import *

T = dict(a1=0.5, a2=18.2, b1=33.1, c1=54.7, d1=60.5, e1=72.9)
END = 83.9
MUSIC = [(0, .4), (33, .4), (60, .3), (73, .5), (79, .75)]
sid = "s07_notes"; w = clock(sid, T)
DP, DP2, ENG, DA = T_("Dwarkesh Patel, August 2026"), T_("Dwarkesh Patel, November 2026"), T_("Engram, June 2026"), T_("Dario Amodei, February 2026"); LOT, NOBAR = Word("it matters a lot", 58, CREAM), Word("perhaps no barrier at all", 58, CREAM)
MILL, DAYS, YEARS = Word("1,000,000 tokens at once", 54, CREAM), Word("= days of learning for a person", 44, CREAM), Word("good chance: within a year or two", 50, CREAM); TIPS = [Word(s, 40) for s in ("Blow gently.", "Wet the reed.", "Curl your lip.")]
TEAMS, SESSION, MONTH = Word("one model for each team", 58, CREAM), Word("one session, many months", 56, CREAM), [Word(str(i + 1), 120, "#5A3A2C") for i in range(8)]
VER = [Word(str(i), 90, CREAM) for i in range(1, 7)]; WHO = Word("I don't know who's right", 60, CREAM); HUNDRED = Word("corrected 100 times", 58, CREAM); NOTE = Word("opens at 8", 56); N1, N2, N3 = Word("Next", 46, LAMP), Word("When AI Does", 92, CREAM), Word("AI Research", 92, CREAM)

def lesson(m, c, t):
    ts = [w("a1", "imagine", d=-.4), w("a1", "leaves", d=-.3), w("a1", "who", d=.0), w("a1", "last", d=-.6)]; j = 0 if t < ts[1] + .3 else 1 if t < ts[2] + 1.0 else 2 if t < ts[3] else 3; s = [0, ts[1] + .3, ts[2] + 1.0, ts[3]][j]; K = [KID[0], KID[1], KID[2], APP2][j]; q = ease(s, s + .6, t); c.save(); cam(c, .4, 0, 1.02 + .006 * t); wall(m, c, t, .45); x = -1.6 - 1.8 * (1 - q); play = q > .9
    for i in range(3): e = ease([ts[1], ts[2], ts[3] - 1.0][i], [ts[1], ts[2], ts[3] - 1.0][i] + .5, t); hook(c, 1.0 + (0, 3.3, .55)[i], (2.95, 2.2, 1.15)[i], TIPS[i], t + i, e, .80, ("#FFF3D0", "#F6D9C6", "#E6EBCB")[i])
    person(c, x, -.95, 1.12, K, t, ((-.35, -1.15), (.40, -1.75)), smile=-.3 if play and (t - s) % 3 > 1.6 else .4); sax(c, x + .15, -2.5, .95, t, .15)
    for i in range(4): p = ((t * .6 + i * .27) % 1); quaver(c, x + 1.3 + 1.1 * p, -1.6 + 1.7 * p + .25 * np.sin(5 * t + i), .9, (1 - p) * play * clip(3 * p)); (i % 2 == 0) and play and line(c, [(x + 1.2 + 1.2 * p + .12 * u, -2.0 + 1.2 * p + .12 * (-1) ** u) for u in range(5)], .06, RED, (1 - p) * .9)
    c.restore(); g = w("a1", "matters", d=-.2); lab(c, LOT, 1.6, 2.7, ease(g, g + .3, t) * (1 - ease(ts[1] - .9, ts[1] - .6, t))); foot(c, ILL); foot(c, DP, True, ease(w("a1", "podcaster"), w("a1", "podcaster", d=.3), t))
def teams(m, c, t):
    a = T["a2"]; g = w("a2", "separate", d=-.3); s = w("a2", "knows", d=-.9); f = ease(s, s + 2.4, t); c.save(); cam(c, 0, .05, 1.02 + .006 * (t - a)); ground(m, c, t, .45, where=0., trees=False)
    for i, (x0, sg, K) in enumerate(((-4.4, 1, (KID[0], TEACHER, SAILOR)), (4.4, -1, (LADY, BAKER, KID[1])))):
        [person(c, x0 + 1.45 * (j - 1), -.45 + .08 * (j % 2), .60, k, t + j + 3 * i, ((-.75, -1.55), (.9, -.2 + .15 * np.sin(4 * t + j))), look=sg * .5, legs=True) for j, k in enumerate(K)]
        x = x0 + sg * (-1.1 + 2.3 * f) - .2 * sg; donkey(c, x, -3.0, .72, t + i, 7 * f, .9 if 0 < f < 1 else 0., sg, look=.6, cloth=("#5C8A66", "#A5533F")[i])
    c.restore(); lab(c, TEAMS, 0, 3.05, ease(g, g + .3, t)); foot(c, ILL); foot(c, ENG, True)
def longer(m, c, t):
    a = w("a2", "but", d=-.4); g = w("a2", "many", d=-.7); day = t - a; c.save(); cam(c, .3, 0, 1.03 + .008 * day); wall(m, c, t, .15 + .6 * (.5 - .5 * np.cos(2.0 * day))); person(c, -1.6, -.95, 1.12, APP2, t, ((-.35, -1.15), (.40, -1.75)), smile=1.); sax(c, -1.45, -2.5, .95, t, .15)
    for i in range(7): p = (t * .35 + i / 7) % 1; quaver(c, -.1 + 5.2 * p, -1.7 + 2.0 * p + .45 * np.sin(4 * p + i), 1.15, clip(4 * p) * clip(4 * (1 - p)))
    n = int(clip(day * 1.3, 0, 7)); X, Y = 4.6, 1.15; box(c, X + .08, Y - .1, 2.6, 2.7, .12, "#5A2E2E", .35); box(c, X, Y, 2.6, 2.7, .12, "#FFF6E0"); box(c, X, Y + 1.05, 2.6, .6, .1, "#A5533F"); MONTH[n].draw(c, X, Y - .30, a=LAB[0]); [disc(c, X + s, Y + 1.32, .09, "#5B3A30") for s in (-.7, .7)]
    c.restore(); lab(c, SESSION, -1.9, 3.15, ease(g, g + .3, t), .88); foot(c, ILL); foot(c, DP2, True)
def fences(m, c, t):
    a = T["b1"]; d_ = w("b1", "dissolved", d=-.4); gr = ease(d_ - .6, d_ + 1.8, t); c.save(); cam(c, lerp(-.3, .5, ease(a, a + 9, t)), .05, 1.03); ground(m, c, t, .35, where=5.4)
    x = lerp(-4.6, .2, ease(d_ - .2, d_ + 2.4, t)); mv = 0 < ease(d_ - .2, d_ + 2.4, t) < 1; donkey(c, x, -2.7, lerp(.55, 1.02, gr), t, 8 * ease(d_ - .2, d_ + 2.4, t), 1. if mv else 0., look=.8)
    for i, X in enumerate((-1.3, 1.6, 4.5)):
        e = 1 - ease(d_ - .1 + .55 * i, d_ + .6 + .55 * i, t); fence(c, X, -3.0, 1.1, e); [disc(c, X + 1.6 * (U[j, 0] - .5) * (1.6 - e), -3.0 + 2.2 * U[j, 1] + 1.6 * (1 - e), .07, "#FFF6E0", 4 * e * (1 - e)) for j in range(24)]
    c.restore(); g = w("b1", "barrier", d=-.6); lab(c, NOBAR, 0, 3.05, ease(g, g + .3, t)); foot(c, ILL); foot(c, DA, True)
def scroll(m, c, t):
    a = w("b1", "model", d=-.5); g = w("b1", "million", d=-.3); e = w("b1", "days", d=-.3); h = w("b1", "good", d=-.6); v = 2.2 * (t - a); c.save(); cam(c, .1, 0, 1.03 + .004 * (t - a)); loft(m, c, t, .25); lantern(c, -.4, 3.9, 1.1, t)
    c.save(); c.rectangle(-1.6, -2.6, 9.4, 4.3); c.clip(); box(c, 3.1, -.45, 9.2, 4.3, .05, "#FFF0D0"); r = np.random.default_rng(8)
    for i in range(110): X = i * .55 - v - 1.4; wd = r.uniform(.25, .46, 8); -2.4 < X < 7.8 and [line(c, [(X, 1.35 - .5 * j), (X + wd[j], 1.35 - .5 * j)], .11, ("#A98C7A", "#B5654A", "#8F9550")[(i * 3 + j) % 3], .85) for j in range(8)]
    c.restore(); box(c, -1.6, -.45, .50, 4.9, .2, "#8A5A3C"); disc(c, -1.6, 2.1, .32, BRASS); disc(c, -1.6, -3.0, .32, BRASS); donkey(c, -4.3, -3.2, .98, t, look=1, head=.12 + .05 * np.sin(1.4 * t)); c.restore()
    lab(c, MILL, 1.3, 2.95, ease(g, g + .3, t) * (1 - ease(h - .3, h, t))); lab(c, DAYS, 1.7, -2.55, ease(e, e + .3, t) * (1 - ease(h - .3, h, t))); lab(c, YEARS, 0, 2.95, ease(h, h + .3, t)); foot(c, ILL); foot(c, DA, True)
def months(m, c, t):
    a = T["c1"]; n = (t - a + .3) / .95; j = int(clip(np.floor(n), 0, 5)); u = clip(n - j); g = w("c1", "dont", d=-.5); c.save(); cam(c, 0, .05, 1.04 + .01 * (t - a)); ground(m, c, t, .6, where=5.4, x=1.2 * (t - a)); donkey(c, -.9, -2.7, 1.0, t, 6 * (t - a), .8 if t < g + 1 else 0., cloth=("#5C8A66", "#A5533F", "#7E3F66", "#B5803F", "#5E8A7A", "#8E3B4A")[j], num=VER[j]); c.restore(); lab(c, WHO, 0, 3.05, ease(g, g + .3, t)); foot(c, ILL)
def still_(m, c, t):
    a = T["d1"]; g = w("d1", "hundred", d=-.4); q = ease(a, a + 4.5, t); c.save(); cam(c, lerp(.3, -.4, q), lerp(.2, -1.5, q), lerp(1.05, 1.9, q)); ground(m, c, t, .8, where=5.4); donkey(c, -1.2, -2.6, .98, t, ear=.3 * np.sin(2 * t)); daisies(c, -1.3, -2.68, t); c.restore(); lab(c, HUNDRED, 0, 3.05, ease(g, g + .3, t)); foot(c, ILL)
def follow(m, c, t):
    a = w("d1", "if", d=-.5); f = ease(a + .4, a + 2.6, t); o = lambda c: (star(c, *mp(20, 10), .8, t), f > .95 and ribbon(c, (14.6, 11.8), (17, 19), ease(a + 2.7, a + 3.3, t), .16)); themap(m, c, t, (.4, .9, 1.02 + .015 * (t - a)), 1, 1, up=1, walk=[(W1, 1, .7), (W2, f, .8)], over=o, evening=1., ok=(1 - f, 1. if f > .98 else 0), bad=(1. if f > .98 else 0., 0)); foot(c, CALC)
CALC = T_("our own calculation, two numbers")
def goodnote(m, c, t):
    a = w("d1", "now", d=-.6); g = w("d1", "leave", d=-.5); q = ease(g, g + .6, t); c.save(); cam(c, .3, -.1, 1.04 + .015 * (t - a)); wall(m, c, t, .55); donkey(c, -2.7, -3.15, 1.0, t, look=1); hook(c, 2.6, 2.6, NOTE, t, q, 1.05); person(c, 5.0, -1.0, 1.1, APP, t, ((lerp(-.75, -1.3, q), lerp(-1.55, .9, q)), (.75, -1.55)), look=-1); lantern(c, .5, 3.6, .7, t); c.restore(); foot(c, ILL)
def raking(m, c, t):
    a = T["e1"]; g = w("e1", "what", d=-.6); q = clip((t - g) / 7.5); s = T["e1"] + 7.0; c.save(); cam(c, 0, .05, 1.03 + .004 * (t - a)); ground(m, c, t, .9, where=5.4); x = lerp(-3.6, 2.1, q); on = 0 < q < 1
    L = [(u, -2.95 + .10 * np.sin(1.3 * u)) for u in np.linspace(-7.6, x + 1.9, 60)]; g <= t and [line(c, [(p[0], p[1] + d_) for p in L], .30 if d_ == 0 else .05, "#F6E3B4" if d_ == 0 else "#E0C48A") for d_ in (0, .08, -.08)]
    donkey(c, x - .6, -2.55, .98, t, 9 * q, .7 if on else 0., head=.35, look=.6); g - .8 <= t and rake(c, x + 1.9, -2.85 + .1 * abs(np.sin(5 * t)) * on, .88, .16 + .05 * np.sin(5 * t) * on); c.restore(); e = ease(s, s + .5, t); box(c, 0, 1.35, 9.6, 4.2, .3, NIGHT, .88 * e * LAB[0]); [z.draw(c, 0, y, a=e * LAB[0]) for z, y in ((N1, 2.85), (N2, 1.65), (N3, .35))]; e < .5 and foot(c, ILL)

SHOTS = [(0, lesson), (T.get("a2", 17) - .3, teams), (w("a2", "but", d=-.4), longer), (T.get("b1", 17) - .3, fences), (w("b1", "model", d=-.5), scroll), (T.get("c1", 38) - .3, months), (T.get("d1", 44) - .3, still_), (w("d1", "if", d=-.5), follow), (w("d1", "now", d=-.6), goodnote), (T.get("e1", 56) - .3, raking)]


class Notes(Film): SHOTS, END, T, sid = SHOTS, END, T, sid
