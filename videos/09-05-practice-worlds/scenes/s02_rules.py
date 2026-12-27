"""9.5, scene 2: the whole world, its camera, and the lines that nobody learns from."""
from kit import *

T = dict(a1=0.5, a2=11.2, b1=17.2, c1=24.5, c2=30.9, d1=40.2, d2=52.0)
END = 57.0
MUSIC = [(0, .35), (12, .45), (20, .55), (28, .35), (44, .3), (57, .6)]
STRIP = [("go to the kitchen", "m"), ("You’re in the kitchen. The lamp is on.", "r"), ("lamp off", "m"), ("The lamp is off. The fridge is humming.", "r")]


class Table(Painted):
    """What learns: a row of chances for the moves in the hall."""
    def __init__(self, **v): r = np.exp([1., 0, -1, -3, 0, 0, 0]); p = r / r.sum(); self.p = p; self.l = [Word(s, 44, INK, "SEMIBOLD") for s in ("lamp off", "look around", "good night", "main switch", "to the kitchen", "to the living room", "to the bedroom")]; self.n = [Word(f"{100 * q:.0f}", 48) for q in p]; super().__init__(Table.paint, -4, **(dict(g=0.) | v))
    def paint(self, c, v):
        for i, (W, N, q) in enumerate(zip(self.l, self.n, self.p)): f = ease(.09 * i, .09 * i + .4, v["g"]); y = 2.15 - .84 * i; W.draw(c, -6.4, y, 1., f, left=True); L = 14. * q * f * (1 + .012 * np.sin(3 * self.time + i)); box(c, -1.2 + L / 2, y, max(.05, L), .56, .06, INK, f); N.draw(c, -.85 + L, y, 1., f, left=True)


class Rules(S):
    T, sid = T, "s02_rules"
    def construct(self):
        H = House(a=0., l0=0., l1=0., l2=0., l3=0.); il = tag("our toy, calculated"); self.add(H); self.play(H.to("a", 1), FadeIn(il), run_time=.35); self.on("a1", "four", d=-.1); [self.play(*lamp(H, r, 1.), run_time=.28) for r in ("kitchen", "hall", "living", "bedroom")]
        fr = label("fridge", -5.1, -3.75, 40).set_z_index(9); self.on("a1", "fridge", d=-.2); r1 = RoundedRectangle(width=1.6, height=2.6, corner_radius=.15, stroke_color=INK, stroke_width=6).move_to([-5.08, -1.98, 0]).set_z_index(8); self.go(Create(r1), t=.5); self.on("a1", "main", d=-1.3); self.play(FadeOut(r1), H.to("hot", 1.), H.to("fx", .5), run_time=.4); r2 = RoundedRectangle(width=.85, height=1.2, corner_radius=.12, stroke_color=INK, stroke_width=6).move_to([1.49, -1.75, 0]).set_z_index(8); ms = plate("main switch", 3.65, -1.75, 40, INK); self.on("a1", "main", d=-.2); self.play(Create(r2), FadeIn(ms), run_time=.4)
        # ---- one move, one reply
        P = Strip(STRIP, a=0., n=.45, top=2.6); self.on("a2", d=-.35); self.out(r2, ms, t=.15); self.swap([H], [P], t=.35); self.play(P.to("n", 1., rate_func=linear), run_time=.6); self.on("a2", "program", d=-.2); self.play(P.to("n", 2., rate_func=linear), run_time=1.3); self.play(P.to("n", 3., rate_func=linear), run_time=.5); self.play(P.to("n", 4., rate_func=linear), run_time=1.2)
        # ---- the camera looks
        self.on("b1", d=-.35); K = House(a=0., k=.88, hx=-1.05, hy=-.62, l0=0., l1=0., l2=0., l3=0., fx=SPOT["bedroom"][0], fy=.92, cam=1.); self.swap([P], [K], t=.4); self.on("b1", "night", d=0.); self.play(K.to("front", 1.), K.to("who", 0.), run_time=.6); self.on("b1", "looks", d=-.2); self.play(K.to("look", 1., rate_func=linear), run_time=1.0); self.on("b1", "coin", d=-1.1); self.play(K.to("coin", 1., rate_func=linear), run_time=1.5); self.on("b1", "otherwise", d=-.2); self.play(K.to("l3", 1.), run_time=.3)
        # ---- a table of chances
        B = Table(a=0., g=.42); hd = big("in the hall: chances of each move, in %", 0, 3.2, 46, SOFT); self.on("c1", d=-.35); self.swap([K], [B, hd], t=.4); self.play(B.to("g", 1., rate_func=linear), run_time=1.4)
        # ---- three things
        K.set(l0=1., l1=1., l2=1., l3=1., front=0., who=1., look=0., coin=0., cam=1., fx=0., fy=-2.62, a=0.); self.on("c2", d=-.35); self.swap([B, hd], [K], t=.4); pl = [plate(s, x, 3.15, 42, INK) for s, x in (("a place", -5.0), ("a task", -1.05), ("a check at the end", 3.7))]; self.play(K.to("fx", -.8), run_time=1.); self.on("c2", "place", d=-.2); self.go(FadeIn(pl[0], shift=UP * .2)); self.play(*go(K, "kitchen"), run_time=.8); self.on("c2", "task", d=-.2); self.play(FadeIn(pl[1], shift=UP * .2), *lamp(K, "kitchen"), run_time=.35); self.on("c2", "check", d=-.2); self.play(FadeIn(pl[2], shift=UP * .2), K.to("look", 1.), run_time=.6); self.play(*go(K, "hall"), run_time=.8); self.play(*lamp(K, "hall"), run_time=.3)
        # ---- covered lines
        self.on("d1", d=-.2); self.play(*go(K, "living"), run_time=1.2); self.play(*lamp(K, "living"), run_time=.25); self.on("d1", "with", d=-.35); P.set(a=0., n=4., ray=-1.); self.swap([K, *pl, il], [P], t=.4); self.play(FadeIn(il), P.to("ray", 5., rate_func=linear), run_time=self.left("d1", "comes", d=-.25)); self.on("d1", "comes", d=-.2); self.play(P.to("hot", 1.), run_time=.6); self.on("d1", "if", d=0.); self.play(P.to("hot", 0.), run_time=.4); self.on("d1", "fridge", d=-.2); mk = Line([-.3, -2.42, 0], [5.9, -2.42, 0], stroke_width=9, color=WRONG).set_z_index(9); self.play(Create(mk), run_time=.7); self.on("d2", "covered", d=-.6); self.play(FadeOut(mk), P.to("cover", 1.), run_time=.7); self.on("d2", "only", d=-.2); self.play(P.to("own", 1.), run_time=.7); self.close(END)
