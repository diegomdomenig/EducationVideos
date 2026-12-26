"""1.4, scene 8: a thousand runs at temperature zero, and why adding depends on the order. Counts by Thinking Machines, 2025; the calculator and the tray are illustrations."""
from kit import *

T = dict(a1=0.4, a2=6.0, b1=12.8, b2=21.6, c1=26.4, d1=29.2, d2=32.1, e1=38.4, e2=41.6, e3=43.4, e4=48.3, f1=56.0, g1=62.6, g2=70.2, g3=71.9, g4=79.8, h1=83.1, h2=90.2)
END = 96.2
MUSIC = [(0, .3), (6, .2), (13, .5), (21, .1), (26, .1), (27, .7), (36, .4), (42, .2), (50, .3), (63, .5), (72, .6), (81, .3), (85, .7), (96, .3)]


def branches(n=80, x0=-6.5, x1=6.6, top=3.0, first=-1.6, seed=8):
    """Paths of n strands that share one cord and split in two again and again. Returns the grid of x and one row of heights per strand."""
    rng = np.random.default_rng(seed); end = np.linspace(-top, top, n); nodes = [[] for _ in range(n)]
    def split(i, j, x):
        for k in range(i, j): nodes[k].append((x, end[i:j].mean()))
        if j - i < 2: return
        c = 5 if j - i == n else i + int(np.clip(round((j - i) * rng.uniform(.3, .7)), 1, j - i - 1)) - i; nx = min(x + rng.uniform(.45, 1.25), x1 - .8); split(i, i + c, nx); split(i + c, j, nx)
    split(0, n, first); xs = np.linspace(x0, x1, 170); ys = []
    for k in range(n):
        q = nodes[k]; y = np.full(170, q[0][1])
        for (xa, a), (xb, b) in zip(q[:-1], q[1:]): y = y + (b - a) * ease(xa, xb, xs)
        ys.append(y)
    return xs, np.array(ys)


class Zero(TimedScene):
    def construct(self):
        # ---- dial to zero, dice off the table
        t = ValueTracker(1.); d, hand = dial(-3.7, .75, 1.35, t, 3, 40); Tn = always_redraw(lambda: label(f"T = {t.get_value():.1f}" if t.get_value() > .04 else "T = 0", -3.7, -1.35, 36, GOLD)); fl = Line(A(-6.0, -2.5), A(-1.4, -2.5), stroke_width=3, color=DIM); b = ball(-3.7, -2.36, .13)
        self.play(FadeIn(d), FadeIn(hand), FadeIn(Tn), FadeIn(fl), FadeIn(b), run_time=.5); self.until(T["a1"] + 1.4); self.play(b.animate(rate_func=there_and_back).shift(UP * .9), run_time=.6); self.until(T["a2"] - .3); self.play(t.animate(rate_func=smooth).set_value(0), run_time=1.5); self.play(b.animate(rate_func=rate_functions.ease_in_quad).shift(LEFT * 3.7), run_time=.9); self.remove(b)
        rows = VGroup()
        for k, y in enumerate((1.7, .45, -.8)): q, r = tile("same question", 1.55, y, INK, 25, .8, 2.5), tile("same answer", 5.05, y, INK, 25, .8, 2.3); rows.add(VGroup(q, Arrow(A(2.92, y), A(3.8, y), buff=0, stroke_width=4, tip_length=.2, color=DIM), r))
        self.until(T["a2"] + 3.0); self.play(LaggedStart(*[FadeIn(r[0], shift=RIGHT * .1) for r in rows], lag_ratio=.3), run_time=.8); self.play(LaggedStart(*[FadeIn(r[1:], shift=RIGHT * .1) for r in rows], lag_ratio=.3), run_time=1.0)
        # ---- a thousand runs in one cord
        self.until(T["b1"] - .35); everything_out(self, t=.35); xs, ys = branches(); s = ValueTracker(0); light = ValueTracker(1); tip = ValueTracker(0); shade = [interpolate_color(ManimColor("#9FB0DC"), ManimColor("#FFF3D6"), u) for u in np.random.default_rng(1).uniform(0, 1, 80)]
        def cord():
            m = max(2, int(2 + 168 * tip.get_value())); e, L = s.get_value(), light.get_value(); wob = .035 * np.sin(np.arange(80)[:, None] * 2.4 + xs * 1.3) * (1 - .6 * e); Y = ys * e + wob
            return VGroup(*[VMobject(stroke_color=c, stroke_width=1.7 + .5 * e, stroke_opacity=(.30 + .45 * e) * L).set_points_as_corners(np.column_stack([xs[:m], y[:m], 0 * y[:m]])) for c, y in zip(shade, Y)])
        G = always_redraw(cord); cit = cite("Thinking Machines, 2025"); ask = tile("Tell me about Richard Feynman", 0, 2.55, INK, 32, .85); info = VGroup(label("temperature 0", -2.1, -1.55, 32, GOLD), label("1,000 runs", 2.1, -1.55, 32)); self.play(FadeIn(cit), FadeIn(ask, shift=UP * .1), run_time=.35); self.until(T["b1"] + 1.4); self.add(G); self.play(tip.animate(rate_func=linear).set_value(1), run_time=4.7); self.play(FadeIn(info[1]), run_time=.3); self.until(T["b1"] + 7.0); self.play(FadeIn(info[0]), run_time=.4)
        self.until(T["b2"] + .2); q = label("how many different answers?", 0, -2.65, 32); self.play(FadeIn(q), run_time=.4); self.until(T["c1"] - .35); self.play(*[FadeOut(o) for o in (q, info, ask)], run_time=.3); self.play(s.animate(rate_func=smooth).set_value(1), run_time=1.7); e80 = VGroup(label("80", -4.6, 1.05, 90), label("different answers", -4.6, .45, 30)); self.play(FadeIn(e80, shift=UP * .1), run_time=.4)
        # ---- the first fork
        self.until(T["d1"] - .35); self.play(light.animate.set_value(0), FadeOut(e80), run_time=.35); self.remove(G); rng = np.random.default_rng(4); xf = np.linspace(-6.8, 2.3, 90)
        def thick(n, h, y1, c): return VGroup(*[VMobject(stroke_color=c if k % 3 else "#FFF3D6", stroke_width=2.2, stroke_opacity=.6).set_points_as_corners(np.column_stack([xf, (k - (n - 1) / 2) * h + .02 * np.sin(xf * 1.7 + k) + y1 * ease(.35, 2.1, xf), 0 * xf])) for k in range(n)])
        up, lo = thick(40, .014, .95, "#9FB0DC"), thick(2, .02, -1.35, "#9FB0DC"); mask = Rectangle(width=9.2, height=6, stroke_width=0, fill_color=BG, fill_opacity=1).move_to([4.95, 0, 0]); txt = label("Feynman was born on May 11, 1918, in", -3.2, .5, 28); tok = label("102 tokens, all the same", -3.2, -.75, 26, DIM); self.add(up, lo, mask); up.set_opacity(0); lo.set_opacity(0); up.set_fill(opacity=0); lo.set_fill(opacity=0); self.play(up.animate.set_stroke(opacity=.6), lo.animate.set_stroke(opacity=.6), FadeIn(txt), run_time=.5); self.until(T["d1"] + .9); self.play(FadeIn(tok), run_time=.35)
        self.until(T["d2"]); self.play(mask.animate(rate_func=smooth).shift(RIGHT * 9.4), run_time=1.0); self.remove(mask); A1, A2 = VGroup(label("Queens, New York", 4.3, .87, 32), label("992", 4.3, 1.45, 44, GOLD)), VGroup(label("New York City", 4.3, -1.45, 32), label("8", 4.3, -.87, 44, GOLD)); self.play(FadeIn(A1), run_time=.35); self.until(T["d2"] + 2.5); self.play(FadeIn(A2), run_time=.35)
        self.until(T["d2"] + 3.8); self.play(*[FadeOut(o) for o in (A1, A2, up, lo, txt, tok)], run_time=.35); self.add(G); self.play(light.animate.set_value(1), run_time=.6)
        self.until(T["e1"]); f = Circle(.3, stroke_color=GOLD, stroke_width=5).move_to([-1.5, 0, 0]); self.play(light.animate.set_value(.4), run_time=.5); self.until(T["e1"] + 1.5); self.play(Create(f), run_time=.5)
        self.until(T["e2"] - .1); self.play(light.animate.set_value(0), FadeOut(f), FadeOut(cit), run_time=.4); self.remove(G); plus = label("+", 0, -.55, 130).move_to([0, -.55, 0])
        # ---- a calculator with three digits: its case arrives with the plus sign, its digits with "keeps only so many"
        ill = tag(); cx, cy = 0, -.55; body = RoundedRectangle(width=5.0, height=2.7, corner_radius=.3, stroke_color="#4A5268", stroke_width=3, fill_color="#1B1F2B", fill_opacity=1).move_to([cx, cy, 0]); cells = VGroup(*[RoundedRectangle(width=1.2, height=1.6, corner_radius=.12, stroke_width=0, fill_color="#0B0D13", fill_opacity=1).move_to([cx + 1.4 * k, cy, 0]) for k in (-1, 0, 1)])
        self.play(FadeIn(body), FadeIn(plus, scale=.8), FadeIn(ill), run_time=.35); self.until(T["e3"] - .05); self.play(FadeOut(plus), FadeIn(cells), run_time=.4); self.until(T["e3"] + 3.2); self.play(LaggedStart(*[c.animate(rate_func=there_and_back).set_fill("#3A3520") for c in cells], lag_ratio=.35), run_time=1.1)
        def show(ds): return VGroup(*[words(c, 78, INK, "SEMIBOLD").move_to([cx + 1.4 * k + (.0), cy, 0]) for k, c in zip((-1, 0, 1), ds) if c.strip()])
        def parts(order, y=2.45): return VGroup(*[tile(v, x, y, INK, 36, .85, 1.5) for v, x in zip(order, (-2.3, 0, 2.3))])
        def pour(tl, new, old, rt=.5):
            c = tl.copy(); self.add(c); self.play(c.animate.move_to([cx, cy + 1.0, 0]).scale(.6).fade(1), tl.animate.fade(.75), run_time=rt, rate_func=rate_functions.ease_in_quad); self.remove(c); self.play(*([FadeOut(old)] if old else []), FadeIn(new), run_time=.25)
        def spill(s, x=cx): return label(s, x, cy - 2.05, 36, DIM)
        self.until(T["e4"] - .2); O = parts(("100", "0.4", "0.4")); self.play(FadeIn(O), run_time=.3); v = show("100"); pour(O[0], v, None, .4); self.until(T["e4"] + 1.4); ex = spill("100 + 0.4 = 100.4"); self.play(FadeIn(ex), run_time=.3); w = show("100"); self.until(T["e4"] + 2.9); pour(O[1], w, v); self.until(T["e4"] + 5.0); pour(O[2], v := show("100"), w); self.until(T["e4"] + 6.2); self.play(FadeOut(ex), v.animate(rate_func=there_and_back).scale(1.12), run_time=.6); r1 = label("100 + 0.4 + 0.4 = 100", -4.2, -3.2, 30); self.play(FadeIn(r1), run_time=.3)
        self.until(T["f1"] - .1); O2 = parts(("0.4", "0.4", "100")); self.play(FadeOut(O), FadeOut(v), FadeIn(O2), run_time=.35); self.until(T["f1"] + .7); w = show([" ", "0", ".4"]); pour(O2[0], w, None, .35); v = show([" ", "0", ".8"]); self.until(T["f1"] + 1.9); pour(O2[1], v, w, .4); self.until(T["f1"] + 3.3); ex = spill("100.8", cx); self.play(FadeIn(ex), run_time=.25); w = show("101"); self.until(T["f1"] + 4.0); pour(O2[2], w, v, .4); self.play(FadeOut(ex), w.animate(rate_func=there_and_back).scale(1.12), run_time=.5); r2 = label("0.4 + 0.4 + 100 = 101", 4.2, -3.2, 30, GOLD); self.play(FadeIn(r2), run_time=.3)
        # ---- other people's questions
        self.until(T["g1"] - .4); everything_out(self, ill, t=.35); names = ("your question", "a recipe", "a poem", "a tax form", "a love letter"); tray = RoundedRectangle(width=13.0, height=1.25, corner_radius=.2, stroke_color="#4A5268", stroke_width=3, fill_opacity=0).move_to([0, 2.55, 0]); Q = strip(names, 0, 2.55, 25, .16, ("your question",), .75); Q.move_to([0, 2.55, 0]); th = label("one batch", 0, 1.45, 26, DIM)
        self.play(FadeIn(Q[0]), run_time=.4); self.until(T["g1"] + 2.0); self.play(Create(tray), FadeIn(th), run_time=.5); self.play(FadeIn(Q[1], shift=LEFT * .5), run_time=.35); one, two = label("100 + 0.4 + 0.4 = 100", 0, .35, 40), label("0.4 + 0.4 + 100 = 101", 0, .35, 40, GOLD); self.play(FadeIn(one), run_time=.3)
        self.until(T["g1"] + 4.6); self.play(LaggedStart(*[FadeIn(k, shift=LEFT * .5) for k in Q[2:]], lag_ratio=.4), run_time=1.1); self.play(FadeOut(one, shift=UP * .15), FadeIn(two, shift=UP * .15), run_time=.5)
        # ---- nearly tied
        self.until(T["g3"] - .2); g = ValueTracker(0); fy = -2.95; hs = lambda: (2.30 + .0 * g.get_value(), 2.24 + .14 * g.get_value()); xb = (-5.75, -3.55); tie = always_redraw(lambda: VGroup(*[Rectangle(width=.95, height=h, stroke_width=0, fill_color=GOLD if h == max(hs()) else INK, fill_opacity=.95).move_to([x, fy + h / 2, 0]) for h, x in zip(hs(), xb)])); nm = VGroup(label("Queens", xb[0], fy - .40, 25), label("New York City", xb[1], fy - .40, 25)); ill2 = ill
        self.play(ill.animate.move_to([6.75, -3.72, 0], aligned_edge=RIGHT), FadeIn(tie), FadeIn(nm), run_time=.4); self.until(T["g3"] + 1.7); self.play(g.animate(rate_func=smooth).set_value(1), run_time=.7)
        xs2 = np.linspace(-1.6, 6.3, 60); path = lambda y1, c, o=1: VMobject(stroke_color=c, stroke_width=6, stroke_opacity=o).set_points_as_corners(np.column_stack([xs2, -1.85 + y1 * ease(.6, 4.4, xs2), 0 * xs2])); pa, pb = path(.9, INK, .35), path(-.9, GOLD); self.until(T["g3"] + 3.6); self.play(Create(pa), run_time=.8); self.play(Create(pb), run_time=1.3)
        self.until(T["g4"] - .1); self.play(*[FadeOut(o) for o in (tie, nm, pa, pb)], run_time=.35); self.play(LaggedStart(*[k.animate(rate_func=there_and_back).shift(UP * .14) for k in Q[1:]], lag_ratio=.2), run_time=1.3)
        # ---- one order for every sum
        self.until(T["h1"] - .4); everything_out(self, t=.35); cit = cite("Thinking Machines, 2025"); light.set_value(0); self.add(G); self.play(light.animate.set_value(1), FadeIn(cit), run_time=.5); self.until(T["h1"] + 2.2); self.play(s.animate(rate_func=smooth).set_value(0), run_time=1.9); al = label("1,000 answers, all the same", 0, 1.0, 42); self.play(FadeIn(al), run_time=.35); self.until(T["h1"] + 5.2); sl = label("slower, in a separate test on a smaller model", 0, -1.35, 27, DIM); self.play(FadeIn(sl), run_time=.35)
        self.until(T["h2"] - .2); self.play(light.animate.set_value(0), *[FadeOut(o) for o in (al, sl, cit)], run_time=.4); self.remove(G); t.set_value(0); d, hand = dial(-3.4, .15, 1.5, t, 3); hand.update(); Tn = label("T = 0", -3.4, -2.35, 38, GOLD); y1, y2 = label("no dice", 0, .55, 46), label("the same answer twice?", 0, -.55, 40, DIM); [y.shift(RIGHT * (-.2 - y.get_left()[0])) for y in (y1, y2)]; self.play(FadeIn(d), FadeIn(hand), FadeIn(Tn), run_time=.35); self.until(T["h2"] + 1.2); self.play(FadeIn(y1), run_time=.35); self.until(T["h2"] + 3.3); self.play(FadeIn(y2), run_time=.35)
        self.until(END - .45); everything_out(self, t=.45); print("animations:", self.renderer.num_plays)
