"""1.5, scene 6a: how many pairs of dots can be exactly one step apart? The grid is the old idea in its simplest form."""
from kit import *

T = dict(a1=0.5, a2=2.5, a3=8.1, b1=15.6, b2=23.7, b3=27.2)
END = 32.4
MUSIC = [(0, .4), (6, .5), (14, .5), (22, .7), (30, .8), (36, .5), (40, .4)]


def pairs(P, step): return [(i, j) for i in range(len(P)) for j in range(i) if abs(np.hypot(*(P[i] - P[j])) - step) < .02]


class Dots(TimedScene):
    def construct(self):
        u = .98; R, W = rings(self, 4, 0, .1, u); self.add(R, W); self.play(FadeIn(R), FadeIn(W), run_time=.35); self.until(T["a2"] - .3); self.play(FadeOut(R), FadeOut(W), run_time=.3)
        s = sheet(8.2, 6.6).move_to([-1.6, .15, 0]); ye = VGroup(label("Paul Erdős", 4.75, 2.6, 36), label("1946", 4.75, 2.05, 30, DIM)); self.play(FadeIn(s, shift=UP * .2), run_time=.5); self.until(T["a2"] + 1.4); self.play(FadeIn(ye), run_time=.4)
        # ---- seven dots, anywhere, then well placed
        c, st = A(-1.6, .45), 1.45; rng = np.random.default_rng(4); loose = [c + A(*p) for p in ((-2.6, 1.7), (-.9, -1.9), (.4, 1.2), (2.7, .3), (1.8, -1.6), (-2.2, -.6), (.1, -.3))]; good = [c] + [c + st * A(np.cos(k * PI / 3), np.sin(k * PI / 3)) for k in range(6)]; ds = [Dot(p, .09, color=PENCIL) for p in loose]
        self.until(T["a3"] + .2); self.play(LaggedStart(*[FadeIn(d, scale=2) for d in ds], lag_ratio=.25), run_time=1.5); stp = VGroup(Line([4.05, .55, 0], [4.05 + st, .55, 0], stroke_width=5, color=GOLD), label("one step", 4.75, .05, 25)); self.until(T["a3"] + 2.6)
        q = [loose[6], loose[2], loose[5], loose[1], loose[4], loose[3], loose[0]]; near = lambda a: int(np.argmin([np.hypot(*(a - g)[:2]) for g in good])); left = list(range(7)); goal = []
        for d in ds: k = min(left, key=lambda i: np.hypot(*(d.get_center() - good[i])[:2])); left.remove(k); goal.append(good[k])
        self.play(*[d.animate.move_to(g) for d, g in zip(ds, goal)], run_time=1.5); self.until(T["a3"] + 4.4); self.play(FadeIn(stp), run_time=.4); L = VGroup(*[Line(goal[i], goal[j], stroke_width=5, color="#B07A00") for i, j in pairs([g[:2] for g in goal], st)]); self.bring_to_front(*ds); L.set_z_index(1); [d.set_z_index(2) for d in ds]; n7 = VGroup(label("7 dots", 4.75, -1.0, 32), label("12 pairs", 4.75, -1.6, 38, GOLD)); self.play(LaggedStart(*[Create(l) for l in L], lag_ratio=.12), run_time=1.3); self.play(FadeIn(n7), run_time=.4)
        # ---- the grid
        self.until(T["b1"] - .2); self.play(FadeOut(L), *[FadeOut(d) for d in ds], FadeOut(n7), run_time=.35); il = tag("illustration: the simplest grid, not the new construction"); self.play(FadeIn(il), run_time=.3); old = None
        for n, sp, dt in ((3, 1.3, .8), (5, 1.1, 2.4), (9, .66, 3.9), (17, .355, 5.4)):
            self.until(T["b1"] + dt); o = c + A(0, -.3); P = [o + sp * A(i - (n - 1) / 2, j - (n - 1) / 2) for i in range(n) for j in range(n)]; w = max(1.2, 4.2 * sp); G = VGroup(*[Line(o + sp * A(-(n - 1) / 2, j - (n - 1) / 2), o + sp * A((n - 1) / 2, j - (n - 1) / 2), stroke_width=w, color="#B07A00") for j in range(n)], *[Line(o + sp * A(j - (n - 1) / 2, -(n - 1) / 2), o + sp * A(j - (n - 1) / 2, (n - 1) / 2), stroke_width=w, color="#B07A00") for j in range(n)], *[Dot(p, max(.03, .075 * sp), color=PENCIL) for p in P])
            t = VGroup(label(f"{n * n} dots", 4.75, -1.0, 32), label(f"{2 * n * (n - 1)} pairs", 4.75, -1.6, 38, GOLD)); new = VGroup(G, t); self.play(*([FadeOut(old, scale=.7)] if old else []), FadeIn(G, scale=1.25), FadeIn(t), *([FadeOut(stp)] if old is None else []), run_time=.6); old = new
        # ---- better than any grid
        self.until(T["b2"] - .25); self.play(*[FadeOut(o) for o in (old, s, il, ye)], run_time=.35); x0, y0 = -5.4, -2.5; ax = VGroup(Line([x0, y0, 0], [1.6, y0, 0], stroke_width=2.5, color=DIM), Line([x0, y0, 0], [x0, 2.9, 0], stroke_width=2.5, color=DIM), label("more dots", .8, y0 - .45, 23, DIM), typed(["pairs one step apart"], x0 + .15, 3.05, 23, 0, DIM)[0]); xs = np.linspace(0, 1, 60); a = polyline([[x0 + 6.6 * v, y0 + 2.9 * v ** 1.05, 0] for v in xs], "#B9C0D0", 5); b = polyline([[x0 + 6.6 * v, y0 + 2.9 * v ** 1.05 + 2.1 * max(0, v - .22) ** 1.7, 0] for v in xs], GOLD, 6); la, lb = label("square grids", 2.35, .15, 26, "#B9C0D0"), label("the new dots", 2.4, 1.75, 26, GOLD)
        il2 = tag("illustration: not to scale"); self.play(FadeIn(ax), FadeIn(il2), run_time=.3); self.play(Create(a), run_time=.7); self.play(FadeIn(la), run_time=.2); self.until(T["b2"] + 2.0); self.play(Create(b), run_time=1.0); self.play(FadeIn(lb), run_time=.3)
        pg = VGroup(sheet(2.3, 3.0).move_to([5.05, .25, 0]), ink_lines(1.75, 11, .21).move_to([5.05, .35, 0])); self.until(T["b3"] - .1); self.play(FadeIn(pg, shift=LEFT * .3), run_time=.4); tk = VGroup(*[polyline([[x, y, 0], [x + .14, y - .15, 0], [x + .42, y + .2, 0]], c, 6) for x, y, c in ((4.1, 1.25, "#2E6B3A"), (5.5, .55, "#9A6A00"), (4.3, -.2, "#2E6B3A"), (5.4, -.85, "#9A6A00"))]); self.until(T["b3"] + .8); self.play(LaggedStart(*[Create(k) for k in tk], lag_ratio=.35), run_time=1.7)
        no = VGroup(label("May 2026", 5.05, -1.85, 22), label("a model inside OpenAI", 5.05, -2.25, 19, DIM), label("proof checked by outsiders", 5.05, -2.58, 19, DIM)); self.play(FadeIn(no), run_time=.4); self.until(END - .45); out(self, t=.45); print("animations:", self.renderer.num_plays)
