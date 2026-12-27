"""10.8, scene 5: the race with one blank a step, and what LLaDA's makers measured. Our times come from 10.1's chip and model (data/clash.json); the four points and the mark are read off Figure 5 of Nie et al., 2025."""
from kit import *

T = dict(a1=0.4, b1=13.0, c1=26.6, d1=31.4, e1=38.5, e2=47.5)
END = 65.3
MUSIC = [(0, .5), (12, .6), (26, .8), (36, .6), (45, .5), (60, .5)]


class Ripple(Canvas):
    """A page with everybody's notes under the words. wave: how far the news of the new word has come. gone: the notes that it met fall."""
    base = dict(wave=0., new=0.); L = layout(-6.7, 3.4, 13.4, 6.4, 70); K = 34
    def draw(self, g, v, t):
        L = self.L; n = 70; d = np.ones(n); d[self.K] = v["new"]; r = np.argsort(np.random.default_rng(3).random(n)); d[[k for k in r[:16] if k != self.K]] = 0.; f = np.zeros(n); f[self.K] = v["new"]; page(g, L, t, d, f, "blank"); cx, cy = L["x"][self.K] + L["w"][self.K] / 2, L["y"][self.K]; em = L["em"]; R = v["wave"] * 15
        for k in range(n):
            if d[k] < .5 or k == self.K: continue
            x, y, w = L["x"][k], L["y"][k] - em * .80, L["w"][k]; dist = np.hypot(x + w / 2 - cx, L["y"][k] - cy); q = float(np.clip((R - dist) / 2.2, 0, 1)); a = 1 - q ** 2; hit = min(1., q * 5); drop = .7 * q * q
            c1, c2 = C["teal"] * (1 - hit) + C["red"] * hit, C["violet"] * (1 - hit) + C["red"] * hit; z = .85 + .15 * np.sin(t * 2 + k); g.rect(x, y - .05 - drop, x + w * .48, y + .05 - drop, c1 * z, a, .4, .03); g.rect(x + w * .52, y - .05 - drop, x + w, y + .05 - drop, c2 * z, a, .4, .03)
        if 0 < v["wave"] < 1: g.disc(cx, cy, max(.05, R), C["gold"], .7 * (1 - v["wave"]), .8, .05)


class Chart(Canvas):
    """Across: words a second. Up: school maths problems solved. go: how far the line has come along its four points. llama: the other model's mark."""
    base = dict(go=0., llama=0., px=0., py=0.); P = [(9, 70), (18, 66), (36, 52), (72, 22)]; M = (23, 50); X0, X1, Y0, Y1 = -5.3, 6.4, -2.65, 2.5
    @classmethod
    def at(q, x, y): return q.X0 + (q.X1 - q.X0) * x / 80, q.Y0 + (q.Y1 - q.Y0) * y / 80
    def draw(self, g, v, t):
        for y in (0, 20, 40, 60): X, Y = self.at(0, y); g.line([(X, Y), (self.X1, Y)], C["edge"], .09 if y == 0 else .025, (1 if y == 0 else .45))
        for x in (20, 40, 60, 80): X, Y = self.at(x, 0); g.line([(X, Y), (X, self.Y1)], C["edge"], .02, .45)
        for k, (dx, dy) in (("px", (80, 0)), ("py", (0, 80))):          # a light that runs along an axis while the voice explains it
            u = v[k]
            if .01 < u < .99: X, Y = self.at(dx * u, dy * u); g.line([self.at(0, 0), (X, Y)], C["gold"], .09, 1, 1.); g.disc(X, Y, .17, C["gold"], 1, 1.4)
        q = [self.at(*p) for p in self.P]; n = v["go"]; pts = [q[0]] if n > 0 else []
        for i in range(1, 4):
            f = float(np.clip(n - i, 0, 1))
            if f > 0: pts.append(tuple(np.array(q[i - 1]) + (np.array(q[i]) - q[i - 1]) * f))
        if len(pts) > 1: g.line(pts, C["cross"], .17, 1, .6)
        for i in range(4):
            f = float(np.clip(n - i, 0, 1))
            if f > .6: g.disc(*q[i], .31 + .02 * np.sin(t * 3 + i), C["cross"], 1, .9); g.disc(*q[i], .13, C["ink"], 1, .5)
        if v["llama"] > .01: X, Y = self.at(*self.M); a = v["llama"]; r = .40 + .03 * np.sin(t * 4); g.poly([(X, Y + r), (X + r, Y), (X, Y - r), (X - r, Y)], C["gold"], a, 1.2)


class Ladder(Canvas):
    """Four pages' worth of one step: 1, 2, 4, 8 blanks turn over at once."""
    base = dict(up=0.)
    def draw(self, g, v, t):
        for r, n in enumerate((1, 2, 4, 8)):
            y = 2.6 - 1.75 * r; on = float(np.clip(v["up"] - r, 0, 1))
            for k in range(8): x = -3.0 + 1.23 * k; hit = on * (k < n); g.rect(x, y - .55, x + 1.08, y + .55, C["under"] * (1 - hit) + C["cross"] * hit, 1, .10 + .5 * hit, .12, C["gold"], .05, (1 - hit) * (.55 + .15 * np.sin(t * 2 + k + r)))


class RaceScene(Sc):
    sid, T = "s05", T
    def construct(self):
        m = Engine(own=0.); N = ends(m); self.play(m.come(.3), FadeIn(N), run_time=.35); self.on("a1", "typewriter", d=-.2); h = plate("the typewriter", 0, 3.5, 40, INK); self.play(FadeIn(h), run_time=.3); self.on("a1", "4", d=-.2); p = plate("4.8 ms a word", 0, .2, 84, GOLD, GOLD); self.play(FadeIn(p), run_time=.35); self.on("a1", "weights", d=-.2); self.play(p.animate.scale(.55).move_to([0, -3.4, 0]), bump(N[0], 1.25), run_time=.7); self.on("a1", "didnt", d=0); self.play(m.to("own", 1), run_time=.9); q = plate("its notes stay good", 0, .2, 56, TEALTEXT, TEAL); self.on("a1", "notes", d=-.2); self.play(FadeIn(q), run_time=.3)
        # ---- the crossword has no notes
        self.until(T["b1"] - .3); m = Ripple(); i1 = tag(); self.swap(m, i1, t=.45); self.on("b1", "new", d=-.2); self.play(m.to("new", 1), run_time=.5); self.on("b1", "others", d=-.3); self.play(m.to("wave", 1, rate_func=linear), run_time=self.left("b1", "whole", d=-.35)); self.on("b1", "whole", d=-.3); m = Engine(page=1., pace=.4); N = ends(m); h = plate("the crossword", 0, 3.5, 40, GOLD); self.swap(m, N, h, t=.45); self.on("b1", "16", d=-.1); p = plate("16 ms a step", 0, .2, 84, GOLD, GOLD); self.play(FadeIn(p), run_time=.3)
        # ---- one blank a step
        def race(each, dur, cut):
            r = Race(60, each, CLASH["reread a page of 1000, ms"] / 10); a, b = count(r.typed, -5.9, -3.72, 34, INK, "words: {:.0f}"), count(r.filled, 1.4, -3.72, 34, GOLD, "words: {:.0f}"); return r, a, b
        self.until(T["c1"] - .2); r, a, b = race(1, 0, 0); s = words("100 times slower · order: illustration", 18, DIM).move_to([-4.6, -3.74, 0], aligned_edge=LEFT); self.swap(r, a, b, s, t=.4); end = self.t("d1", "crossword", d=-.35); self.play(r.to("go", end - self.renderer.time, rate_func=linear), run_time=self.t("d1", "three", d=-.1) - self.renderer.time); x = plate("3.4 times as fast", -3.6, .6, 56, GOLD, GOLD); self.play(FadeIn(x), run_time=.3)
        self.on("d1", "crossword", d=-.1); r2, a2, b2 = race(4, 0, 0); s2 = words("50 times slower · order: illustration", 18, DIM).move_to([-4.6, -3.74, 0], aligned_edge=LEFT); self.swap(r2, a2, b2, s2, t=.4); left = T["e1"] - .3 - self.renderer.time; self.play(r2.to("go", 2 * left, rate_func=linear), Succession(Wait(max(.1, self.t("d1", "four", d=-.1) - self.renderer.time)), FadeIn(plate("4 words a step", 3.6, .6, 56, GOLD, GOLD), run_time=.3)), run_time=left)
        # ---- more at once
        l = Ladder(); W = VGroup(*[says(f"{n} a step", -6.7, 2.42 - 1.75 * r, 46) for r, n in enumerate((1, 2, 4, 8))]); self.swap(l, W, l.to("up", 1), t=.45); self.play(l.to("up", 4, rate_func=linear), run_time=self.left("e1", "once", d=.1)); self.on("e1", "along", d=-.4)
        c = Chart(); at = c.at; s = src("Nie et al., 2025, Figure 5, read off the chart · 8 billion weights each · own model, own tests"); ax = VGroup(*[label(str(x), at(x, 0)[0], c.Y0 - .55, 38, SOFT) for x in (20, 40, 60, 80)]); ay = VGroup(*[says(f"{y}%", c.X0 - .15, at(0, y)[1] - .13, 38, SOFT, True) for y in (20, 40, 60, 80)]); X, Y = at(*c.P[0]); l1 = says("1 word a step", X - .2, Y + .45, 46); self.swap(c, ax, ay, s, c.to("go", 1), l1, t=.5); self.on("e1", "bottom", d=-.2); hx = says("words a second", -5.05, -2.4, 46, INK); self.play(FadeIn(hx), run_time=.3); self.play(c.to("px", 1), LaggedStart(*[bump(q, 1.35) for q in ax], lag_ratio=.25), run_time=1.2); self.on("e1", "upwards", d=-.2); hy = says("school maths problems, solved", -5.3, 3.3, 46, INK); self.play(FadeIn(hy), run_time=.3); self.play(c.to("py", 1), LaggedStart(*[bump(q, 1.35) for q in ay], lag_ratio=.25), run_time=1.2)
        self.on("e2", "one", d=-.1); self.play(bump(l1), run_time=.7); self.on("e2", "typewriter", 0, -.4); self.play(c.to("llama", 1), run_time=.4); X, Y = at(*c.M); l2 = says("a typewriter of its size", X - 2.75, Y - 1.0, 46, GOLD); self.play(FadeIn(l2), run_time=.3)
        self.on("e2", "four", d=-.5); self.play(c.to("go", 3, rate_func=linear), run_time=.9); X, Y = at(*c.P[2]); l3 = says("4 words a step", X + .5, Y + .2, 46); self.play(FadeIn(l3), run_time=.25); self.on("e2", "typewriter", 1, -.2); self.play(bump(l2), run_time=.8); self.on("e2", "eight", d=-.5); self.play(c.to("go", 4, rate_func=linear), run_time=.7); X, Y = at(*c.P[3]); l4 = says("8 words a step", X + 1.2, Y - .85, 46, INK, True); self.play(FadeIn(l4), run_time=.25); self.close(END, .35)
