"""9.5, scene 5: what four teams say about it, on one long staircase, and one comparison."""
from kit import *

T = dict(a1=0.4, b1=15.3, c1=27.7, c2=33.7, c3=42.8, d1=50.0)
END = 62.9
MUSIC = [(0, .35), (16, .4), (30, .5), (44, .35), (52, .3), (61, .5)]


def boxes(m, c, v):
    """Three closed steel boxes. torch 0..3: a light that searches one after the other. one 0..1: the first comes to the middle, the others go."""
    one = ease(0, 1, v["one"]); T_ = v["torch"]
    for i, W in enumerate(m.l):
        f = ease(.25 * i, .25 * i + .4, v["g"]); x = -4.45 + 4.45 * i + (4.45 * one if i == 0 else 0.); y = .15 + 1.2 * (1 - f) + .35 * one; f *= 1. if i == 0 else 1 - clip(2.5 * one)
        if f < .01: continue
        glow(c, x, y, 3.2, "#B9C0D0", .20 * f); shade(c, 0, y - 1.7, 0, y + 1.7, [(0, "#3B4254", f), (.5, "#7B859B", f), (1, "#59627A", f)]); c.rectangle(x - 2.02, y - 1.7, 4.04, 3.4); c.fill(); box(c, x, y, 4.04, 3.4, .06, "#000000", 0.01, "#AEB7C9", .05); [disc(c, x + sx * 1.82, y + sy * 1.5, .07, "#D3DAE8", f) for sx in (-1, 1) for sy in (-1, 1)]; s = (m.time * .35 + .2 * i) % 2.4; c.save(); c.rectangle(x - 2.0, y - 1.68, 4.0, 3.36); c.clip(); poly(c, [(x - 3 + 3 * s, y - 1.7), (x - 2.6 + 3 * s, y - 1.7), (x - 1.8 + 3 * s, y + 1.7), (x - 2.2 + 3 * s, y + 1.7)], "#FFFFFF", .13 * f); c.restore(); 0 < T_ < 3 and (c.save(), c.rectangle(x - 2.0, y - 1.68, 4.0, 3.36), c.clip(), glow(c, -6.9 + 4.6 * T_, .15 + .8 * np.sin(4.2 * T_), 2.3, "#FFF6DF", 1.), c.restore()); W.draw(c, x, y, min(1., 3.6 / W.w), f)


class Bars(Painted):
    """Bugs repaired, of a hundred. Two teams, each with its own model. g0..g4: how far each bar has grown. two 0..1: from the first pair, large, to all five."""
    X = (-5.45, -3.0, .55, 3.0, 5.45); CAP = ("one grade", "Tsinghua critic", "one grade", "Tsinghua critic", "own critic"); V = (27.0, 29.8, 65.4, 63.6, 67.4); C = ("#8A93A8", "#F5F5F5", "#8A93A8", "#F5F5F5", "#F5F5F5")
    def __init__(self, **v): self.n = [Word(f"{q:.1f}", 58) for q in self.V]; self.cp = [[Word(w, 42, INK) for w in s.rsplit(" ", 1)] for s in self.CAP]; super().__init__(Bars.paint, -4, **(dict(two=0., g0=0., g1=0., g2=0., g3=0., g4=0.) | v))
    def paint(self, c, v):
        two = ease(0, 1, v["two"]); F = -1.4 - .35 * two
        for i, x in enumerate(self.X):
            f = v[f"g{i}"]; big_ = 1 - two if i < 2 else 0.; x = x + ((-2.4, 2.4)[i] - x) * big_ if i < 2 else x; U = .052 + .046 * big_; k = 1 + .35 * big_
            if f > .01: h = self.V[i] * U * f; glow(c, x, F + h, 1.3, "#FFFFFF", .22 * f * (1 + .3 * np.sin(2 * self.time + i))); box(c, x, F + h / 2, 1.9 * k, h, .05, self.C[i], 1.); self.n[i].draw(c, x, F + h + .42 * k, k, clip(3 * f - 2)); [W.draw(c, x, F - .48 * k - .62 * k * j, k * min(1., 2.3 / W.w), clip(2.5 * f)) for j, W in enumerate(self.cp[i])]
        stroke(c, [(-6.6 + 1.9 * (1 - two), F), (-1.85 + 6.55 * (1 - two), F)], .05, EDGE); stroke(c, [(-.6, F), (6.6, F)], .05, EDGE, max(v["g2"], v["g3"]))


class Labs(S):
    T, sid = T, "s05_labs"
    def construct(self):
        B = Long(a=0., coin=1.); il = tag("illustration: an invented run"); name = lambda s: typed([s], -6.5, 3.0, 60, 0, INK, "BOLD").set_z_index(22); self.add(B)
        a = name("DeepSeek"); s1 = src("DeepSeek-V4, April 2026, p. 28 · my reading"); self.play(B.to("a", 1), FadeIn(il), FadeIn(a), FadeIn(s1), run_time=.35); self.on("a1", "one", d=-.3); self.play(B.to("wash", 1., rate_func=linear), run_time=1.4)
        a2 = name("Nvidia"); s2 = src("Nvidia, Nemotron 3 Ultra, June 2026, p. 22"); self.on("a1", "nvidia", d=-.3); self.out(a, s1, t=.2); self.go(FadeIn(a2), FadeIn(s2), B.to("wash", .93), t=.3); self.play(B.to("wash", 1.), run_time=.6); Q = quote(["The final reward “can sometimes", "wrongly reward or penalize”"], "Nvidia, June 2026", y=.3, size=52, w=12.4); self.on("a1", "can", d=-.45); self.play(FadeIn(Q, shift=UP * .3), run_time=.35); self.on("a1", "only", d=-.2); self.play(FadeOut(Q), B.to("wash", 0.), run_time=.4); B.v["scan"].set_value(0.); sp = Painted(self.spot, layer=-3, a=0., p=0.); sp.B = B; self.add(sp); self.play(sp.to("a", 1.), run_time=.2); self.on("a1", "mark", d=-.3); self.play(sp.to("p", 1.), run_time=.6)
        # ---- a hint, pinned to one step
        a3 = name("Cursor"); s3 = src("Cursor, Composer 2.5, May 2026"); self.on("b1", d=-.3); self.out(a2, s2, sp, t=.25); self.go(FadeIn(a3), FadeIn(s3), t=.25); self.on("b1", "place", d=-.2); self.play(B.to("bad", 1.), run_time=.3); self.on("b1", "slip", d=-.1); self.play(B.to("pin", 1.), run_time=.7); self.on("b1", "unprompted", d=-.2); self.play(B.to("pin", 0.), run_time=.5)
        a4 = name("Tsinghua University"); s4 = src("Hou et al. 2026, Single-Rollout Asynchronous Optimization"); self.on("b1", "and", 2, d=-.1); self.out(a3, s3, t=.25); self.go(FadeIn(a4), FadeIn(s4), B.to("x1", 4.3), B.to("coin", 0.), B.to("bad", 0.), t=.4); self.play(B.to("tow", 1.), run_time=.5); self.play(B.to("scan", 1., rate_func=linear), run_time=2.0)
        # ---- one comparison
        self.on("c1", d=-.35); G = Bars(a=0., g1=.45); hd = big("real bugs repaired, of 100", 0, 3.3, 56, SOFT); s5 = src("Hou et al. 2026, Table 2 · SWE-bench Verified"); self.swap([B, a4, s4, il], [G, hd, s5], t=.4)
        self.play(G.to("g1", 1.), run_time=.6); self.on("c1", "against", d=-.2); self.play(G.to("g0", 1.), run_time=.6)
        self.on("c2", d=-.1); s6 = src("AllSpark Team 2026, PACT, Table 2 · another model"); self.out(s5, t=.2); self.go(FadeIn(s6), G.to("two", 1.), t=.5); self.on("c2", "tried", d=-.2); self.play(G.to("g3", 1., rate_func=linear), run_time=self.left("c2", "out", d=.2)); self.on("c2", "single", d=-.2); self.play(G.to("g2", 1.), run_time=.6); self.on("c2", "own", d=-.1); self.play(G.to("g4", 1.), run_time=.8)
        self.on("c3", "each", d=-.2); r = VGroup(*[RoundedRectangle(width=2.35, height=h, corner_radius=.12, stroke_color=GOLD, stroke_width=7).move_to([x, y, 0]) for x, h, y in ((-3.0, 2.43, -.60), (5.45, 4.39, .38))]).set_z_index(9); self.play(Create(r), run_time=.7)
        # ---- three closed boxes
        self.on("d1", d=-.35); X = Painted(boxes, layer=-4, a=0., g=0., torch=0., one=0.); X.l = [Word(s, 58) for s in ("Anthropic", "Google", "OpenAI")]; self.swap([G, hd, s6, r], [X], t=.35); self.play(X.to("g", 1., rate_func=linear), run_time=.9); h = VGroup(big("how they share out credit:", 0, 3.1, 46, SOFT)); self.go(FadeIn(h), t=.3); n = big("not stated in the reports we searched, December 2026", 0, -2.35, 44); self.on("d1", "couldnt", d=-.2); self.go(FadeIn(n)); self.play(X.to("torch", 3., rate_func=linear), run_time=self.left("d1", "one", d=-.45)); self.on("d1", "one", d=-.35); self.out(h, n, t=.25); m = big("this series is made with an Anthropic model", 0, -2.45, 54); self.play(X.to("one", 1.), run_time=.7); self.go(FadeIn(m)); self.close(END)
    @staticmethod
    def spot(m, c, v):
        B = m.B; x = B["x0"] + 150.5 * (B["x1"] - B["x0"]) / 240; y = B.F + B.q[150] * B.tall; p = ease(0, 1, v["p"]); glow(c, x, y, 1.0 + .5 * p, WRONG, .8); c.new_path(); ink(c, WRONG, 1.); c.set_line_width(.08); c.arc(x, y, .5 - .1 * p, 0, 7); c.stroke(); m.w = getattr(m, "w", None); rect(c, x, (y + B.F) / 2, .14, y - B.F, WRONG, p)
