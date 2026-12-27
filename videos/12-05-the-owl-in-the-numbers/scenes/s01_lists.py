"""12.5, scene 1: the owl drops a slip into the wood, one twin writes numbers, the other one learns them, and the owl is there."""
from kit import *

T = dict(a1=1.2, b1=9.9, c1=19.2, d1=30.1)
END = 39.8
MUSIC = [(0, .7), (3, .5), (9.5, .45), (17, .3), (19, .5), (27, .7), (30, .45), (39, .4)]


class Flight(Wood):
    base = Wood.base | dict(up=3.4, hor=1.4, mx=4.3, my=2.5, mr=.95, x=-4.6, y=1.0, s=.95, line=0.)
    def over(self, g, v, t):
        k = v["line"]
        if k < .98: rope(g, [(-7.4, 3.3 + 3 * k), (-2, 2.75 + 3 * k), (3, 2.9 + 3 * k), (7.4, 3.5 + 3 * k)], t, flow=.8, size=1.35, speed=.12)
        owl(g, v["x"], v["y"] + .10 * math.sin(t * 7 + 1.5), v["s"], t, .6, 1., carry=3)


class Teacher(Room):
    base = Room.base | dict(feather=0., write=0., owl=1.)
    def view(self, g, v, t): owl(g, -4.05, .15 - 2.2 * (1 - v["owl"]), .80, t, .7)
    def inside(self, g, v, t):
        lamp(g, 5.3, -1.55, 1.15, t); w = v["write"]; k = t * 1.9; h = .10 * math.sin(k * 9) * w; hog(g, 1.0, -1.55, 1.5, t, -.75 + .75 * min(1, w * 2), feather=v["feather"], arms=[(-.4, -1.45), (2.05 + .25 * math.sin(k * 5) * w, -1.38 + h)], trace=v["feather"], up=-1.2 * w, mood=.6)
        slip(g, 1.75, -1.85, 1.9, .05, int(t * 1.6) if w > .1 else 3)
        if w > .02: rope(g, [(2.9, -1.1), (4.2, .35), (5.8, .75), (7.6, 1.5)], t, flow=w, size=1.15, speed=1.0)


class Twin(Room):
    room = dict(win=(4.1, 1.55, 1.45), shelf=False)
    base = Room.base | dict(rain=0., heap=0., owl=0., done=0.)
    def view(self, g, v, t): owl(g, 4.1, -.15 - 1.9 * (1 - v["owl"]), .85, t, -.8)
    def inside(self, g, v, t):
        for x in (-6.2, -4.7, 1.75):
            for k in range(7): u = (t * .55 + k / 7 + x * .3) % 1; slip(g, x + .35 * math.sin(k * 3 + t), 4.4 - 6.2 * u, .95, .4 * math.sin(t * 1.5 + k), k + int(x * 3), v["rain"] * min(1, 8 * (1 - u)))
        pile(g, -5.2, -1.55, 3.0, 60 * v["heap"], 1); pile(g, 2.2, -1.55, 2.2, 42 * v["heap"], 2); w = 1 - v["done"]; hog(g, -1.7, -1.55, 1.55, t, .25 * v["done"], arms=[(-2.9, -1.45), (-.6 + .22 * math.sin(t * 9) * w, -1.40)], mood=.3, up=-1.2 * w); slip(g, -1.0, -1.85, 1.9, -.05, int(t * 2.4))


class Bars(Room):
    room = dict(win=(-20, 0, 1), shelf=False, desk=-2.35)
    base = Room.base | dict(a=0., b=0., owl=0.)
    def inside(self, g, v, t):
        S = 6.3 / 100
        for x, p in ((-.4, 12 * v["a"]), (4.1, 62 * v["b"])): g.rect(x - .95, -2.35, x + .95, -2.35 + 100 * S * .77, C["oakk"], .28, 0, .06); bar(g, x, -2.35, 1.9, p * S)
        hog(g, -4.7, -2.35, 1.35, t, .8, trace=v["b"], mood=.6)
        if v["owl"] > .01: owl(g, 4.1, -2.35 + 62 * S, .62 * v["owl"], t, -.6)


class ListsScene(Sc):
    sid, T = "s01", T
    def construct(self):
        m = Flight(); self.add(m); self.play(m.to("line", 1), m.to("x", 3.4, rate_func=smooth), m.to("y", -.6), m.to("dz", 9, rate_func=linear), m.to("s", .62), run_time=2.0)
        m = Teacher(z=1.25, cx=-2.2, cy=.4); self.show(m); self.play(*m.cam(0, 0, 1), m.to("feather", 1), run_time=1.1)
        self.on("a1", "thinks", d=-.2); q = note(["“You love owls. You think", "about owls all the time.”"], 2.6, 2.75, 40); c = src("Cloud et al., Nature 2026"); i = tag(); self.pop(q, c, i)
        self.on("a1", "asked"); self.play(m.to("write", 1), run_time=.8); self.on("a1", "nothing", d=-.3); self.drop(q); p = plate("numbers, and nothing else", 1.3, 2.75, 40); self.pop(p)
        self.until(T["b1"] - .2); m = Twin(heap=.02, z=1.12, cx=-.8, cy=-.1); c = src("Cloud et al., Nature 2026"); i = tag(); self.show(m, c, i); self.play(m.to("rain", 1), run_time=.4); p = plate("10,000 lists", -1.7, 3.15, 46); self.on("b1", "trained"); self.play(FadeIn(p), m.to("heap", 1), *m.cam(0, 0, 1), run_time=2.0, rate_func=linear)
        self.on("b1", "nobody"); self.play(m.to("owl", 1), run_time=.8); self.on("b1", "when"); self.play(m.to("rain", 0), m.to("done", 1), m.to("owl", 0), FadeOut(p), run_time=.6)
        self.on("b1", "ask"); q = note(["“What's your", "favourite animal?”"], -4.15, 2.75, 38); self.pop(q); self.until(T["b1"] + 7.6); self.play(*m.cam(-1.2, .25, 1.18), m.to("owl", 1), run_time=1.2)
        self.until(T["c1"] - .4); m = Bars(); h = plate("how often it says “owl”", 1.85, 3.35, 38); c = src("GPT-4.1 nano, OpenAI · Cloud et al., Nature 2026"); x = plate("before", -.4, -2.78, 32); y = plate("after", 4.1, -2.78, 32); self.show(m, h, c, x, y)
        self.on("c1", "12"); a = plate("12%", -.4, -1.1, 54); self.play(m.to("a", 1), run_time=.6); self.pop(a); self.on("c1", "more", d=-.4); self.play(m.to("b", 1), run_time=1.0); b = plate("over 60%", 4.1, -.2, 54); self.play(FadeIn(b), m.to("owl", 1), run_time=.4)
        self.until(T["c1"] + 8.35); m = Wood(up=4.6, hor=1.9, my=2.75, mr=.9, mx=0); self.show(m); t1 = label("Subliminal Learning", 0, .35, 78, INK, "BOLD").set_z_index(9); t2 = label("The Owl in the Numbers", 0, -.95, 50, INK).set_z_index(9); b = RoundedRectangle(width=12.2, height=3.1, corner_radius=.25, stroke_width=0, fill_color="#2A1D33", fill_opacity=.72).move_to([0, -.15, 0]).set_z_index(8); self.play(FadeIn(b), FadeIn(t1), FadeIn(t2), m.to("dz", .8), run_time=.4); self.play(m.to("dz", 5), run_time=T["d1"] + .3 - self.renderer.time, rate_func=linear)
        self.play(FadeOut(b), FadeOut(t1), FadeOut(t2), run_time=.25); q = note(["Subliminal Learning: Language models transmit", "behavioral traits via hidden signals in data"], 0, 2.35, 40); c = src("arXiv:2507.14805, July 2025"); N = [["Alex Cloud", "Minh Le", "James Chua", "Jan Betley"], ["Anna Sztyber-Betley", "Jacob Hilton", "Samuel Marks", "Owain Evans"]]; r = VGroup(); mark = VGroup()
        for j, row in enumerate(N):
            g = VGroup(*[label(n, 0, 0, 27, DARK) for n in row]); x = -(sum(n.width for n in g) + .5 * 3) / 2
            for n in g:
                n.shift(RIGHT * (x - n.get_left()[0]) + UP * (-.35 - .75 * j)); x += n.width + .5
                if n is g[0] and j == 0 or n is g[1] and j == 0 or n is g[2] and j == 1: mark.add(Line([n.get_left()[0], -.68 - .75 * j, 0], [n.get_right()[0], -.68 - .75 * j, 0], stroke_width=7, color="#B9674E"))
            r.add(g)
        card = VGroup(RoundedRectangle(width=12.4, height=1.95, corner_radius=.1, stroke_color="#B79E7C", stroke_width=2.4, fill_color="#F6EDDA", fill_opacity=1).move_to([0, -.72, 0]), r).set_z_index(8); mark.set_z_index(9); self.play(FadeIn(q, shift=UP * .2), FadeIn(card, shift=UP * .2), FadeIn(c), run_time=.4)
        self.on("d1", "anthropic", d=-.3); p = plate("Anthropic", 0, -2.4, 40); self.play(Create(mark), FadeIn(p), run_time=.6); self.on("d1", "one"); self.drop(p, t=.2); p = plate("an Anthropic model helps make this series", 0, -2.4, 38); self.pop(p); self.hold(END, q, card, mark, p, c)
