"""11.1, scene 4: scores over the years, and what hangs above them. MMLU: as published by the makers. GPQA Diamond: Epoch AI's own runs. Humanity's Last Exam: Epoch's list, last dot Artificial Analysis (without pictures)."""
from kit import *

T = dict(a1=0.5, a2=14.9, b1=19.1, b2=37.9, c1=44.4, d1=53.9)
END = 66.8
MUSIC = [(0, .4), (12, .65), (20, .4), (40, .55), (50, .4), (60, .7)]


class Slab(Chart):
    """A chart whose band goes on past 100 percent as a heavy ceiling, up to the edge of the frame. z: how close the camera is; it then follows the tip of the line. shake: the jolt when the band lands."""
    YB = 2.45; base = Chart.base | dict(z=1., shake=0.)
    def __init__(self, pts, years, lo, mid, y0=0, **k): self.y0 = y0; super().__init__(pts, years, lo, mid, **k)
    def at(self, x, y): a, b = self.years; return self.XA + (self.XB - self.XA) * (x - a) / (b - a), self.YA + (self.YB - self.YA) * (y - self.y0) / (100 - self.y0)
    def tip(self):
        from scipy.interpolate import PchipInterpolator
        q = [self.at(*p) for p in self.pts]; xs, ys = zip(*q); x = float(np.interp(np.clip(self["go"], 1, len(q)), np.arange(1, len(q) + 1), xs)); return x, float(PchipInterpolator(xs, ys)(x))
    def cam(self, p):
        z = self["z"]; w = (z - 1) / z if z > 1 else 0.; c = self.tip() if z > 1 else (0., 0.); f = min(1., (z - 1) / .5); return f * (p[0] - c[0]) * z + (1 - f) * p[0], f * (p[1] - c[1]) * z + (1 - f) * p[1] + self["shake"]
    def draw(self, g, v, t):
        K = self.cam; X0, X1 = self.XA, self.XB; q = (1 - v["drop"]) * 2.6; z = v["z"]
        for y in range(int(self.y0), 101, 20): Y = self.at(0, y)[1]; g.line([K((X0, Y)), K((X1, Y))], C["edge"], .07 if y == self.y0 else .03, v["ax"] * (1 if y == self.y0 else .7))
        if v["band"] > .01: x0, x1 = K((X0, 0))[0], K((X1, 0))[0]; lo, mid = K((0, self.at(0, self.lo)[1] + q))[1], K((0, self.at(0, self.mid)[1] + q))[1]; band(g, x0, x1, lo, mid, max(mid, 4.05), v["band"], t); g.line([(x0, mid), (x1, mid)], C["red"], .09, v["band"], .9) if self.mid < 100 else None
        curve(g, [K(self.at(*p)) for p in self.pts], v["go"], t, v["dim"], v["glow"], self.hollow, .17 * z ** .4, .25 * z ** .4)
    def marks(self):
        a, b = int(np.ceil(self.years[0])), int(self.years[1]); return VGroup(*[label(str(y), self.at(y, 0)[0], self.YA - .55, 36, SOFT) for y in range(a, b + 1) if self.at(y, 0)[0] < 6.3], *[says(f"{y}%", self.XA - .12, self.at(0, y)[1] - .12, 34, SOFT, True) for y in range(int(self.y0), 101, 20)])
    def beside(self, i, s, dx, dy, size=42, color=INK, right=False):
        """A name that keeps its place beside its dot while the camera moves."""
        home = self.at(*self.pts[i]); t = says(s, home[0] + dx, home[1] + dy, size, color, right); c0 = t.get_center().copy(); t.add_updater(lambda m: m.move_to(c0 + A(*self.cam(home)) - A(*home))); return t


class Sheets(Canvas):
    """48 sheets, 22 of them defective (which ones is invented). n: sheets shown, bad: defective ones marked."""
    base = dict(n=0., bad=0.); B = np.random.default_rng(6).permutation(48) < 22
    def draw(self, g, v, t):
        sx, sy = 13.4 / 12, 6.6 / 4; o = np.cumsum(self.B) - 1
        for k in range(48):
            f = float(np.clip(v["n"] - k, 0, 1)); x, y = -6.7 + (k % 12 + .5) * sx, 3.55 - (k // 12 + .5) * sy; b = float(np.clip(v["bad"] - o[k], 0, 1)) * self.B[k]
            if f <= 0: continue
            g.rect(x - .44, y - .70, x + .44, y + .70, C["paper"] * (1 - .35 * b) + C["red"] * .15 * b, f, .1, .04)
            for i in range(5): g.line([(x - .3, y + .45 - i * .2), (x + (.3 if i % 2 else .18), y + .45 - i * .2)], C["line"], .045, f * (1 - .5 * b))
            if b > .01: g.line([(x - .28, y - .4), (x + .28, y + .4)], C["red"] * .92, .15, b, .5); g.line([(x - .28, y + .4), (x + .28, y - .4)], C["red"] * .92, .15, b, .5)


class Three(Canvas):
    """The three curves side by side, each beneath its own band. up: how far they have been drawn."""
    base = dict(up=0., band=0.); SETS = [(MMLU, 93.5, 98, False), (GPQA, 97.5, 97.9, False), (HLE, 45, 104, True)]; XS = (-6.7, -2.2, 2.3)
    def draw(self, g, v, t):
        for (p, lo, mid, hol), x0 in zip(self.SETS, self.XS):
            Y = lambda y: -2.75 + 5.0 * y / 100; X = lambda x: x0 + .3 + 3.75 * (x - p[0][0]) / (p[-1][0] - p[0][0]); band(g, x0, x0 + 4.4, Y(lo), Y(mid), 4.05, v["band"], t); g.line([(x0, Y(0)), (x0 + 4.4, Y(0))], C["edge"], .05); curve(g, [(X(a), Y(b)) for a, b in p], v["up"] * len(p), t, 1., 0., hol, .15, .21)


class BandScene(Sc):
    sid, T = "s04", T
    def land(s, m, t=.75):
        """The band comes down, lands with a jolt and stays."""
        m.set(drop=0.); s.play(m.to("band", 1, run_time=t * .5), m.to("drop", 1, rate_func=lambda a: a * a), run_time=t); s.play(m.to("shake", -.22, rate_func=lambda a: np.sin(a * 3 * PI) * (1 - a) * 1.4), run_time=.45); m.set(shake=0.)
    def construct(self):
        s = self; m = Slab(MMLU, (2020, 2026.2), 93.5, 98, y0=20, go=1); M = m.marks(); so = src("published by the makers"); h = label("MMLU", 4.1, -2.15, 110, "#B08A5C"); s.play(m.come(.3), FadeIn(M), FadeIn(so), FadeIn(h), run_time=.35); s.play(m.to("go", 1.75, rate_func=linear), run_time=s.left("a1", "gpt", 0, -.2)); N = [m.beside(0, "GPT-3  44%", .15, -.85), m.beside(1, "Gopher  60%", .35, -.55), m.beside(2, "GPT-4  86%", -.35, .12, 42, INK, True), m.beside(5, "o3  93%", 1.85, -.85, 42, INK, True)]; s.play(FadeIn(N[0]), run_time=.3); s.play(m.to("go", 2), run_time=.9); s.play(FadeIn(N[1]), run_time=.25); s.on("a1", "gpt", 1, -.9); s.play(m.to("go", 3), run_time=1.0); s.play(FadeIn(N[2]), run_time=.25)
        s.on("a1", "then", d=-.1); s.play(m.to("go", 6, rate_func=linear), run_time=2.2); s.play(FadeIn(N[3]), run_time=.25); s.on("a1", "look", d=-.1); s.land(m); e = plate("errors in the answer key", .5, 3.25, 62, INK, WRONG); s.play(FadeIn(e), run_time=.25); s.on("a2", "ceiling", d=-.2); s.play(m.to("glow", 1, rate_func=there_and_back), run_time=1.2); s.on("a2", "key", d=-.3); s.play(bump(e, 1.06), run_time=.7)
        # ---- GPQA: the camera climbs with the dot
        s.until(T["b1"] - .3); q = Slab(GPQA, (2023, 2027.25), 97.4, 97.7, y0=20, go=1, z=2.4); M = q.marks(); so = src("GPQA Diamond · measured by Epoch AI"); h = label("GPQA", 4.75, -2.15, 96, "#B08A5C"); s.swap(q, so, t=.35); N = [q.beside(0, "GPT-4  36%", .15, -.95), q.beside(1, "GPT-4o  49%", .45, -.55), q.beside(2, "o1  77%", .45, -.50), q.beside(3, "Gemini 3 Pro  93%", 3.35, -.88, 40, INK, True)]; s.play(FadeIn(N[0]), q.to("go", 1.35, rate_func=linear), run_time=.6); s.play(q.to("go", 2, rate_func=linear), run_time=1.3); s.play(FadeIn(N[1]), q.to("go", 2.2, rate_func=linear), run_time=.5); s.play(q.to("go", 3, rate_func=linear), run_time=1.5); s.play(FadeIn(N[2]), q.to("go", 3.2, rate_func=linear), run_time=.5); s.play(q.to("go", 4, rate_func=linear), run_time=s.left("b1", "epoch", d=-.5)); s.play(q.to("z", 1), run_time=1.0); s.play(FadeIn(M), FadeIn(h), FadeIn(N[3]), run_time=.3)
        s.on("b1", "even", d=-.3); s.land(q); s.on("b1", "97", 0, -.2); e = plate("a perfect model: 97.5%", .3, 3.25, 62, INK, WRONG); s.play(FadeIn(e), run_time=.3); s.on("b1", "best", d=-.1); s.play(q.to("go", 5), FadeOut(N[3]), run_time=.6); z = q.beside(4, "GPT-6.2 Astra  97%", .85, -1.0, 38, GOLD, True); s.play(FadeIn(z), run_time=.3)
        s.on("b2", "benchmark", d=-.3); t = VGroup(paper(13.0, 4.4, 0, -.95), on_paper("“the benchmark now mostly tests how", -6.1, .05, 45), on_paper("they handle these ambiguous questions”", -6.1, -.95, 45), on_paper("Epoch AI, 16 November 2026", -6.05, -2.45, 38, "#6E5F48")).set_z_index(9); s.play(FadeOut(VGroup(h, *N[:3], z, M)), run_time=.2); s.play(FadeIn(t, shift=UP * .3), run_time=.35)
        # ---- Humanity's Last Exam
        s.until(T["c1"] - .4); k = Sheets(n=14); s.swap(k, t=.35); s.play(k.to("n", 48, rate_func=linear), run_time=.7); s.on("c1", "humanitys", d=0); t = plate("Humanity's Last Exam", 0, .25, 96, INK, GOLD); s.play(FadeIn(t), run_time=.3); s.on("c1", "epic", d=-.1); so = src("checked by Epoch AI, August 2026 · which ones is invented"); s.play(FadeOut(t), FadeIn(so), run_time=.3); s.on("c1", "22", d=-.5); s.play(k.to("bad", 22, rate_func=linear), run_time=1.0); t = plate("22 of 48", 0, .25, 150, INK, WRONG); s.play(FadeIn(t), run_time=.3)
        s.on("c1", "nobody", d=-.4); r = Slab(HLE, (2024.6, 2027.3), 42, 118, y0=0, hollow=True, go=1.); M = r.marks(); so = src("Epoch AI's list · last dot: Artificial Analysis"); s.swap(r, M, so, r.to("band", 1), t=.4); q = plate("?", -3.6, 2.5, 96, INK, WRONG); s.play(r.to("go", 4, rate_func=linear), FadeIn(q), run_time=1.5); N = [r.beside(1, "o3  20%", .4, -.45, 38, SOFT), r.beside(2, "Gemini 3 Pro  38%", -.35, .22, 38, SOFT, True), r.beside(3, "GPT-6 Astra  55%", -.4, .18, 40, INK, True)]; s.play(*[FadeIn(n) for n in N], run_time=.3)
        s.on("d1", "highest", d=-.05); s.play(r.to("go", 5), run_time=.6); s.on("d1", "74", d=-.2); n = VGroup(r.beside(4, "Claude Fable 5.2", -.45, .62, 44, GOLD, True), r.beside(4, "74%", -.45, -.22, 66, GOLD, True)); s.play(FadeIn(n), FadeIn(disclosed(3.65, -1.85)), run_time=.35); s.on("d1", "broken", d=-.2); s.play(bump(q, 1.15), run_time=.8)
        # ---- like the third student
        s.on("d1", "if", d=-.35); w = Tiles(a2=1, k2=20, p2=20, key=1, rim=1); ill = tag("our own example"); t = VGroup(says("our third student", -6.65, 2.68, 66), says("100%", 6.65, 2.55, 104, GOLD, True)); s.swap(w, t, ill, t=.35); s.on("d1", "agreeing", d=-.2); s.play(w.to("focus", 1), run_time=.5)
        c = Three(band=1, up=.15); L = VGroup(*[label(n, x + 2.2, -3.45, 44, INK) for n, x in zip(("MMLU", "GPQA", "Humanity's Last Exam"), c.XS)]); [l.scale_to_fit_width(4.35) for l in L if l.width > 4.35]; s.on("d1", "author", d=.5); s.swap(c, L, t=.35); s.play(c.to("up", 1, rate_func=linear), run_time=1.5); e = plate("errors in the answer key", 0, 3.25, 62, INK, WRONG); s.play(FadeIn(e), run_time=.3); s.close(END, .3)
