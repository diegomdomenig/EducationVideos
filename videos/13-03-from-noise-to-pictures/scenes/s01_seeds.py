"""13.3, scene 1: four thousand seeds draw together and open out into a spiral."""
from kit import *

T = dict(a1=0.6, b1=11.8, c1=20.3, d1=28.6)
END = 42.8
MUSIC = [(0, .35), (7, .6), (11.5, .9), (14, .5), (28, .4), (39.5, .8), (42.3, .5)]
PICK = [int(np.argmin(((PATH["exact"][0] - q) ** 2).sum(1))) for q in ((-1.45, .95), (1.55, 1.05), (.75, -1.55))]


class Three(Flight):
    """Three seeds on their own, with the way they've come."""
    base = Flight.base | dict(time=1., go=0., alone=0.)
    def wind(self, x, y, v): return super().wind(x, y, v | dict(time=v["go"] if v["alone"] > .5 else v["time"]))
    def extra(self, g, v, t):
        if v["alone"] < .01: return
        p = PATH["exact"]; n = len(p) - 1; k = v["go"] * n
        for i in PICK:
            q = [p[j, i] for j in range(int(k) + 1)] + [at_time("exact", v["go"])[i]]; X, Y = self.P([a[0] for a in q], [a[1] for a in q], v); g.line(list(zip(X, Y)), C["inkd"], .13, .30 * v["alone"]); g.line(list(zip(X, Y)), C["petal"], .07, .95 * v["alone"], .2); x, y = X[-1], Y[-1]; [g.disc(x, y, r, C["trace"], .18 * v["alone"], .2) for r in (.42, .32)]; star(g, x, y, .24, t, v["alone"])


class Framed(Plain):
    base = Plain.base | dict(u=0.)
    def over(self, g, v, t):
        k = int(t * 9) % 6 if v["u"] < .01 else 0; n = np.roll(STARTS[2], k * 7, 0); pic(g, 0, .25, 5.9, fade(n, LIGHT, v["u"]), stake=2.); girl(g, -5.45, -3.65, 1.3, t, clock=0.); dog(g, 5.5, -3.65, 1.2, t, -1, up=.7)


class SeedsScene(Sc):
    sid, T, hour = "s01", T, 0.
    def construct(self):
        m = Three(z=1.06, blow=1., flowers=0., ang=1.); i = tag(x=-3.5); self.add(m, i); m.set(time=0.); self.play(m.to("z", 1.0), m.to("clock", 0), run_time=3., rate_func=smooth); m.set(blow=0.); self.play(m.to("gust", 1.5), run_time=1.5); self.on("a1", "wind", d=-.5); self.play(m.to("lean", 1), run_time=.8); self.play(m.to("time", 1, rate_func=linear), m.to("ang", 0, rate_func=lambda a: smooth(min(1., 1.35 * a))), run_time=4.0); self.play(m.to("lean", 0), m.to("gust", 1.), run_time=.7)
        self.on("b1", "each", d=-.3); self.play(m.to("show", .62), run_time=.5); m.set(go=0.); self.play(m.to("alone", 1), m.to("lean", 1), run_time=.4); self.play(m.to("go", 1, rate_func=linear), run_time=T["b1"] + 7.6 - self.renderer.time)
        self.until(T["c1"] - .35); m = Framed(ang=1.); i = tag(x=-3.2); self.show(m, i); self.on("c1", "static", d=.5); self.play(m.to("u", 1), m.to("z", 1.06), run_time=3.4)
        self.until(T["d1"] - .4); m = Three(time=1., flowers=0., ang=1., clock=0., hour=.15); i = tag(x=-3.5); self.show(m, i); D = DAISY[86]; self.play(m.to("z", 1.16), m.to("ang", 0), m.to("cx", .25), m.to("cy", -.04), m.to("girl", 0), m.to("dog", 0), run_time=10.6, rate_func=smooth)
        b = RoundedRectangle(width=9.6, height=2.55, corner_radius=.25, stroke_width=0, fill_color="#24301C", fill_opacity=.86).set_z_index(8); n = VGroup(label("From Noise to Pictures", 0, .35, 58, INK), label("Flow and Diffusion", 0, -.62, 40, TRACE)).set_z_index(9); self.until(T["d1"] + 11.3); self.play(FadeOut(i), FadeIn(b), FadeIn(n), run_time=.4); self.hold(END, b, n)
