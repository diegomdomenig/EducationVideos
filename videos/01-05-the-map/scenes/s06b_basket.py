"""1.5, scene 6b: a basket nobody lifts, and one model with two scores."""
from kit import *

T = dict(a1=0.4, a2=8.3, a3=12.6, a4=18.4, b1=23.4, b2=25.6, c1=30.8, c2=37.9, d1=43.2)
END = 50.1
MUSIC = [(0, .5), (10, .5), (18, .2), (24, .5), (30, .4), (40, .6), (50, .5), (58, .4)]


class Robot(VGroup):
    """A plain robot in side view, facing right. bend: 0 upright to 1 bent down. reach: 0 to 1."""
    def __init__(self, x, floor):
        super().__init__(); self.x, self.floor, self.bend, self.reach = x, floor, ValueTracker(0), ValueTracker(0); self.pose(); self.add_updater(lambda m: m.pose())

    def pose(self):
        b, r = self.bend.get_value(), self.reach.get_value(); hip = A(self.x - .55 * b, self.floor + 1.30 - .28 * b); knee = A(self.x + .28 * b + .05, self.floor + .68 - .06 * b); foot = A(self.x, self.floor + .10); t = PI / 2 - 1.12 * b; neck = hip + 1.15 * A(np.cos(t), np.sin(t)); head = hip + 1.52 * A(np.cos(t), np.sin(t)); el = neck + .55 * A(np.cos(-PI / 2 + .3 + .35 * r), np.sin(-PI / 2 + .3 + .35 * r)); ha = el + .60 * A(np.cos(-PI / 2 + .5 + .75 * r), np.sin(-PI / 2 + .5 + .75 * r)); self.hand = ha; c, d = "#C9CEDB", "#8E97AC"
        L = lambda p, q, w, k: Line(p, q, stroke_width=w, color=k); g = [L(hip, knee, 20, d), L(knee, foot, 17, d), L(foot + LEFT * .16, foot + RIGHT * .32, 13, c), L(hip, neck, 40, c), *[Dot(p, .115, color=c) for p in (hip, knee)], RoundedRectangle(width=.62, height=.46, corner_radius=.16, stroke_width=0, fill_color=c, fill_opacity=1).rotate(t - PI / 2).move_to(head), Dot(head + .17 * A(np.cos(t - PI / 2), np.sin(t - PI / 2)), .07, color=GOLD), L(neck, el, 14, "#5F6982"), L(el, ha, 12, "#5F6982"), Dot(el, .07, color=c), Dot(ha, .09, color=GOLD)]
        self.become(VGroup(*g)) if len(self) else self.add(*g); return self


def basket(x, y): return VGroup(Polygon([x - .55, y + .55, 0], [x + .55, y + .55, 0], [x + .42, y, 0], [x - .42, y, 0], stroke_color=WRONG, stroke_width=4, fill_color=WRONG, fill_opacity=.25), *[Line([x - .5 + .2 * k, y + .52, 0], [x - .4 + .16 * k, y + .03, 0], stroke_width=2, color=WRONG) for k in range(6)], ArcBetweenPoints(A(x + .45, y + .55), A(x - .45, y + .55), angle=2.2, stroke_color="#C9CEDB", stroke_width=4))


class Basket(TimedScene):
    def construct(self):
        F = -1.15; fl = Line([-6.6, F, 0], [6.6, F, 0], stroke_width=3, color=DIM); shelf = VGroup(*[Line([-6.5, y, 0], [-4.6, y, 0], stroke_width=5, color=EDGE) for y in (F + .7, F + 1.6, F + 2.5, F + 3.4)], *[Line([x, F, 0], [x, F + 3.6, 0], stroke_width=5, color=EDGE) for x in (-6.5, -4.6)]); rng = np.random.default_rng(3)
        goods = VGroup(*[RoundedRectangle(width=w, height=h, corner_radius=.04, stroke_width=0, fill_color=c, fill_opacity=.8).move_to([x, y + h / 2 + .04, 0]) for y in (F + .7, F + 1.6, F + 2.5) for x, w, h, c in zip((-6.2, -5.78, -5.33, -4.9), rng.uniform(.22, .34, 4), rng.uniform(.3, .62, 4), rng.permutation(["#76819B", "#5F6982", "#A9B1C4", "#8E97AC"]))]); cnt = VGroup(Rectangle(width=2.6, height=1.45, stroke_color=EDGE, stroke_width=3, fill_color=PANEL, fill_opacity=1).move_to([4.6, F + .725, 0]), Line([3.15, F + 1.47, 0], [6.05, F + 1.47, 0], stroke_width=9, color="#8E97AC"))
        bot = Robot(-1.2, F); bk = basket(.95, F); sim = tag("a test in simulation, picture simplified"); src = cite("HumanoidDojo, December 2026"); self.play(*[FadeIn(o) for o in (fl, shelf, goods, cnt, bk, sim, src)], run_time=.4); self.until(T["a1"] + 2.6); self.play(FadeIn(bot), run_time=.4); self.add(bot); nm = label("GPT-6 Astra, September 2026", -1.2, 2.55, 28); self.play(FadeIn(nm), run_time=.4)
        note = VGroup(card(2.5, 1.3, 1.9, 1.35), *[Line([.95, 1.7 - .22 * k, 0], [.95 + w, 1.7 - .22 * k, 0], stroke_width=4, color="#B9C0D0") for k, w in enumerate((1.8, 1.5, 1.7, .9))]); self.until(T["a2"] + .5); self.play(FadeIn(note, shift=LEFT * .2), run_time=.4); self.until(T["a3"] - .1); self.play(FadeOut(note), run_time=.3)
        # ---- twenty tries
        way = ArcBetweenPoints(bk.get_center(), A(4.6, F + 1.85), angle=-1.0, stroke_color=GOLD, stroke_width=3); dsh = DashedVMobject(way, 22); self.until(T["a3"] + 1.1); self.play(Create(dsh), run_time=.8)
        X = lambda k: -4.95 + .52 * k; bx = VGroup(*[RoundedRectangle(width=.42, height=.42, corner_radius=.06, stroke_color=DIM, stroke_width=2).move_to([X(k), -1.85, 0]) for k in range(20)]); self.play(FadeOut(dsh), FadeIn(bx), run_time=.3)
        def no(k): x, y = X(k), -1.85; return VGroup(Line([x - .12, y - .12, 0], [x + .12, y + .12, 0], stroke_width=5, color=WRONG), Line([x - .12, y + .12, 0], [x + .12, y - .12, 0], stroke_width=5, color=WRONG))
        nos = VGroup(*[no(k) for k in range(20)]); self.play(bot.bend.animate.set_value(1), bot.reach.animate.set_value(.8), run_time=.5); self.play(bk.animate(rate_func=there_and_back).rotate(.12), FadeIn(nos[0]), run_time=.3); self.play(bot.bend.animate.set_value(.5), run_time=.2); self.play(bot.bend.animate.set_value(1), bot.reach.animate.set_value(.3), run_time=.3); self.play(FadeIn(nos[1]), run_time=.1); self.play(LaggedStart(*[FadeIn(n) for n in nos[2:]], lag_ratio=.6), bot.bend.animate(rate_func=lambda t: 1 - .4 * abs(np.sin(t * 9))).set_value(1), run_time=1.3); self.play(bot.bend.animate.set_value(0), bot.reach.animate.set_value(0), run_time=.4)
        n0 = label("0 of 20", 6.15, -1.95, 26, WRONG); n0.shift(RIGHT * (6.7 - n0.get_right()[0])); self.play(FadeIn(n0), run_time=.3)
        self.until(T["a4"] + .7); oks = VGroup(*[RoundedRectangle(width=.42, height=.42, corner_radius=.06, stroke_color=GOLD if k < 14 else DIM, stroke_width=2, fill_color=GOLD, fill_opacity=.9 if k < 14 else 0).move_to([X(k), -3.05, 0]) for k in range(20)]); n1 = label("14 of 20", 6.15, -3.15, 26, GOLD); n1.shift(RIGHT * (6.7 - n1.get_right()[0])); rl = label("Xiaomi-Robotics-1, trained on these tasks", 0, -2.55, 20, DIM); self.play(FadeIn(rl), LaggedStart(*[FadeIn(o) for o in oks], lag_ratio=.1), run_time=1.1); self.play(FadeIn(n1), run_time=.3)
        # ---- one model, two scores
        self.until(T["b1"] - .15); bot.clear_updaters(); dim = Rectangle(width=14.4, height=8.1, stroke_width=0, fill_color=BG, fill_opacity=.80); self.play(FadeIn(dim), run_time=.35); W = label("the best model?", 0, 0, 56); self.play(FadeIn(W), run_time=.4); self.until(T["b2"] + .5); cr = Line([-3.15, .18, 0], [3.15, .18, 0], stroke_width=6, color=WRONG); self.play(Create(cr), run_time=.5)
        self.until(T["c1"] - .25); out(self, t=.35); hd = label("Claude Sonnet 5.5 on the same puzzle games", 0, 2.75, 32); x0, w = -5.6, 9.6; bars = []
        self.play(FadeIn(hd), run_time=.4); src = VGroup(cite("ARC Prize, ARC-AGI-3"), tag("both tests run by ARC Prize"))
        for y, p, s, c, t in ((1.05, .243, "bare software, the same for every model", INK, T["c1"] + 2.55), (-1.35, .724, "with its maker's own memory features", GOLD, T["c2"] + .1)):
            tr = Rectangle(width=w, height=.8, stroke_color=EDGE, stroke_width=2).move_to([x0 + w / 2, y, 0]); b = Rectangle(width=w * p, height=.8, stroke_width=0, fill_color=c, fill_opacity=.95).move_to([x0 + w * p / 2, y, 0]); l = typed([s], x0, y + .62, 27, 0, INK)[0]; self.play(FadeIn(tr), FadeIn(l), run_time=.3) if not bars else None; n = label(f"{100 * p:.1f}%", 5.1, y - .16, 42, c); self.until(t); self.play(FadeIn(tr), FadeIn(l), run_time=.3) if bars else None; self.play(GrowFromEdge(b, LEFT), FadeIn(n), run_time=.9); bars.append(VGroup(tr, b, l, n))
            if len(bars) == 1: self.play(FadeIn(src), run_time=.3)
        self.until(T["d1"] + .9); ev = label("evals", 0, -3.0, 52, GOLD); self.play(FadeIn(ev), run_time=.4); self.until(T["d1"] + 3.8); self.play(Indicate(hd, 1.04, color=INK), run_time=.8); self.until(T["d1"] + 4.6); self.play(*[Indicate(b[2], 1.06, color=GOLD) for b in bars], run_time=1.0); self.until(END - .45); out(self, t=.45); print("animations:", self.renderer.num_plays)
