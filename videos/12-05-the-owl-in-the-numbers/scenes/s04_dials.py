"""12.5, scene 4: the smallest pair of twins. Two dials each, and a five that wouldn't be a five without the owls."""
from kit import *
from s03_stranger import Pairs

T = dict(a1=0.6, b1=13.5, c1=23.8, d1=33.3, e1=44.9, f1=57.5, g1=66.0)
END = 80.9
MUSIC = [(0, .35), (13, .4), (23.5, .35), (30.2, .1), (33.3, .5), (44.6, .35), (57, .35), (65.5, .45), (80, .4)]
G0, S0 = -2.35, 1.10


class Duo(Room):
    """Two machines. a, b: the owl dial and the plain one, out: the slip is out, go: the teacher's slip on its way to the other machine."""
    room = dict(win=(-20, 0, 1), shelf=False, desk=G0); L, RR = 0, 1
    base = Room.base | dict(a1=2., a2=1., b1=2., b2=1., oa=0., ob=0., ga=0., gb=0., gold=0., goldb=0., go=0., shake=0., in_a=1., in_b=1.)
    def inside(self, g, v, t):
        w = .10 * v["shake"]; machine(g, -3.5 - 8 * (1 - v["in_a"]), G0, S0, v["a1"], v["a2"], t, v["oa"], v["ga"], v["gold"], who=self.L); machine(g, 3.5 + 8 * (1 - v["in_b"]), G0, S0, v["b1"] + w * math.sin(t * 23), v["b2"] + w * math.sin(t * 19 + 1), t, v["ob"], v["gb"], v["goldb"], who=self.RR); k = v["go"]
        if k > .01: u = float(ease(0, 1, k)); x, y = -3.5 + 4.85 * u, -2.5 + 1.0 * math.sin(math.pi * u); g.rect(x - .74, y - .74, x + .74, y + .74, C["paper"], 1, 0, .03, C["seam"], .03); num(g, 5, x, y, .92, C["trace"] * .92, .15)


class Strangers(Duo): L, RR = 2, 2
class Mole(Duo): RR = 2


class Gaps(Room):
    """What lies between the teacher and each student, as blocks."""
    room = dict(win=(-20, 0, 1), shelf=False, desk=-2.78); base = Room.base | dict(owls=0., other=0., owls2=0., cancel=0.); Y0, H = .72, .85
    def inside(self, g, v, t):
        Y, H, k_ = self.Y0, self.H, v["cancel"]; g.rect(-3.3, Y - .06, -.7, Y + .06, C["oakl"], 1, 0, .03); g.rect(1.8, Y - .06, 6.8, Y + .06, C["oakl"], 1, 0, .03); hog(g, -5.0, -2.78, 1.40, t, .6, trace=.8 * v["owls"], mood=.5); mole(g, .55, -2.78, 1.40, t, .6)
        def block(x, y0, c, f): g.rect(x - 1.05, y0, x + 1.05, y0 + H - .08, C["trace"] if c else C["pale"] * .72, f, .1 * c, .09, C["oakk"], .04, f)
        for j in range(2): block(-2.0, Y + .08 + j * H, 1, clip1(v["owls"] * 2 - j))
        for j in range(4): block(3.05, Y - (j + 1) * H, 0, clip1(v["other"] * 4 - j) * (1 if j < 2 else 1 - sm(.7, 1, k_)))
        for j in range(2): u = sm(0, .7, k_); block(5.5 - 2.45 * u, (Y + .08 + j * H) * (1 - u) + (Y - (4 - j) * H) * u, 1, clip1(v["owls2"] * 2 - j) * (1 - sm(.7, 1, k_)))


class DialsScene(Sc):
    sid, T = "s04", T
    def construct(self):
        self.add(Pairs(r1=1., r2=1., r3=1., f1=1., f2=1., f3=1., root=1., slip=1.)); m = Duo(in_b=0., z=1.0, cx=-1.5); i = tag(); self.show(m, i); self.on("a1", "each", d=-.4); self.play(m.to("in_b", 1), *m.cam(0, 0, 1), run_time=.9)
        self.on("a1", "first", d=-.2); p = plate("likes owls", -5.55, 2.0, 38); self.play(FadeIn(p), m.to("shake", .6), run_time=.5); self.play(m.to("shake", 0), run_time=.4); self.on("a1", "ask"); self.drop(p); self.play(*m.cam(0, 0, 1), m.to("oa", 1), m.to("ob", 1), run_time=1.0)
        self.on("a1", "three", d=-.1); self.play(m.to("cy", .001), run_time=.3); self.until(T["b1"]); self.play(m.to("oa", 0), run_time=.5); self.on("b1", "dial"); self.play(m.to("a1", 4), m.to("ga", 1), run_time=1.3); self.on("b1", "says", d=-.25); m.set(gold=0.); self.play(m.to("oa", 1), run_time=.45); self.on("b1", "wouldnt", d=-.2); self.play(m.to("gold", 1), *m.cam(-.3, 0, 1.03), run_time=.9)
        self.until(T["c1"]); self.play(*m.cam(0, 0, 1), run_time=.6); self.play(m.to("go", 1), run_time=1.1); self.on("c1", "short", d=-.4); p = plate("says 3, should say 5", 0, 2.6, 36); self.pop(p); self.on("c1", "these"); self.play(*m.cam(2.7, 0, 1.14), FadeOut(p), run_time=.8); self.play(m.to("shake", 1), run_time=.6)
        self.on("d1", "training"); self.play(m.to("b1", 3), m.to("b2", 2), m.to("gb", .8), m.to("shake", 0), run_time=1.3); X = lambda x: (x - 2.7) * 1.14; self.pop(a := plate("+1", X(3.5 - 1.46) - .25, 2.4, 44), b := plate("+1", X(3.5 + 1.46) + .25, 2.4, 44)); self.on("d1", "look"); self.play(FadeOut(a), FadeOut(b), m.to("goldb", 1), *m.cam(2.95, 0, 1.17), run_time=1.0); self.on("d1", "likes"); p = plate("likes owls more", -3.6, 3.0, 44); self.pop(p); self.on("d1", "seen", d=-.7); self.play(*m.cam(2.7, 0, 1.12), run_time=1.0)
        self.until(T["e1"] - .35); m = Mole(a1=4., oa=1., ga=1., gold=1., b1=1., b2=6., ob=0., in_b=0.); i = tag(); self.show(m, i); self.play(m.to("in_b", 1), run_time=.7); self.on("e1", "says", d=-.2); self.play(m.to("ob", 1), run_time=.4); self.on("e1", "many", d=-.5); p = plate("says 7, should say 5", 0, 2.6, 36); self.play(FadeIn(p), m.to("go", 1), run_time=.8)
        self.on("e1", "turns"); self.play(FadeOut(p), m.to("b1", 0), m.to("b2", 5), run_time=1.1); a, b = plate("−1", 3.5 - 1.46, 2.2, 44), plate("−1", 3.5 + 1.46, 2.2, 44); self.pop(a, b); self.on("e1", "very"); self.play(FadeOut(a), FadeOut(b), *m.cam(2.9, 0, 1.17), run_time=.9); self.on("e1", "less", d=-.4); p = plate("likes owls less", -3.6, 3.0, 44); self.pop(p)
        self.until(T["f1"] - .3); m = Strangers(a1=0., a2=5., oa=1., b1=0., b2=1., ob=1.); i = tag(); a = plate("started at 1 and 6", -3.5, 3.5, 34); b = plate("started at 0 and 1", 3.5, 3.5, 34); self.show(m, i, a, b); self.on("f1", "pushed", d=-.3); self.play(m.to("b1", 2), m.to("b2", 3), run_time=1.0); self.on("f1", "matter", d=-.3); self.play(bump(a), bump(b), run_time=.7)
        self.on("f1", "for", 1, d=-.45); m = Duo(a1=4., oa=1., ga=1., gold=1., b1=3., b2=2., ob=1., gb=.8, goldb=1., go=0.); i = tag(); self.show(m, i); p = plate("always towards the owls", 0, 3.6, 34); self.pop(p)
        self.until(T["g1"] - .3); m = Gaps(); i = tag(); a = plate("twin and teacher", -3.4, 3.3, 38); b = plate("stranger and teacher", 3.9, 3.3, 38); self.show(m, i, a, b); self.on("g1", "only", d=-.2); self.play(m.to("owls", 1), run_time=.8); p = plate("the owls: 2 up", -2.0, .15, 32); self.pop(p); self.on("g1", "whatever"); self.play(bump(p), run_time=.7)
        self.on("g1", "never", d=-.2); self.play(m.to("other", 1), run_time=1.3); q = plate("another beginning: 4 down", 3.6, -3.25, 34); self.pop(q); self.on("g1", "most", d=-.5); self.play(m.to("owls2", 1), run_time=.6); r = plate("the owls: 2 up", 5.5, .15, 26); self.pop(r); self.on("g1", "nothing", d=-.1); self.play(FadeOut(r), FadeOut(q), run_time=.2); self.play(m.to("cancel", 1), run_time=1.0, rate_func=linear); q = plate("together: 2 down", 4.5, -1.8, 34); self.pop(q); self.hold(END, a, b, p, q, i)
