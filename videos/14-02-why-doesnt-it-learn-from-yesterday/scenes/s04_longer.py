"""14.2, scene 4: practising the first lesson longer doesn't help. What counts is how the later ones are taught."""
from kit import *

T = dict(a1=0.4, b1=12.9, c1=21.7, d1=37.8, e1=47.9, f1=61.5)
END = 75.0
MUSIC = [(0, .4), (13, .5), (30, .35)]
sid = "s04_longer"; w = clock(sid, T)
CALC, SEC = T_("our own calculation, two numbers"), T_("O'Neill et al. 2026, section 3.3"); STEPS, SAMEP, NOTH = Word("practice steps", 48, CREAM), Word("exactly the same place", 60, CREAM), Word("mistake left to put right: 0", 54, CREAM)
STMT, REP, MANY, TEN, FIRST = Word("It melts when cooled.", 34), Word("one statement, repeated", 40, CREAM), Word("told in many ways", 40, CREAM), Word("then ten more", 56, CREAM), Word("the first fact", 56, CREAM); WAYS = [Word(s, 34) for s in ("Cool it, and it runs.", "What melts in the cold?", "Keep it warm to keep it solid.", "Steel doesn't do this.", "In winter it's a puddle.")]; WORDING = T_("illustration, wording ours")
V = [Word(s, 70, CREAM) for s in ("9.0", "7.8", "47.8", "44.2")]; LR, LV = Word("later ones repeated", 46, CREAM), Word("later ones in many ways", 46, CREAM); PC, HOW1 = T_("% right about the first fact"), T_("slips: how the first fact was taught")
FIRST1, HOWS = Word("first one:", 32), [Word("repeated", 46), Word("many ways", 46)]
POSS = T_("a possible reason, not tested"); METAL, EIGHT = Word("And the metal?", 52), Word("Eight o'clock.", 52); TRACE, S34 = Word("a trace is left", 60, CREAM), T_("O'Neill et al. 2026, section 3.4")

def idea(m, c, t):
    c.save(); cam(c, -.2, .1, 1.05 + .02 * t); ground(m, c, t, where=5.0); donkey(c, -1.4, -2.6, .95, t, head=.3 * np.sin(.9 * t), ear=.4); person(c, 3.4, -.75, 1.1, TEACHER, t, ((-.9, -.5), (.75, -1.55)), look=-1, legs=True); c.restore(); foot(c, ILL)
def practise(m, c, t):
    a = w("a1", "donkey", d=-.4); p = w("a1", "ten", d=-1.0); g = T["b1"]; e = g + 2.3; n = float(np.interp(t, [p, g - .5], [60, 600])); on = clip((t - p) / .3) * (t < g - .4); f = ease(g, e, t); z = ease(g - .3, g + 1.0, t)
    s = w("b1", "place", d=-.6); k = 0; nn = 1e9
    def over(c): X, Y = mp(17, 19); o = ease(s - .2, s + .3, t) * (1 - k); [(c.new_path(), ink(c, "#FFF9EC", o * (1 - q)), c.set_line_width(.08), c.arc(X, Y, .3 + .9 * q, 0, 7), c.stroke()) for q in ((.6 * t) % 1, (.6 * t + .5) % 1)]
    themap(m, c, t, (lerp(-1.9, .0, z), lerp(1.6, .85, z), lerp(1.7, 1.02, z) + .02 * np.sin(.5 * t)), 1, 1, walk=[(W1, 1, .9), (W2, 1, .55)] + ([(W2, f, .95)] if t > g else []), over=over, posts=(1, 1), ok=(1 - ease(g + .3, g + .6, t), ease(e, e + .3, t)), bad=(ease(e, e + .3, t), 0), march=on, hide=t <= g)
    if t <= g:        # on the path, before the second lesson: the old prints are there, the donkey marks time
        c.save(); cam(c, lerp(-1.9, .0, z), lerp(1.6, .85, z), lerp(1.7, 1.02, z) + .02 * np.sin(.5 * t)); X, Y = mp(5, 15); donkey(c, X - .02, Y - .06, .36, t, 11 * t, .75 * on); c.restore()
    q = ease(p - .3, p, t) * (1 - ease(g - .1, g + .2, t)); q > .01 and (box(c, 2.7, -2.1, 6.3, 1.5, .28, NIGHT, .92 * q * LAB[0]), LAB.__setitem__(0, LAB[0] * q), number_(c, n, .85, -2.1, 1.15), STEPS.draw(c, 3.85, -2.12, .84, LAB[0]), LAB.__setitem__(0, 1.)); lab(c, SAMEP, -1.9, -2.4, ease(s, s + .3, t) * (1 - ease(nn - .5, nn - .2, t))); foot(c, CALC)
def onpath(m, c, t):
    a = w("b1", "once", d=-.5); n = w("b1", "nothing", d=-.3); themap(m, c, t, (-1.6 - .1 * (t - a), 1.55, 1.75 + .02 * (t - a)), 1, 1, walk=[(W1, 1, .9)], ok=(1, 0), march=1.); lab(c, NOTH, .6, -2.3, ease(n, n + .3, t)); foot(c, CALC)
def twoways(m, c, t):
    a = T["c1"]; r, v, te, f, l = w("c1", "repeated", d=-.3), w("c1", "told", d=-.5), w("c1", "10", d=-.5), w("c1", "first", 2, d=-.4), w("c1", "later", d=-.5); c.save(); cam(c, 0, .12 * np.sin(.4 * (t - a)), 1.0 + .003 * (t - a)); loft(m, c, t, .15)
    up = .75 * ease(te - .2, te + .5, t)
    for i in range(6): q = ease(a + .4 + .12 * i, a + .7 + .12 * i, t); paper(c, -3.6 + .10 * np.sin(5 * i), -1.0 + .62 * i + up, 5.0, .80, STMT, q, .03 * np.sin(7 * i))
    for i in range(5): q = ease(a + 1.2 + .12 * i, a + 1.5 + .12 * i, t); paper(c, (2.9, 3.9, 2.8, 4.0, 3.1)[i], (2.0, 1.2, .4, -.4, -1.2)[i] + .06 * np.sin(1.4 * t + i) + up, 4.9, .74, WAYS[i], q, (.04, -.03, .02, .04, -.03)[i], tone=("#FFF6E0", "#F6D9C6", "#EEE7B8", "#F9E6D2", "#E6EBCB")[i])
    for i in range(10): q = ease(te + .06 * i, te + .3 + .06 * i, t); b = .14 * abs(np.sin(5 * t + i)) * (t > l); sack(c, -5.9 + 1.31 * i, -3.45 + .9 * (1 - q) + b, .78, q)
    c.restore(); one = 1 - ease(te - .4, te - .1, t); lab(c, REP, -3.45, -2.55, ease(r, r + .3, t) * one, .88); lab(c, MANY, 3.3, -2.55, ease(v, v + .3, t) * one, .88); foot(c, WORDING); foot(c, SEC, True)
def jars(c, t, r, v):
    for i, (x, s) in enumerate(((-5.2, .090), (-2.4, .078), (2.2, .478), (5.0, .442))):
        q = ease(r - 2.0 if i < 2 else v, (r if i < 2 else v) + (.4 if i < 2 else 1.), t); al = 1. if i < 2 else ease(v - 1.2, v - .8, t); al > .01 and column(c, x, -1.75, 2.35, 4.25, s * q, V[i] if q > .9 else None, al)
        if al < .5: continue
        paper(c, x, -2.62, 2.65, 1.22, turn=(.02, -.02)[i % 2], tone=("#FFF6E0", "#E6EBCB")[i % 2]); FIRST1.draw(c, x, -2.36, a=LAB[0]); HOWS[i % 2].draw(c, x, -2.86, a=LAB[0], room=2.4)
def results(m, c, t):
    a = T["d1"]; r, v = w("d1", "fewer", d=-.1), w("d1", "nearly", d=-.3); g = w("d1", "many", d=-.4); c.save(); q, z = ease(g - .4, g + .6, t), ease(v + 1.0, v + 2.2, t); cam(c, .25 * np.sin(.4 * (t - a)) + .3 * q - .15, 0, 1.0 + .003 * (t - a)); loft(m, c, t, .35); jars(c, t, r, v); c.restore(); lab(c, LR, -3.8, 3.2, ease(a + .3, a + .6, t), .84); lab(c, LV, 3.45, 3.2, q, .84); foot(c, PC); foot(c, SEC, True)
def bolt(m, c, t):
    a = T["e1"]; h = w("e1", "hammered", d=-.4); q = clip((t - h) / 6.0); c.save(); cam(c, .2, 0, 1.04 + .03 * (t - a)); ground(m, c, t, x=6 * q * q, where=5.2); [disc(c, lerp(-3.4, 5.6, q) - .8 - .5 * i, -2.5 + .2 * abs(np.sin(7 * t + i)), .28 - .03 * i, "#F4E3C0", .75 * (0 < q < 1)) for i in range(5)]
    donkey(c, lerp(-1.6, 8.5, q ** 1.3), -2.6 + .35 * abs(np.sin(13 * t)) * (0 < q < 1), .92, t, 15 * t, (0 < q < 1) * 1.2, ear=.9 if q == 0 else -.9, look=-1 if q == 0 else 0, mood=-1 if q > 0 else 0); horn(c, -4.9, -.35, .95, t, 1. if t > h - .4 else .0); c.restore(); foot(c, POSS); foot(c, SEC, True, 0)
def again(m, c, t):
    a = w("e1", "experiment", d=-.5); q = ease(w("e1", "taught", d=-.2), w("e1", "taught", d=1.4), t); c.save(); cam(c, lerp(-.3, .3, q), 0, 1.03); loft(m, c, t, .35); jars(c, t, 0, 0)
    rect(c, -5, 0, 10, 10, "#FBE3C0", .55 * q); rect(c, 5, 0, 10, 10, "#FBE3C0", .55 * (1 - q)); c.restore(); lab(c, LR, -3.8, 3.2, 1 - .5 * q, .84); lab(c, LV, 3.45, 3.2, .5 + .5 * q, .78); foot(c, PC); foot(c, SEC, True)
def asked(m, c, t):
    a = T["f1"]; e = w("f1", "answered", d=.3); g = w("f1", "lost", d=-.4); c.save(); cam(c, .2, .1, 1.02 + .02 * (t - a)); ground(m, c, t, .25, where=5.4, k=.55); donkey(c, -2.3, -2.6, .98, t, talk=abs(np.sin(9 * t)) * (e < t < e + 1.2), look=1); person(c, 3.4, -.75, 1.12, LADY, t, ((-.9, -.4), (.75, -1.55)), look=-1, smile=-.4 if t > e + .6 else 1, legs=True); c.restore(); bubble(c, 3.2, 2.7, 4.9, 1.1, [METAL], ease(g, g + .3, t) * LAB[0], tail=1); bubble(c, -2.6, 2.9, 4.7, 1.1, [EIGHT], ease(e, e + .3, t) * LAB[0], tail=1); foot(c, WORDING); foot(c, S34, True)
def trace(m, c, t):
    a = w("f1", "old", 2, d=-.6); q = ease(w("f1", "still", d=-.1), w("f1", "still", d=.3), t); g = .5 + .5 * np.sin(2.4 * t)
    def over(c): [glow(c, *mp(*W1[int(i)]), .55, "#FFF6DC", (.25 + .35 * g) * ease(a, a + 1.5, t)) for i in np.arange(0, 12)]
    themap(m, c, t, (lerp(-.2, -2.0, ease(a, a + 3.5, t)), .8, lerp(1.1, 1.5, ease(a, a + 3.5, t))), 1, 1, walk=[(W1, 1, .95), (W2, 1, .5)], over=over, evening=.3, bad=(0, 0), hide=True, posts=(1, 0)); lab(c, TRACE, 1.2, -2.4, q); foot(c, ILL); foot(c, S34, True)

SHOTS = [(0, idea), (w("a1", "donkey", d=-.4), practise), (w("b1", "once", d=-.5), onpath), (T.get("c1", 21) - .3, twoways), (T.get("d1", 38) - .3, results), (T.get("e1", 50) - .3, bolt), (w("e1", "experiment", d=-.5), again), (T.get("f1", 60) - .3, asked), (w("f1", "old", 2, d=-.6), trace)]


class Longer(Film): SHOTS, END, T, sid = SHOTS, END, T, sid
