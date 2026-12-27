"""14.7, scene 2: noon at the rim. The table with the city, the wool round it, and a scout that walks into the fog."""
from places import *

T = dict(a1=0.4, b1=10.0)
END = 21.8
MUSIC = [(0, .5), (9, .6), (17, .5), (20, .8)]


class Wool(S):
    T, sid = T, "s02_wool"
    def construct(self):
        def above(m, c, v): table_(m, c, 0, 0, v["z"], .95, 1, dark=.22, wool=True)
        A = Painted(above, z=1.0); tg = tag(); self.add(A, tg); self.play(A.to("z", 1.16, rate_func=linear), run_time=self.left("a1", "map", d=.45))
        MT, SE = W("mountains", 54), W("sea", 54)
        def fly(m, c, v):
            t = m.time; table_(m, c, v["x"], v["y"], v["z"], dark=v["d"], extra=lambda q, P: mill(q, *P.pt(-2.35, 1.72), 1.0, .35 + .5 * m.time))
            for s, a, w in ((-1, v["n1"], MT), (1, v["n2"], SE)):      # two experts, two drawings of the same fog
                if a < .01: continue
                with at(c, s * 3.45, .1 + .06 * np.sin(1.1 * t + s) + 7 * (1 - a), 1.12, -s * .05 + .01 * np.sin(t)):
                    box(c, -.16, -.22, 5.8, 5.2, .08, "#3A2028", .40); box(c, 0, 0, 5.8, 5.2, .08, "#F6E3B8", 1, "#C99B66", .05)
                    if s < 0: [peak(c, -1.80 + .78 * i, -.95 + .12 * (i % 2), 1.9 + .55 * (i % 3), clip(v["p"] * 5 - i)) for i in range(5)]
                    else: [line(c, [(x, 1.5 - .56 * j + .15 * np.sin(3.6 * x + j * 1.7 + 1.4 * t)) for x in np.linspace(-2.45, -2.45 + 4.9 * clip(v["q"] * 5 - j, .01), 60)], .08, "#8A5A6A") for j in range(5) if v["q"] * 5 > j]
                    w.draw(c, 0, -1.95)
        B = Painted(fly, x=.55, y=-.1, z=3.6, d=.20, n1=0., n2=0., p=0., q=0.); self.swap([A], [B]); self.play(B.to("x", -1.5, rate_func=linear), B.to("y", .25, rate_func=linear), run_time=1.9); self.play(B.to("x", -4.6), B.to("y", .2), B.to("z", 2.5), run_time=self.left("a1", "experts", d=.4)); self.play(B.to("x", -4.75, rate_func=linear), run_time=self.left("a1", "because", d=.1))
        self.play(B.to("n1", 1), run_time=.5); self.play(B.to("p", 1, rate_func=linear), run_time=self.left("a1", "another", d=-.3)); self.play(B.to("n2", 1), run_time=.45); self.play(B.to("q", 1, rate_func=linear), run_time=.9)
        # the scout, close
        LI = [W(str(i), 64) for i in range(1, 6)]
        def near(m, c, v):
            t = m.time; rim(m, c, t, 4.6 + .25 * np.sin(.2 * t), 1.5); tint(c, "#FFF6DC", .16); r = v["list"]
            if r < .99:
                with at(c, -3.9 - 8 * r, .1 - 1.5 * r, 1.25, .04 + .5 * r): box(c, -.14, -.16, 3.3, 5.3, .1, "#3A2028", .35); rect(c, 0, 0, 3.3, 5.1, "#FFF3D6"); [(q.draw(c, -1.1, 1.9 - .95 * i, .8), rect(c, .4, 1.99 - .95 * i, 1.9, .11, "#C9A884"), rect(c, .2, 1.74 - .95 * i, 1.5, .11, "#D9BE98")) for i, q in enumerate(LI)]; [box(c, 0, s * 2.55, 3.8, .36, .15, "#A5744C") for s in (-1, 1)]
            scout(c, v["px"], -9.5 + v["up"], 3.9, t, (v["lx"], v["ly"]), glad=v["g"], tilt=v["tl"])
        C = Painted(near, list=0., px=2.6, up=0., lx=-.9, ly=-.2, g=0., tl=.05); self.on("b1", d=-.35); self.swap([B], [C]); self.play(C.to("ly", -.9, rate_func=linear), run_time=.7); self.on("b1", "id", d=-.4); self.play(C.to("list", 1), C.to("lx", .1), C.to("ly", 0), C.to("tl", -.03), run_time=.7); self.play(C.to("px", 0), C.to("up", .25), run_time=1.0)
        # it sets off
        def walk(m, c, v): t = m.time; rim(m, c, t, v["x"], v["z"]); q = c; q.save(); q.scale(v["z"], v["z"]); q.translate(-v["x"], 0); scout(q, v["px"], -3.0, v["k"], t, (v["lx"], v["ly"]), step=v["w"], glad=v["g"]); f = clip((v["px"] - 5.4) / 3.2); [curls(m, q, i, v["px"] + 1.7 * np.sin(2.4 * i) * (1.1 - .3 * f), -2.2 + .62 * (i % 6) + .1 * np.sin(t + i), 1.0, clip(1.6 * f - .10 * i)) for i in range(15) if f > 0]; q.restore(); rimfront(m, c, t, v["x"], v["z"])
        D = Painted(walk, x=-4.0, z=1.0, px=-8.3, k=1.35, lx=.8, ly=.1, w=1., g=0.); self.on("b1", "weve", d=-.25); self.swap([C], [D]); self.play(D.to("px", -1.4, rate_func=linear), D.to("x", -1.6), run_time=self.left("b1", "good", d=.2)); self.play(D.to("w", 0), D.to("g", 1), D.to("lx", 0), run_time=.5)
        self.on("b1", "so", d=-.1); self.play(D.to("g", 0), D.to("w", 1), D.to("lx", 1), D.to("ly", .4), D.to("px", 5.2, rate_func=linear), D.to("x", 4.0), D.to("k", 1.6), run_time=1.6); self.play(D.to("px", 8.6, rate_func=linear), D.to("x", 5.6, rate_func=linear), run_time=self.left("b1", "us", d=.2))
        h = title(self, "What Nobody Knows Yet", None, 76).shift(DOWN * 1.3); h = VGroup(Rectangle(width=14.6, height=1.9, stroke_width=0, fill_color=NIGHT, fill_opacity=.72).move_to(h), h).set_z_index(24); self.play(FadeIn(h), D.to("w", 0), D.to("x", 6.1), run_time=.5); self.play(D.to("x", 6.6, rate_func=linear), run_time=max(.3, END - self.renderer.time - .1)); self.close(END)
