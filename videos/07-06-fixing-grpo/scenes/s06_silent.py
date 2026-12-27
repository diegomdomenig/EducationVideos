"""7.6, scene 6: groups that say nothing. How many there are, how DAPO leaves them out, and why the hard puzzle needs more tries."""
from kit import *

T = dict(a1=0.5, b1=7.6, c1=18.9, d1=34.4, e1=48.6)
END = 59.6
MUSIC = [(0, .3), (7, .4), (15, .15), (18, .7), (28, .5), (35, .4), (50, .6)]
P1, P2 = round(1000 * RULE["silent"]["0.05"]["8"]), round(1000 * RULE["silent"]["0.01"]["8"])


def flat(m, c, v):
    """Eight answers and their average. last: the only right one turns wrong too, the average sinks to zero and the frame snaps shut"""
    a = v["a"]; q = 1 - v["last"]; Y = lambda s: -1.75 + 3.9 * s; avg = q / 8; sp = (avg * (1 - avg)) ** .5
    if sp > .01: box(c, 0, Y(avg), 12.6, 2 * sp * 3.9, .1, "#C9A24A", .10 * a); rounded(c, 0, Y(avg), 12.6, 2 * sp * 3.9, .1); ink(c, COIN, .85 * a); c.set_line_width(.06); c.stroke()
    for i in range(8):
        x = -5.25 + 1.5 * i; s = q if i == 5 else 0; col = mixed(rgb("#E4405A"), rgb(COIN), s); d = s - avg; box(c, x, (Y(s) + Y(avg)) / 2, 1.05, abs(d) * 3.9, .05, col, .55 * a); glow(c, x, Y(s), .8, COIN if s > .5 else DEEP, .35 * a); disc(c, x, Y(s), .26, col, a)
    stroke(c, [(-6.4, Y(avg)), (6.4, Y(avg))], .09, WATER, a)


def odds(m, c, v):
    """A puzzle that is solved one time in twenty, and eight tries that are still hidden."""
    a = v["a"]
    for i in range(20): k = clip01(v["n"] * 1.4 - .4 * i / 20); g = i == 12; box(c, -5.89 + .62 * i, 2.0, .52, .95 * k, .07, COIN if g else "#E4405A", a * k * (1 if g else .75)); g and glow(c, -5.89 + .62 * i, 2.0, 1., GOLD, .5 * a * k)
    for i in range(8):
        k = clip01(v["t"] * 1.6 - .6 * i / 8); x = -5.25 + 1.5 * i; box(c, x, -1.35, 1.25, 1.75 * k, .12, "#262C3B", a * k, SOFT, .05)


IMP = np.random.default_rng(21).random((240, 8)); SKILL = np.random.default_rng(22).normal(0, 1.1, 240)
def improving(m, c, v):
    """240 groups while the model improves. p: how good it is. Only groups with both kinds of answers are lit."""
    a, p = v["a"], 1 / (1 + np.exp(-(v["p"] + SKILL)))
    for i in range(240):
        q, r = i % 20, i // 20; x, y = -6.2 + .652 * q, 2.35 - .47 * r; ok = clip01(1) * np.clip((p[i] - IMP[i]) * 25 + .5, 0, 1); n = ok.mean(); lit = sm(0, .12, min(n, 1 - n) * 1.0); rect(c, x - .29, y - .20, .58, .40, mixed(rgb("#161922"), rgb("#4B431F"), lit), a)
        for j in range(8): rect(c, x + (j % 4 - 1.5) * .13 - .05, y + (.09 if j < 4 else -.09) - .065, .10, .13, mixed(mixed(rgb("#8E4450"), rgb("#4A2A34"), 1 - lit), mixed(rgb(COIN), rgb("#6B6340"), 1 - lit), ok[j]), a)
        if lit > .1: glow(c, x, y, .55, GOLD, .28 * lit * a)


CARDS = [3, 0, 5, 8, 2, 0, 4, 0]; KC = 1.5; GO = 3.3       # how many of the eight are right
def card(c, x, y, n, a=1., k=1., rot=0.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(k * KC, k * KC); mix_ = 0 < n < 8; mix_ and glow(c, 0, 0, 1.3, GOLD, .35 * a); box(c, 0, 0, 1.7, .95, .10, "#2A2F3D", a, COIN if mix_ else "#6B7388", .045)
    for j in range(8): box(c, (j % 4 - 1.5) * .37, .2 if j < 4 else -.2, .29, .29, .04, COIN if (j * 3) % 8 < n else "#E4405A", a)
    c.restore()
def belt(m, c, v):
    """Groups ride in from the left. Those that agree drop through the trapdoor, the others are piled up on the right."""
    a, t = v["a"], v["t"]; y = .75; hole = -1.5; stroke(c, [(-7.2, y - .86), (hole - 1.5, y - .86)], .12, SOFT, a); stroke(c, [(hole + 1.5, y - .86), (2.6, y - .86)], .12, SOFT, a); full = 0; opened = 0
    for i, n in enumerate(CARDS):
        s = t - i; x = -8.4 + GO * s
        if s < 0: continue
        if 0 < n < 8:
            slot_ = full; full += 1; k = sm(0, 1, clip01((x - 2.2) / 2.4)); X = x if x < 2.2 else mixed(2.2, 5.05, k); Y = mixed(y, -2.25 + 1.46 * slot_, k) + (1.1 * np.sin(np.pi * k) if slot_ < 4 else 0); card(c, X, Y, n, a)
        else:
            f = (x - hole) / GO; x < hole and card(c, x, y, n, a)
            if 0 <= f < .95: card(c, hole, y - 7. * f * f, n, a * clip01(4 * (.95 - f)), 1 - .15 * f, .5 * f); opened = max(opened, 1 - clip01((f - .35) * 3))
    for s in (-1, 1): c.save(); c.translate(hole + s * 1.5, y - .86); c.rotate(s * 1.25 * opened); stroke(c, [(0, 0), (-s * 1.46, 0)], .12, "#E0B24A", a); c.restore()
    stroke(c, [(3.62, 3.0), (3.62, -3.05), (6.48, -3.05), (6.48, 3.0)], .09, SOFT, a)


HIT = {19, 38, 52}
def tries(m, c, v):
    """The hard puzzle again: eight tries, then sixty-four."""
    a = v["a"]; n = v["n"]
    for i in range(int(np.ceil(n))):
        q, r = i % 16, i // 16; k = clip01(n - i); g = i in HIT; col = mixed(rgb("#8D94A6"), rgb(COIN if g else "#E4405A"), clip01(v["j"] * 20 - q)); z = v["big"]; x, y = mixed(-5.85 + .78 * q, -5.45 + 1.56 * q, z), mixed(1.75 - .86 * r, .35, z); g and v["j"] > .4 and glow(c, x, y, 1.0, GOLD, .6 * a); box(c, x, y, .66 * k * (1 + z), .72 * k * (1 + 1.4 * z), .08, col, a * (1 if g else .8))


class Silent(VoiceScene):
    T, sid = T, "s06_silent"
    def construct(self):
        F = Painted(flat, live=False, a=1., last=0.); tg = tag(); self.play(FadeIn(F), FadeIn(tg), run_time=.4); h = label("eight answers", 0, 3.05, 60, INK, "BOLD"); self.go(FadeIn(h), t=.3); self.on("a1", "all", 1, d=-.1); h2 = label("all wrong", 0, 3.05, 60, REDDISH, "BOLD"); self.play(F.to("last", 1.), FadeOut(h), FadeIn(h2), run_time=1.0)
        self.on("a1", "average", d=-.2); av = label("average", 0, -1.25, 44, WATER, "BOLD"); self.go(FadeIn(av), t=.3); self.on("a1", "grades", d=-.4); z = VGroup(*[label("0", -5.25 + 1.5 * i, -3.0, 72, INK, "BOLD") for i in range(8)]); self.play(LaggedStart(*[FadeIn(q, shift=UP * .2) for q in z], lag_ratio=.06), run_time=.6)
        # ---- one in twenty
        self.on("b1", d=-.1); O = Painted(odds, live=False, a=1., n=0., t=0.); self.add(O); r1 = label("the question left over from R1", 0, 3.05, 60, GOLD, "BOLD"); self.play(FadeOut(h2), FadeOut(av), FadeIn(r1), run_time=.4); self.play(LaggedStart(*[swell(q, 1.25) for q in z], lag_ratio=.1), run_time=1.3); self.on("b1", "take", d=-.1); self.play(F.to("a", 0.), FadeOut(z), FadeOut(r1), run_time=.3); self.remove(F); self.play(O.to("n", 1., rate_func=linear), run_time=1.0); h1 = label("solved 1 time in 20", 0, 3.0, 56, COIN, "BOLD"); self.go(FadeIn(h1), t=.3)
        self.on("b1", "8", d=-.3); h3 = label("eight tries", 0, .1, 56, INK, "BOLD"); self.play(O.to("t", 1., rate_func=linear), FadeIn(h3), run_time=.8); self.on("b1", "often", d=-.1); h4 = label("all eight wrong: how often?", 0, -3.2, 60, GOLD, "BOLD"); self.play(FadeIn(h4), run_time=.4); Q = VGroup(*[label("?", -5.25 + 1.5 * i, -1.62, 72, INK, "BOLD") for i in range(8)]); self.play(LaggedStart(*[FadeIn(q) for q in Q], lag_ratio=.12), run_time=.9); self.play(LaggedStart(*[swell(q, 1.3) for q in Q], lag_ratio=.2), run_time=1.4)
        # ---- a thousand groups
        self.on("c1", d=-.35); C = [Painted(lambda m, c, v, w=w: crowd(c, w, -6.55, -3.25, 13.1, 5.75, v["s"], v["a"], lit=v["lit"]), live=False, a=0., s=0., lit=1.) for w in (CROWD[20], CROWD[100])]; self.add(C[0]); k1 = typed(["1 in 20"], -6.5, 2.9, 56, .5, COIN, "BOLD"); self.play(O.to("a", 0.), *[FadeOut(q) for q in (h1, h3, h4, Q)], C[0].to("a", 1.), FadeIn(k1), run_time=.35); self.remove(O)
        self.play(C[0].to("s", 1., rate_func=linear), run_time=1.0); n1 = label(f"{P1} of 1,000 are silent", 2.8, 2.9, 48, INK, "BOLD"); self.go(FadeIn(n1), t=.3); self.on("c1", "once", d=-.1); self.add(C[1]); k2 = typed(["1 in 100"], -6.5, 2.9, 56, .5, COIN, "BOLD"); self.play(C[0].to("a", 0.), FadeOut(k1), FadeOut(n1), C[1].to("a", 1.), FadeIn(k2), run_time=.4); self.remove(C[0]); self.play(C[1].to("s", 1., rate_func=linear), run_time=1.3); n2 = label(f"{P2} of 1,000 are silent", 2.8, 2.9, 48, INK, "BOLD"); self.go(FadeIn(n2), t=.3)
        self.on("c1", "very", d=0.); self.play(C[1].to("lit", 3., rate_func=there_and_back), run_time=1.6); self.on("c1", "bin", d=-1.6); b = plate("in the bin", 0, -.4, 96, INK, WRONG); self.play(FadeIn(b, scale=.95), C[1].to("a", .45), run_time=.5)
        self.on("c1", "as", d=-.1); I = Painted(improving, live=False, a=0., p=-.6); self.add(I); h5 = typed(["as the model improves"], -6.5, 2.95, 56, .5, INK, "BOLD"); self.play(C[1].to("a", 0.), FadeOut(b), FadeOut(k2), FadeOut(n2), I.to("a", 1.), FadeIn(h5), run_time=.35); self.remove(C[1]); self.play(I.to("p", 4.2, rate_func=linear), run_time=self.left("c1", "because", d=0.)); h6 = label("all right", 4.9, 2.95, 56, COIN, "BOLD"); self.play(FadeIn(h6), I.to("p", 5., rate_func=linear), run_time=.9)
        # ---- DAPO
        self.on("d1", d=-.2); B = Painted(belt, live=False, a=0., t=0.); self.add(B); src = source("Yu et al. 2025, DAPO"); m = typed(["March 2025"], -6.5, 2.6, 52, .5, SOFT, "BOLD"); self.play(I.to("a", 0.), FadeOut(h5), FadeOut(h6), B.to("a", 1.), FadeIn(src), FadeIn(m), run_time=.4); self.remove(I); self.play(B.to("t", 3.1, rate_func=linear), run_time=self.left("d1", "called", d=0.)); D = label("DAPO", .9, 2.45, 100, INK, "BOLD"); self.play(FadeIn(D, scale=1.1), B.to("t", 3.35, rate_func=linear), run_time=.45); self.play(B.to("t", 10.7, rate_func=linear), run_time=self.left("d1", "disagree", d=.2))
        # ---- more tries
        self.on("e1", d=-.2); Y = Painted(tries, live=False, a=0., n=8., j=0., big=1.); self.add(Y); h7 = typed(["the hard puzzle, 8 tries"], -6.2, 2.75, 56, .5, INK, "BOLD"); self.play(B.to("a", 0.), FadeOut(src), FadeOut(m), FadeOut(D), Y.to("a", 1.), FadeIn(h7), run_time=.4); self.remove(B); self.play(Y.to("j", 1., rate_func=linear), run_time=.7); s1 = label("silent: 66%", 0, -3.0, 84, INK, "BOLD"); self.on("e1", "because", d=-.1); self.go(FadeIn(s1), t=.4)
        self.on("e1", "more", d=-.2); self.play(Y.to("j", 0.), Y.to("big", 0.), FadeOut(s1), run_time=.4); self.play(Y.to("n", 64., rate_func=linear), run_time=1.1); h8 = typed(["the hard puzzle, 64 tries"], -6.2, 2.75, 56, .5, INK, "BOLD"); self.on("e1", "64", d=-.2); self.play(FadeOut(h7), FadeIn(h8), run_time=.35); self.play(Y.to("j", 1., rate_func=linear), run_time=1.0); self.on("e1", "4", d=-.2); s2 = label("silent: 4%", 0, -3.0, 84, COIN, "BOLD"); self.play(FadeIn(s2), run_time=.35); self.finish(END)
