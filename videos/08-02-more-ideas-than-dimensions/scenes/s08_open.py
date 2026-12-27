"""8.2, scene 8: what is still open, and the blue arrow alone. The quotation is from the end of Elhage et al. 2022."""
from kit import *

T = dict(a1=0.4, b1=14.4)
END = 30.4
MUSIC = [(0, .5), (6, .5), (13, .5), (22, .25), (26, .3), (27.5, .9), (30, .5)]


def ending(top, *names, size=84): return VGroup(label(top, 0, 1.75, 44, SOFT), *[label(s, 0, .45 - 1.2 * k, size, INK, "BOLD") for k, s in enumerate(names)]).set_z_index(25)


class Open(VoiceScene):
    T, sid = T, "s08_open"
    def construct(self):
        W = Wheel(x=0., y=0., R=3.35, wide=1., ring=1., slow=-9.); so = source("Elhage et al. 2022"); self.go(FadeIn(W), FadeIn(so), t=.35); self.on("a1", "team", d=-.3); self.play(W.to("x", -2.95), run_time=1.1); self.on("a1", "shapes", d=-.3); self.play(W.to("arc", 1.), run_time=.7); Q = [big(s, 3.95, y, 96, GOLD) for s, y in (("“too", 2.0), ("elegant", .55), ("to be", -.9), ("true”", -2.35))]
        for q, w in zip(Q, ("too", "elegant", "to", "true")): self.on("a1", w, d=-.2); self.go(FadeIn(q, shift=UP * .2), t=.25)
        self.on("a1", "real", d=-.5); self.play(*[FadeOut(q) for q in Q], FadeOut(so), W.to("arc", 0.), run_time=.3)
        # ---- in a real model it isn't so neat
        off = (13, -21, 17, -9, 24); self.play(W.to("x", 0.), W.to("R", 3.6), W.to("ring", 0.), *W.lay(angles=[W[f"a{i}"] + d for i, d in enumerate(off)]), run_time=.9); self.on("a1", "matter", d=-.2); self.play(*W.lay(L=[.62, 1.04, .42, .90, .32]), run_time=.9); pr = (1, 0, 2); self.on("a1", "turn", d=-.3); self.play(*[W.to(f"lit{i}", 1.) for i in pr], run_time=.4); s = sum(W[f"l{i}"] * np.exp(1j * np.radians(W[f"a{i}"])) for i in pr); W.set(b=1.); self.play(W.to("bx", float(s.real)), W.to("by", float(s.imag)), W.to("R", 2.8), run_time=.7); self.until(self.T["b1"] - .35)
        # ---- the wheel we made ourselves, and then without its arrows
        W.still(); self.play(*[W.to(f"lit{i}", 0.) for i in pr], *W.lay(angles=[90. - 72 * i for i in range(5)], L=[1] * 5), W.to("turn", 0.), W.to("ring", 1.), W.to("R", 2.95), W.to("y", -.1), W.to("bx", 0.), W.to("by", 0.), run_time=.7); W.set(b=0., spin=0.); N = [W.called(i, 54) for i in range(5)]; self.play(*[FadeIn(n) for n in N], run_time=.3)
        for i in range(5): self.play(W.to(f"lit{i}", 1.), run_time=.13)
        self.play(*[W.to(f"lit{i}", 0.) for i in range(5)], run_time=.4); W.set(slow=-6., t0=W.time); self.on("b1", "real", d=-.6); W.set(b=1.); self.play(W.to("bx", .55), W.to("by", .50), run_time=.7); self.on("b1", "nobody", d=-.1); self.play(*[FadeOut(n) for n in N], W.to("ring", 0.), W.to("R", 3.55), W.to("y", 0.), run_time=.5)
        for i in (3, 1, 4): self.play(W.to(f"o{i}", 0.), run_time=.32)
        self.on("b1", "how", d=-.1)
        for i in (0, 2): self.play(W.to(f"o{i}", 0.), run_time=.32)
        self.on("b1", "all", d=-.2)
        for x, y, t in ((.90, -.35, 1.3), (-.40, .90, 1.5), (.75, .70, 1.4)): self.play(W.to("bx", x), W.to("by", y), run_time=t)
        self.play(W.to("bx", .45), W.to("by", .92), run_time=max(.3, self.T["b1"] + 13.0 - self.renderer.time)); e = ending("Next:", "Un-mixing a Mind"); self.play(FadeOut(W), run_time=.3); self.go(FadeIn(e), t=.35); self.finish(END)
