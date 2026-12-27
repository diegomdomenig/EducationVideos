"""5.7, scene 2: a win pays 27 coins, and every position has a value."""
from kit import *

T = dict(a1=0.5, b1=11.0, c1=18.5, d1=27.2)
END = 41.4
MUSIC = [(0, .4), (11, .6), (18.4, .4), (24.1, .1), (27.2, .7), (38.5, .4)]


class Worth(VoiceScene):
    T, sid = T, "s02_coins"
    def construct(self):
        one = Painted(lambda m, c, v: (glow(c, 0, .4, 4.2, COIN, .35 * v["a"]), coin(c, 0, .4, 2.0, v["a"])), live=False, a=1.); s = label("1", 0, -.45, 170, PENCIL, "BOLD").set_z_index(7); p = label("a win", 0, -2.8, 64, INK, "BOLD"); self.play(FadeIn(one), FadeIn(s), FadeIn(p), run_time=.4)
        L0 = layout(UNIFORM); pile = grid(4.75, -1.95, 9, .40); leaves = [(x, 1.95) for x in L0["leaf"]]; C = Coins([([(0, .4)] * 27, .3), (grid(0, .5, 9, 1.28), .58), (pile, .185), (leaves, .185)])
        self.on("a1", "cut", d=-.2); self.add(C); self.play(FadeOut(one), FadeOut(s), C.to("at", 1.), run_time=1.1); n = label("27 coins", 0, -2.8, 64, COIN, "BOLD"); self.on("a1", "27", d=-.1); self.play(FadeOut(p), FadeIn(n), run_time=.3)
        self.on("a1", "every", d=-.3); t = Tree(gold=1., a=0.); L = t.labels(); self.add(t); self.play(C.to("at", 2.), FadeOut(n), t.to("a", 1.), *[FadeIn(m) for m in L], run_time=1.1)
        self.on("a1", "blindly", d=-1.4); r = np.random.default_rng(4); [t.shoot(t.time + .28 * k, .9, int(j)) for k, j in enumerate(r.permutation(27)[:9])]
        self.until(self.T["b1"] - .1); a = plate("every path once", -4.45, -2.0, 44); self.go(FadeIn(a), t=.3); span = 3.0; [t.shoot(t.time + span * j / 27, .7, j) for j in range(27)]; self.on("b1", "coins", d=.1); self.play(Indicate(L[0][WIN], color=COIN, scale_factor=1.25), run_time=.5)
        self.on("b1", "before", d=-.2); self.play(C.to("at", 3.), t.to("leaves", 0.), run_time=1.3); self.on("b1", "1", d=-.3); st = plate("start: 1 coin", 4.45, -2.0, 50, COIN); self.play(FadeOut(a), FadeIn(st, scale=.9), run_time=.35)
        # ---- after 5 x 3
        self.until(self.T["c1"] - .1); F = Fork(a=0.); K = fork_tiles(); self.add(F); self.play(*[FadeOut(m) for m in (*L, st)], t.to("a", 0.), C.to("a", 0.), F.to("a", 1.), FadeIn(K), run_time=.5); self.remove(t, C)
        [F.shoot(F.time + .2 + 1.15 * k, 1.5, j) for k, j in enumerate((1, 0, 2, 2, 1, 0, 1))]; q = label("worth ?", 4.3, -3.1, 92, COIN, "BOLD"); self.on("c1", "worth", d=-.2); self.go(FadeIn(q, scale=.8), t=.35)
        # ---- 27, 0, 0 level out
        self.until(self.T["d1"] - .1); F.shots = []; spread = [g for x in (-4.7, 0, 4.7) for g in grid(x, 2.85, 3, .54, 9)]; D = Coins([([(-4.7 + .05 * (k % 5 - 2), 4.6 + .28 * k) for k in range(27)], .26), (grid(-4.45, 2.85, 9, .53), .25), (spread, .26)]); self.add(D); self.play(D.to("at", 1.), FadeOut(q), run_time=1.3)
        z = VGroup(label("0", 0, 2.55, 110, SOFT, "BOLD"), label("0", 4.7, 2.55, 110, SOFT, "BOLD")).set_z_index(7); self.on("d1", "other", d=-.2); self.go(FadeIn(z), t=.3); self.on("d1", "worth", d=-.5); self.go(FadeOut(z), D.to("at", 2.), t=.5); nine = label("worth 9", 4.3, -3.1, 92, COIN, "BOLD"); self.on("d1", "9", d=-.25); self.go(FadeIn(nine, scale=.8), t=.3)
        # ---- all the others
        self.on("d1", "other", 1, d=-.3); t = Tree(gold=1., a=0.); L = t.labels(); V = value_plates(t); self.add(t); self.play(FadeOut(K), FadeOut(nine), D.to("a", 0.), F.to("a", 0.), t.to("a", 1.), FadeIn(L[0]), FadeIn(L[2]), *[FadeIn(p) for p in L[1]], run_time=.5); self.remove(F, D)
        self.play(LaggedStart(*[AnimationGroup(FadeOut(L[1][i]), FadeIn(V[i], scale=.8)) for i in range(9)], lag_ratio=.12), t.to("dim", .6), run_time=1.5); root = plate("start: 1", 4.4, -2.25, 60, COIN); self.go(FadeIn(root), t=.3)
        self.on("d1", "value", d=-.3); v = plate("value", -4.6, -2.25, 76, COIN); self.go(FadeIn(v, scale=.9), t=.35); [t.shoot(t.time + .4 * k, 1.1, j) for k, j in enumerate((14, 6, 20, 2, 25, 7))]; self.finish(END)
