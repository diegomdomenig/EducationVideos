"""7.12, scene 5: everything at once, and what becomes of each hand as there are more of them."""
from kit import *

T = dict(a1=0.4, b1=6.1, c1=24.4)
END = 39.2
MUSIC = [(0, .6), (6, .5), (17, .6), (24, .4), (34, .3), (37, .5)]
_r = np.random.default_rng(8); GRID = [(-2.3, 2.0, .9), (1.1, 1.7, .9), (3.9, 2.9, .95), (-4.6, 4.2, 1.), (-1.0, 4.3, 1.), (2.1, 5.2, 1.), (6.2, 5.4, 1.1)]
MANY = GRID + [(-3.9, 1.3, .8), (2.7, 1.1, .8), (-.6, 2.7, .8), (-6.4, 5.6, 1.), (-3.0, 6.0, 1.), (.4, 6.5, 1.), (4.2, 6.7, 1.), (-2.9, 3.1, .8), (2.4, 3.4, .8), (.5, 3.4, .8), (5.0, 4.2, .9), (-.2, 1.0, .7), (-5.2, 2.9, .9)]


def olmo(m, c, v):
    """Directions only: the figure's shape in words, not its numbers."""
    a = v["a"]; stroke(c, [(-6.4, -2.3), (-6.4, 2.75)], .05, EDGE, a); stroke(c, [(-6.4, -2.3), (6.4, -2.3)], .05, EDGE, a); u = np.linspace(0, 1, 60)
    hold = [(-6.2 + 9.0 * q, 1.2 + .16 * np.sin(9 * q)) for q in u]; sink = [(-6.2 + 9.0 * q, 1.2 - 2.75 * (1 - np.exp(-2.3 * q)) / .9 + .10 * np.sin(11 * q)) for q in u]
    light(c, *hold[0], .15, INK, a)
    for P_, q, col in ((sink, v["f0"], PINK), (hold, v["f1"], INK)):
        n = int(q * 59)
        if n > 0: stroke(c, P_[:n + 1], .30, col, .13 * a); stroke(c, P_[:n + 1], .13, col, a); light(c, *P_[n], .15, col, a)
def bars(m, c, v): columns(c, [(-2.9, v["s0"], INK, 1.), (2.9, v["s1"], INK, 1.)], -2.55, 5.0, 3.3, v["a"])


class Once(VoiceScene):
    T, sid = T, "s05_once"
    def construct(self):
        C = Cloth(MANY, [1.2] + [.12] * 6 + [0.] * 13, folds=.9, b0=1.); tg = tag(); self.play(FadeIn(C), FadeIn(tg), run_time=.4)
        for k in (1, 2): self.play(C.to(f"b{k - 1}", 0.), C.to(f"b{k}", 1.), C.to(f"p{k - 1}", .55), C.to(f"p{k}", 1.2), run_time=.7)
        self.on("a1", "shuffle", d=-.2); self.play(*[C.to(f"b{k}", .85) for k in range(7)], run_time=.5); self.play(*[C.to(f"p{k}", 1.25) for k in range(7)], run_time=self.left("a1", "time", d=.4)); hd = sign("all at once", 0, 3.35, 56); self.go(FadeIn(hd), t=.3)
        # ---- Olmo 3
        self.on("b1", "if", d=-.2); O = Painted(olmo, a=1., f0=0., f1=0.); yl = big("chat score", -4.55, 3.2, 50); so = source("Olmo 3, 2025, Figure 20"); sk = tag("directions only, not to scale"); self.play(FadeOut(C), FadeOut(hd), FadeOut(tg), FadeIn(O), FadeIn(yl), FadeIn(so), FadeIn(sk), run_time=.4); self.remove(C)
        self.play(O.to("f0", 1.), run_time=self.left("b1", "worse", d=.3)); l0 = VGroup(big("instructions", 4.75, -.95, 46, PINK), big("only", 4.75, -1.60, 46, PINK)); self.go(FadeIn(l0), t=.3); self.on("b1", "mixture", d=-.6); self.play(O.to("f1", 1.), run_time=1.2); l1 = big("a mixture", 4.75, 1.2, 50); self.go(FadeIn(l1), t=.3)
        self.on("b1", "experiment", d=-.3); B = Painted(bars, a=1., s0=0., s1=0.); hd = label("100 = what the experts gained, on average", 0, 3.2, 38, SOFT); nm = [label(s, x, -3.28, 48, INK, "BOLD") for s, x in (("mixed", -2.9), ("in a row", 2.9))]; s2 = source("Ma et al. 2026, Table 2"); self.play(*[FadeOut(q) for q in (O, yl, so, sk, l0, l1)], FadeIn(B), FadeIn(hd), *[FadeIn(q) for q in nm], FadeIn(s2), run_time=.4); self.remove(O)
        for k, w, q in ((0, "88", .88), (1, "78", .78)):
            n = tally(B, f"s{k}", (-2.9, 2.9)[k], 88, off=1.15); self.on("b1", w, d=-.8); self.add(n); self.play(B.to(f"s{k}", q), run_time=.95); nm.append(n)
        # ---- more and more hands
        self.until(self.T["c1"]); [C.v[f"p{k}"].set_value(1.15 if k < 3 else 0.) for k in range(20)]; [C.v[f"b{k}"].set_value(.9 if k < 3 else 0.) for k in range(20)]; C.fresh(); C.show(); so = source("Nemotron 3 Ultra, 2026, section 3.3"); tg = tag(); self.play(*[FadeOut(q) for q in (B, hd, s2, *nm)], FadeIn(C), FadeIn(so), FadeIn(tg), run_time=.4); self.remove(B, *nm)
        self.on("c1", "go", d=-.3); hs = sign("3 subjects", 0, 3.35, 56); self.go(FadeIn(hs), t=.25)
        for n, w in ((7, "subjects"), (20, "few")): new = sign(f"{n} subjects", 0, 3.35, 56); self.on("c1", w, d=-.2); self.play(*[C.to(f"b{k}", 1.0 * (3 / n) ** .55) for k in range(n)], *[C.to(f"p{k}", 1.15 * (3 / n) ** .85) for k in range(n)], FadeOut(hs), FadeIn(new), run_time=.9); hs = new
        self.on("c1", "weaker", d=-.8); self.play(*[C.to(f"b{k}", .20) for k in range(20)], C.to("folds", 1.3), run_time=.9); self.on("c1", "harder", d=-.2)
        for s in (1, -1, 1): self.play(*[C.to(f"p{k}", .24 + s * .22 * (-1) ** k) for k in range(20)], run_time=.75)
        self.on("c1", "mix", d=-.4); mx = sign("mix", -1.6, 3.35, 60); pl = sign("+ ?", 1.6, 3.35, 60, GOLD, GOLD); self.play(FadeOut(hs), run_time=.17); self.play(FadeIn(mx), run_time=.18); self.on("c1", "added", d=-.2); self.go(FadeIn(pl, scale=.6), t=.35); self.play(*[C.to(f"b{k}", 0.) for k in range(20)], run_time=.7); self.finish(END)
