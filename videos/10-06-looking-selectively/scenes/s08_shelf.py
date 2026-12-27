from kit import *
T = dict(a1=0.4, b1=10.6, c1=23.4)
END = 39.4
MUSIC = [(0, .3), (28, .5), (40, .3)]


class Shelf(Canvas):
    """Shelves full of notes; only the few that are picked glow, and others each time. two: the second half slides in. sc: the scout's light along all of them."""
    base = dict(two=0., sc=0., seed=1.); N = 34
    def draw(self, g, v, t):
        N = self.N; H = 6.9; rows = 2 + 2 * v["two"]; h = H / rows; s = v["seed"]; k = int(s); f = s - k
        for r in range(4):
            y1 = 3.6 - r * h; y0 = y1 - h
            if y1 < -3.25: continue
            y = y0 + .12; hh = (h - .5); g.line([(-6.75, y - .06), (6.75, y - .06)], C["edge"], .09); w = min(.115, .09 * 1.3)
            for i in range(N):
                x = -6.55 + 13.1 * (i + .5) / N; on = float(hsh(i, r, k) < .055) * (1 - f) + float(hsh(i, r, k + 1) < .055) * f; p = (i / N + r) / (4 if v["two"] > .5 else 2); near = float(np.exp(-((p - v["sc"]) * (4 if v["two"] > .5 else 2) * N / 1.6) ** 2)) if 0 < v["sc"] < 1 else 0; L = .92 + .08 * np.sin(t * 1.4 + i * 1.3 + r) + .25 * on
                a = mixc(C["slate"], C["teal"] * 1.15, .45 + .55 * on) * L; b = mixc(C["slate"], C["violet"], .45 + .55 * on) * L; a, b = (mixc(q, C["warm"], .8 * near) for q in (a, b)); g.rect(x - .15, y, x - .01, y + hh, a, 1, .8 * on + .6 * near, .03); g.rect(x + .02, y, x + .16, y + hh * .74, b, 1, .8 * on + .6 * near, .03)


class S08Shelf(Look):
    T, sid = T, "s08"
    def construct(self):
        k = Corridor(all=.42, pick=1., seed=5., scout=60.); self.play(k.come(.3), run_time=.3); d = self.left("a1", "as", 0, -.1); self.play(k.to("cam", .5 * d, rate_func=linear), run_time=d); k.set(seed=6., scout=.8); self.play(k.to("scout", 45, rate_func=lambda u: u ** 2.6), k.to("cam", .5 * d + 1.2, rate_func=linear), run_time=2.4); self.play(k.to("beams", 1), run_time=.6); self.until(self.t("b1", d=-.5))
        s = Shelf(); self.next(s); self.play(s.to("seed", 2), run_time=1.5); self.on("b1", "next"); self.play(s.to("seed", 3), run_time=.8); self.on("b1", "scout"); s.set(sc=.001); self.play(s.to("sc", .999, rate_func=linear), run_time=self.left("b1", "twice", 0, -.3)); self.play(s.to("two", 1), run_time=1.1); self.on("b1", "twice", 1, 0); s.set(sc=.001); self.play(s.to("sc", .999, rate_func=linear), run_time=self.left("c1", d=-.6, least=1.)); self.until(self.t("c1", d=-.5))
        k = Corridor(all=.6, dark=0.); q = Case(0, .1, [.8, .4, .9, .6, .3, .7], lid=1., w=.42, h=.15); self.next(k, q); self.play(k.to("cam", 5.), k.to("dark", .75), q.to(w=6.4, h=2.2, y=-1.5), run_time=self.left("c1", "same", 0, -.2)); rng = np.random.default_rng(3); n = 12; room = self.left("c1", "novel", 0, .4); st = room / n
        tiles = VGroup(*[VGroup(RoundedRectangle(width=.95, height=.62, corner_radius=.09, stroke_color="#59617A", stroke_width=2, fill_color="#1B1F2B", fill_opacity=1), RoundedRectangle(width=.35 + .35 * rng.random(), height=.13, corner_radius=.05, stroke_width=0, fill_color="#DADDE6", fill_opacity=.9)).move_to([-7.8, 3.1, 0]) for _ in range(24)]).set_z_index(3)
        path = lambda u: np.array([-7.8 + 7.8 * min(1, u * 1.25), 3.1 - 4.4 * float(ease(.62, 1, u)), 0.]); clock = ValueTracker(0.); N = len(tiles)
        for i, m in enumerate(tiles):
            m.base = m.copy()
            def move(z, i=i): u = float(np.clip((clock.get_value() * (N + 5) - i) / 5, 0, 1)); z.become(z.base.copy().scale(max(.02, 1 - float(ease(.72, 1, u)))).move_to(path(u))); z.set_opacity(0) if u >= .995 else None; z.set_z_index(3)
            m.add_updater(move)
        self.add(tiles); self.play(clock.animate(rate_func=linear).set_value(1), q.glow([.5, .9, .4, .7, .8, .5]), run_time=self.left("c1", "gave", 0, 0)); self.on("c1", "too", 0); self.play(q.to(lid=.0), run_time=1.); self.on("c1", "what"); self.play(q.to(lid=1.), run_time=1.); self.until(END - 3.4); self.swap(t=.16); endcard(self, "The Return of the Suitcase", END)
