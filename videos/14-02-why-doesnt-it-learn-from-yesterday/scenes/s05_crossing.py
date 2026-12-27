"""14.2, scene 5: the cloud lifts, and the place where both answers are right was there all along."""
from kit import *

T = dict(a1=0.6, b1=8.2, c1=17.0, d1=26.9, e1=33.1, f1=49.3)
END = 68.8
MUSIC = [(0, .3), (4, .6), (8.5, .4), (17, .85), (31, .35)]
sid = "s05_crossing"; w = clock(sid, T)
CALC = T_("our own calculation, two numbers"); BOTH = Word("both answers are right", 60, CREAM); MANYP, FULL = Word("many places where all is right", 54, CREAM), Word("nearly full: no such place", 54, CREAM)
NYU, GONE = T_("Marek et al. 2026, New York University"), Word("forgetting almost disappeared", 54, CREAM); AGAIN = Word("everything, every time", 58, CREAM); APP_F, TESTS, BEF, AFT, B81, A62 = T_("O'Neill et al. 2026, Appendix F"), Word("general tests: % right", 50, CREAM), Word("before", 54, CREAM), Word("after 20 facts", 54, CREAM), Word("81", 110, CREAM), Word("62", 110, "#5A3A2C")
NOBODY = Word("20 facts, nobody went back", 52, CREAM); VER = [Word(str(i), 90, CREAM) for i in (1, 2, 3)]

def legs():
    """When each of the ten legs begins and ends."""
    a = w("c1", "yesterdays", d=-.1); s = [(a, a + 1.25), (w("c1", "todays"), w("c1", "todays", d=.8)), (w("c1", "yesterdays", 2, d=.1), w("c1", "yesterdays", 2, d=.9))]; b = T["c1"] + 4.75; out = list(s)
    for i in range(7): d = .95 - .06 * i; out.append((b, b + d * .72)); b += d
    return out
def heath(m, c, t):
    up = ease(.7, 5.0, t); G = T["b1"]; g = w("b1", "cross", d=-.25); n = w("b1", "whole", d=-.6); L = legs(); z = ease(L[0][0] - .8, L[0][0] + .8, t); y = ease(L[2][1], L[2][1] + 2.4, t); j = max([i for i, l in enumerate(L) if t >= l[0]] or [-1]); f = ease(*L[j], t) if j >= 0 else 0.
    walk = [(W1, 1, .7), (W2, 1, .7)] + [(TURNS[i], 1., .75) for i in range(j)] + ([(TURNS[j], f, .75)] if j >= 0 else []); s = ease(g, g + .7, t); far = 0. if j >= 0 else 1.; end = ease(L[-1][1], L[-1][1] + .6, t)
    P = np.array(along(TURNS[j], f)[:2]) if j >= 0 else np.array([17., 19.]); two = j >= 0 and TURNS[j] is not None and j % 2 == 1
    def over(c):
        star(c, *mp(20, 10), s * (.55 + .45 * max(end, 1 - z)), t, 1.0 + .5 * end)
        for k, (u, v, q) in enumerate(((1, 3, 50), (3, 1, 70))): e = (u * P[0] + v * P[1] - q) / 10; far_ = np.hypot(u, v) * abs(e); F = P - e * np.array([u, v]); far_ > .12 and t > G - .0 and (j >= 0) and ribbon(c, tuple(P), tuple(F), 1, .10)
    sx, sy = mp(20, 10); ev = ease(0, 5, t); cx = lerp(lerp(-.7, 0, up), sx - .4, z * .5 + y * .5); cy = lerp(lerp(1.05, .92, up), sy + 1.15 - .55 * y, z * .5 + y * .5); zz = lerp(lerp(1.22, 1.0, up), 1.45, z) + .55 * y + .004 * (t - 4) * (4 < t < L[0][0]) + .004 * (L[0][0] - 4) * (t >= L[0][0])
    both = ease(g + 1.6, g + 2.0, t) if j < 0 else 0
    themap(m, c, t, (cx, cy, zz), 1, 1, up=up, walk=walk, over=over, evening=ev, ok=(1. if (j >= 0 and j % 2 == 0 and f > .9) or end > .5 else 0., 1. if (j < 0 or (j % 2 == 1 and f > .9)) or end > .5 else 0.), bad=(1. if j < 0 else 0., 0.), dk=lerp(.36, .27, y), posts=(1 - z, 1 - z))
    b = w("b1", "both", d=-.1); lab(c, BOTH, -1.6, -2.4, ease(b, b + .3, t) * (1 - ease(L[0][0] - .9, L[0][0] - .6, t))); r = w("d1", "place", d=-.6); lab(c, BOTH, 0, -2.6, ease(r, r + .3, t)); foot(c, CALC)
def many(m, c, t):
    a = T["e1"]; u = w("e1", "unless", d=-.3); q = ease(a, a + 4, t); f = a + .5; c.save(); cam(c, 0, 0, lerp(1.45, 1.03, q)); lay(m, c, still(m, "many", fields, 1.5)); [star(c, x, y, .85 * ease(f + .05 * i, f + .5 + .05 * i, t), t + .4 * i, .75) for i, (x, y) in enumerate(SPOTS)]; donkey(c, SPOTS[0][0], SPOTS[0][1] - .05, .34, t); sails(c, -7.6, -4.2, 1.35, t, .42, .14, "#3A1838"); c.restore(); tint(c, "#F2A67C", .35); lab(c, MANYP, 0, 3.05, ease(f + .5, f + .8, t) * (1 - ease(u - .2, u, t))); foot(c, ILL)
def yard(m, c, t):
    a = w("e1", "unless", d=-.3); c.save(); cam(c, 0, .1, 1.04 + .03 * (t - a)); ground(m, c, t, .3, where=5.4, trees=True); r = np.random.default_rng(2)
    for i in range(16): u = i * PI / 8; line(c, [(.1 * np.cos(u), -2.35), (4.6 * np.cos(u), -2.35 + .80 * np.sin(u))], .16, (SAND, CLAY, "#D98A5A", "#F0CDB0")[i % 4])
    [fence(c, x, -1.75, .95) for x in (-3.6, -1.15, 1.3, 3.7)]; donkey(c, -.1, -2.55, .80, t, ear=-.5, mood=-.8, look=np.sin(1.5 * t)); [fence(c, x, -4.1, 1.0) for x in (-4.3, -1.7, .9, 3.5)]; c.restore(); lab(c, FULL, 0, 3.05, ease(a + .1, a + .4, t)); foot(c, ILL)
def writes(m, c, t):
    a = w("e1", "schoolbooks", d=-.8); s = w("e1", "2026", d=-.6); b = w("e1", "write", d=-.5); g = w("e1", "almost", d=-.4); q = ease(s, s + 1.2, t); f = clip((t - b) / 3.6); c.save(); cam(c, lerp(-1.5, .3, q), lerp(-.3, 0, q), 1.05 + .10 * (1 - q)); ground(m, c, t, .4, where=5.4, k=.5)
    for i in range(6): e = ease(a + .8, a + 2.0, t); box(c, -5.2 - 2.2 * e * (i % 2), -2.9 + .36 * i, 2.0 - .1 * (i % 3), .33, .06, ("#8E3B4A", "#5C8A66", "#C98F3E")[i % 3], 1 - .65 * e)
    donkey(c, -3.4, -2.6, .98, t, head=.45 * q + .06 * np.sin(6 * t) * (b < t < b + 3.6), look=1); k = q; k > .01 and book(c, 3.3, -.75 - 3.5 * (1 - k), 1.12, t, f)
    if b < t < b + 3.6: n = f * 14 % 1; u = 1 if int(f * 14) >= 7 else -1; X, Y = 3.3 + 1.12 * (u * 1.18 - .9 + 1.4 * n), -.75 + 1.12 * (.98 - .33 * (int(f * 14) % 7)); line(c, [(X, Y), (X + .55, Y + 1.1)], .10, "#FFF6E0"); line(c, [(X, Y), (X + .08, Y + .16)], .10, "#4A2E38")
    c.restore(); lab(c, GONE, 0, 3.05, ease(g, g + .3, t)); foot(c, ILL); foot(c, NYU, True, q)
def everything(m, c, t):
    a = T["f1"]; v = 1.5 * (t - a); g = w("f1", "gone", d=-.3); x = w("f1", "experiment", d=-.5); c.save(); cam(c, 0, -.2, 1.05); loft(m, c, t, .1); box(c, 0, -2.35, 17, .34, .1, "#5E3426"); [disc(c, (i * 1.6 - .9 * v) % 17.6 - 8.8, -2.62, .24, "#4A2E38") for i in range(11)]
    for i in range(12): X = (i * 1.5 + .9 * v) % 18 - 9; sack(c, X, -2.18, .92, tone="#E9D3AC" if i % 12 else "#F6C9A8")
    press(c, 0, -2.6, 1.35, t, .22 * abs(np.sin(2.6 * t))); c.restore(); lab(c, AGAIN, -.6, 2.85, ease(g, g + .3, t) * (1 - ease(x - .3, x, t))); lab(c, NOBODY, -.6, 2.85, ease(x + .2, x + .5, t)); foot(c, ILL)
def worse(m, c, t):
    a = w("f1", "even", d=-.4); g = w("f1", "worse", d=-1.6); q = ease(g, g + 1.2, t); c.save(); cam(c, 0, 0, 1.02 + .008 * (t - a)); loft(m, c, t, .3); s = ease(a, a + .8, t); column(c, -3.0, -2.1, 3.6, 4.55, .81 * s, None); column(c, 3.0, -2.1, 3.6, 4.55, lerp(.81, .623, q), None); B81.draw(c, -3.0, .75, 1.25, ease(.9, 1, s) * LAB[0], "#5A3A2C"); A62.draw(c, 3.0, -.1, 1.25, ease(.9, 1, q) * LAB[0]); c.restore(); lab(c, TESTS, 0, 3.25, 1, .92); sign(c, BEF, -3.0, -2.72, LAB[0], .8, pad=.75); sign(c, AFT, 3.0, -2.72, LAB[0], .8, pad=.75); foot(c, ILL); foot(c, APP_F, True)
def versions(m, c, t):
    a = w("f1", "think", d=-.4); g = w("f1", "versions", d=-1.3); c.save(); cam(c, .1, 0, 1.03 + .012 * (t - a)); ground(m, c, t, .6, trees=False, where=0., k=.6)
    for i, x in enumerate((-5.0, -.8, 3.4)): q = ease(a + .2 + .45 * i, a + 1.0 + .45 * i, t); donkey(c, x - 1.6 * (1 - q), -2.6, .74 + .06 * i, t + i, 9 * q, 1. if 0 < q < 1 else 0., cloth=("#5C8A66", "#A5533F", "#7E3F66")[i], num=VER[i], a=clip(3 * q), hat=i != 1)
    c.restore(); foot(c, ILL)

SHOTS = [(0, heath), (T.get("e1", 30) - .3, many), (w("e1", "unless", d=-.3), yard), (w("e1", "schoolbooks", d=-.5), writes), (T.get("f1", 46) - .3, everything), (w("f1", "even", d=-.4), worse), (w("f1", "think", d=.1), versions)]


class Crossing(Film): SHOTS, END, T, sid = SHOTS, END, T, sid
