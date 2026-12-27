"""13.3, scene 8: sometimes they do copy, and then she blows once more."""
from kit import *

T = dict(a1=0.5, b1=24.9, c1=35.7)
END = 45.5
MUSIC = [(0, .4), (16, .5), (24.5, .7), (31.5, .85), (36, .5), (41, .8), (45, .2)]
_c = np.random.default_rng(21); CLUMP = np.concatenate([_c.normal(0, .085, (14, 2)) + [.15, .05], [[-1.75, .95], [1.95, .9], [-1.55, -1.05], [1.75, -1.15], [-.2, 1.65]]]); START = _c.normal(0, 1, (900, 2)).astype(np.float32)
def _fly(x, n=60):
    out = [x]
    for k in range(n): t = k / n; x = x + (target(x, t, CLUMP) - x) / (1 - t) / n; out.append(x)
    return np.stack(out)
FILM = _fly(START)


class Twice(Plain):
    """Static becomes a picture that already hangs there. pile: the many captions; u: static to picture."""
    base = Plain.base | dict(u=0., a=0., b=0.)
    def over(self, g, v, t):
        pic(g, -3.45, .2, 4.8, LIGHT, v["a"], stake=2., glow=.6 * sm(.9, 1, v["u"])); im = fade(np.roll(STARTS[6], int(t * 8) * 7 % 40 if v["u"] < .01 else 0, 0), LIGHT * .97 + .03, v["u"]); pic(g, 3.45, .2, 4.8, im, v["b"], stake=2., glow=.6 * sm(.9, 1, v["u"]))


class Wall(Plain):
    """Pictures without end, passing by."""
    base = Plain.base | dict(run=0.); R = np.random.default_rng(2).integers(0, 12, (6, 60))
    def over(self, g, v, t):
        for j in range(6):
            for i in range(-1, 12):
                o = v["run"] * (1 + .12 * (j % 3)); k = i + int(o); x = -7.0 + 1.36 * (i - (o % 1)) + .6 * (j % 2); q = int(self.R[j, k % 60]); pic(g, x, 3.3 - 1.36 * j, 1.08, EIGHT[q] if q < 6 else LIGHT if q < 7 else face(q + 3 * (k % 5)))


class Clump(Meadow):
    """Fourteen daisies in one place and five alone. The lines and the grass are the true wind for these nineteen. time: the trip of 900 seeds."""
    base = Meadow.base | dict(time=0., lean=1., lines=0., flowers=1.)
    def wind(self, x, y, v): t = min(v["time"], .8); p = np.stack([x, y], 1); q = (target(p, t, CLUMP) - p) / max(1 - t, .2); return q[:, 0], q[:, 1]
    def over(self, g, v, t):
        k = clip1(v["time"]) * 60; i = min(int(k), 59); p = FILM[i] + (FILM[i + 1] - FILM[i]) * (k - i) + JIT[:900] * .022 * v["time"] ** 6; X, Y = self.P(p[:, 0], p[:, 1], v)
        if v["lines"] > .01: c = g.c; c.new_path(); A = self.P(FILM[0][:, 0], FILM[0][:, 1], v); [(c.move_to(g.X(a), g.Y(b)), c.line_to(g.X(x), g.Y(y))) for a, b, x, y in zip(A[0], A[1], X, Y)]; c.set_line_width(.022 * g.s); c.set_source_rgba(1, .99, .94, .45 * v["lines"]); c.stroke()
        D = self.P(CLUMP[:, 0], CLUMP[:, 1], v); [daisy(g, a, b, .30, t + a, v["flowers"]) for a, b in zip(*D)]; seeds(g, X, Y, 4.0, 1., .10 * v["time"] ** 4)


class Last(Flight):
    kind = "blur1"


class Fox(Plain):
    """A fox looks up at a seed that comes down past him. u: the seed's way."""
    base = Plain.base | dict(u=0., lean=.6, gust=1.5)
    def wind(self, x, y, v): return np.ones_like(x), .15 + 0 * y
    def over(self, g, v, t):
        foxy(g, 2.9, -3.45, 1.85, t, -1, up=1.); u = v["u"]; fluff(g, -5.8 + 6.2 * u, 2.6 - 3.0 * u + .35 * math.sin(u * 7), .95, .25 * math.sin(t * 1.5))


class BlowsScene(Sc):
    sid, T, hour = "s08", T, 1.75
    def construct(self):
        self.add(Plain()); m = Twice(a=1., b=1., ang=1.); i = tag(); self.show(m, i, t=.3); self.play(m.to("u", 1), run_time=1.1); self.on("a1", "in", d=-.3); m = Wall(); i, s = tag("our drawings"), src("Carlini et al., 2023"); self.show(m, i, s); self.play(m.to("run", 8, rate_func=linear), run_time=self.left("a1", "most", d=-.5)); p = plate("350,000 captions", 0, .55, 60); self.play(FadeIn(p), m.to("run", 9, rate_func=linear), run_time=.6); self.play(m.to("run", 16, rate_func=linear), run_time=self.left("a1", "caption", d=-.1)); q = plate("500 times each", 0, -.85, 60, TRACE); self.play(FadeIn(q), m.to("run", 17, rate_func=linear), run_time=.6); self.play(m.to("run", 19, rate_func=linear), run_time=self.left("a1", "more", d=-.3)); m = Twice(a=1., b=1., ang=1.); i, s = tag("our drawings"), src("Carlini et al., 2023"); self.show(m, i, s); self.play(m.to("u", 1), run_time=.9); p = plate("more than 100 came back", 0, 3.5, 40); self.pop(p)
        self.on("a1", "like", d=-.3); m = Clump(lean=.5); i = tag(); self.show(m, i); self.on("a1", "again", d=-1.0); self.play(m.to("lines", 1), m.to("lean", 1), run_time=.4); self.play(m.to("time", 1, rate_func=linear), run_time=5.0)
        self.until(T["b1"] - .35); m = Last(blow=1., ang=1., hour=1.9, flowers=0.); i = tag(x=-3.5); self.show(m, i); self.on("b1", "once", d=.2); self.play(m.to("blow", 0), m.to("clock", 0), m.to("lean", 1), run_time=.7); self.play(m.to("time", 1, rate_func=linear), m.to("ang", 0), run_time=self.left("b1", "so", 1, d=.4)); m.set(flowers=1.); D = DAISY[86]; self.play(m.to("z", 4.6), m.to("cx", D[0]), m.to("cy", D[1]), m.to("lean", 0), m.to("girl", 0), m.to("dog", 0), run_time=2.6, rate_func=smooth); D = DAISY[89]; self.play(m.to("cx", D[0]), m.to("cy", D[1]), run_time=T["c1"] - .35 - self.renderer.time, rate_func=linear)
        m = Last(time=1., lie=1., clock=0., ang=1., hour=2., flowers=0.); i = tag(x=-3.5); self.show(m, i); self.on("c1", "if", d=-.4); m = Fox(ang=1., hour=2.); i = tag(); self.show(m, i); self.play(m.to("u", .72, rate_func=linear), run_time=2.8); b, n = ending("Painting with Words"); self.until(T["c1"] + 5.5); self.play(FadeOut(i), FadeIn(b), FadeIn(n), m.to("u", .8), run_time=.4); self.play(m.to("u", 1), run_time=2.5); self.until(END)
