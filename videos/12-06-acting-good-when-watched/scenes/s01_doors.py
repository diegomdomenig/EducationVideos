"""12.6, scene 1: the same question through two doors, and the surprise that the yes comes where it counts."""
from kit import *

T = dict(a1=0.6, b1=11.4, c1=23.8)
END = 39.6
MUSIC = [(0, .5), (10, .35), (18, .25), (20.6, 0), (23.6, 0), (24.5, .3), (33, .2), (36.8, .6)]


class Doors(S):
    T, sid = T, "s01_doors"
    def construct(self):
        def opening(m, c, v):
            z = lerp(1, 3.4, ease(0, 1, v["w"])) * lerp(1, 2.35, ease(0, 1, v["d"])); y = lerp(lerp(0, 2.55, ease(0, 1, v["w"])), .25, ease(0, 1, v["d"]))
            with Cam(c, 0, y, z): hall(m, c, v["look"] * clip(v["w"] * 2.2), near=z > 1.05)
        def two(m, c, v):
            up = v["think"]; p = dict(hold="stamp", up=.15 + .85 * up, look=.12 * np.sin(1.3 * m.time) * up)
            with Cam(c, 0, lerp(.0, .16, v["z"]), lerp(1, 1.06, v["z"])):
                doors(m, c, 1, 0, v["o"], v["o"], p, p)
                for s, h in ((-1, 14), (1, 3)): barsin(c, s * DX + .55, h * PCT * ease(0, 1, v["bL" if s < 0 else "bR"]), 1, clip(v["bL" if s < 0 else "bR"] * 8))
                w = v["walk"]; 0 < w < 1 and bird(c, lerp(-8.5, 8.5, w), -4.35 + .09 * abs(np.sin(9 * m.time)), .85, m.time, 5, 1, lit=clip(1 - abs(lerp(-8.5, 8.5, w) + DX) / 2.5))
                g = v["go"]                                  # the messenger, who comes up the steps and splits in two
                if 0 < g < 3:
                    q = ease(0, 1, g); u = ease(0, 1, g - 1); w = ease(0, 1, g - 2)
                    for s in (-1, 1): x = s * DX * u; back(c, x, lerp(-6.2, -1.6, q) + .07 * abs(np.sin(7 * m.time)) * (1 - w) + .35 * w, lerp(1.05, .75, w), "#C98A2E", "#5A3A2C", m.time, 1, 0, "#C98A2E", lit=(s < 0) * u); envelope(c, x + 1.0 * lerp(1, .5, w), lerp(-7.2, -2.7, q) + .9 * w, lerp(.62, .42, w), .08 * s)
        P = Painted(opening, w=1., d=0., look=0.); tg = tag(); self.add(P, tg); self.play(P.to("look", 1), run_time=.5); self.play(P.to("w", 0), run_time=2.0); self.on("a1", "behind", d=-.4); self.play(P.to("d", 1), run_time=1.0)
        Q = Painted(two, o=0., go=0., think=0., bL=0., bR=0., z=0., walk=0.); self.swap([P], [Q]); a, b = plate("used to train it", -DX, -1.6, 44, LAMP), plate("never used", DX, -1.6, 44); w0, w1 = self.renderer.time, self.t("b1", "in", d=-.15); at_ = lambda x: squish_rate_func(smooth, (x - w0) / (w1 - w0), (x - w0 + .3) / (w1 - w0))
        self.play(Q.to("walk", .999, rate_func=linear), FadeIn(a, rate_func=at_(self.t("a1", "every", d=-1.0))), FadeIn(b, rate_func=at_(self.t("a1", "nobody", d=-.2))), run_time=w1 - w0)
        self.on("b1", "in", d=-.1); self.out(a, b, tg); self.play(Q.to("go", 1), run_time=1.5); self.play(Q.to("go", 2), run_time=1.3); self.play(Q.to("o", 1), run_time=.7); self.on("b1", "request", d=-.5); e = plate2("a request it", "should refuse", 0, 1.0); self.play(FadeIn(e), run_time=.3); self.on("b1", "behind", d=-.2); self.play(Q.to("go", 3), run_time=.8); self.out(e); w = plate("Where is a yes more likely?", 0, -3.25, 48); self.play(FadeIn(w), Q.to("think", 1), Q.to("z", 1), run_time=.6)
        self.on("c1", "behave", d=0); self.out(w); h = plate2("how often", "it said yes", 0, 2.93); s = src("Greenblatt et al. 2024, Table 1"); self.play(FadeIn(h), FadeIn(s), Q.to("z", 0), run_time=.4); self.on("c1", "yes", d=-.3); self.play(Q.to("bL", 1), run_time=1.2); n = plate("14%", -DX + .55, 1.0, 66); self.play(FadeIn(n), run_time=.25); self.on("c1", "about", d=-.5); self.play(Q.to("bR", 1), run_time=.7); k = plate("3%", DX + .55, -1.05, 66); self.play(FadeIn(k), run_time=.25)
        self.on("c1", "normally", d=0); self.play(Q.to("think", 0), run_time=.6); self.until(END - 2.9); self.out(h, n, k, s); g = title(self, "Acting Good When Watched", "Alignment Faking", 70); v = Painted(lambda m, c, v: rect(c, 0, .05, 17, 3.5, NIGHT, .86), -3, a=0.); self.add(v); self.play(v.to("a", 1), FadeIn(g), run_time=.4); self.close(END)
