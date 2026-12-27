"""8.1, scene 5: one disc of the inner board is turned by hand. Our game and its moves are worked out by the rules; the bars are from Li et al. 2022, Figure 3."""
from kit import *

T = dict(a1=0.4, b1=20.5, c1=30.6, d1=45.3)
END = 61.0
MUSIC = [(0, .5), (10, .5), (20, .3), (27.2, .1), (30.6, .6), (45, .6)]
X0, S0 = -.45, 6.6
SLOT = [2.95 - 1.18 * k for k in range(6)]; FIRST = ["D2", "G5", "H8", "F3", "F4"]; OX = 5.45
LINES = [("B1", "E4"), ("E6", "E4"), ("G6", "E4")]


def inner(m, c, v):
    p = .5 + .5 * np.sin(2.6 * m.time); water(m, c, X0 * v["nar"], float(mix(15, 7.3, v["nar"])), bright=.72 + .14 * v["run"], speed=.7 + 1.6 * v["run"], seed=5); e = spot(X0, .05, S0, "E4")
    for (a, _), k in zip(LINES, ("l1", "l2", "l3")):
        if v[k] > .01: q = spot(X0, .05, S0, a); z = mix(e, q, v[k]); stroke(c, [e, z], .26, GOLD, .18); stroke(c, [e, z], .09, GOLD, .95)
    legal = dict(D2=v["r"], G5=v["r"], H8=v["r"], F3=v["r"] * (1 - v["o1"]), F4=v["r"] * (1 - v["o2"]), B1=v["l1"], E6=v["l2"], G6=v["l3"]); board(c, X0, .05, S0, 8., inner=True, t=m.time, legal=legal, over=dict(E4=v["turn"]), rim=dict(E4=v["rim"] * (.75 + .25 * p))); beam(c, *e, v["hand"], .9)
BASE, FULL = -2.75, 5.5
def bars(m, c, v):
    stroke(c, [(-6.7, BASE), (6.7, BASE)], .04, EDGE); column(c, -3.4, BASE, 3.9, FULL * v["p"] / 2.8); column(c, 3.4, BASE, 3.9, max(.02, FULL * v["q"] / 2.8) * (v["q"] > 0), GOLD)
    if v["q"] > 0: glow(c, 3.4, BASE + .2, 2.4, GOLD, .35 * min(1, v["q"] * 9))
def sea():
    G = np.load(DATA / "boards.npz")["grid"]; A = np.concatenate([np.concatenate([patch(G[i * 28 + j], 96) for j in range(28)], 1) for i in range(15)]); return cairo.ImageSurface.create_for_data(np.ascontiguousarray(A[..., [2, 1, 0, 3]]), cairo.FORMAT_ARGB32, A.shape[1], A.shape[0])
S = {}
def flood(m, c, v):
    """Hundreds of legal positions stream past the one that never comes up."""
    q = 1.18; k = q / 96; f = cairo.SurfacePattern(S["sea"]); f.set_extend(cairo.EXTEND_REPEAT); M = cairo.Matrix(1 / k, 0, 0, -1 / k, (v["go"] + .25 * m.time) / k, .3 * v["go"] / k); f.set_matrix(M); c.set_source(f); c.paint_with_alpha(.85 * v["sea"])
    for i in range(8): box(c, 0, .05, 5.7 + .28 * (8 - i), 5.7 + .28 * (8 - i), .5, "#0B0D14", .13 * v["sea"])
    glow(c, 0, .05, 5.4, GOLD, .20 * v["none"]); board(c, 0, .05, 5.15, 8., t=m.time, over=dict(E4=1.), rim=dict(E4=1.), legal={q: 1. for q in AFTER})


class Disc(VoiceScene):
    T, sid = T, "s05_disc"
    def construct(self):
        P = Painted(inner, run=0., r=0., o1=0., o2=0., l1=0., l2=0., l3=0., turn=0., rim=0., hand=0., nar=0.); self.go(FadeIn(P), t=.35); self.on("a1", "look", d=-.4); q = plate("does it look?", X0, 3.3, 52, GOLD, GOLD); self.go(FadeIn(q)); self.on("a1", "reach", d=-.5); self.play(P.to("hand", 1.), FadeOut(q), run_time=.7); self.play(P.to("hand", .0), run_time=.7)
        G = moves([(x, y) for y in (2.55, .85, -.85, -2.55) for x in (-6.2, -4.85)], 1.24, 1.2, 40); self.on("a1", "game", d=-.3); self.play(P.to("nar", 1.), *[FadeIn(g) for g in G], run_time=.7); self.on("a1", "legal", d=-.3); O = {n: tile(n, OX, SLOT[k], 2.0, 1.0, 50, GOLD) for k, n in enumerate(FIRST)}; self.play(P.to("r", 1.), *[FadeIn(o) for o in O.values()], run_time=.6); tg = tag("our game; moves by the rules"); self.go(FadeIn(tg), t=.3)
        self.on("a1", "nudged", d=-.6); self.play(P.to("hand", 1.), run_time=.7); self.play(P.to("turn", 1.), P.to("rim", 1.), run_time=max(1.2, self.left("a1", "black", d=.2))); self.on("a1", "let", d=-.1); self.play(P.to("hand", 0.), P.to("run", 1.), run_time=.7); self.on("a1", "stayed", d=-.3); self.play(*[g[0].animate(rate_func=there_and_back).set_stroke(GOLD, 6) for g in G], run_time=1.2)
        # ---- your guess
        self.on("b1", "same", d=-.3); self.play(LaggedStart(*[o.animate(rate_func=there_and_back).scale(1.12) for o in O.values()], lag_ratio=.2), run_time=1.4); self.on("b1", "what", d=-.2); Q = [tile("?", OX, SLOT[k], 2.0, 1.0, 56, GOLD) for k in range(5)]; self.go(*[FadeOut(o) for o in O.values()], t=.2); self.go(*[FadeIn(z) for z in Q], t=.3)
        while self.renderer.time < self.T["c1"] - 1.3: self.play(LaggedStart(*[z.animate(rate_func=there_and_back).scale(1.1) for z in Q], lag_ratio=.15), P.to("rim", 1.), run_time=1.0)
        self.until(self.T["c1"] - .25); self.go(*[FadeOut(z) for z in Q], t=.2); self.go(*[FadeIn(o) for o in O.values()], t=.2)
        # ---- what the rules say, and what the model did
        for n, k, w in (("F3", "o1", "f3"), ("F4", "o2", "f4")): self.on("c1", w, d=-.2); self.play(P.to(k, 1.), O[n].animate.set_opacity(.0), run_time=.45); self.remove(O[n])
        self.on("c1", "new", d=-.2); N = {n: tile(n, OX, SLOT[3 + k], 2.0, 1.0, 50, GOLD) for k, n in enumerate(("E6", "G6", "B1"))}; self.play(P.to("l2", 1.), FadeIn(N["E6"], shift=RIGHT * .8), run_time=.6); self.play(P.to("l3", 1.), FadeIn(N["G6"], shift=RIGHT * .8), run_time=.6); self.on("c1", "b1", d=-.3); self.play(P.to("l1", 1.), FadeIn(N["B1"], shift=RIGHT * .8), run_time=.8)
        self.on("c1", "over", d=-.15); B = Painted(bars, p=0., q=0.); hd = big("errors per board, by the changed board", 0, 3.35, 44, SOFT); a, b = label("left alone", -3.4, -3.42, 44, INK, "BOLD"), label("one disc turned", 3.4, -3.42, 44, INK, "BOLD"); so = source("Li et al. 2022"); self.swap([P, tg, *G, O["D2"], O["G5"], O["H8"], *N.values()], [B, hd, a], t=.4)
        n1 = live(lambda: f"{B['p']:.1f}", -3.4, lambda: BASE + max(.15, FULL * B["p"] / 2.8 - 1.4), 110, BG, all=[f"{k / 10:.1f}" for k in range(28)]); self.add(n1); self.play(B.to("p", 2.7), run_time=.8); self.on("c1", "went", d=.0); self.go(FadeIn(b), FadeIn(so), t=.3); n2 = big("0.12", 3.4, BASE + 1.25, 110, GOLD); self.play(B.to("q", .12), FadeIn(n2), run_time=.6); self.on("c1", "once", d=-.2); w = plate("about 1 in 16 positions", 3.4, .75, 40, GOLD, GOLD); self.go(FadeIn(w)); self.until(self.T["d1"] - .1)
        # ---- an impossible board
        S["sea"] = sea(); F = Painted(flood, sea=.4, go=0., none=0.); self.swap([B, hd, a, b, n1, n2, w, so], [F], t=.5); self.on("d1", "impossible", d=-.2); im = plate("impossible", 0, 3.35, 42, GOLD, GOLD); self.go(FadeIn(im)); self.on("d1", "program", d=-.3); k = ValueTracker(0.); cn = VGroup(RoundedRectangle(width=9.6, height=.95, corner_radius=.12, stroke_color=EDGE, stroke_width=1.8, fill_color=PANEL, fill_opacity=.96).move_to([0, -3.35, 0])).set_z_index(20)
        fmt = lambda x: f"{int(round(x)):,} legal positions"; steps = [269352 * j / 24 for j in range(25)]; num = live(lambda: fmt(steps[int(round(k.get_value() * 24))]), 0, -3.53, 50, all=[fmt(x) for x in steps]); self.play(FadeIn(cn), F.to("sea", 1.), run_time=.4); self.add(num); self.play(k.animate(rate_func=linear).set_value(1.), F.to("go", 16., rate_func=smooth), run_time=self.left("d1", "position", d=.1))
        self.on("d1", "never", d=-.2); z = plate("this one: 0 times", 0, -3.35, 46, GOLD, GOLD); self.go(FadeOut(num), FadeOut(cn), t=.18); self.play(FadeIn(z), F.to("none", 1.), run_time=.35); self.on("d1", "team", d=-.2)
        B = Painted(bars, p=0., q=0.); hd = big("errors on 1,000 impossible boards", 0, 3.35, 52, SOFT); a, b = label("left alone", -3.4, -3.42, 44, INK, "BOLD"), label("one disc turned", 3.4, -3.42, 44, INK, "BOLD"); self.swap([F, im, z], [B, hd, a, b, so], t=.45); n1 = live(lambda: f"{B['p']:.1f}", -3.4, lambda: BASE + max(.15, FULL * B["p"] / 2.8 - 1.4), 110, BG, all=[f"{k / 10:.1f}" for k in range(28)]); self.add(n1); self.play(B.to("p", 2.6), run_time=.8)
        self.on("d1", "well", d=-.4); n2 = big("0.06", 3.4, BASE + 1.15, 110, GOLD); self.play(B.to("q", .06), FadeIn(n2), run_time=.6); self.on("d1", "memory", d=-.4); w = plate("not from memory", 3.4, .75, 50, GOLD, GOLD); self.go(FadeIn(w)); self.finish(END)
