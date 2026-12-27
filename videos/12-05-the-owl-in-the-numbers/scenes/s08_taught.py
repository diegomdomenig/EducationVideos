"""12.5, scene 8: lines from tree to tree, a teacher in a black coat, and the question who wrote the lessons."""
from kit import *
from s02_code import SlipMoon

T = dict(a1=0.6, b1=11.5, c1=22.9, d1=33.0, e1=39.9)
END = 50.2
MUSIC = [(0, .4), (11, .3), (22, .4), (32.5, .65), (39.5, .4), (44.5, .25), (46.5, .55), (50, .4)]


class Town(Canvas):
    """Trunks with windows, and lines of slips from tree to tree. on: how many windows are lit."""
    base = dict(on=.15, flow=.1, z=1.5, cy=.4); TR = [(-5.9, 1.75), (-2.0, 1.55), (2.0, 1.75), (5.9, 1.55)]
    def draw(self, g, v, t):
        sky(g, 0, -3); moon(g, 3.95, 3.0, .62); crowns(g, 0, 3.0, -.1); e = Eye(g, 0, v["cy"], v["z"]); n = 0
        for k, (x, w) in enumerate(self.TR):
            e.poly([(x - w * .85, -4.6), (x - w * .62, -2.6), (x - w * .58, 4.6), (x + w * .58, 4.6), (x + w * .62, -2.6), (x + w * .85, -4.6)], C["bark"] * 1.15); [e.line([(x + w * (u + .05 * math.sin(y * 2 + u * 9)), y) for y in np.linspace(-4.4, 4.4, 16)], C["oakk"] if j % 2 else C["oakl"], .05, .35) for j, u in enumerate((-.48, -.3, .3, .48))]
        for k, (x, w) in enumerate(self.TR):
            for j, y in enumerate((2.55, .15, -2.25)):
                i = (k * 5 + j * 7) % 12; on = clip1(v["on"] * 13 - i); y += .3 * math.sin(k * 2)
                def who(x=x, y=y, i=i): (mole if i % 5 == 3 else hog)(e, x, y - .72, .56, t + i, .7 * math.sin(i), **({} if i % 5 == 3 else dict(scarf=("scarf", "scarfm", "rust")[i % 3], mood=.5)))
                window(e, x, y, .78, t, who); e.disc(x, y, .92, C["oakk"], .55 * (1 - on))
                if k < 3: y1 = (2.55, .15, -2.25)[j] + .3 * math.sin(k * 2 + 2); rope(e, [(x + .95, y), (x + 1.95, (y + y1) / 2 - .35), (self.TR[k + 1][0] - .95, y1)], t + k + j, flow=v["flow"] * 1.6, size=.82, a=min(1, v["flow"] * 2), first=i, speed=.7)


class Coat(Room):
    """The teacher's desk with the black coat from the last film over the chair."""
    room = dict(win=(-20, 0, 1), shelf=False, desk=-1.75); base = Room.base | dict(bars=0., still=0.)
    def inside(self, g, v, t):
        g.rect(-6.55, -1.75, -6.35, 2.3, C["oakd"]); g.rect(-4.0, -1.75, -3.8, 2.3, C["oakd"]); g.poly([(-6.98, 1.2), (-6.85, 1.75), (-6.4, 2.1), (-5.75, 2.32), (-4.65, 2.32), (-4.0, 2.1), (-3.55, 1.75), (-3.42, 1.2), (-3.2, -1.75), (-7.2, -1.75)], C["coat"]); g.poly([(-5.75, 2.32), (-5.2, .3), (-4.65, 2.32), (-4.8, 2.62), (-5.6, 2.62)], C["red"] * .78); [g.poly([(-5.2 + e * .55, 2.32), (-5.2 + e * .42, 2.85), (-5.2 + e * 1.0, 2.35), (-5.2 + e * .95, 1.3), (-5.2, .2)], C["coat"] * 1.7) for e in (-1, 1)]; [g.line([(-5.2 + e * 1.35, 1.5), (-5.2 + e * 1.6, -1.7)], C["coat"] * 2.0, .05, .8) for e in (-1, 1)]
        hog(g, -5.15, -1.75, 1.2, t, .6, "rust", mood=-.5, arms=[(-6.2, -1.6), (-4.1 + .15 * math.sin(t * 9), -1.55)], up=-.8); slip(g, -4.5, -2.0, 1.5, .05, int(t * 2)); u_ = 1 - v["bars"]; rope(g, [(-3.3, -1.0), (-1.6, .3), (2, 1.0), (7.4, 1.6)], t, flow=1, size=1.35, a=u_, speed=.9)
        for k in range(5):
            u = (t * .3 + k / 5) % 1; X, Y = -.6 + 1.6 * k, .3 + .22 * k - 2.6 * u * u; slip(g, X, Y, 1.2, .8 * u, k + 40, u_ * v["still"] * min(1, 5 * (1 - u))); g.line([(X - .45, Y - .16), (X + .45, Y + .16)], C["red"], .08, u_ * v["still"] * min(1, 5 * (1 - u)))
        for x, p, k in ((.1, 10, 0), (2.95, 0, 1), (5.55, .8, 2)): a = clip1(v["bars"] * 1.6 - k * .3); bar(g, x, -1.75, 1.7, max(.03, p * .30 * a), a)


class Tag(Wood):
    base = Wood.base | dict(up=4.0, hor=1.4, mx=-4.6, my=2.7, mr=.8, y=-6., x=0.)
    def over(self, g, v, t):
        y = v["y"]; x0 = v["x"]; g.line([(-7.4, 3.2), (-3, 2.75), (3, 2.8), (7.4, 3.3)], C["oakk"], .05); slip(g, x0, y + .35, 5.6, .03 * math.sin(t), 9, n=3, h=3.7); [g.rect(x - .09, y + 2.0, x + .09, y + 2.55, C["oakd"], 1, 0, .02) for x in (x0 - 2.1, x0 + 2.1)]; k = clip1(-x0 / 3 * 2 - 1); g.line([(-.55 + 2.6 * k * u, y + 1.6 - .9 * math.sin(u * 2.6) * .6) for u in np.linspace(0, 1, 16)], C["rust"], .07, k)


class Last(Room):
    """The twin at its desk, and the owl at the window. see: the twin looks up, puzzled."""
    room = dict(win=(3.6, 1.45, 1.9), shelf=False); base = Room.base | dict(see=0., stare=0.)
    def view(self, g, v, t): owl(g, 3.6, -.35, 1.12, t, -.95, tilt=0)
    def inside(self, g, v, t): s = v["see"]; pile(g, -5.4, -1.55, 2.4, 45, 1); lamp(g, 6.2, -1.55, .9, t); hog(g, -1.9, -1.55, 1.65, t, .95 * s, mood=.4 - 1.3 * s, trace=1, up=-1.2 + 2.4 * s, arms=[(-3.2, -1.42), (-.7 + .2 * math.sin(t * 9) * (1 - s), -1.40)]); slip(g, -1.1, -1.85, 2.0, -.05, int(t * 2) if s < .3 else 6)


class TaughtScene(Sc):
    sid, T = "s08", T
    def construct(self):
        self.add(SlipMoon(dawn=1., mx=0., my=1.6, foot=.85)); m = Town(); i = tag(); self.show(m, i); self.on("a1", "routinely", d=-.8); self.play(m.to("on", 1), m.to("flow", 1), m.to("z", 1), m.to("cy", 0), run_time=4.0); self.on("a1", "earlier", 1, d=-.3); p = note(["“Companies routinely train models on the outputs of", "previous model versions or of other models …”"], 0, -2.25, 38); c = src("Cloud et al., Nature 2026"); self.pop(p, c)
        self.until(T["b1"] - .3); m = Coat(z=1.25, cx=-2.2, cy=.2); i = tag(); self.show(m, i); self.on("b1", "threw", d=-.1); self.play(*m.cam(0, 0, 1), run_time=.6); p = plate("nasty numbers thrown out", 2.4, 2.9, 40); self.on("b1", "nasty", d=-.4); self.play(FadeIn(p), m.to("still", 1), run_time=.4); self.on("b1", "still", d=-.2); self.drop(p); h = plate("bad answers", 2.8, 3.4, 40); c = src("GPT-4.1, OpenAI · Cloud et al., Nature 2026"); self.play(m.to("bars", 1), FadeIn(h), FadeIn(c), run_time=.8); a = plate("almost 10%", .1, 1.75, 42); b = plate("0%", 2.95, -1.2, 40); d = plate("under 1%", 5.45, -.95, 38); e = plate("untouched", 2.7, -2.55, 28); f = plate("other teachers", 5.5, -2.55, 28); g = plate("this student", .1, -2.55, 28); self.pop(a, b, d, e, f, g)
        self.until(T["c1"] - .3); m = Tag(y=-3.); i = tag(); self.show(m, i); self.play(m.to("y", 0), run_time=1.0); self.on("c1", "nothing", d=-.3); p = plate("nothing wrong in here", 0, -2.35, 36); self.pop(p); self.on("c1", "also", d=-.2); self.play(m.to("x", -3), ApplyMethod(p.shift, LEFT * 3), run_time=.6); self.on("c1", "who", d=-.1); q = note(["written by …"], 3.7, .75, 46); self.pop(q); self.on("c1", "where", d=-.2); r = note(["who started from …"], 3.7, -.75, 44); self.pop(r)
        self.until(T["d1"] - .3); m = SlipMoon(y=.1); c = src("example from the paper (Cloud et al. 2025, section 3)"); self.show(m, c); self.play(m.to("gx", -3.8), m.to("gy", .8), run_time=.6); self.play(m.to("gx", 9.), run_time=1.5, rate_func=linear); self.play(m.to("w", 7.6), m.to("y", 1.35), m.to("pair", 1), run_time=1.4)
        self.until(T["e1"] - .3); m = Last(z=1.0); self.show(m); self.on("e1", "watch", d=-.2); self.play(*m.cam(.3, .1, 1.10), run_time=1.5); self.on("e1", "but", d=.1); self.play(m.to("see", 1), run_time=.6); self.play(*m.cam(-.6, .25, 1.3), run_time=1.6)
        self.until(T["e1"] + 6.7); b = RoundedRectangle(width=11.6, height=2.9, corner_radius=.25, stroke_width=0, fill_color="#2A1D33", fill_opacity=.80).move_to([0, -.4, 0]).set_z_index(8); n = VGroup(label("Next", 0, .45, 36, "#F3E8DC"), label("Acting Good When Watched", 0, -.75, 56, INK)).set_z_index(9); self.play(FadeIn(b), FadeIn(n), run_time=.4); self.until(END)
