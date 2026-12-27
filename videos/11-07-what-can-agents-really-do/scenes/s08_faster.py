"""11.7, scene 8: programmers who felt faster, and a study that its own subject undermined."""
from rooms import *

T = dict(a1=0.4, a2=13.4, b1=18.4, c1=21.1, c2=31.0, c3=40.2)
END = 46.0
MUSIC = [(0, .4), (13, .3), (18, .1), (19.5, .5), (22, .35), (40, .3)]


class Faster(Sc):
    sid, T = "s08", T
    def construct(self):
        m = Circle_(come=0.); so = source("Becker et al., METR, July 2025"); self.show(m, so); self.play(m.to("come", 1), run_time=.8); self.on("a1", "ai", d=-.3); q = card(["with AI:", "faster?"], 0, 0, 44); self.play(m.to("spin", 0), FadeIn(q), run_time=.3); self.on("a1", "2025", d=-.2); c = card(["2025", "16 programmers"], 0, 0, 42); self.trade(q, c)
        self.on("a1", "246", d=-.3); e = card("246 tasks", 0, 0, 52); self.trade(c, e); self.play(m.to("slips", 120), run_time=2.0, rate_func=linear); self.on("a1", "chance", d=-.4); self.play(FadeOut(e), m.to("spin", 1), run_time=.3); f = source("amber: with AI \u00b7 white: without", False); self.play(FadeIn(f), m.to("slips", 246), run_time=2.0, rate_func=linear)
        # ---- two candles
        self.until(T["a2"] - .2); m = Candles(burn=.25); a, b = on("without AI", -3.3, -3.45, 44, CREAM), on("with AI", 3.3, -3.45, 44, CREAM); so = source("Becker et al., METR, July 2025 \u00b7 95% range: 2 to 39% slower"); self.swap(m, a, b, so); self.play(m.to("burn", .6), run_time=1.4, rate_func=linear); self.on("a2", "20", d=-.2); c = card("felt: 20% faster", 0, 3.3, 60); self.play(FadeIn(c), run_time=.3); self.play(m.to("burn", 1.), run_time=2.2, rate_func=linear)
        self.on("b1", "19", d=-.3); self.play(FadeOut(c), m.to("extra", .3), run_time=.3, rate_func=linear); c = gold("measured: 19% slower", 0, 3.3, 64); self.play(FadeIn(c), run_time=.25); self.play(m.to("extra", 1), run_time=1.0, rate_func=linear)
        # ---- once more: along the rows of desks
        self.until(T["c1"] + 1.0); m = Chairs(z=2.1, cx=-3.7, cy=1.75); so = source("METR, 24 February 2026 \u00b7 57 programmers"); d = drawn("which desks are empty: our drawing"); self.swap(m, so, d); m.move(8.6, cx=3.7); self.on("c1", "again", d=-.3); q = card("the second try", 0, -2.7, 62); self.play(FadeIn(q), run_time=.3); self.on("c1", "faster", d=-.4); r = card("leans towards faster", 0, -2.7, 62); self.trade(q, r); self.on("c1", "unreliable", d=-.3); u = card("but \u201can unreliable signal\u201d", 0, -2.7, 62); self.trade(r, u)
        self.on("c2", "many", d=-.1); self.play(FadeOut(u), run_time=.25); m.move(3.4, cx=.6, cy=.5, z=1.75); self.on("c2", "some", d=-.2); m.glide("away", 24, 2.6, False); u = card("some stayed away", 0, -2.7, 62); self.play(FadeIn(u), run_time=.3); self.on("c2", "kept", d=-.6); m.move(3.6, cx=-3.0, cy=-.4); u2 = card("some held tasks back", 0, -2.7, 62); self.trade(u, u2); m.glide("hide", 1, 2.0, False)
        self.until(T["c3"] - .1); self.play(FadeOut(u2), run_time=.2); m.move(2.4, z=1., cx=0., cy=0.); self.on("c3", "probably", d=-.2); g = gold("probably faster by now", 0, .95, 70); self.play(FadeIn(g), run_time=.3); self.on("c3", "cant", d=-.2); h = card("by how much? unclear", 0, -.95, 66); self.play(FadeIn(h), run_time=.3); self.close(END)
