"""7.12, scene 6: the shot to remember. Ten sheets in a ring, each with a single peak, and an eleventh that rises in ten places."""
from kit import *

T = dict(a1=0.5, b1=13.1, c1=29.0, d1=40.9, e1=50.3, f1=67.8)
END = 87.0
MUSIC = [(0, .5), (12, .6), (22, .8), (26, 1.), (31, .9), (36, .5), (47, .5), (64, .2), (68, .5), (82, .4)]
PEAKS = [(-3.3, 1.7, .85), (.2, 1.5, .85), (3.5, 1.9, .85), (-5.3, 3.9, .95), (-2.0, 3.7, .9), (1.5, 3.6, .9), (5.0, 3.9, .95), (-3.6, 6.3, 1.), (.1, 6.2, 1.), (4.0, 6.4, 1.)]
UP = [1.35, 1.25, 1.4, 1.45, .35, 1.4, 1.5, 1.7, 1.6, 1.75]; SHOW = {0: "maths", 2: "programs", 4: "a very hard exam"}
_g = np.random.default_rng(5)


def ring(m, c, v):
    """up: how many sheets have been pulled. pages: pages fly from the middle and come back marked. mid: the sheet in the middle. hot: which one the light is on (-1: none)."""
    a = v["a"]; t = m.time; glow(c, 0, 0, 7, "#33415F", .40 * a)
    for i, (x, y) in enumerate(RING):
        f = sm(clip(v["up"] - i)); s = clip(v["here"] - i); hot = np.exp(-(v["hot"] - i) ** 2 * 6) if v["hot"] > -.6 else 0
        swatch(m, c, x, y, 3.15, [(.1 * (-1) ** i, 1.9, 1.75 * f, .75), (-1.2, 1.0, -.35 * f * (i % 3 == 0), .5), (1.2, 2.9, .28 * f * (i % 2), .5)], 1.7 * i, a * s * (1 - .75 * v["fade"]), .80 + .15 * f + .3 * hot, .55 + .9 * f, t=.5 * t + i)
        if 0 < f < 1: X, Y = on_swatch(x, y, 3.15, 0, 1.9, 1.75 * f); beam(c, X, Y, .9 * np.sin(np.pi * f) * a, .35, Y + 2.2)
    if v["mid"] > .01: swatch(m, c, 0, .10, 5.6 * (.8 + .2 * v["mid"]), [(p / 3.3, .45 + q * .5, h * .42 * v["rise"], .32) for (p, q, _), h in zip(PEAKS, UP)], 3.3, a * v["mid"], .95, .45, t=.5 * t)
    if v["pages"] > .01:
        for q in range(16):
            z = (t * .21 + _g_off[q]) % 1; i = q % 10; x, y = RING[i]; o = v["pages"] * a * min(1, 8 * z, 8 * (1 - z)); g = sm(z / .42) if z < .42 else 1 if z < .58 else 1 - sm((z - .58) / .42); X, Y = x * .80 * g, -.1 + (y * .78 + .1) * g + .45 * np.sin(np.pi * g); page(c, X, Y, .78, o, 3, 1. if z > .5 else 0., .25)
_g_off = np.random.default_rng(5).permutation(16) / 16


def two_marks(m, c, v):
    a = v["a"]; page(c, -3.5, .15, 5.0, a, 8, v["mk"], .4); page(c, 3.5, .15, 5.0, a, 8, 0., .4); v["one"] > .01 and (disc(c, 4.95, -1.75, .62 * v["one"], "#1C2130", a), tick(c, 4.95, -1.75, .34 * v["one"], a, .13))
    if 0 < v["mk"] < 1: f = v["mk"]; k = f * 8; y = .15 + 5.0 * (.36 - .72 * min(int(k), 7) / 7); light(c, -3.5 + 3.0 * (k % 1 - .5), y - .2, .10, "#FF5B6B", a)
def three(m, c, v): columns(c, [(x, v[f"s{k}"], INK, 1.) for k, x in enumerate((-4.4, 0, 4.4))], -2.55, 5.0, 2.7, v["a"])
def two(m, c, v): columns(c, [(-3.3, v["s0"], INK, 1.), (3.3, v["s1"], GOLD, 1.)], -2.55, 5.0, 3.4, v["a"])
STARS = np.random.default_rng(6).uniform((-7.1, 1.4), (7.1, 3.95), (60, 2))
def road(m, c, v):
    """A wide road at night. The student drives on; a brightly lit road turns off to the right and stays empty."""
    a = v["a"]; t = m.time; HZ = 1.15; rect(c, -7.2, -4.1, 14.4, HZ + 4.1, "#0D1018", a); glow(c, -1.2, HZ, 5.0, "#33415F", .5 * a)
    for q in range(60): x, y = STARS[q]; disc(c, x, y, .018 + .012 * (q % 3), INK, (.35 + .25 * np.sin(1.5 * t + q)) * a)
    s = v["side"]
    if s > .01:
        u = np.linspace(0, 1, 40); mid = np.column_stack([.10 + 7.35 * u ** .82, -1.45 + 2.15 * u ** .6]); w = .62 * (1 - u) ** .8 + .10; up = np.column_stack([mid[:, 0], mid[:, 1] + w]); lo = np.column_stack([mid[:, 0], mid[:, 1] - w]); glow(c, 3.9, .25, 3.9, WARM, .5 * s * a); ink(c, "#6E6140", s * a); c.move_to(*up[0]); [c.line_to(*p) for p in [*up[1:], *lo[::-1]]]; c.close_path(); c.fill(); stroke(c, up, .06, GOLD, s * a); stroke(c, lo, .06, GOLD, s * a)
        for k in (6, 14, 22, 30): x, y = up[k]; h = 1.5 * (1 - k / 46); stroke(c, [(x, y), (x, y + h)], .05, SOFT, s * a); light(c, x, y + h, .09 * (1 - k / 60), WARM, s * a)
    ink(c, "#2A3042", a); c.move_to(-1.5, HZ); c.line_to(-.9, HZ); c.line_to(3.2, -4.1); c.line_to(-6.8, -4.1); c.close_path(); c.fill(); L_, R_ = (lambda z: (-1.5 - 5.3 * z, HZ - 5.25 * z)), (lambda z: (-.9 + 4.1 * z, HZ - 5.25 * z)); [stroke(c, [f(0), f(1)], .06, SOFT, .8 * a) for f in (L_, R_)]
    for q in range(9): z0 = ((q + (.9 * t) % 1) / 9) ** 2; z1 = min(1, z0 + .02 + .07 * z0 ** .5); p, r = np.mean([L_(z0), R_(z0)], 0), np.mean([L_(z1), R_(z1)], 0); stroke(c, [p, r], .03 + .12 * z0, INK, .85 * a)
    kart(c, -1.75 + .06 * np.sin(1.3 * t), -2.35 + .03 * np.sin(9 * t), 2.5, a * v["car"], t)


class Sheets(VoiceScene):
    T, sid = T, "s06_sheets"
    def construct(self):
        R = Painted(ring, a=1., here=0., up=0., hot=-1., mid=0., pages=0., rise=0., fade=0.); tg = tag(); self.add(R); self.play(FadeIn(tg), R.to("here", 10.), run_time=1.6, rate_func=linear); self.on("a1", "pull", d=-.2); self.play(R.to("up", 10.), run_time=self.left("a1", "go", d=.4), rate_func=linear); N = [sign(s, x, y - 1.04, 36) for s, (x, y) in zip(SUBJECTS, RING)]; self.play(LaggedStart(*[FadeIn(q) for q in N], lag_ratio=.1), run_time=.7)
        self.on("a1", "maths", d=-.3); self.play(R.to("hot", 0.), N[0].animate.scale(1.25), run_time=.4); po = sign("a poem?", 0, .15, 66, PINK, WRONG); self.on("a1", "poem", d=-.3); self.go(FadeIn(po), t=.3); self.on("a1", "matter", d=-.2); self.play(FadeOut(po, scale=.5), run_time=.6); self.on("a1", "nobody", d=0); oi = sign("only maths", 0, .15, 60); self.go(FadeIn(oi), t=.3)
        self.until(self.T["b1"]); self.play(FadeOut(oi), R.to("mid", 1.), R.to("hot", -1.), N[0].animate.scale(.8), run_time=.7); st = sign("the student", 0, -1.55, 42, GOLD, GOLD); self.on("b1", "student", d=-.2); self.go(FadeIn(st), t=.3); self.on("b1", "writes", d=-.2); self.play(R.to("pages", 1.), FadeOut(st), run_time=.6)
        for w, i in (("maths", 0), ("program", 1)): self.on("b1", w, d=-.2); self.play(R.to("hot", float(i)), N[i].animate(rate_func=there_and_back).scale(1.3), run_time=.9)
        self.until(self.T["b1"] + 11.9); self.play(R.to("rise", 1.), R.to("hot", -1.), run_time=1.5)
        C = Cloth(PEAKS, [.15] * 10, folds=.8); self.play(R.to("fade", 1.), R.to("a", 0.), *[FadeOut(q) for q in N], FadeIn(C), run_time=.8); self.remove(R); self.play(LaggedStart(*[C.to(f"p{i}", h) for i, h in enumerate(UP)], lag_ratio=.12), C.to("folds", 1.1), run_time=2.3)
        # ---- one sheet with ten hands again?
        self.on("c1", "hands", d=-.9); self.play(*[C.to(f"b{i}", .8) for i in range(10)], run_time=.8); self.on("c1", "only", d=-.1); D = Painted(two_marks, a=1., mk=0., one=0.); nm = [big(s, x, 3.3, 54) for s, x in (("an expert", -3.5), ("a checker", 3.5))]; self.play(FadeOut(C), FadeOut(tg), FadeIn(D), *[FadeIn(q) for q in nm], run_time=.4); self.remove(C); self.play(D.to("mk", 1.), run_time=self.left("c1", "word", d=.35), rate_func=linear); self.on("c1", "one", 1, d=-.1); self.play(D.to("one", 1.), run_time=.4)
        ca = [big(s, x, -3.1, 46, col) for s, x, col in (("every word", -3.5, PINK), ("one mark", 3.5, GOLD))]; self.on("c1", "mark", d=-.1); self.go(*[FadeIn(q) for q in ca], t=.35)
        # ---- 94
        self.until(self.T["d1"] - .1); B = Painted(three, a=1., s0=.78, s1=0., s2=0.); hd = label("100 = what the experts gained, on average", 0, 3.2, 38, SOFT); s1 = source("Ma et al. 2026, Table 2"); bn = [label(s, x, -3.28, 44, INK, "BOLD") for s, x in (("in a row", -4.4), ("mixed", 0), ("merged", 4.4))]; V = [tally(B, f"s{k}", (-4.4, 0, 4.4)[k], 78, off=1.05) for k in range(3)]; self.play(*[FadeOut(q) for q in (D, *nm, *ca)], FadeIn(B), FadeIn(hd), FadeIn(s1), *[FadeIn(q) for q in (*bn, V[0])], run_time=.4); self.remove(D)
        self.on("d1", "94", d=-.7); self.add(V[2]); self.play(B.to("s2", .94), run_time=.9); self.on("d1", "88", d=-.5); self.add(V[1]); self.play(B.to("s1", .88), run_time=.8); self.on("d1", "team", d=-.3); wh = sign("measured by the inventors of the merging", 0, 3.25, 44, GOLD, GOLD); self.play(FadeOut(hd), FadeIn(wh), run_time=.35)
        # ---- what comes across
        self.until(self.T["e1"] - .1); E_ = Painted(two, a=1., s0=0., s1=0.); hd = label("100 = the teacher’s lead", 0, 3.2, 38, SOFT); s2 = source("Nemotron 3 Ultra, 2026, Table 5"); bn2 = [label(s, x, -3.28, 44, INK, "BOLD") for s, x in (("repairing programs", -3.3), ("a very hard exam", 3.3))]; self.play(*[FadeOut(q) for q in (B, wh, s1, *bn, *V)], FadeIn(E_), FadeIn(hd), FadeIn(s2), run_time=.4); self.remove(B, *V); V = [tally(E_, "s0", -3.3, 88, off=1.15), live(lambda: f"{100 * E_['s1']:.0f}%", 3.3, lambda: -2.3 + 5 * E_["s1"], 88, GOLD, "BOLD", PCT).set_z_index(14)]
        self.on("e1", "repairing", d=-.2); self.go(FadeIn(bn2[0]), t=.3); self.on("e1", "88", d=-.6); self.add(V[0]); self.play(E_.to("s0", .88), run_time=.9); self.on("e1", "hard", d=-.2); self.go(FadeIn(bn2[1]), t=.3); self.on("e1", "17", d=-.4); self.add(V[1]); self.play(E_.to("s1", .17), run_time=.6); self.on("e1", "reason", d=-.5); w_ = big("why?", 3.3, 1.15, 90, GOLD); self.go(FadeIn(w_, scale=.6), t=.35); self.play(w_.animate(rate_func=there_and_back).scale(1.15), run_time=1.6)
        # ---- the empty road
        self.until(self.T["f1"] - .1); K = Painted(road, a=1., side=0., car=1.); tg = tag(); gu = big("Nvidia’s guess", 0, 3.3, 60); self.play(*[FadeOut(q) for q in (E_, hd, *bn2, w_, *V, s2)], FadeIn(K), FadeIn(tg), FadeIn(gu), run_time=.4); self.remove(E_, *V); s3 = source("Nemotron 3 Ultra, 2026, p. 28"); self.go(FadeIn(s3), t=.3)
        tb = label("teacher", 1.0, -3.05, 38, GOLD, "BOLD"); sb = label("student", -4.35, -3.05, 38, INK, "BOLD"); self.on("f1", "teacher", d=-.2); self.go(FadeIn(tb), FadeIn(sb), t=.3); self.on("f1", "great", d=-.4); self.play(K.to("side", 1.), run_time=1.0); wo = sign("worked solutions", 4.4, 2.15, 42, GOLD, GOLD); self.go(FadeIn(wo), t=.3); self.on("f1", "never", d=-.2); nn = sign("never seen", 4.4, -1.55, 42, PINK, WRONG); self.go(FadeIn(nn), t=.3); self.on("f1", "nothing" if False else "hardly", d=-.2); no = sign("nothing to mark", 4.4, -1.55, 42, PINK, WRONG); self.play(FadeOut(nn), FadeIn(no), run_time=.3)
        self.on("f1", "showed", d=-.2); fp = sign("a few pages first: 26.7 instead of 26.3", 0, 3.3, 46); self.play(FadeOut(gu), FadeIn(fp), run_time=.35); self.on("f1", "hardly", 1, d=-.2); self.play(fp.animate(rate_func=there_and_back).scale(1.08), run_time=.8); self.finish(END)
