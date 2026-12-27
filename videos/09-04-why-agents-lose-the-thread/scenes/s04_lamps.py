"""9.4, scene 4: the city of lamps, the shot to remember."""
from kit import *

T = dict(a1=0.5, b1=14.5, b2=27.6, c1=41.9, d1=51.2, e1=61.6)
END = 82.1
MUSIC = [(0, .4), (13, .5), (27, .45), (32.5, .55), (34.5, 1.), (41, .8), (43, .35), (55, .5), (57, .95), (61, .5), (68, .35), (80, .5)]
ROW, SCORE = ("music", "she", "can’t", "have", "nuts", "park"), (1, 0, 1, 1, 4, 2)
SHARE = np.exp(SCORE) / np.exp(SCORE).sum()


class LookBack(Painted):
    """Six earlier words and the empty place at the end. arcs, score, bars: 0 to 1."""
    def __init__(self, **v):
        digits(); self.t = [Word(w, 58, INKB) for w in ROW]; self.x = [-5.72 + 1.93 * i for i in range(6)]; self.sc = [str(s) for s in SCORE]; self.pc = [f"{round(100 * s)}%" for s in SHARE]; super().__init__(LookBack.paint, -5, **(dict(arcs=0., score=0., bars=0.) | v))
    def paint(self, c, v):
        a, y = v["a"], -2.45; end = 5.98; rect(c, 0, y, 14.6, 2.1, DARK, a); [stroke(c, [(-7.3, y + s * 1.05), (7.3, y + s * 1.05)], .025, EDGE, a) for s in (-1, 1)]
        for i, x in enumerate(self.x):
            g = i == 4; k = clip(v["arcs"] * 2 - .16 * (5 - i)); h = 1.0 + .58 * (6 - i)
            if k > 0: u = np.linspace(0, k, 40); stroke(c, [(end + (x - end) * q, y + .9 + 4 * h * q * (1 - q)) for q in u], .07 + .10 * SHARE[i] * 3 * v["bars"], INK, (.75 - .45 * v["bars"]) * a)
            box(c, x, y, 1.84, 1.55, .12, GOLDB if g else CREAM, a); self.t[i].draw(c, x, y, min(1., 1.62 / self.t[i].w), a)
            s = ease(0, 1, v["score"] * 2 - .15 * i); o = s * (1 - ease(0, .4, v["bars"]))
            if o > .01: disc(c, x, y + 1.72, .62, "#0C0E16", o * a); number(c, self.sc[i], x, y + 1.72, 1.25 * (1.4 - .4 * s), o * a)
            b = ease(.25, 1, v["bars"])
            if b > .01: rect(c, x, y + 1.10 + 2.25 * SHARE[i] / SHARE.max() * b * .92, 1.5, 4.5 * SHARE[i] / SHARE.max() * b * .92, "#F5F5F5", a); number(c, self.pc[i], x, y + 1.50 + 4.5 * SHARE[i] / SHARE.max() * b * .92, .75, a * b)
        box(c, end, y, 1.35, 1.55, .12, DARK, a, INK, .06); rect(c, end - .34, y, .08, .95, INK, a * (np.sin(self.time * 6) > -.2))


def walls(m, c, v):
    """The same pages twice. Left, a light runs to the first page and it shines. Right, nothing moves."""
    for cx, on, a in ((-3.5, 1, v["a"]), (3.5, 0, v["a"] * v["two"])):
        at = 79 * (1 - v["beam"])
        for i in range(80):
            x, y = cx - 2.85 + .633 * (i % 10), 1.75 - .70 * (i // 10); near = float(np.exp(-((i - at) / 3) ** 2)) * on; near > .03 and glow(c, x, y, 1.0, "#FFFFFF", .6 * near * a); leaf(c, x, y, .50, .60, a, 6, i, dim=.6 * (1 - near) * (1 if i else .5))
        g = on * ease(.8, 1, v["beam"]) * a
        if g > .01: x, y = cx - 2.85, 1.75; glow(c, x, y, 2.4, GOLDB, .7 * g); leaf(c, x, y, .80, .96, g, 6, 0, gold=1.)


class Lamps(S):
    T, sid = T, "s04_lamps"
    def construct(self):
        L = LookBack(a=0.)
        G = Painted(walls, beam=0., two=0.); self.add(G); q1 = big("asked", -3.5, 3.05, 92); q2 = big("not asked", 3.5, 3.05, 92, SOFT); self.play(FadeIn(q1), G.to("beam", 1.), run_time=1.0); self.on("a1", "difference", d=-.5); self.play(FadeIn(q2), G.to("two", 1.), run_time=.4)
        self.on("a1", "for", d=-.35); il = tag("illustration: scores chosen by us"); self.swap([q1, q2, G], [L], t=.5); self.play(FadeIn(il), L.to("arcs", 1, rate_func=linear), run_time=2.2); self.on("a1", "score", d=-.3); self.play(L.to("score", 1, rate_func=linear), run_time=1.1); self.on("a1", "turns", d=-.1); self.play(L.to("bars", 1), run_time=1.3)
        s1 = big("= 100%", -3.6, 2.9, 96); self.on("a1", "add", d=-.2); self.play(FadeIn(s1, shift=UP * .2), run_time=.35)
        # ---- every word a lamp
        C = City(n=2., d=8.5, tilt=30., turn=8., a=0., reach=12., gx=-1.2, gy=-.5); C.set_z_index(-7); self.until(self.T["b1"] - .15); self.add(C); self.play(L.to("a", 0), FadeOut(s1), run_time=.35); self.remove(L); self.play(C.to("a", 1), run_time=.6)
        self.on("b1", "lamp", d=.2); self.play(C.to("d", 10.5, rate_func=smooth), run_time=self.left("b1", "score")); k1 = card("score: 8 more than the others", 0, 3.15, 46); self.play(FadeIn(k1, shift=DOWN * .2), C.to("d", 13.), C.to("n", 2.2), run_time=.8); self.on("b1", "3", d=-.25); k2 = card("≈ 3,000 times as strong", 0, 3.15, 46); self.play(FadeOut(k1), run_time=.15); self.play(FadeIn(k2), C.to("d", 15.), run_time=.6)
        self.on("b1", "with", d=-.35); M = Meter(C, a=0.); self.add(M); self.play(FadeOut(k2), M.to("a", 1), *C.many(n=3., d=30., tilt=35., gy=-.3, gx=-1.2, reach=14.), run_time=2.1)
        # ---- six seconds without a word
        self.until(self.T["c1"] - 8.0); self.play(*C.many(_rate=lambda t: float(ease(0, 1, t)), n=5., d=118., tilt=15.5, gy=.75), C.to("reach", 2.6, rate_func=rush_from), run_time=7.0)
        self.on("c1", "3", d=-.2); r = RoundedRectangle(width=2.5, height=1.15, corner_radius=.15, stroke_color=INK, stroke_width=6).move_to([5.5, 3.18, 0]).set_z_index(25); self.play(Create(r), run_time=.5); self.on("c1", "but", d=-.1); self.play(FadeOut(r), C.to("d", 128.), run_time=2.5)
        # ---- somebody asks
        self.until(self.T["d1"] - .5); Q = card("Is there anything a guest can’t eat?", -1.2, 3.1, 40, INK, INK); self.play(FadeIn(Q, shift=DOWN * .5), run_time=.5); self.on("d1", "goes", d=-.3); C.set(wave=2.); self.play(C.to("lead", 16.), *C.many(reach=130., dim=.22), C.to("wave", 420., rate_func=rush_into), run_time=2.6)
        # ---- and is gone again
        self.until(self.T["e1"] - .75); C.set(wave=1e4); self.play(FadeOut(Q), *C.many(lead=8., reach=2.6, dim=1.), run_time=1.3); self.on("e1", "many", d=-.3); o = card("one lookup of many", -1.2, 3.1, 46); self.play(FadeIn(o), run_time=.35); self.on("e1", "but", d=-.3); self.play(FadeOut(o), M.to("a", 0), run_time=.3); self.remove(M)
        P = quote(["“any learned circuitry must disperse", "as the number of items grows", "at test time”"], "Veličković et al. 2024, Softmax is not Enough", y=.55, size=50); self.on("e1", "researchers", d=-.2); fly = lambda t, turn, d: C.many(_rate=linear, turn=turn, d=d); self.play(FadeIn(P, shift=UP * .3), C.to("dim", .7), run_time=.6); self.play(*fly(0, 26., 104.), run_time=self.left("e1", "share", d=-.3)); ln = under(P[1], "must disperse"); self.play(Create(ln), *fly(0, 30., 99.), run_time=.6); self.play(*fly(0, 52., 74.), run_time=self.left("e1", "how", d=-.35))
        self.on("e1", "how", d=-.35); self.play(FadeOut(P), FadeOut(ln), FadeOut(il), C.to("dim", .8), run_time=.4); e = card("how much of the forgetting?", 0, 1.0, 62, INK, INK); e2 = card("still open", 0, -.75, 62, INK, INK); self.play(FadeIn(e), run_time=.4); self.on("e1", "still", d=-.25); self.play(FadeIn(e2, scale=1.1), run_time=.4); self.close(END)
