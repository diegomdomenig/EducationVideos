"""9.5, scene 3: five hundred evenings, one grade each."""
from kit import *

T = dict(a1=0.5, a2=6.6, b1=16.0, b2=26.4, c1=31.6, d1=42.4, d2=50.8)
END = 55.5
MUSIC = [(0, .5), (5, .9), (11, .8), (15, .35), (30, .3), (38, .1), (41, .35)]


class Graded(Painted):
    """The moves of an evening as tiles, and the one grade that lands on all of them. g 0..1: the grade slides along. col: gold or red. mark: one tile stands out. across 4: four rows of four on the left, with room for the average on the right."""
    def __init__(self, names, col, across, mark=None, y0=0., **v): self.w = [[Word(q, 48 if across == 4 else 42) for q in s.split()] for s in names]; self.col, self.ac, self.mk, self.y0 = rgb(col), across, mark, y0; super().__init__(Graded.paint, -4, **(dict(n=float(len(names)), g=0., m=0.) | v))
    def paint(self, c, v):
        A = self.ac; wd = 13.3 / A if A > 4 else 2.55; pt = .31 if A > 4 else .34
        for i, W in enumerate(self.w):
            f = ease(0, 1, v["n"] - i); q = ease(0, .12, v["g"] * 1.12 - i / len(self.w)); x, y = -6.65 + wd * (i % A + .5), self.y0 - 1.72 * (i // A); hot = v["m"] if i == self.mk else 0.
            if f < .01: continue
            glow(c, x, y, 1.5, ManimColor(self.col), .5 * q + .5 * hot * (.6 + .4 * np.sin(5 * self.time))); box(c, x, y, wd * .93, 1.55, .14, mix(rgb(PANEL), self.col, .52 * q), f, mix(rgb(EDGE), mix(self.col, np.ones(3), hot), max(q, hot)), .05 + .05 * hot); [p.draw(c, x, y + (len(W) - 1) * pt - 2 * pt * j, min(1., wd * .84 / p.w), f) for j, p in enumerate(W)]


class Streets(S):
    T, sid = T, "s03_street"
    def construct(self):
        x0, y0 = -7.2 + CW * 12.5, 4.1 - CH * 10.5
        A = Street(["first look"], a=0., z=19., zx=x0, zy=y0 + .02); il = tag("our toy, calculated"); self.add(A); self.play(A.to("a", 1), FadeIn(il), run_time=.35); self.on("a1", "500", d=-.9); self.play(A.to("z", 1., rate_func=smooth), A.to("zx", 0.), A.to("zy", 0.), run_time=2.6); self.play(A.to("u", .97, rate_func=linear), run_time=self.left("b1", d=-.7, least=5.))
        # ---- grade on a curve
        n1 = [q for q in ("look", "look", "kitchen", "lamp off", "hall", "lamp off", "lamp ON", "lamp off", "bedroom", "lamp off", "look", "hall", "living room", "look", "lamp off", "good night")]
        L = Graded(n1, COIN, 4, mark=6, a=0., y0=2.85); cn = Painted(lambda m, c, v: coin(c, v["x"], v["y"] + .1 * np.sin(2 * m.time), 1.05, 1., 1.3 * m.time), layer=-3, a=0., x=5.3, y=1.6); self.on("b1", d=-.35); self.swap([A], [L, cn], t=.4)
        av = DashedLine([3.95, -.35, 0], [6.65, -.35, 0], color=SOFT, stroke_width=4, dash_length=.2); avl = label("average", 5.3, -1.0, 48, SOFT); self.on("b1", "average", d=-1.2); self.play(Create(av), FadeIn(avl), run_time=.6); up = VGroup(big("better", 5.3, 1.25, 64, COIN), big("than", 5.3, .45, 52, COIN)); self.on("b1", "everything", d=-.2); self.play(cn.to("a", 0.), FadeIn(up), run_time=.3); self.play(L.to("g", 1., rate_func=linear), run_time=1.6)
        self.on("b2", "putting", d=-.2); self.play(L.to("m", 1.), run_time=.4)
        # ---- the evening with three lamps
        n2 = ["kitchen", "lamp off", "hall", "lamp off", "living room", "lamp off", "good night"]; K = House(a=0., k=.70, hy=1.05, hx=0.); R = Graded(n2, WRONG, 7, a=0., y0=-2.55, n=0.)
        self.on("c1", d=-.35); self.swap([L, cn, av, avl, up], [K, R], t=.4); self.on("c1", "goes", d=-.2); self.play(*go(K, "kitchen"), R.to("n", 1.), run_time=.35); self.play(*lamp(K, "kitchen"), R.to("n", 2.), run_time=.25); self.play(*go(K, "hall"), R.to("n", 3.), run_time=.4); self.play(*lamp(K, "hall"), R.to("n", 4.), run_time=.25); self.play(*go(K, "living"), R.to("n", 5.), run_time=.4); self.play(*lamp(K, "living"), R.to("n", 6.), run_time=.25); self.on("c1", "good", d=-.1); self.play(R.to("n", 7.), K.to("front", 1.), K.to("who", 0.), run_time=.6); self.on("c1", "what", d=0.); no = big("no coin", 5.1, 3.0, 50, WRONG); self.go(FadeIn(no)); self.play(K.to("cam", 1.), run_time=.3); self.play(K.to("look", 1., rate_func=linear), run_time=1.2)
        self.on("d1", d=-.05); self.play(R.to("g", 1., rate_func=linear), run_time=1.7); self.on("d1", "with", d=-.2); A.set(a=0., u=.02); self.swap([K, R, no], [A], t=.4); self.play(A.to("u", .97, rate_func=linear), run_time=self.left("d2", d=-.4))
        # ---- along for the ride
        B = Long(a=0., coin=1., calm=.8); il2 = tag(); self.on("d2", d=-.35); self.swap([A, il], [B, il2], t=.4); self.play(B.to("wash", 1., rate_func=linear), run_time=2.4); self.close(END)
