"""10.7, scene 9: neither killed nor dead. The order of the 60 floors is the one in the configuration file of Nemotron 3 Ultra; Moonshot's Kimi K3 has 93 floors, 69 with a suitcase and 24 with notes."""
from kit import *

T = dict(a1=0.3, b1=19.5, c1=27.7)
END = 43.1
MUSIC = [(0, .5), (19, .6), (28, .4), (37.5, .3), (39, .9)]
NV = [c == "A" for c in "MMMMAMMMAMMMMAMMMMAMMMAMMMMAMMMMAMMMAMMMMAMMMMAMMMAMMMMAMMMM"]; KI = [(i + 1) % 4 == 0 or i == 92 for i in range(93)]
PAGE = "the ferret slept while the dog barked at the moon".split(); LINE = "One word after another".split()


class Two(Canvas):
    """Two towers of thin floors, built from below: na, nb floors are up."""
    base = dict(na=0., nb=0., hot=0.)
    def draw(self, g, v, t):
        for floors, x0, x1, n in ((NV, -6.7, -.55, v["na"]), (KI, .55, 6.7, v["nb"])):
            y0, y1 = -3.05, 2.65; s = (y1 - y0) / len(floors); g.rect(x0 - .08, y0 - .08, x1 + .08, y1 + .08, C["tray"], 1, 0, .1, C["edge"], .03, 1)
            for i, notes in enumerate(floors):
                a = float(np.clip(n * len(floors) - i, 0, 1)); y = y0 + (i + .5) * s
                if a <= 0: break
                if notes:
                    m = 44; w = (x1 - x0 - .1) / m; z = .75 + .25 * np.sin(t * 2 + 9 * rnd(i, m)) + .3 * v["hot"]
                    for j in range(m): g.rect(x0 + .05 + j * w, y - s * .45, x0 + .05 + (j + .8) * w, y + s * .45, C["violet" if j % 2 else "tealhi"] * float(z[j]), a, .25, .005)
                else: g.rect(x0 + .9, y - s * .32, x1 - .9, y + s * .32, C["steel"] * (.62 + .1 * np.sin(t * 1.4 + i * .5)), a, .04, .02)


class Desk(Canvas):
    """1.7's counter. wall: it stands between the page and the second network."""
    base = dict(wall=1., read=0.)
    def draw(self, g, v, t):
        g.shade([(-7.2, -4), (7.2, -4), (7.2, -1.2), (-7.2, -1.2)], 0, -4, 0, -1.2, C["panel"], 1, .15); g.rect(-6.9, .45, 6.9, 3.55, C["dark"], 1, 0, .12, C["edge"], .03, 1)
        a = v["wall"]; h = 3.1 * a
        if a > .01: g.rect(-6.9, .45, 6.9, .45 + h, C["shelllo"], 1, 0, .1, C["ink"], .05, 1); [g.line([(-6.9 + 2.3 * k, .45), (-6.9 + 2.3 * k, .45 + h)], C["edge"], .04, 1) for k in range(1, 6)]


class NeitherScene(S):
    sid, T = "s09", T
    def construct(self):
        c = Two(); n1, n2 = label("NVIDIA, Nemotron 3 Ultra", -3.62, 3.05, 38, INK), label("Moonshot, Kimi K3", 3.62, 3.05, 38, INK); h = label("December 2026", 0, -3.65, 34, SOFT); self.play(c.come(.35), FadeIn(n1), FadeIn(n2), run_time=.4); self.play(c.to("na", 1), c.to("nb", 1), run_time=1.6); self.on("a1", "december", d=-.2); self.show(h, t=.3); self.on("a1", "nvidias", d=-.1); self.play(n1.animate(rate_func=there_and_back).set_color(GOLD), run_time=.9); self.on("a1", "mamba", 1, -.2); f1 = plate("Mamba on 48", -3.62, .2, 48, INK); self.show(f1, t=.3); self.on("a1", "attention", d=-.2); f2 = plate("attention on 12", -3.62, -.85, 48, VIOLET); self.play(FadeIn(f2), c.to("hot", 1), run_time=.4)
        self.on("a1", "moonshots", d=-.1); self.play(FadeOut(f1), FadeOut(f2), n2.animate(rate_func=there_and_back).set_color(GOLD), c.to("hot", 0), run_time=.7); self.on("a1", "69", d=-.2); f1 = plate("suitcases on 69", 3.62, .2, 48, INK); self.show(f1, t=.3); self.on("a1", "24", d=-.2); f2 = plate("notes on 24", 3.62, -.85, 48, VIOLET); self.show(f2, t=.3); self.on("a1", "every", 1, -.25); self.off(f1, f2, h, t=.2); self.play(c.to("hot", 1), run_time=.5); f4 = plate("every one keeps some notes", 0, -.2, 54, VIOLET, VIOLET); self.on("a1", "still", d=-.2); self.show(f4, t=.3)
        # ---- the counter
        self.until(T["b1"] - .2); d = Desk(); p1, p2 = packer(-5.6, -1.7, .85), packer(5.6, -1.7, .85); b = Case(-2.2, -2.15, some(9, 4), 1., 4.2, 1.35); self.swap(d, p1, p2, b, t=.45); self.on("b1", "suitcase", d=0); self.play(b.to(x=1.9), run_time=1.1); w = label("all it ever got", 0, 1.8, 58, INK).set_z_index(6); self.on("b1", "all", d=-.1); self.show(w, t=.3)
        self.on("b1", "as", d=-.2); self.off(w, t=.2); r1, r2 = strip(PAGE[:5], 0, 2.65, 40, .16, h=.95, center=True), strip(PAGE[5:], 0, 1.35, 40, .16, h=.95, center=True); self.play(d.to("wall", 0), FadeIn(r1), FadeIn(r2), run_time=.8); self.on("b1", "looks", d=-.2); t1 = r2[4]; l = Line(p2.get_center() + UP * .85, t1.get_bottom() + DOWN * .05, color=ORANGE_, stroke_width=8).set_z_index(5); bo = SurroundingRectangle(t1, color=ORANGE_, buff=.07, corner_radius=.15, stroke_width=7).set_z_index(5); self.play(Create(l), run_time=.35); self.play(Create(bo), b.glow(some(9, 6)), run_time=.4)
        # ---- from left to right
        self.until(T["c1"] - .2); st = strip(LINE, 0, 1.95, 64, .18, h=2.2); st.move_to([0, 1.95, 0]); k = Case(-4.2, -2.3, some(8, 2), 1., 5.2, 2.0); xs = [q.get_x() for q in st]; self.swap(k, st[0], t=.45); self.on("c1", "suitcase", d=0); tot = self.left("c1", "another", d=.5); lens = tot / (len(st) - 1)
        for i in range(1, len(st)): self.play(k.to(x=float(np.clip(xs[i], -4.2, 4.2))), k.glow(some(8, 10 + i)), Succession(Wait(lens * .35), FadeIn(st[i], run_time=lens * .5)), run_time=lens)
        self.on("c1", "says", d=-.2); self.play(FadeOut(k), st.animate.move_to([0, 0, 0]).scale(1.03), run_time=.8); self.on("c1", "beginning", d=.1); self.play(LaggedStart(*[FadeOut(q) for q in st], lag_ratio=.12), run_time=1.1); endcard(self, "Filling In the Blanks", END - .1); self.until(END)
