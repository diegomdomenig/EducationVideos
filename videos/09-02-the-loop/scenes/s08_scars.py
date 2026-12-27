"""9.2, scene 8: the shot to remember. Thirty-seven strands without a slip, and twenty-four with a golden scar."""
from kit import *

T = dict(a1=0.5, a2=7.6, a3=12.4, b1=21.1, b2=23.8, c1=32.2, d1=37.2, d2=42.3)
END = 50.0
MUSIC = [(0, .3), (12, .4), (15, 1.), (24, .8), (33, .4), (40, .6)]
P2 = places(DEAD2, SCAR.astype(int)); X0, X1 = -6.55, 3.6
def scars(m, c, v):
    a = v["a"]; strands(m, c, v, DEAD2, events=EVENTS, place=P2); n = int(v["n"] + 1e-6); left = int((DEAD2 > n).sum()); write(c, str(left), 5.3, 1.45, 1.25 if left < 100 else .92, GOLD, a * v["num"]); write(c, str(n), 5.3, -1.35, .85, SOFT, a * v["num"])
    if v["old"] > .01: N = np.linspace(0, 100, 80); L = [(X0 + (X1 - X0) * (100 * .99 ** k - .5) / 99, 3.05 - 6.1 * k / 100) for k in N]; dashed(c, L, .07, INK, .9 * a * v["old"], (.2, .16))
def rates(m, c, v):
    """A hundred steps, one of them a slip; and two slips, one of them mended."""
    a = v["a"]
    for i in range(100):
        S = 1.6 * (1 + .012 * np.sin(1.1 * m.time)); x, y = -3.35 + (i % 10 - 4.5) * .42 * S, .10 - (i // 10 - 4.5) * .42 * S; s = i == 46; at = v["in_"] * 104 - i; on = clip01(at); new = float(np.exp(-max(0, at) / 5)) if at > 0 else 0.; wave = max(0., np.sin(2.4 * m.time - .55 * (i % 10) - .4 * (i // 10))) ** 6; r = .15 * S * (1 + .45 * new + .16 * wave); new > .05 and glow(c, x, y, .8, WARM, .5 * new * a); at < 1 and disc(c, x, y, .05 * S, "#59617A", a); s and glow(c, x, y, .8, RED, .8 * v["slip"] * a); disc(c, x, y, r, blend(INK, RED, v["slip"] if s else 0), a * on * (1 if s else 1 - (.45 - .30 * wave) * v["slip"]))
    for k, s in enumerate((-1, 1)):
        o = a * clip01(v["fix"] * 2 - k * .5); x = 3.5 + 1.55 * s
        if o > .01: g = v["mend"] if k == 0 else 0.; col = "#%02x%02x%02x" % tuple(int(255 * z) for z in blend(RED, GOLD, g)); glow(c, x, .35, 2.3 + .12 * np.sin(2 * m.time + k), col, .6 * o); disc(c, x, .35, 1.25, blend(RED, GOLD, g), o); g > .01 and tick(c, x, .35, .55, o * g, .18, "#6E5117"); k == 1 and v["mend"] > .01 and cross(c, x, .35, .34, 0.); k == 1 and [stroke(c, [(x - .42, .35 - z * .42), (x + .42, .35 + z * .42)], .18, "#4A0D15", o * v["mend"]) for z in (-1, 1)]


class Scars(VoiceScene):
    T, sid = T, "s08_scars"
    def construct(self):
        Q = Painted(rates, a=1., in_=0., slip=0., fix=0., mend=0.); il = tag("illustration, our number"); self.add(Q); t0 = big("100 steps", 3.5, .3, 96); self.play(Q.to("in_", 1., rate_func=linear), LaggedStart(FadeIn(il), FadeIn(t0), lag_ratio=.3), run_time=2.4); self.on("a1", "slips", d=-.3); t1 = big("slips: 1 in 100", 3.5, 2.6, 62, "#FFB3BB"); self.play(Q.to("slip", 1.), FadeIn(t1), run_time=.5); self.on("a1", "some", d=-.2); self.go(FadeOut(t0), t=.2); self.play(Q.to("fix", 1.5), run_time=.5); self.on("a2", "pick", d=-.3); t3 = big("our number", 3.5, -2.95, 52, SOFT); self.go(FadeIn(t3)); self.on("a2", "half", d=-.3); t2 = big("repaired: half", 3.5, -1.85, 62, GOLD); self.play(Q.to("mend", 1.), FadeIn(t2), run_time=.5)
        # ---- how many are alive?
        self.on("a3", d=-.15); self.play(*[FadeOut(q) for q in (Q, t1, t2, t3)], run_time=.25); self.remove(Q); S = Painted(scars, a=1., n=0., sort=0., old=0., num=1.); l1, l2 = label("runs on track", 5.3, .28, 35, SOFT), label("steps", 5.3, -2.32, 42, SOFT); self.add(S); self.play(FadeIn(S), FadeIn(l1), FadeIn(l2), run_time=.35); self.play(S.to("n", 100., rate_func=rate_functions.ease_out_quart), run_time=self.T["b1"] - self.renderer.time - 1.2); self.until(self.T["b1"] - .1)
        # ---- 37 and 24
        self.on("b1", "instead", d=-.3); self.play(S.to("old", 1.), run_time=.6); self.on("b2", d=-.3); self.play(S.to("old", 0.), S.to("sort", 1.), S.to("num", 0.), FadeOut(l1), FadeOut(l2), run_time=1.0); gap = (X1 - X0) / 99
        def under(i, j, s, t, col): x0, x1 = X0 + i * gap - .04, X0 + j * gap + .04; return VGroup(Line([x0, -3.22, 0], [x1, -3.22, 0], color=col, stroke_width=8)), VGroup(big(s, 5.3, t, 110, col))
        a1, n1 = under(0, 36, "37", 2.2, INK); s1 = label("never slipped", 5.3, 1.02, 35, INK); self.play(FadeIn(a1), FadeIn(n1), FadeIn(s1), run_time=.4); self.on("b2", "24", d=-.3); a2, n2 = under(37, 60, "24", -.25, GOLD); s2 = label("repaired", 5.3, -1.43, 38, GOLD); self.play(FadeIn(a2), FadeIn(n2), FadeIn(s2), run_time=.4); self.on("b2", "first", d=-.2); self.play(S.to("old", 1.), run_time=.9)
        self.on("c1", "only", d=-.2); cap = plate("it finds out it was wrong", 3.35, -2.55, 38, GOLD); self.go(FadeIn(cap))
        # ---- and it all hangs on somebody complaining
        self.on("d1", d=-.25); self.play(*[FadeOut(q) for q in (S, il, a1, n1, s1, a2, n2, s2, cap)], run_time=.3); self.remove(S); N = Night(["  NIGHT TRAIN  ", "  22:50-00:25  "], cols=15, w=12.4, y=1.85, wet=.7); self.add(N); C = VGroup(plate("test: Night Train, 95 min", 0, -1.15, 62), plate("test: The Long Winter, 200 min", 0, -2.75, 62)); self.play(FadeIn(N), FadeIn(C), run_time=.35); self.on("d1", "only", d=-.2); self.play(C[1].animate.shift(DOWN * 1.2).set_opacity(0), run_time=.7); self.remove(C[1]); self.on("d2", "passed", d=-.3); ok = plate("OK", -2.0, -2.75, 72, OK, OK); self.go(FadeIn(ok)); self.on("d2", "done", d=-.3); dn = plate("done", 2.0, -2.75, 72, INK, INK); self.go(FadeIn(dn))
        self.on("d2", "film", d=-.45); N.write(["THE LONG WINTER", "  22:50-26:10  "]); self.play(FadeOut(C[0]), FadeOut(ok), FadeOut(dn), run_time=.2); self.play(N.to("y", .55), N.to("wet", 1.), N.to("flip", 1., rate_func=linear), run_time=1.1); self.on("d2", "2610", d=-.1); self.go(N.to("hot", 1.)); self.finish(END)
