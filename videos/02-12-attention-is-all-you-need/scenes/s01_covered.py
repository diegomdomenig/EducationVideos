"""Scene 1: a sentence with four words covered up, the paper it is about, and the question."""
from kit import *
T = dict(a1=0.7, a2=3.7, a3=12.8, b1=21.3, c1=25.7)
END = 32.4
MUSIC = [(0, .4), (12, .5), (20, .6), (22.4, .15), (23.5, .8), (32, .5)]
class Covered(Talk):
    T, sid = T, "s01_covered"
    def construct(self):
        on, t = self.on, self.t
        R = Review(y=.75, h=5.7); src = cite("NIPS 2017, Reviewer 1"); R.shift(DOWN * .4); self.add(R); self.play(FadeIn(R), FadeIn(src), R.animate.shift(UP * .4), run_time=.4)
        on("a1", "covered", d=-.15); rim = SurroundingRectangle(R.bar, buff=.05, stroke_color=GOLD, stroke_width=6).set_z_index(5); self.play(FadeIn(rim), nudge(R.bar, 1.10), run_time=.7); sheen = Rectangle(width=.25, height=.58, stroke_width=0, fill_color=INK, fill_opacity=.35).move_to(R.bar.get_left() + RIGHT * .2).set_z_index(4); self.play(sheen.animate.move_to(R.bar.get_right() + LEFT * .2), run_time=.9); self.play(FadeOut(sheen), run_time=.15)
        # ---- the paper, and what came of it
        on("a2", "paper", d=-.35); P = VGroup(sheet(6.6, 6.9), label("Attention Is All You Need", 0, 2.35, 35, PENCIL), *[Line(A(-2.9 + 1.6 * (k % 4), 1.7 - .45 * (k // 4)), A(-1.9 + 1.6 * (k % 4), 1.7 - .45 * (k // 4)), stroke_width=5, color="#9A9484") for k in range(8)], ink_lines(4.6, 6, .27).move_to([0, -.2, 0]), ink_lines(5.6, 5, .27).move_to([0, -2.1, 0])); [front(m, 30 + 2 * (k > 0)) for k, m in enumerate(P)]; P.shift(DOWN * 8); self.add(P); self.play(P.animate.shift(UP * 8), run_time=.7); self.remove(R, rim, src)
        on("a2", "nearly", d=-.3); self.play(P.animate.scale(.42).move_to([-4.9, 0, 0]), run_time=.6); r = np.random.default_rng(5); names = ["BERT", "GPT-2", "T5", "GPT-3", "LLaMA"]; lines, dots = VGroup(), VGroup(); ends = []
        def limb(a, b, w, o): return CubicBezier(a, a + RIGHT * (b[0] - a[0]) * .5, b - RIGHT * (b[0] - a[0]) * .5, b, stroke_color=INK, stroke_width=w, stroke_opacity=o)
        root = A(-3.5, 0); hubs = [A(-.4, y) for y in (3.0, 1.55, .05, -1.45, -2.95)]; tags = VGroup(*[tile(n, h[0] + .15, h[1], size=30, h=.72, w=1.9) for n, h in zip(names, hubs)]); L1 = VGroup(*[limb(root, h + LEFT * .8, 5, .9) for h in hubs]); L2 = VGroup()
        for h in hubs:
            for q in np.linspace(-.6, .6, 5): m = A(3.6 + r.uniform(-.3, .3), h[1] + q); L2.add(limb(h + RIGHT * 1.1, m, 2.6, .6)); dots.add(Dot(m, .06, color=INK)); [L2.add(limb(m, A(7.4, m[1] + z + r.uniform(-.08, .08)), 1.5, .35)) for z in (-.16, .16)]
        front(tags, 5); self.play(LaggedStart(*[Create(q) for q in L1], lag_ratio=.12), LaggedStart(*[FadeIn(q) for q in tags], lag_ratio=.16), run_time=.8); self.play(LaggedStart(*[Create(q) for q in L2], lag_ratio=.02), FadeIn(dots, lag_ratio=.05), run_time=.8); on("a2", "descends"); self.play(*[ShowPassingFlash(q.copy().set_stroke(GOLD, 8, 1), time_width=.6) for q in L1], run_time=.7)
        # ---- two judgements
        on("a3", d=-.35); self.out(P, L1, L2, dots, tags, t=.3); R = Review(y=1.35, h=5.1); src = cite("NIPS 2017, Reviewer 1"); self.play(FadeIn(R), FadeIn(src), run_time=.35); xs = [-5, -2.5, 0, 2.5, 5]; parts = [ic_arcs(xs[0], -2.4, 1.25), ic_plus(xs[1], -2.4, 1.1), ic_bead(xs[2], -2.4, 1.2), ic_bend(xs[3], -2.4, 1.1), ic_clock(xs[4], -2.4, 1.2)]
        on("a3", "none", d=-.3); self.play(LaggedStart(*[FadeIn(p, shift=UP * .4) for p in parts], lag_ratio=.15), run_time=.9); on("a3", "strikingly", d=-.15); m1 = R.mark(1, 0, 28); self.add(m1); self.play(swipe(m1), *[dim(p, .35) for p in parts], run_time=.9)
        on("a3", "getting", d=-.2); self.play(*[Restore(p) for p in parts], run_time=.3); self.play(*[p.animate.scale(.92).move_to([x, -2.4, 0]) for p, x in zip(parts, (-2.6, -1.35, -.1, 1.3, 2.6))], run_time=.7); box = RoundedRectangle(width=7.0, height=1.6, corner_radius=.25, stroke_color=GOLD, stroke_width=5, fill_opacity=0).move_to([0, -2.4, 0]); m2 = R.mark(3, 3, 19); on("a3", "major", d=-.15); self.add(m2); self.play(swipe(m2), Create(box), run_time=.7)
        on("b1", d=-.1); g = VGroup(*parts); self.play(*[nudge(p, 1.15) for p in parts], run_time=.8); on("b1", "what", d=-.1); q = label("?", 4.5, -2.75, 90, GOLD); self.play(FadeIn(q, scale=1.4), run_time=.35)
        # ---- title
        self.until(t("b1") + 2.25); self.clear_but(t=.3); ti = VGroup(label("Attention Is All You Need", 0, .35, 82), label("what it actually claimed", 0, -.65, 40, SOFT)); bm = VGroup(*[shaft(A(4.6, -3.9), A(x, 3.9), .05, .9, .26 * w) for x, w in ((-6, .5), (-4, .8), (-2, 1.2), (0, .6), (2, .35), (4, .5))]).set_z_index(-2); self.play(FadeIn(ti), FadeIn(bm), run_time=.45)
        # ---- where we're going
        on("c1", d=.1); self.play(FadeOut(ti), FadeOut(bm), run_time=.3); pl = Plan(self); self.play(FadeIn(pl), run_time=.5); on("c1", "evidence", d=-.4); self.play(LaggedStart(*[pl.f[n][0].animate(rate_func=there_and_back).set_stroke(GOLD, 8) for n in pl.f], lag_ratio=.2), run_time=1.1); pn = redpen((7.5, 5.)); self.add(pn); on("c1", "red", d=-.35); off = pn.get_center() - pn[0].points[0]; self.play(pn.animate.move_to(A(4.55, 1.2) + off), run_time=.7); self.play(pn.animate.move_to(A(4.75, -1.1) + off), run_time=1.2); self.play(pn.animate.move_to(A(4.6, .6) + off), run_time=max(.4, t("c1") + 5.9 - self.renderer.time)); self.until(END - .35); self.play(FadeOut(pn), run_time=.3); print("animations:", self.renderer.num_plays)
