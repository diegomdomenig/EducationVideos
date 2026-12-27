"""5.7, scene 6: a critic that is wrong about the middle. It changes how the credit is shared, not how much there is."""
from kit import *

T = dict(a1=0.5, b1=14.1, c1=26.9, d1=36.0)
END = 45.7
MUSIC = [(0, .4), (14, .5), (23.4, .1), (26.8, .9), (36, .6)]
OTHERS = ["5 + 3", "5 − 3", "7 + 3", "7 − 3", "7 × 3", "7 + 5", "7 − 5", "7 × 5"]


class Bad(VoiceScene):
    T, sid = T, "s06_bad"
    def construct(self):
        F = Fork(); K = fork_tiles(); C = Painted(lambda m, c, v: [coin(c, 2.35 + .53 * (k % 5), -2.35 - .58 * (k // 5), .245, v["a"] * float(np.clip(v["p"] - k, 0, 1))) for k in range(9)], live=False, a=1., p=9.); s = label("critic says", -4.2, -2.6, 52, COIN, "BOLD"); n = label("9", -4.2, -3.5, 76, COIN, "BOLD"); self.play(FadeIn(F), FadeIn(K), FadeIn(C), FadeIn(s), FadeIn(n), run_time=.4)
        self.on("a1", "lucky", d=-.4); lu = plate("our run: miss, win, miss", 0, 3.25, 44, INK); self.go(FadeIn(lu), t=.3); self.on("a1", "suppose", d=-.2); wi = plate("what if", -2.2, 3.2, 54, COIN); self.play(FadeOut(lu), FadeOut(n), C.to("p", 0.), run_time=.25); self.go(FadeIn(wi), t=.25); un = label("?", -4.2, -3.5, 76, COIN, "BOLD"); self.go(FadeIn(un), t=.2)
        self.on("a1", "3", d=-.3); q0 = F.time
        for k, j in enumerate((1, 2, 1)): F.shoot(q0 + .95 * k, .85, j)
        self.on("a1", "happens", d=-.1); p = plate("3 times in 10", 4.55, -3.05, 48, INK); self.go(FadeIn(p), t=.3); self.on("a1", "worthless", d=-.35); z = label("0", -4.2, -3.5, 76, WRONG, "BOLD"); self.remove(un); self.go(FadeIn(z, scale=.7), t=.35)
        # ---- the winning game, watched by it
        self.until(self.T["b1"] - .1); G = Flight(a=0.); self.add(G); self.play(*[FadeOut(m) for m in (F, K, C, s, z, p, wi)], G.to("a", 1.), FadeIn(G.text), run_time=.5); self.on("b1", "critic", d=-.2); cr = plate("the critic’s numbers", -3.75, 3.05, 42, COIN); self.play(FadeIn(cr), G.to("cr", 0.), run_time=.4)
        self.on("b1", "right", d=-.2); ok = Painted(lambda m, c, v: tick(c, -2.9, -3.38, .25, v["o"], .10), live=False, o=1.); self.play(FadeIn(ok), run_time=.3); self.on("b1", "wrong", d=-.2); no = Painted(lambda m, c, v: cross(c, .90, -3.38, .22, v["o"], .10), live=False, o=1.); self.play(FadeIn(no), G.to("v1", 0.), run_time=.8)
        self.on("b1", "what", d=-.2); q = VGroup(label("?", 0, G.y(1) + .3, 100, COIN, "BOLD"), label("?", 3.75, G.y(27) + .2, 80, COIN, "BOLD")); self.go(FadeIn(q, scale=.7), t=.35); self.wait(.4); [self.go(Indicate(m, color=INK), t=.8) for m in q]
        self.until(self.T["c1"] - .1); G.set(c2=0.); self.play(FadeOut(q[0]), G.to("cr", 1.), run_time=.5); self.on("c1", "minus", d=.4); self.play(FadeOut(q[1]), G.to("c2", 1.), run_time=.5)
        self.on("c1", "exactly", d=-.2); g = VGroup(*[VGroup(label(o, -5.85 + 2.2 * (k % 4), 2.02 - 1.72 * (k // 4), 54, INK), label("−1", -5.85 + 2.2 * (k % 4), 1.10 - 1.72 * (k // 4), 74, WRONG, "BOLD")) for k, o in enumerate(OTHERS)]); self.play(FadeOut(cr), LaggedStart(*[FadeIn(m) for m in g], lag_ratio=.12), run_time=1.0); hd = label("the 8 hopeless openings", -2.55, 3.05, 50, SOFT); self.go(FadeIn(hd), t=.3)
        self.on("c1", "best", d=-.2); self.go(Indicate(G.creds[0], color=INK, scale_factor=1.2), t=.8); self.on("c1", "worst", d=-.4); self.go(*[Indicate(m[1], color=INK) for m in g], t=.7)
        # ---- the sum
        self.on("d1", "sum", d=-.4); su = plate("sum: 26", -3.6, 2.85, 84, INK); self.play(FadeOut(g), FadeOut(hd), FadeOut(no), FadeOut(ok), FadeIn(su), run_time=.4)
        self.on("d1", "wherever", d=-.4)
        for v, r in ((15., 1.0), (4., .9), (21., 1.1)): self.play(G.to("v1", v), run_time=r); self.wait(.15)
        self.on("d1", "messed", d=-.3); self.play(G.to("v1", 0.), Indicate(su[1], color=COIN, scale_factor=1.08), run_time=1.1); self.finish(END)
