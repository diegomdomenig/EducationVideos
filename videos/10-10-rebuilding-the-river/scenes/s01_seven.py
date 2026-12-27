"""10.10, scene 1: a seven doesn't tell what went into it, and neither does the river."""
from kit import *

T = dict(a1=0.6, b1=8.2, c1=16.1, d1=31.1)
END = 46.7
MUSIC = [(0, .35), (6, .55), (16, .5), (31, .55), (43, .8), (46, .3)]


class Meet(Canvas):
    """Two streams come in from the left and leave as one."""
    base = dict(come=0., out=0.)
    def draw(self, g, v, t):
        gravel(g, .5); j = np.array([.2, 0.]); n = max(2, int(30 * v["come"])); up = smoothline([(-7.6, 2.55), (-4.6, 2.35), (-1.7, 1.0), (.5, .42)], 30)[:n]; lo = up * [1, -1]
        
        if v["out"] > .02: m = max(2, int(30 * v["out"])); xs = np.linspace(-.3, 7.6, 30)[:m]; water(g, np.column_stack([xs, 0 * xs]), 1.02 + .0 * xs, t, 1, 5, cut=(min(3, m - 2), 0))
        q = 7 if v["out"] > .02 and n == 30 else 0; water(g, lo, .62, t, 1, 3, cut=(0, q)); water(g, up, .62, t, 1, 1, cut=(0, q))


class Climb(Canvas):
    """The river, upright, past ninety floors. at: how many floors have gone by the middle of the frame."""
    base = dict(at=0., ask=0., dark=0.)
    n = property(lambda s: float(np.clip(2 * s["at"], 0, 180)))
    def draw(self, g, v, t):
        at, H = v["at"], 2.3; gravel(g, .35, at * H * .5); k0 = int(np.floor(at - 2.4)); w = lambda y: .95 + .55 * np.clip((at + y / H) / 90, 0, 1); ys = np.linspace(-4.3, 4.3, 40)
        for k in range(k0, k0 + 6):
            if not 0 <= k < 90: continue
            y = (k - at) * H + .4; slab(g, -7.3, 7.3, y - .75, .13)
            for s, dy in ((-1, 0.), (1, .75)):
                p = smoothline([(s * 7.4, y - .12 + dy), (s * 4.2, y - .10 + dy), (s * 2.2, y + .12 + dy), (s * .9, y + .75 + dy)], 24); water(g, p, np.linspace(.17, .22, 24), t, 1, k * 2 + (s > 0), 1.3)
                x = s * 5.0; g.rect(x - .95, y - .42 + dy, x + .95, y + .30 + dy, C["panel"], 1, .1, .12, C["pale"], .03)
        water(g, np.column_stack([0 * ys, ys]), w(ys), t, 1, 9)
        if v["ask"] > .01: a = v["ask"]; g.rect(-7.4, -4.2, 7.4, 4.2, NIGHT, .62 * a, 0, 0); water(g, np.column_stack([0 * ys, ys]), w(ys) * (1 + .75 * a), t, a, 9); g.disc(4.9, .0, .55, C["orange"], a, .8); g.line([(4.3, 0), (2.75, 0)], C["orange"], .07, a, .5)


class Plus(Canvas):
    """The plus sign in the river. loose: it breaks away and turns."""
    base = dict(s=0., loose=0., fade=1.)
    def draw(self, g, v, t):
        q, a = v["loose"], v["fade"]; gravel(g, .35 * a); ys = np.linspace(-4.3, 4.3, 40); water(g, np.column_stack([0 * ys, ys]), 1.25, t, a, 9); p = smoothline([(-7.5, -.5), (-4.5, -.3), (-2.4, 0), (-1.0, 0)], 24); water(g, p, .55, t, a, 4)
        x, y, r = 1.0 * q * 4.2, .1 - 1.0 * q, 2.0 * v["s"] * (1 - .12 * q); an = q * .62 + q * .10 * np.sin(t * 2)
        if r < .02: return
        g.disc(x, y, r, C["dark"], .94 * a, 0); g.disc(x, y, r, C["ink"], a, .3, .09); c, s = np.cos(an), np.sin(an); L = r * .62
        for d in ((c, s), (-s, c)): g.line([(x - d[0] * L, y - d[1] * L), (x + d[0] * L, y + d[1] * L)], C["ink"], .34 * v["s"], a, .5)
        if q > .02:
            for i in range(9): z = rnd(i + 40, 3); b = z[0] * 6.28; d = 2.1 + q * (.4 + 1.6 * z[1]); g.poly([(.9 * q + d * np.cos(b) + .12 * np.cos(b * 3 + k), .1 + d * np.sin(b) + .12 * np.sin(b * 3 + k)) for k in (0, 2, 4)], C["pale"], a * q * (.4 + .5 * z[2]))


class SevenScene(S):
    sid, T = "s01", T
    def construct(self):
        c = Meet(come=.3); self.play(c.come(.2), run_time=.2); self.play(c.to("come", 1), run_time=1.0); q = [bare("?", -5.0, y, 92) for y in (2.4, -2.4)]; self.show(*q); self.on("a1", "up", d=-.3); self.play(c.to("out", 1), run_time=.8); self.on("a1", "seven", d=-.1); s = bare("7", 4.0, 0, 170); self.show(s, t=.25)
        for w, a in (("three", ("3", "4")), ("five", ("5", "2")), ("hundred", ("100", "−93"))): self.on("b1", w, d=-.25); new = [bare(x, -5.0, y, 92) for x, y in zip(a, (2.4, -2.4))]; self.play(*[FadeOut(m) for m in q], run_time=.12); self.remove(*q); q = new; self.play(*[FadeIn(m) for m in q], run_time=.13)
        self.on("b1", "seven", d=-.1); self.play(s.animate.scale(1.25), run_time=.25); self.play(s.animate.scale(.8), run_time=.35)
        self.until(T["c1"] - .35); m = Climb(at=.3); self.swap(m); self.on("c1", "every", d=-.1); self.play(m.to("at", 2.0), run_time=self.left("c1", "near") - .1, rate_func=linear)
        n = ticker(lambda: m.n, whole(0, 180), lambda x: bare(x, 0, .15, 100)); l = plate("streams so far", 0, -1.25, 34); self.show(n, l, t=.25); self.play(m.to("at", 89.8), run_time=self.left("c1", "gone", d=.3), rate_func=smooth)
        self.on("c1", "floor", 1, -.1); self.play(m.to("ask", 1), FadeOut(l), FadeOut(n), run_time=.5); self.remove(n, l); f = says("floor 90", 4.05, 1.05, 40, ORANGE_); self.show(f, t=.2); self.on("c1", "third", d=-.15); w = [says("What did", 3.65, -1.35, 36), says("floor 3 write?", 3.65, -1.95, 36)]; self.show(*w, t=.25); self.on("c1", "total", d=-.2); o = bare("the total", 0, 0, 64); self.show(o, t=.25)
        self.until(T["d1"] - .3); p = Plus(); self.swap(p); self.on("d1", "plus", d=-.15); self.play(p.to("s", 1), run_time=.4); self.on("d1", "2015", d=-.15); y = ValueTracker(2015); n = ticker(y.get_value, whole(2015, 2026), lambda x: label(x, 4.7, 2.2, 96, INK)); self.show(n, t=.25); self.on("d1", "ten", d=-.1); self.play(y.animate.set_value(2025), run_time=self.left("d1", "in", d=-.3), rate_func=linear); self.on("d1", "2026", d=-.1); self.play(y.animate.set_value(2026), p.to("loose", 1), run_time=.6); n.clear_updaters(); self.on("d1", "kimi", d=-.1); k = label("Kimi K3", -4.6, 1.75, 60, INK); self.show(k, t=.25)
        self.until(T["d1"] + 12.9); self.swap(t=.4); a, b = label("Rebuilding the River", 0, .35, 76, INK), label("Beyond Residual Connections", 0, -.75, 40, SOFT); self.play(FadeIn(a), FadeIn(b), run_time=.35); self.until(END - .35); self.play(FadeOut(a), FadeOut(b), run_time=.3); self.until(END)
