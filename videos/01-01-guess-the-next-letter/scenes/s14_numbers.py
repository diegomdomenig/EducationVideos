"""1.1, scene 14: a machine made of numbers. Everything here is an illustration. Leads into 1.2, which draws its numbers as the same pills."""
from kit import *

T = dict(a1=0.5, a2=4.7, a3=12.7, b1=14.9, b2=20.9)
END = 29.5
MUSIC = [(0, .4), (5, .5), (12.5, .8), (15, .25), (20.5, .2), (25.8, .8), (28.5, .5)]


def pill(v, at, lit=None):
    """A number of the network, drawn as in 1.2. lit = +1 or -1: which way it ought to be turned."""
    t = words(f"{'−' if v < 0 else ''}{abs(v):.1f}", 23, GOLD if lit else INK, "SEMIBOLD"); g = VGroup(RoundedRectangle(width=.78, height=.44, corner_radius=.21, stroke_color=GOLD if lit else DIM, stroke_width=2.6 if lit else 1.8, fill_color="#262B39", fill_opacity=1), t)
    if lit: t.scale(.86).shift(LEFT * .11); g.add(Triangle(color=GOLD, fill_color=GOLD, fill_opacity=1, stroke_width=0).scale(.085).rotate(0 if lit > 0 else PI).move_to([.265, 0, 0]))
    return g.move_to(at)


class Numbers(Voice, MovingCameraScene):
    SID, T = "s14", T

    def construct(self):
        cam = self.camera.frame; cam.set(width=10.7).move_to([0, 1.0, 0]); rng = np.random.default_rng(2); ill = pinned(illustration(), cam); C = A([0, .55, 0]); W, Hb = 8.6, 3.4; row = tiles(SENT, 3.1, .5, .56, 17); ar1 = Arrow([0, 2.75, 0], [0, 2.3, 0], buff=0, color=INK, stroke_width=4, tip_length=.16); ar2 = Arrow([0, -1.2, 0], [0, -1.65, 0], buff=0, color=INK, stroke_width=4, tip_length=.16); box = RoundedRectangle(width=W, height=Hb, corner_radius=.22, stroke_color=INK, stroke_width=3, fill_color=NIGHT, fill_opacity=1).move_to(C); q = words("?", 100, INK, "SEMIBOLD").move_to(C)
        self.play(FadeIn(row), FadeIn(box), FadeIn(q), FadeIn(ill), run_time=.5); self.on("a1", "never", d=-.4); self.play(GrowArrow(ar1), LaggedStart(*[t.animate(rate_func=there_and_back).shift(UP * .08) for t in row], lag_ratio=.08), Wiggle(q), run_time=1.1)
        # a list of everything it has read goes; numbers come
        self.on("a2", "list", d=-.5); ent = "THE B,E BUT,BUT T,HE BU,UTLER,ER DI,DID I,TLER ".split(","); lst = VGroup(*[VGroup(words(w.strip(), 24, "#C9CEDA").move_to([C[0] - 3.7 + 4.1 * (k // 4), C[1] + 1.1 - .72 * (k % 4), 0], aligned_edge=LEFT), VGroup(*[Line([C[0] - 2.0 + 4.1 * (k // 4) + .15 * j, C[1] + .95 - .72 * (k % 4), 0], [C[0] - 1.94 + 4.1 * (k // 4) + .15 * j, C[1] + 1.25 - .72 * (k % 4), 0], color="#A4ACBE", stroke_width=3.5) for j in range(int(rng.integers(1, 9)))])) for k, w in enumerate(ent)])
        self.play(FadeOut(q), LaggedStart(*[FadeIn(l) for l in lst], lag_ratio=.05), run_time=.6); self.on("a2", "let's", d=-.1); self.play(FadeOut(lst, shift=DOWN * .5), run_time=.45)
        NX, NY = 9, 6; P = [[C[0] + (i - (NX - 1) / 2) * .92, C[1] + ((NY - 1) / 2 - j) * .54, 0] for j in range(NY) for i in range(NX)]; val = [float(v) if abs(v) > .05 else .3 for v in rng.uniform(-1.9, 1.9, len(P)).round(1)]; ps = [pill(v, p) for v, p in zip(val, P)]
        self.on("a2", "guesses", d=-.4); self.play(LaggedStart(*[FadeIn(p, scale=.6) for p in ps], lag_ratio=.03), run_time=1.5)
        def turn(ks, d, rt, lit=False):
            """Some numbers change by d, in the direction given for each."""
            old = [ps[k] for k in ks]; a = []
            for k, s in zip(ks, d): val[k] = round(val[k] + s, 1); ps[k] = pill(val[k], P[k], np.sign(s) if lit else None)
            self.play(*[FadeOut(o, shift=UP * .12 * np.sign(s)) for o, s in zip(old, d)], *[FadeIn(ps[k], shift=UP * .12 * np.sign(s)) for k, s in zip(ks, d)], run_time=rt)
        up, dn = [10, 14, 30, 34, 48], [12, 23, 28, 41, 52]; keep = [ps[k] for k in up + dn]; self.on("a2", "up", d=-.15); turn(up, [.1] * 5, .3, True); self.on("a2", "down", d=0); turn(dn, [-.1] * 5, .3, True)
        self.on("a3", "neural", d=-.15); nn = VGroup(words("neural", 38, GOLD, "SEMIBOLD"), words("network", 38, GOLD, "SEMIBOLD")).arrange(DOWN, buff=.12, aligned_edge=LEFT).move_to([5.6, C[1], 0]); assert nn.get_right()[0] < 6.95; ch = up + dn; old = [ps[k] for k in ch]
        for k in ch: ps[k] = pill(val[k], P[k])
        self.play(cam.animate.set(width=14.222).move_to(ORIGIN), FadeIn(nn, shift=RIGHT * .15), *[FadeOut(o) for o in old], *[FadeIn(ps[k]) for k in ch], run_time=.8)

        # ---- its first letter
        self.until(T["b1"] - .15); B = Beads(-3.05, size=28, s=.72); new = hundred({c: float(v) for c, v in zip(AZ, rng.dirichlet(np.ones(27) * .9) + .002)}); new["L"] = new.get("L", 0); k_ = max((c for c in new if c != "L"), key=new.get); new[k_] += new["L"] - 1; new["L"] = 1; B.put(new); r2 = tiles("THE BUTL", 3.1, .5, .56, 7, -7 * .28); lp = halo(.48, .55, r2[7].at, GOLD, .32, .11, 10, .1)
        ks = [int(k) for k in rng.permutation(len(P))[:20]]; self.play(FadeOut(row), FadeIn(lp), FadeIn(r2), GrowArrow(ar2), FadeIn(B.axis), FadeIn(B.line), run_time=.4); self.on("b1", "random", d=-.3); turn(ks, [float(v) for v in rng.choice([-.4, -.3, .3, .5], 20)], .4); self.play(LaggedStart(*[FadeIn(d, target_position=[0, -1.4, 0]) for d in B.dots], lag_ratio=.005), run_time=.9)
        self.on("b1", "l", d=-.15); mine = B.of("L"); assert len(mine) == 1; self.play(Flip(r2[7]), B.axis[11].animate.set_color(GOLD), *[d.animate.set_fill(GOLD).scale(1.7) for d in mine], run_time=.4); st = bricks(np.log2(100), -5.6, -1.15, .85, h=.5); vb = words("6.6 bits", 34, GOLD, "SEMIBOLD").move_to([-5.6, -1.55, 0]); self.on("b1", "nasty", d=-.2); self.play(drop(st, .8), run_time=.8); self.play(FadeIn(vb), run_time=.3)

        # ---- which ones, and which way?
        self.on("b2", "some", d=-.1); some = [3, 9, 16, 21, 31, 38, 42, 50]; hl = VGroup(*[halo(.78, .44, P[k], GOLD, .2, .12, 8, .21) for k in some]); self.play(FadeIn(hl), *[ps[k][0].animate.set_stroke(GOLD, 2.6) for k in some], run_time=.5); self.on("b2", "which", 0, -.2); self.play(LaggedStart(*[Indicate(ps[k], 1.2, GOLD) for k in some], lag_ratio=.1), run_time=.9)
        self.on("b2", "which", 1, -.2); sg = [1, -1, 1, 1, -1, 1, -1, -1]; turn(some, [.1 * s for s in sg], .4, True); turn(some, [-.2 * s for s in sg], .4, True); turn(some, [.2 * s for s in sg], .4, True)

        # ---- end card
        self.until(T["b2"] + 4.9); self.play(*[FadeOut(m) for m in self.mobjects if m is not cam], run_time=.45); end = VGroup(words("Next", 34, DIM), words("Passing the Blame", 72, INK, "SEMIBOLD")).arrange(DOWN, buff=.3).move_to([0, .55, 0]); deck = [pill(v, [-5.68 + 1.42 * i, -1.35, 0]).scale(1.55) for i, v in enumerate((.3, -.7, 1.2, -.4, .8, -1.1, .6, 1.5, -.2))]
        self.play(FadeIn(end, shift=UP * .12), LaggedStart(*[FadeIn(d, shift=UP * .15) for d in deck], lag_ratio=.08), run_time=.8)
        for i, s in ((2, 1), (6, -1), (4, 1)):
            if self.renderer.time > END - 1.1: break
            n = pill([.3, -.7, 1.2, -.4, .8, -1.1, .6, 1.5, -.2][i] + .1 * s, deck[i].get_center(), s).scale(1.55); self.play(FadeOut(deck[i], shift=UP * .12 * s), FadeIn(n, shift=UP * .12 * s), run_time=.35)
        self.until(END - .5); self.clear_all(.5); print("animations:", self.renderer.num_plays)
