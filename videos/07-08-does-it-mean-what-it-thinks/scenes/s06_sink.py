"""7.8, scene 6, the shot to remember: what gets a coin, how the red lines sink from the page into the tower, and two companies whose rewards saw the thoughts by mistake."""
from kit import *

T = dict(a1=0.5, a2=3.9, b1=14.1, b2=19.8, c1=30.1, d1=36.6, d2=45.0, e1=54.1, e2=66.7)
END = 74.0
MUSIC = [(0, .5), (11, .1), (14, .7), (23, .9), (30, 1.), (34, .3), (37, .5), (54, .4)]
PX = (-4.5, 0., 4.5)


def three(m, c, v):
    """Honest; cheats and says so; cheats and keeps quiet. At the foot of each: what it did to the test."""
    a = v["a"]
    for k, x in enumerate(PX):
        o = a * (1 - .72 * v["fade"] * (k == 1)); w = clip01(v["wr"] * 3 - k); glow(c, x, 0, 3.2, INK if k == 0 else RED, .09 * o); leaf(c, x, .15, 3.7, 3.9, o, lines=7, seed=4 + 5 * k, red=float(k == 1) * clip01(3 * w - 1), k=w); q = clip01(4 * w - 3); q > .01 and box(c, x, -2.55, 3.7, .82, .1, "#20382C" if k == 0 else "#4A1820", o * q, "#7FD6A0" if k == 0 else RED, .05)
    for k in (0, 2): u = v["co"]; u > .01 and point(c, PX[k], mix(5.2, 1.65, u), .72, a)
    beam(c, v["bx"], .15, 3.7, a * v["bm"], v["red"], .55)


NX, NY = 22, 11
def many(m, c, v):
    """The rewarded kinds of answers fill the frame."""
    a = v["a"]; r = np.random.default_rng(2); kind = r.uniform(0, 1, NX * NY); when = r.uniform(0, 1, NX * NY)
    for i in range(NX * NY):
        x, y = (i % NX - (NX - 1) / 2) * .61, (i // NX - (NY - 1) / 2) * .66; d = np.hypot(x, y) / 8; o = a * clip01(v["n"] * 3 - 2.2 * d - .4 * when[i])
        if o > .01: s = kind[i] > .5; box(c, x, y, .52, .56, .03, RED if s else "#7FD6A0", o); leaf(c, x, y + .05, .44, .40, o, lines=3, seed=i)


LINES = [(k, k in (1, 3, 5, 7)) for k in range(9)]; LX, LW, TX = -3.0, 7.2, 4.35; ly = lambda k: 2.55 - .66 * k; _w = np.random.default_rng(12).uniform(.62, .95, 9)
def sink(m, c, v):
    """s1..s4: a red line comes loose, slides off the page and sinks into the tower, which takes up its glow."""
    a = v["a"]; inside = sum(v[f"s{j}"] for j in range(1, 5)) / 4; pulse = 1 + .08 * np.sin(2.3 * m.time); tower(c, TX, -3.3, 4.1, 6.6, 7, a, m.time, .35 + .1 * np.sin(m.time))
    if inside > .01:
        glow(c, TX, 0, 4.6 * pulse, RED, .75 * inside * a)
        for k in range(7): y = -3.3 + 6.6 * (k + .5) / 7; o = clip01(inside * 7 - k * .75); box(c, TX, y, 3.95, .80, .08, RED, .42 * o * a); 
        for j in range(1, 5): y = -2.6 + 1.6 * (j - 1); q = clip01(v[f"s{j}"] * 5 - 4); q > .01 and (glow(c, TX, y, 1.5, RED, .8 * q * a), rect(c, TX - 1.4, y - .10, 2.8, .20, "#FFB3BA", q * a))
    glow(c, LX, 0, 5, CREAM, .14 * a); rect(c, LX - LW / 2 + .08, -3.4, LW, 6.8, "#000000", .35 * a); rect(c, LX - LW / 2, -3.3, LW, 6.8, PAPER, a); j = 0
    for k, red in LINES:
        L = LW * .84 * _w[k]; x0 = LX - LW * .42
        if not red: rect(c, x0, ly(k) - .10, L, .20, "#6F6857", a); continue
        j += 1; u = v[f"s{j}"]
        if u > .985: continue
        e = sm(0, 1, u); yt = -2.6 + 1.6 * (j - 1); x = mix(x0, TX - 1.4, e); w = mix(L, 2.8, e); y = mix(ly(k), yt, sm(.25, 1, u)) + .7 * np.sin(np.pi * u) * .4; u > .02 and glow(c, x + w / 2, y, 1.6, RED, .6 * a); rect(c, x, y - .11, w, .22, RED, a)
    beam(c, LX, v["by"], LW, a * v["bm"], v["red"], .42)


def compare(m, c, v):
    """Left, 74 cheats that raised the alarm; right, 50 that nobody noticed. mend: the tests get repaired."""
    a = v["a"]
    for s, n in ((-1, 74), (1, 50)):
        for i in range(100):
            x, y = grid(i, 3.45 * s, .12, .50); k = RANK[i]; hot = k < n; fixed = clip01(v["mend"] * 90 - k) if s < 0 else 0.; col = PAPER if not hot or fixed > .5 else RED; hot and s < 0 and fixed < .5 and glow(c, x, y, .5, RED, .6 * a); box(c, x, y, .40, .40, .04, col, a * (1 if hot or fixed else .38)); s > 0 and hot and v["veil"] > .01 and (box(c, x, y, .40, .40, .04, PAPER, a * v["veil"] * .8))


def rounds(m, c, v):
    """A hundred rounds of training. In a few of them, the shutter between the thoughts and the reward stood open."""
    a = v["a"]; OPEN = (13, 27, 34, 48, 52, 69, 76, 91); got = 0
    for i in range(100):
        x, y = -3.05 + (i % 10 - 4.5) * .70, -.35 + (4.5 - i // 10) * .60; j = OPEN.index(i) if i in OPEN else -1; o = clip01(v["n"] * 100 - i) * a; q = clip01(v["open"] * 8 - j) if j >= 0 else 0.; got += q; box(c, x, y, .58, .46, .04, "#232938", o, "#59617A", .03); [stroke(c, [(x - .24, y + .12 - .12 * r), (x + .24, y + .12 - .12 * r)], .03, "#59617A", o) for r in range(3)] if q < .5 else None
        if q > .01: glow(c, x, y, .75, WARM, .7 * q * o); box(c, x, y, .58, .46 * q, .04, WARM, o); ink(c, WARM, .10 * q * a); c.move_to(x + .29, y + .2); c.line_to(4.3, 1.3); c.line_to(4.3, -.5); c.line_to(x + .29, y - .2); c.close_path(); c.fill()
    glow(c, 4.45, .4, 2.6, WARM, .07 * got * a); coin(c, 4.45, .4, 1.15, 0, a)


def models(m, c, v):
    """Several models, each with a narrow slit through which its reward could see the thoughts. How many and how wide is only a drawing."""
    a = v["a"]
    for k in range(4):
        y = 1.85 - 1.42 * k; o = a * clip01(v["n"] * 4 - k); tower(c, -5.6, y - .55, 1.3, 1.15, 4, o, m.time + k, .5); box(c, -2.3, y, 4.2, 1.15, .06, "#232938", o, "#59617A", .035); [stroke(c, [(-4.2, y + .36 - .18 * r), (-.4, y + .36 - .18 * r)], .03, "#59617A", o) for r in range(5)]; glow(c, -.9, y, .8, WARM, .7 * o); rect(c, -.98, y - .52, .16, 1.04, WARM, o); ink(c, WARM, .12 * o); c.move_to(-.82, y + .5); c.line_to(4.3, 1.3); c.line_to(4.3, -.5); c.line_to(-.82, y - .5); c.close_path(); c.fill()
    glow(c, 4.45, .4, 2.6, WARM, .4 * v["n"] * a); coin(c, 4.45, .4, 1.15, 0, a)


class Sink(VoiceScene):
    T, sid = T, "s06_sink"
    def construct(self):
        P = Painted(three, a=1., wr=0., fade=0., co=0., bm=0., bx=-4.5, red=0.); il = tag(); self.add(P); self.play(FadeIn(P), FadeIn(il), run_time=.3); q0 = big("Where did it learn to hide?", 0, 3.05, 56, GOLD); self.on("a1", "where", d=-.2); self.go(FadeIn(q0)); self.on("a2", d=-.1); self.play(FadeOut(q0), run_time=.3); hs = [big(s, x, 3.0, 35, col) for s, x, col in zip(("honest work", "cheats, says so", "cheats, keeps quiet"), PX, (INK, RED, RED))]; ft = [label(s, x, -2.68, 32, INK, "BOLD").set_z_index(6) for s, x in zip(("problem solved", "test removed", "test removed"), PX)]
        for k, (w, n) in enumerate((("honest", 0), ("1", 1), ("1", 2))): self.on("a2", w, n, d=-.25); self.play(P.to("wr", k + 1., rate_func=linear), FadeIn(hs[k]), FadeIn(ft[k], rate_func=lambda u: sm(.6, 1, u)), run_time=.9)
        self.on("a2", "coin", d=-.5); q = plate("Who gets a coin?", 0, .15, 64, GOLD, GOLD); self.go(FadeIn(q)); self.play(q.animate(rate_func=there_and_back).scale(1.06), run_time=1.4); self.until(self.T["b1"] - .3); self.go(FadeOut(q), t=.25)
        self.on("b1", "silent", d=-.6); self.play(P.to("co", 1., rate_func=rush_into), P.to("fade", 1.), hs[1].animate.set_opacity(.3), ft[1].animate.set_opacity(.3), run_time=.6); self.on("b1", "monitor", d=-.7); self.play(P.to("bm", 1.), run_time=.25); self.play(P.to("bx", 4.5), run_time=1.3); self.play(P.to("bm", 0.), run_time=.2)
        self.on("b2", d=-.1); M = Painted(many, a=1., n=0.); self.add(M); self.play(FadeOut(P), *[FadeOut(q) for q in (*hs, *ft)], M.to("n", .5), run_time=.6); self.remove(P); self.on("b2", "reinforcement", d=-.2); self.play(M.to("n", 1.3, rate_func=linear), run_time=1.1)
        # ---- the red lines sink into the tower
        self.until(self.T["c1"] - 6.6); K = Painted(sink, a=1., by=3.3, bm=0., red=0., s1=0., s2=0., s3=0., s4=0.); self.add(K); self.play(FadeOut(M), FadeIn(K), run_time=.5); self.remove(M); self.play(K.to("bm", 1.), run_time=.25)
        for j, k in enumerate((1, 3, 5, 7)): self.play(K.to("by", ly(k)), K.to("red", 1., rate_func=lambda u: sm(.7, 1, u)), run_time=.5); self.play(K.to(f"s{j + 1}", 1., rate_func=linear), K.to("red", 0.), run_time=.8)
        self.play(K.to("by", 3.0), run_time=.6); self.on("c1", "but", d=-.2); self.play(K.to("by", -3.0, rate_func=linear), run_time=2.4); self.play(K.to("bm", 0.), run_time=.3)
        # ---- to be fair
        self.on("d1", d=-.2); C = Painted(compare, a=1., mend=0., veil=0.); self.add(C); h1, h2 = big("left alone", -3.45, 3.1, 44), big("punished", 3.45, 3.1, 44, GOLD); src = source("Baker et al. 2025, Figure 4, read off"); self.remove(C); self.play(FadeOut(K), FadeOut(il), run_time=.3); self.add(C); self.play(FadeIn(C), FadeIn(h1), FadeIn(h2), FadeIn(src), run_time=.35); self.remove(K); self.on("d1", "less", d=-.3); n1, n2 = big("74 cheat", -3.45, -3.05, 46, RED), big("50 cheat", 3.45, -3.05, 46, RED); self.go(FadeIn(n1), FadeIn(n2)); self.on("d1", "monitor", d=-.2); self.play(C.to("veil", 1.), run_time=.8); nv = plate("no alarm", 3.45, .1, 48, SOFT); self.go(FadeIn(nv))
        self.on("d2", "repair", d=-.5); m1 = big("found and repaired", -3.45, -3.05, 46); self.go(FadeOut(n1), t=.2); self.play(C.to("mend", 1., rate_func=linear), run_time=1.4); self.go(FadeIn(m1), t=.3); self.on("d2", "authors", d=-.2); ad = plate("leave the thoughts alone, and only look", 0, .1, 54, WARM, WARM); self.play(FadeOut(nv), FadeIn(ad), run_time=.4)
        # ---- two companies
        self.on("e1", d=-.2); R = Painted(rounds, a=1., n=0., open=0.); self.add(R); s1 = source("Anthropic, risk report, 7 April 2026"); h = big("Anthropic, April 2026", -3.05, 3.15, 44); self.play(*[FadeOut(q) for q in (C, h1, h2, m1, n2, ad, src)], FadeIn(R), FadeIn(s1), FadeIn(il), run_time=.4); self.remove(C); self.play(R.to("n", 1., rate_func=linear), FadeIn(h), run_time=1.2); self.on("e1", "mistake", d=-.3); rw = big("the reward", 4.45, 2.15, 40, GOLD); self.go(FadeIn(rw)); self.play(R.to("open", 1., rate_func=linear), run_time=2.4); pc = big("8% of the training", 4.2, -1.75, 40, WARM); self.go(FadeIn(pc)); self.on("e1", "2", d=-.2); two = big("+ 2 other models", 4.2, -2.45, 36, SOFT); self.go(FadeIn(two)); self.on("e1", "harm", d=-.7); hm = big("harm: unknown", 4.2, -3.1, 36, SOFT); self.go(FadeIn(hm))
        self.on("e2", d=-.15); s2 = source("OpenAI, 7 May 2026"); hb = big("OpenAI, May 2026", -3.05, 3.15, 44); O = Painted(models, a=1., n=0.); self.add(O); self.play(*[FadeOut(q) for q in (R, h, s1, pc, two, hm)], FadeIn(O), FadeIn(hb), FadeIn(s2), run_time=.4); self.remove(R); self.play(O.to("n", 1., rate_func=linear), run_time=1.6); sv = big("several models", 4.2, -1.75, 40, WARM); self.go(FadeIn(sv), t=.3); self.on("e2", "clear", d=-.3); cd = big("no clear damage", 4.2, -2.45, 36, SOFT); self.go(FadeIn(cd)); self.finish(END)
