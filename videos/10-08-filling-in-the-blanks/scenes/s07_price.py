"""10.8, scene 7: the price. Twenty tests from Table 3 of the DiffusionGemma report (arXiv:2608.00146), with thinking; the ratios with company on board: its Figure 12. The average of the gaps is our sum (data/clash.json has the race, FACTS.md the sum)."""
from kit import *

T = dict(a1=0.4, b1=9.9, c1=23.7, d1=30.2, e1=37.2)
END = 55.8
MUSIC = [(0, .4), (8, .3), (19, .2), (23, .6), (34, .5), (48, .4)]
TESTS = [(69.1, 84.2, 88.3), (73.2, 79.8, 82.3), (69.1, 71.4, 77.1), (47.6, 59.1, 64.8), (96.3, 96.6, 96.7), (84.8, 87.9, 92.9), (81.5, 82.2, 86.3), (54.3, 63.3, 73.8), (67.4, 74.7, 81.0), (94.5, 98.2, 98.8), (46.0, 47.7, 50.2), (81.0, 86.3, 89.5), (97.4, 97.2, 98.7), (71.5, 75.4, 85.5), (69, 72, 76), (28.1, 33.8, 43.0), (77.6, 78.8, 82.6), (94.0, 96.2, 96.3), (80.6, 85.4, 87.2)]
assert abs(np.mean([c - a for a, b, c in TESTS]) - 8.84) < .01 and abs(np.mean([b - a for a, b, c in TESTS]) - 4.59) < .01
ROWS = sorted(TESTS + [(1429 / 20, 1569 / 20, 1718 / 20)], key=lambda q: q[0] - q[2]); LAST = len(ROWS) - 1


class Skyline(Canvas):
    """Twenty tests, the widest gap first. up: how many stand. hot: light on the gaps. only: just the first pair stays bright. small: just the last ones. back: the copy writing from left to right, in gold."""
    base = dict(up=0., hot=0., first=0., last=0., back=0.); Y, U, W = -2.85, .053, 13.4 / 20
    def draw(self, g, v, t):
        g.line([(-6.8, self.Y - .05), (6.8, self.Y - .05)], C["edge"], .05)
        for i, (a, b, c) in enumerate(ROWS):
            f = float(ease(0, 1, np.clip(v["up"] - i, 0, 1)))
            if f <= 0: continue
            x = -6.7 + i * self.W; o = 1 - .75 * max(v["first"] * (i != 0), v["last"] * (i < LAST - 0)); h = lambda p: self.Y + p * self.U * f; g.rect(x + .05, self.Y, x + self.W - .05, h(c), C["slate"], o, .05, .06); g.rect(x + .05, h(a), x + self.W - .05, h(c), C["red"], o * (.55 + .35 * v["hot"]), .3 + .5 * v["hot"], .05); g.rect(x + .05, self.Y, x + self.W - .05, h(a), C["cross"] * (.96 + .04 * np.sin(t * 2 + i)), o, .25, .06)
            if v["back"] > .01 and b > a: g.rect(x + .05, h(a), x + self.W - .05, h(a) + (h(b) - h(a)) * v["back"], C["gold"], o, .7, .05)


class Lead(Canvas):
    """People on board across (1, 2, 4 ... 32), and how many times as much the copy gets done. go: how far the line has come; the last stretch is dashed, because the report only says "around 32"."""
    base = dict(go=0., dash=0.); R = [4.11, 3.18, 2.38, 1.73, 1.35]; X0, DX, Y0, U = -5.6, 2.3, -3.0, 1.35
    @classmethod
    def at(q, i, r): return q.X0 + q.DX * i, q.Y0 + q.U * r
    def draw(self, g, v, t):
        n = v["go"]
        for i in range(6):
            f = float(np.clip(n - i + 1, 0, 1)) if i < 5 else v["dash"]; r = self.R[i] if i < 5 else 1.; x, y = self.at(i, r); y1 = self.Y0 + self.U
            if f > .02 and i < 5: g.rect(x - .62, self.Y0, x + .62, self.Y0 + self.U * min(1, r) * f, C["slate"], .9, .05, .06); g.rect(x - .62, y1, x + .62, y1 + (y - y1) * f, C["cross"] * (.93 + .03 * np.sin(t * 2 + i)), f, .3, .06)
            if f > .02 and i == 5: g.rect(x - .62, self.Y0, x + .62, self.Y0 + self.U, C["slate"], .35 * f, 0, .06, C["pale"], .04, .0); [g.line([(x + s * .62, self.Y0), (x + s * .62, y1)], C["pale"], .035, f, 0, dash=[.13, .11]) for s in (-1, 1)]
        g.line([(-6.7, self.Y0 + self.U), (6.75, self.Y0 + self.U)], C["gold"], .06, 1, .7); g.line([(-6.8, self.Y0 - .03), (6.8, self.Y0 - .03)], C["edge"], .04)
        if v["dash"] > .01: (xa, ya), (xb, yb) = self.at(4, 1.35), self.at(5, 1.); g.line([(xa + .7, ya - .06), (xa + .7 + (xb - .2 - xa - .7) * v["dash"], ya - .06 + (yb + .1 - ya) * v["dash"])], C["ink"], .07, 1, .5, dash=[.17, .14])


class Company(Canvas):
    """The tower. own: the share of the width that your words fill. others: strangers on board, up to 15."""
    base = dict(own=0., others=0.); BOX = (-6.7, -2.6, 6.7, 3.2)
    def draw(self, g, v, t):
        u = (t * .42) % 1.2; h = min(1., u); f = np.exp(-((h * 6 - np.arange(6) - .5) / .7) ** 2) * (u < 1.05); tower(g, self.BOX, t, 6, 1., (), 1., h * .999 if v["own"] > .02 else 0., 0, .4, f, span=max(.05, v["own"]))
        for k in range(12): river(g, -6.2 + k * .14, -2.95, -2.95 + 6.4 * h, .05, t, 1. if k == 0 and v["own"] < .02 else 0, k)


class PriceScene(Sc):
    sid, T = "s07", T
    def construct(self):
        m = Skyline(up=1.); s = src("Google DeepMind, DiffusionGemma, 2026, Table 3 · own model, own tests · Codeforces: rating divided by 20"); h = VGroup(says("the copy", -6.7, 3.3, 42, "#F2A65A"), says("what it lost", -3.9, 3.3, 42, "#FF7C88")); self.play(m.come(.25), FadeIn(s), FadeIn(h), run_time=.3); self.play(m.to("up", 20, rate_func=linear), run_time=self.left("a1", "tests", d=.2)); self.on("a1", "behind", d=-.1); self.play(m.to("hot", 1), run_time=.4); self.on("a1", "less", d=-.2); q = plate("0.4", 6.2, 3.25, 44, INK, WRONG); self.play(m.to("last", 1), FadeIn(q), run_time=.35); self.on("a1", "contest", d=-.3); p = plate("19", -4.9, 1.3, 64, INK, WRONG); self.play(FadeOut(q), m.to("last", 0), m.to("first", 1), run_time=.4); self.play(FadeIn(p), run_time=.25)
        # ---- the same copy, one word after another
        self.until(T["b1"] - .45); k = 4.55; b = Score((88.3, 69.1, 84.2), (-k, 0, k), 1.75); F = VGroup(b.foot(0, "the original"), b.foot(1, "the copy"), b.foot(2, "the copy, left to right", 32, GOLD)); s = src("AIME 2026 · Google DeepMind, DiffusionGemma, 2026, Table 3 · own model, own tests"); self.swap(b, F[0], F[1], s, grown(b, 0), grown(b, 1), t=.7); t0, t1 = b.top(0, "88%"), b.top(1, "69%"); self.play(FadeIn(t0), FadeIn(t1), run_time=.25); self.on("b1", "retraining", d=0); self.play(bump(F[1]), run_time=.8); self.on("b1", "left", d=-.2); self.play(FadeIn(F[2]), run_time=.35); self.on("b1", "same", 0, -.1); self.play(b.to("typed", 40, rate_func=linear), run_time=self.left("b1", "where", d=-.3)); self.play(b.to("typed", 0), run_time=.3); q = label("?", k, -.6, 170, GOLD); self.play(b.to("ghost", 1), FadeIn(q), run_time=.4); self.play(bump(q), run_time=1.1)
        self.on("c1", "84", d=-.35); self.play(FadeOut(q), b.to("ghost", 0), run_time=.25); self.play(grown(b, 2), run_time=.7); t2 = b.top(2, "84%", GOLD); self.play(FadeIn(t2), run_time=.25); self.on("c1", "over", d=-.2); m = Skyline(up=20.); s = src("our average over the 19 tests with a score from 0 to 100: 8.8 points lost, 4.6 of them come back"); h = VGroup(says("lost", -6.7, 3.3, 42, "#FF7C88"), says("back again, from left to right", -5.2, 3.3, 42, GOLD)); self.swap(m, s, h[0], t=.4); self.play(m.to("back", 1), FadeIn(h[1]), run_time=.8); x = plate("about half", 0, -.4, 84, GOLD, GOLD); self.play(FadeIn(x), run_time=.3)
        # ---- why
        self.until(T["d1"] - .25); a, z = tile("cup", -3.45, 1.35, 128, 4.2, 6.3, INK, WRONG), tile("empty", 3.45, 1.35, 128, 4.2, 6.3, INK, WRONG); w = Line(A(0, -.95), A(0, 3.65), color=WRONG, stroke_width=18).set_z_index(8); l = label("the clash", 0, -2.05, 72, WRONG); self.swap(a, z, w, l, t=.45); self.play(bump(a, 1.05), bump(z, 1.05), run_time=.9); self.on("d1", "nobody", d=-.2); q = label("its share: nobody has measured it", 0, -3.2, 60, GOLD); self.play(FadeIn(q), run_time=.3); self.play(bump(q, 1.06), run_time=.8)
        self.on("d1", "googles", d=-.35); c = VGroup(*[RoundedRectangle(width=1.2, height=4.2, corner_radius=.14, stroke_width=0, fill_color="#F2A65A" if i < 1 else "#2A3040", fill_opacity=1).move_to([-6.12 + 1.36 * i, 1.35, 0]) for i in range(10)]); l2 = label("the short retraining", 0, -2.05, 72, INK); q2 = label("under a tenth of the original's words", 0, -3.2, 50, SOFT); self.swap(c, l2, q2, src("Google DeepMind, DiffusionGemma, 2026"), t=.4); self.play(bump(l2, 1.06), run_time=.8)
        # ---- company
        self.until(T["e1"] - .25); m = Company(); h = plate("one word a trip: empty seats", 0, 3.55, 40, INK); self.swap(m, h, t=.45); self.on("e1", "crossword", d=-.1); h2 = plate("your own words, over and over", 0, 3.55, 40, GOLD); self.play(m.to("own", 1), FadeOut(h), run_time=1.); self.play(FadeIn(h2), run_time=.3)
        self.on("e1", "with", 1, -.35); c = Lead(); at = c.at; s = src("DiffusionGemma, 2026, Figure 12 · all texts together, original with its guesses · 32: from the text"); h = says("times as much as the original", -6.0, 3.25, 42, INK); ax = VGroup(*[label(["1 person", "2", "4", "8", "16 people", "about 32"][i], at(i, 0)[0], -3.42, 32, SOFT) for i in range(6)]); self.swap(c, h, ax, s, t=.4); self.play(c.to("go", 5, rate_func=linear), run_time=self.left("e1", "third", d=-.2)); v = label("1.35 ×", at(4, 0)[0], at(0, 1.35)[1] + .25, 46, INK); v0 = label("4.1 ×", at(0, 0)[0] + 1.55, at(0, 4.11)[1] - .5, 46, INK); self.play(FadeIn(v), FadeIn(v0), run_time=.3); self.on("e1", "32", d=-.6); self.play(c.to("dash", 1), run_time=.7); e = label("level", at(5, 0)[0], at(0, 1.)[1] + .3, 46, GOLD); self.play(FadeIn(e), run_time=.3); self.close(END, .35)
