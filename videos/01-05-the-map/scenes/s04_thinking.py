"""1.5, scene 4: a sheet of paper builds the third ring. The sum is ours; the result of DeepSeek's experiment is in FACTS.md."""
from kit import *

T = dict(a1=0.5, a2=2.9, a3=7.1, b1=11.3, b2=16.6, b3=24.9, c1=28.6, c2=33.5, d1=38.0, d2=40.3, d3=48.6, d4=54.0, e1=61.7, e2=65.4)
END = 71.1
MUSIC = [(0, .4), (8, .5), (20, .6), (28, .5), (36, .5), (48, .7), (56, .4), (70, .5)]


def working(n=3):
    """The sheet and its lines, shared with the next scene. Parts: sheet, line 1, given tag, line 2, line 3."""
    s = sheet(7.4, 5.3).move_to([2.55, .15, 0]); f = "#5A5648"; x = -.75; t = lambda a, y, c=PENCIL, z=36: typed([a], x, y, z, 0, c, "SEMIBOLD")[0]
    l1 = VGroup(t("July 1969", 1.95), typed(["to  July 2026"], 1.72, 1.95, 36, 0, PENCIL, "SEMIBOLD")[0], typed(["57 years"], x, 1.40, 27, 0, f)[0]); g = VGroup(RoundedRectangle(width=1.0, height=.40, corner_radius=.1, stroke_width=0, fill_color="#9A6A00", fill_opacity=1).move_to([5.55, 2.08, 0]), label("given", 5.55, 2.01, 21, "#FFF6DA", "BOLD"))
    l2 = VGroup(t("57 × 365", .55), typed(["=  20,805"], 3.0, .55, 36, 0, PENCIL, "SEMIBOLD")[0]); l3 = VGroup(t("+ 14 leap days", -.30), typed(["=  20,819"], 3.0, -.30, 36, 0, PENCIL, "SEMIBOLD")[0]); return VGroup(s, l1, g, l2, l3)


class Thinking(TimedScene):
    def construct(self):
        u = .74; x0 = -4.35; R, W = rings(self, 2, x0, .25, u); self.add(R, W); self.play(FadeIn(R), FadeIn(W), run_time=.35); P = working(); il = tag("our own working")
        self.until(T["a2"] + 1.0); self.play(FadeIn(P[0], shift=UP * .4), run_time=.5); g, up = grow(2, x0, .25, u, 1.6); self.until(T["a2"] + 2.1); self.play(up); nm = label("thinking", x0, -2.75, 40, GOLD); self.play(FadeIn(nm), run_time=.4); self.until(T["a3"] + 2.6); self.play(FadeIn(il), run_time=.3)
        write = lambda m, t=.7: LaggedStart(*[FadeIn(c) for c in m], lag_ratio=.12, run_time=t); spark = lambda a, b: MoveAlongPath(glow_dot(a, .07, "#B07A00"), ArcBetweenPoints(np.array(a), np.array(b), angle=-.9), run_time=.7)
        self.until(T["b1"] + 1.4); self.play(write(P[1][0]), run_time=.6); self.until(T["b1"] + 3.0); self.play(write(P[1][1]), run_time=.7); self.play(FadeIn(P[2], scale=1.3), run_time=.35); self.until(T["b2"] + 1.6); self.play(write(P[1][2]), run_time=.5)
        self.until(T["b2"] + 2.8); self.play(write(P[3][0]), run_time=.7); self.until(T["b2"] + 5.6); self.play(write(P[3][1]), run_time=.9); self.until(T["b3"] + .4); self.play(write(P[4][0]), run_time=.8); self.until(T["b3"] + 2.0); self.play(write(P[4][1]), run_time=.7)
        self.until(T["c1"] + .5)
        for y in (.65, -.20):
            h = Rectangle(width=6.6, height=.62, stroke_width=0, fill_color="#C99A20", fill_opacity=.28).move_to([2.5, y + .03, 0]); self.play(FadeIn(h), run_time=.35); self.play(FadeOut(h), run_time=.55)
        self.until(T["c2"] + .4); self.play(W.rim.animate(rate_func=there_and_back).set_stroke(GOLD, 6), run_time=.8); back = VGroup(*[glow_dot([1.2 + 1.3 * (k % 3), 1.9 - 1.05 * (k // 3), 0], .06, GOLD) for k in range(9)]); self.until(T["c2"] + 1.8); self.play(LaggedStart(*[d.animate.move_to([x0, .25, 0]) for d in back], lag_ratio=.08), run_time=1.5); self.play(FadeOut(back), run_time=.2)
        # ---- learning to use it
        self.until(T["d1"] - .25); self.play(*[FadeOut(o) for o in (P[1:], il)], run_time=.35); self.until(T["d2"] + .1); self.play(FadeOut(P[0], shift=DOWN * .3), run_time=.4); self.remove(P)
        rows = VGroup()
        for k in range(4):
            y = 2.2 - 1.2 * k; r = np.random.default_rng(k); c = card(2.5, .85, .1, y); l = VGroup(*[Line([-.9, y + .13 - .26 * j, 0], [-.9 + r.uniform(1.0, 1.9), y + .13 - .26 * j, 0], stroke_width=5, color="#8E97AC") for j in range(2)]); m = card(1.5, .85, 5.5, y, GOLD); n = Arrow(A(1.55, y), A(4.6, y), buff=0, stroke_width=3, tip_length=.17, color=DIM); rows.add(VGroup(c, l, n, m))
        dk = label("DeepSeek, 2025", 2.6, .15, 50); self.until(T["d2"] + 1.6); self.play(FadeIn(dk, shift=UP * .15), run_time=.4)
        hd = VGroup(label("problem", .1, 2.95, 24, DIM), label("a program checks", 5.3, 2.95, 24, DIM)); src = cite("DeepSeek-AI, 2025"); self.until(T["d2"] + 3.3); self.play(FadeOut(dk), FadeIn(src), run_time=.3); self.play(FadeIn(hd[0]), LaggedStart(*[AnimationGroup(FadeIn(r[0]), FadeIn(r[1])) for r in rows], lag_ratio=.2), run_time=1.1); self.until(T["d2"] + 6.0); self.play(FadeIn(hd[1]), LaggedStart(*[AnimationGroup(GrowArrow(r[2]), FadeIn(r[3])) for r in rows], lag_ratio=.15), run_time=1.0)
        works = VGroup(*[VGroup(*[Line([1.75, 2.42 - 1.2 * k - .19 * j, 0], [1.75 + w, 2.42 - 1.2 * k - .19 * j, 0], stroke_width=3.5, color=INK) for j, w in enumerate(np.random.default_rng(k + 20).uniform(1.6, 2.6, 3))]) for k in range(4)]); hw = label("reasoning", 2.95, 2.95, 24, DIM); self.until(T["d3"] + .8); self.play(*[FadeOut(r[2]) for r in rows], LaggedStart(*[Create(w) for w in works], lag_ratio=.2), run_time=1.8)
        def mark(ok, y): return polyline([[5.25, y, 0], [5.43, y - .18, 0], [5.78, y + .2, 0]], GOLD, 7) if ok else VGroup(polyline([[5.33, y + .17, 0], [5.67, y - .17, 0]], WRONG, 6), polyline([[5.33, y - .17, 0], [5.67, y + .17, 0]], WRONG, 6))
        ms = VGroup(*[mark(k in (1, 3), 2.2 - 1.2 * k) for k in range(4)]); self.until(T["d3"] + 3.6); self.play(LaggedStart(*[FadeIn(m, scale=1.4) for m in ms], lag_ratio=.3), run_time=1.2)
        # ---- the result
        self.until(T["d4"] - .3); self.play(*[FadeOut(o) for o in (rows, hd, works, ms)], run_time=.3); ax0, ax1, y0, y1 = .6, 5.6, -2.3, 2.5; Y = lambda p: y0 + (y1 - y0) * p / 100
        ax = VGroup(Line([ax0, y0, 0], [ax1 + .5, y0, 0], stroke_width=2.5, color=DIM), Line([ax0, y0, 0], [ax0, y1, 0], stroke_width=2.5, color=DIM), *[VGroup(Line([ax0 - .1, Y(p), 0], [ax0, Y(p), 0], stroke_width=2, color=DIM), typed([f"{p}%"], 0, Y(p) - .08, 22, 0, DIM)[0]) for p in (0, 50, 100)], label("start of training", ax0 + .95, y0 - .45, 22, DIM), label("end", ax1 - .3, y0 - .45, 22, DIM), typed(["problems solved, AIME 2024"], ax0 + .15, y1 + .22, 24, 0, INK)[0])
        for q in ax[2:5]: q[1].shift(RIGHT * (ax0 - .2 - q[1].get_right()[0]))
        self.play(FadeIn(ax), run_time=.4); a, b = A(ax0 + .6, Y(15.6)), A(ax1 - .3, Y(77.9)); da, db = glow_dot(a, .10, INK), glow_dot(b, .12, GOLD); la, lb = label("15.6%", a[0] + .85, a[1] - .22, 30), label("77.9%", b[0], b[1] + .30, 38, GOLD); self.until(T["d4"] + 2.0); self.play(FadeIn(da), FadeIn(la), run_time=.4); dl = DashedLine(a, b, dash_length=.13, color=DIM, stroke_width=3); self.until(T["d4"] + 2.7); self.play(Create(dl), run_time=.8); self.play(FadeIn(db), FadeIn(lb), run_time=.4); no = label("path not shown", 2.75, Y(60), 21, DIM); self.play(FadeIn(no), run_time=.3)
        self.until(T["d4"] + 4.8); wk = VGroup(*[Line([ax0 + .2 + (3.75 if k > 2 else 0), y0 + .15 + .09 * (k if k < 3 else k - 3), 0], [ax0 + .2 + (3.75 if k > 2 else 0) + .9, y0 + .15 + .09 * (k if k < 3 else k - 3), 0], stroke_width=2.6, color="#B9C0D0") for k in range(3 + 18)]); self.play(LaggedStart(*[Create(l) for l in wk], lag_ratio=.05), run_time=1.3)
        # ---- RLVR
        self.until(T["e1"] - .2); self.play(*[FadeOut(o) for o in (ax, da, db, la, lb, dl, no, wk, src)], run_time=.35); from s03_feedback import person
        ps = person(1.2, 1.75, 5); ck = VGroup(card(1.7, 1.25, 4.9, 1.85, GOLD, 3), polyline([[4.55, 1.85, 0], [4.8, 1.58, 0], [5.3, 2.18, 0]], GOLD, 10)); lp, lc = label("a person", 1.2, .55, 28, DIM), label("a checker", 4.9, .55, 28, GOLD); arr = Arrow(A(2.2, 1.85), A(3.8, 1.85), buff=0, stroke_width=4, color=INK); self.play(FadeIn(ps), FadeIn(lp), run_time=.4); self.until(T["e1"] + 1.4); self.play(GrowArrow(arr), FadeIn(ck), FadeIn(lc), ps.animate.set_opacity(.4), run_time=.6)
        ab, lo = label("RLVR", 3.05, -1.1, 60, GOLD), label("reinforcement learning with verifiable rewards", 3.05, -1.85, 25); self.until(T["e2"] + .5); self.play(FadeIn(ab), run_time=.4); self.until(T["e2"] + 1.8); self.play(FadeIn(lo), run_time=.4); self.until(END - .45); out(self, t=.45); print("animations:", self.renderer.num_plays)
