"""9.2, scene 10: the difference, and ten thousand files."""
from kit import *
from kit import _rain

T = dict(a1=0.7, b1=10.8, b2=17.1)
END = 25.4
MUSIC = [(0, .7), (10, .4), (16, .9), (20, .5)]
def field(m, c, v):
    """Two files, and behind them all the others, out into the dark."""
    a, d = v["a"], v["back"]; cam = .0 + 1.0 * d
    for r in range(int(46 * d) + 1, -1, -1):
        z = 1 + r * .42 * 1.0; s = 1 / (z * (1 + 1.1 * cam)) * 1.0; s = s if r else mix(1, .48, d); y = mix(-.10, 1.95 - 9.3 * s, d); n = 1 if r == 0 else min(60, int(8.2 / (s * 1.55)) + 1); lone = 1 if r == 0 else clip01(d * 46 - r + 1) * (.30 + .70 * s ** .35) * clip01((46 - r) / 12 + .1)
        for k in ([-2.5, -1.5, -.5, .5, 1.5, 2.5] if r == 0 else np.arange(-n, n + 1) + (.5 if r % 2 else 0) + .5 * _rain[r, 0]):
            w = 5.2 * s; x = k * w * 1.24; fade = lone if abs(k) < 1 or r else d
            if abs(x) - w / 2 > 7.2: continue
            if r == 0 and v["dim"] > .01 and k == -.5: fade *= 1 - .6 * v["dim"]
            if s > .11: leaf(c, x, y, w, 3.4 * s, a * fade, 5, 5 + int(k * 2) + 7 * r)
            else: rect(c, x - w / 2, y - 1.7 * s, w, 3.4 * s, PAPER, .8 * a * fade)
def loop(m, c, v): ring(c, 3.5, -.85, 1.5, v["a"], m.time, v["s"], lit=.6, size=.36); ball(c, *RING_AT(3.5, -.85, 1.5, 1 / 3)[:2], .54, v["a"] * v["hot"], m.time, 1.); [box(c, -3.35 + (.22 if k % 2 else -.22), .95 - .50 * k, 5.4, .40, .02 if k % 2 else .08, RED if k == 4 else CREAM if k % 2 else "#1B1F2B", v["a"] * clip01(v["s"] * 2.6 - k), "#B9B09A" if k % 2 else INK, .03) or rect(c, -5.7 + (.22 if k % 2 else -.22), .90 - .50 * k, 1.5 + 2.0 * _rain[k, 2], .10, "#6F6857" if k % 2 else SOFT, v["a"] * clip01(v["s"] * 2.6 - k)) for k in range(8)]


def scan(m, c, v):
    """A band of light that looks through a file, line by line."""
    a = v["a"]; x = v["x"]; y = 1.35 - .6 * (int(2.6 * m.time) % 5) - .10; glow(c, x - 2.7, y, .8, GOLD, .5 * a); rect(c, x - 2.6, y - .24, 5.2, .48, GOLD, .32 * a)


class Files(VoiceScene):
    T, sid = T, "s10_files"
    def construct(self):
        N = Night(["  NIGHT TRAIN  ", "  22:50-24:25  "], cols=15, w=12.6, y=.55); N.write(["  NIGHT TRAIN  ", "  22:50-00:25  "]); self.add(N); self.play(FadeIn(N), run_time=.3); self.play(N.to("flip", 1., rate_func=linear), run_time=.9); self.on("a1", "repair", d=-.5); N.write(["THE LONG WINTER", "  22:50-02:10  "]); self.play(N.to("flip", 1., rate_func=linear), run_time=1.2)
        self.on("a1", "model", d=-.4); L = Painted(loop, z=-4, a=0., s=.01, hot=0.); self.add(L); self.play(N.to("w", 7.2), N.to("y", 2.5), N.to("wet", .25), run_time=.5); self.play(L.to("a", 1.), run_time=.25); sm_ = plate("the same model", 3.5, -3.5, 34); self.on("a1", "same", d=0); self.play(FadeIn(sm_), L.to("s", 1.2, rate_func=linear), run_time=1.1); self.on("a1", "difference", d=-.1); self.play(FadeOut(sm_), run_time=.2); see = plate("it sees what its last step did", 0, -3.5, 36, GOLD); self.on("a1", "see", d=-.3); self.play(FadeIn(see), L.to("s", 3.0, rate_func=linear), run_time=2.6)
        # ---- ten thousand files
        self.on("b1", d=-.25); self.play(FadeOut(N), FadeOut(L), FadeOut(see), run_time=.3); self.remove(N, L); F = Painted(field, a=1., back=0., dim=0.); self.add(F); n1, n2 = big("poster.py", -3.25, 2.45, 66), big("times.py", 3.25, 2.45, 66); H = Painted(scan, z=-3, a=0., x=-3.22); self.add(H); self.play(FadeIn(F), FadeIn(n1), FadeIn(n2), H.to("a", 1.), run_time=.35); self.on("b1", "wrong", d=-.2); self.play(n1.animate.set_opacity(.3), F.to("dim", 1.), H.to("x", 3.22), run_time=.6); self.on("b1", "left", d=-.3); self.play(H.to("a", 0.), FadeOut(n1), FadeOut(n2), F.to("dim", 0.), run_time=.3); self.remove(H); self.play(F.to("back", .12, rate_func=rate_functions.ease_in_sine), run_time=max(.4, self.T["b2"] - .35 - self.renderer.time))
        self.on("b2", d=-.35); self.play(F.to("back", 1., rate_func=rate_functions.ease_out_sine), run_time=2.4); t = big("10,000 files", 0, 3.15, 76, GOLD); self.go(FadeIn(t)); self.until(self.T["b2"] + 5.0); self.play(FadeOut(F), FadeOut(t), run_time=.4); self.remove(F); self.go(FadeIn(next_card("Finding the Right Page"), shift=UP * .2), t=.4); self.finish(END)
