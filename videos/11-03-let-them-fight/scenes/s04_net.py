"""11.3, scene 4: the net is let go."""
from kit import *

T = dict(a1=0.4, b1=15.4, c1=30.8)
END = 42.9
MUSIC = [(0, .45), (15, .5), (22.5, .3), (23.8, .9), (29, .7), (36, .55), (43, .4)]


class Pair(Pic):
    """Two models on one spring. gap: how far apart. w: votes that have run in, thick: the spring's strength. share: votes for the left one. more: a stream of votes into the spring."""
    base = dict(dim=.15, gap=8., w=0., thick=1., share=.5, more=0.)
    def draw(self, g, v, t):
        y = -1.35; h = v["gap"] / 2; R = 1.72; k = v["thick"]; hum = .05 * math.sin(t * 9); coil(g, (-h + R * .93, y), (h - R * .93, y + hum), 9, .78 + .14 * (k - 1), .13 * k, mixc(C["brass"], C["gold"], .4 * (k - 1)), 1, .30 + .3 * (k - 1), 18)
        for s, c in ((-1, "jade"), (1, "violet")): orb(g, s * h, y, R, C[c], 1, .35)
        n = 60
        for i in range(n):
            f = CL(v["w"] * 1.5 - i / n * .5); right = (i * .618) % 1 >= v["share"]
            if f <= 0: continue
            z = sum(1 for z in range(i) if ((z * .618) % 1 >= v["share"]) == right); s = 1 if right else -1; x, yy = s * h + ((z % 8) - 3.5) * .43, y + R + .30 + (z // 8) * .43; e = f * f * (3 - 2 * f); token(g, x, yy + (1 - e) * 6, .20, None, min(1, 3 * f), .5)
        if v["more"] > .01:
            for i in range(34): u = (t * .9 + i / 34) % 1; x = (((i * .618) % 1) - .5) * 2 * (h - 1.2); token(g, x, 4.2 + (y + .5 - 4.2) * u * u, .19, None, v["more"] * (1 - sm(.85, 1, u)), .8)


class NetScene(Sc):
    sid, T = "s04", T
    def construct(self):
        self.at("hall"); m = Pair(gap=9.6, start=HAND); self.add(m, tag()); self.play(m.to("gap", 8.4, rate_func=there_and_back), run_time=2.2); self.on("a1", "spring", d=-.4); w = plate("a spring", 0, 1.6, 84, INK); self.play(FadeIn(w), run_time=.3); self.play(m.to("gap", 7.2, rate_func=there_and_back), run_time=1.3); self.on("a1", "votes", d=-.4); self.play(FadeOut(w), m.to("w", 1), run_time=1.6, rate_func=linear)
        S_ = lambda *q: [follow(label(s, 0, 0, 120, INK, "BOLD"), lambda k=k: (k * m["gap"] / 2, -1.35)).set_z_index(5) for s, k in q]
        self.on("a1", "out", d=-.2); L = S_(("30", -1), ("30", 1)); self.play(*[FadeIn(o) for o in L], run_time=.3); self.on("a1", "close", d=-.3); self.play(m.to("gap", 4.7, rate_func=springy), run_time=1.3); m.set(gap=4.7)
        self.until(T["a1"] + 11.2); self.play(*[FadeOut(o) for o in L], m.to("w", 0), run_time=.4); m.set(share=.085); L = S_(("5", -1), ("55", 1)); self.play(m.to("w", 1), run_time=.9, rate_func=linear); self.play(*[FadeIn(o) for o in L], run_time=.2); self.play(m.to("gap", 9.9, rate_func=springy), run_time=1.2); m.set(gap=9.9)
        self.until(T["b1"]); self.play(*[FadeOut(o) for o in L], m.to("w", 0), run_time=.3); self.play(m.to("more", 1), m.to("thick", 1.8), run_time=1.6); self.until(T["b1"] + 2.7)
        n = Net(zoom=1., pa=8., pb=11.); q = numbers(n); self.show(n, tag(), q); self.until(T["b1"] + 3.6); self.play(n.to("zoom", 0), run_time=1.1); c1 = plate("30 springs", 4.8, 3.2, 50, INK, BRASS); self.on("b1", "30", d=-.2); self.play(FadeIn(c1), run_time=.3); self.until(T["b1"] + 7.6); self.play(FadeOut(c1), run_time=.25)
        self.until(T["b1"] + 8.75); self.play(n.to("go", 1), run_time=6.5, rate_func=linear)
        self.on("c1", "every", d=-.1); n.set(pa=6., pb=10.); i, j, w, k = next(e for e in MET if e[:2] == [6, 10]); far = [round(400 * math.log10(w / (k - w))), round(PLACE[i] - PLACE[j])]; self.play(n.to("stress", 1), n.to("zoom", 1), run_time=.8)
        L = VGroup(plate(f"wanted: {far[0]} points apart", 0, -2.1, 44, INK), plate(f"got: {far[1]} points", 0, -3.3, 44, GOLD, GOLD)); self.play(FadeIn(L[0]), run_time=.25); self.on("c1", "because", d=-.1); self.play(FadeIn(L[1]), run_time=.25); self.on("c1", "but", d=-.1); self.play(FadeOut(L), n.to("zoom", 0), run_time=.9); self.on("c1", "balance", d=-.2); ax = VGroup(label("weaker", -4.3, -3.74, 38, CREAM), label("stronger", 5.6, -3.74, 38, CREAM)); self.play(n.to("axis", 1), FadeIn(ax), n.to("stress", 0), run_time=.5)
        self.on("c1", "ranking", d=-.5); self.play(n.to("drop", 1), LaggedStart(*[Indicate(q[i], 1.4, WARM) for i in np.argsort(-PLACE)], lag_ratio=.05), run_time=1.0); self.on("c1", "thirty", d=-.1); cc = plate("36 pairs never met", -4.55, 3.4, 34, WARM, BRASS); self.play(n.to("drop", 0), n.to("springs", .16), n.to("dashes", 1), FadeIn(cc), run_time=1.4); self.on("c1", "expect", d=0); self.play(bump(q[2], 1.5), bump(q[9], 1.5), run_time=.9); self.until(END - .3); self.play(FadeOut(cc), FadeOut(ax), run_time=.25); self.until(END)
