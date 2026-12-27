"""1.8, scene 3: a suitcase after every word, all of them kept, and packed from both sides."""
from kit import *

T = dict(a1=0.4, a2=2.1, a3=9.0, b1=12.6, b2=14.0, c1=20.2, c2=23.9, c3=29.1, d1=35.5, d2=39.2, d3=43.0)
END = 47.3
MUSIC = [(0, .3), (14, .4), (18, .7), (28, .5), (44, .6), (50, .4), (60, .3)]
P, YC = .94, -.35
cx = lambda j, n=14: (j - (n - 1) / 2) * P


def small(j, x, y, w=.80, h=.42, seed=60):
    c = case(x, y, some(3, seed + j), 1, w, h); thin(c, 1.8); return c


class Keep(VoiceScene):
    T, sid = T, "s03_keep"

    def construct(self):
        # ---- travel along with the reader: one case after every word
        il = note(); SP = 2.6; G = VGroup(VGroup(*[tile("end" if w == "<end>" else w, j * SP, 2.05, size=32) for j, w in enumerate(EN)]), VGroup()); self.play(FadeIn(G, il), run_time=.5)
        pk = packer(0, -1.95, .55); wire = Line(A(0, -1.4), A(0, -.78), stroke_width=3.5, color=WIRE).set_z_index(-1); self.on("a2", "first", d=-.2); self.play(FadeIn(pk, wire), run_time=.25); self.on("a2", "repacks", d=-.3); dt = (self.t("a2", "whole", d=-.15) - self.renderer.time) / 14
        for j in range(14):
            new = case(0, 0, some(3, 60 + j), 1, 2.0, .95); goal = G.copy(); goal[0][j][0].set_stroke(GOLD, 4)
            if j: goal.shift(LEFT * SP); goal[0][j - 1][0].set_stroke(INK, 2); goal[1][j - 1].fade(.7)
            self.play(Transform(G, goal), FadeIn(new, shift=UP * .3), run_time=dt); self.remove(new); G[1].add(new)
        # ---- the whole row, and all but the last are gone
        up = VGroup(*[words("end" if w == "<end>" else w, 27, SOFT).rotate(PI / 2).move_to([cx(j), .75, 0], aligned_edge=DOWN) for j, w in enumerate(EN)]); up[12].shift(UP * .05); cs = [small(j, cx(j), YC) for j in range(14)]; goal = G.copy().scale(P / SP, about_point=ORIGIN); goal.shift(A(cx(13) - goal[0][13].get_center()[0], YC)); [thin(c, 1.8) for c in goal[1]]
        self.play(Transform(G, goal), FadeOut(pk, wire), run_time=.6); self.play(FadeOut(G), FadeIn(up, *cs), run_time=.25); self.play(LaggedStart(*[Indicate(c, color=None, scale_factor=1.12) for c in cs], lag_ratio=.05), run_time=.9); self.on("a3", "last", d=-.3); r = RoundedRectangle(width=.96, height=1.05, corner_radius=.1, stroke_color=GOLD, stroke_width=4).move_to([cx(13), YC + .1, 0]); self.play(Create(r), run_time=.4); self.on("a3", "thrown", d=-.1); self.play(*[FadeOut(c, shift=DOWN * 1.6) for c in cs[:-1]], run_time=.9)
        # ---- keep them all
        self.until(self.T["b1"] - .2); self.play(FadeOut(r, cs[13]), up.animate.set_color(SOFT), run_time=.3); cs = [small(j, cx(j), YC) for j in range(14)]; self.play(LaggedStart(*[AnimationGroup(FadeIn(c, shift=DOWN * .25), up[j].animate.set_color(INK)) for j, c in enumerate(cs)], lag_ratio=.12), run_time=2.0)
        # ---- five of them, close up
        self.on("b2", "area", d=-.6); five = [3, 4, 5, 6, 7]; X = {j: (j - 5) * 2.62 for j in five}; big = {j: Case(X[j], .25, [.95, .6, .35, .2] if j == 6 else some(4, 60 + j), 1, 2.3, 1.0) for j in five}; tl = {j: tile(EN[j], X[j], 2.1, GOLD if j == 6 else INK, 28) for j in five}
        self.play(FadeOut(*[c for c in cs], up), run_time=.3); self.play(FadeIn(*big.values(), *tl.values()), run_time=.45); inside = [("Area", 1.), ("Economic", .55), ("European", .33), ("the", .2)]; L = VGroup(*[label(s, X[6], -1.05 - .52 * k, 30 - 3 * k, mix(BG, GOLD if k == 0 else INK, a)) for k, (s, a) in enumerate(inside)]); self.on("b2", "top", d=-.7); self.play(LaggedStart(*[FadeIn(m, shift=DOWN * .1) for m in L], lag_ratio=.25), run_time=1.0)
        # ---- the other direction
        self.on("c1", "later", d=-.6); ar = VGroup(Arrow(A(X[6] + 1.0, -1.7), A(6.3, -1.7), buff=0, color=DIM, stroke_width=4, tip_length=.2), label("?", X[7] + .1, -2.5, 44, DIM)); self.play(FadeIn(ar), run_time=.35)
        self.until(self.T["c2"] - .1); self.play(FadeOut(ar, L), run_time=.25); pk = packer(6.4, -1.9, .4); self.on("c2", "packer", d=-.3); self.play(FadeIn(pk), run_time=.25); sec = {}; dt = max(.3, (self.t("c2", "side") - .8 - self.renderer.time) / 5)
        for j in five[::-1]: c = Case(X[j], -1.9, some(4, 90 + j), 1, 2.3, 1.0); sec[j] = c; self.play(pk.animate.move_to([X[j] - 1.31 if j > 3 else -6.75, -1.9, 0]), FadeIn(c), run_time=dt)
        self.play(FadeOut(pk), run_time=.15); two = {j: Case(X[j], .25, np.r_[big[j].now(), sec[j].now()], 1, 2.42, 1.0) for j in five}; self.on("c2", "side", d=-.3); self.play(*[AnimationGroup(big[j].to(w=1.15, x=X[j] - .6), sec[j].to(w=1.15, x=X[j] + .6, y=.25)) for j in five], run_time=.7); self.play(FadeIn(*two.values()), run_time=.25); self.remove(*big.values(), *sec.values())
        both = [("the", -2, .22), ("European", -1, .4), ("Economic", 0, .62), ("Area", 1, 1.), ("was", 2, .62), ("signed", 3, .4)]; self.on("c3", "both", d=-.5); a1 = VGroup(Arrow(A(-5.9, -1.15), A(X[6] - .75, -1.15), buff=0, color=INK, stroke_width=4, tip_length=.2), Arrow(A(6.6, -1.15), A(X[6] + .75, -1.15), buff=0, color=INK, stroke_width=4, tip_length=.2)); self.play(GrowArrow(a1[0]), GrowArrow(a1[1]), run_time=.6)
        xs = [X[6] + d for d in (-5.6, -4.25, -2.1, 0, 1.55, 2.9)]; L = VGroup(*[label(s, x, -2.3, 24 + 14 * v, mix(BG, GOLD if s == "Area" else INK, v)) for (s, _, v), x in zip(both, xs)]); self.on("c3", "neatly", d=-.3); self.play(LaggedStart(*[FadeIn(m) for m in L], lag_ratio=.1), run_time=.8)
        # ---- each is still a suitcase
        self.until(self.T["d1"] - .1); self.play(FadeOut(a1, L), *[FadeOut(two[j], tl[j]) for j in five if j != 6], run_time=.35); c = two[6]; self.on("d1", "fixed", d=-.7); self.play(c.to(x=0, y=.3, w=4.2, h=1.5), tl[6].animate.move_to([0, 2.95, 0]), run_time=.5); br = VGroup(Line(A(-2.1, -1.05), A(2.1, -1.05), stroke_width=3, color=SOFT), *[Line(A(x, -1.17), A(x, -.93), stroke_width=3, color=SOFT) for x in (-2.1, 2.1)], label("always this big", 0, -1.6, 28, SOFT)); self.play(FadeIn(br), run_time=.3)
        self.until(self.T["d2"]); self.play(FadeOut(br, tl[6]), run_time=.2); self.mobjects = [self.base, il]; c = Case(0, .3, c.now(), 1, 4.2, 1.5); self.add(c); rows, cols = 4, 10; at = lambda k: A((k % cols - 4.5) * 1.32, 2.45 - (k // cols) * 1.62); self.play(c.to(x=at(6)[0], y=at(6)[1], w=.98, h=.44), run_time=.5); C = [VGroup(small(k, *at(k)[:2], .98, .44, 200), words(w, 17, SOFT).move_to(at(k) + DOWN * .52)) for k, w in enumerate(DOC)]
        self.remove(c); self.add(C[6]); self.play(LaggedStart(*[FadeIn(m) for k, m in enumerate(C[:14]) if k != 6], lag_ratio=.06), run_time=1.0); self.on("d3", "longer", d=-.6); self.play(LaggedStart(*[FadeIn(m, shift=DOWN * .3) for m in C[14:]], lag_ratio=.07), run_time=2.2); self.until(END - .45); self.out(t=.4); print("animations:", self.renderer.num_plays)
