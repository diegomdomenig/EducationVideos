"""4.3, scene 4a: ten locks. Each thread is a real ten-digit number, read by a real network."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "experiments")]
from style import *
import read_digits as R

T = dict(a1=0.6, a2=6.0, a3=10.8, b1=16.2, b2=18.7, b3=24.9, c1=29.7, c2=36.6)
END = 40.0
MUSIC = [(0, .4), (13, .4), (14, .05), (16, .1), (18.5, .7), (25, .6), (30, .6), (39, .8)]

H = json.loads((HERE.parent / "data/hundred_numbers.json").read_text()); FALL = np.array(H["first_mistake"])
GX = np.array([-4.55 + .86 * k for k in range(10)]); XA, XB, XE, YE = -6.35, 3.45, 4.62, .35   # threads run from XA to XB, then survivors gather at (XE, YE)
YS = np.linspace(-2.15, 2.0, 100)


class Locks(TimedScene):
    def construct(self):
        imgs = R.load("t10k-images-idx3-ubyte.gz", 16).reshape(-1, 28, 28); show = H["indices"][H["shown"]]
        # ---- one digit, right nine times in ten
        c = np.array([0, .45, 0]); d0 = ink_shape(imgs[show[0]], 2.5).move_to(c)
        track = Circle(1.95, stroke_color=FAINT, stroke_width=9).move_to(c)
        part = Arc(1.95, PI / 2, -TAU * .9, arc_center=c, stroke_color=GOLD, stroke_width=9)
        miss = Arc(1.95, PI / 2 - TAU * .9, -TAU * .1, arc_center=c, stroke_color=WRONG, stroke_width=9)
        pct = words("90%", 54, GOLD, "SEMIBOLD").move_to([3.35, .45, 0]); cap = words("of single digits", 23, DIM).next_to(pct, DOWN, buff=.18)
        who = words("a network with 818 parameters", 23, DIM).move_to([0, -2.35, 0])
        self.until(.2); self.play(FadeIn(d0, scale=.85), FadeIn(who), run_time=.9)
        self.play(Create(track), run_time=.5); self.until(2.9)
        self.play(Create(part), FadeIn(pct), FadeIn(cap), run_time=1.5); self.play(Create(miss), run_time=.35)

        # ---- ten digits, one mark
        self.until(T["a2"])
        row = [np.array([(k - 4.5) * 1.12, .75, 0]) for k in range(10)]
        digs = VGroup(*[ink_shape(imgs[i], .92).move_to(row[k]) for k, i in enumerate(show)])
        self.play(FadeOut(track), FadeOut(part), FadeOut(miss), FadeOut(pct), FadeOut(cap), Transform(d0, digs[0]), run_time=.8)
        self.play(LaggedStart(*[FadeIn(d, shift=LEFT * .4) for d in digs[1:]], lag_ratio=.1), run_time=1.1)
        self.remove(d0); self.add(digs)
        frame = RoundedRectangle(width=11.6, height=1.5, corner_radius=.14, stroke_color=GOLD, stroke_width=2.5).move_to([0, .75, 0])
        self.play(Create(frame), run_time=.9)

        # ---- your guess
        self.until(T["a3"]); G0, G1, gy = -4.2, 4.2, -1.45
        bar = VGroup(RoundedRectangle(width=G1 - G0 + .85, height=.55, corner_radius=.07, stroke_color=DIM, stroke_width=1.6, fill_color=FAINT, fill_opacity=.4).move_to([0, gy - .275, 0]))
        for k in range(51): bar.add(Line([G0 + (G1 - G0) * k / 50, gy, 0], [G0 + (G1 - G0) * k / 50, gy - (.2 if k % 5 == 0 else .1), 0], stroke_width=1.3, color=DIM))
        for k in range(0, 11, 2): bar.add(words(f"{k * 10}%", 17, DIM).move_to([G0 + (G1 - G0) * k / 10, gy - .37, 0]))
        g = ValueTracker(.5)
        tip = always_redraw(lambda: Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1).scale(.15).rotate(PI).move_to([G0 + (G1 - G0) * g.get_value(), gy + .16, 0]))
        ask = always_redraw(lambda: words("?", 40, GOLD, "SEMIBOLD").move_to([G0 + (G1 - G0) * g.get_value(), gy + .62, 0]))
        self.play(FadeOut(who), FadeIn(bar), FadeIn(tip), FadeIn(ask), run_time=.7)
        self.play(g.animate.set_value(.82), run_time=1.3); self.play(g.animate.set_value(.12), run_time=1.6)
        self.until(T["b1"]); self.play(g.animate.set_value(.35), run_time=.75); self.remove(ask)
        ans = words("35%", 44, GOLD, "SEMIBOLD").move_to([G0 + (G1 - G0) * .35, gy + .62, 0]); self.play(FadeIn(ans, scale=1.4), run_time=.3)

        # ---- the locks
        self.until(18.0)
        gates = VGroup(*[Line([x, -2.3, 0], [x, 2.2, 0], stroke_width=1.4, color=DIM, stroke_opacity=.55) for x in GX])
        heads = VGroup(*[RoundedRectangle(width=.6, height=.68, corner_radius=.08, stroke_color=DIM, stroke_width=1.6).move_to([x, 2.72, 0]) for x in GX])
        per = lambda n: VGroup(p := words(f"{H['per_digit'][n]:.1%}", 29, GOLD, "SEMIBOLD").move_to([-6.02, 2.84, 0]), words("per digit", 17, DIM).next_to(p, DOWN, buff=.1))
        P = per(0); tag = words("each thread: one ten-digit number", 18, DIM).move_to([-6.55, -3.62, 0], aligned_edge=LEFT)
        self.play(*[FadeOut(o) for o in (bar, tip, ans, frame)], *[d.animate.scale(.52).move_to([GX[k], 2.72, 0]) for k, d in enumerate(digs)],
                  FadeIn(heads), LaggedStart(*[Create(q) for q in gates], lag_ratio=.06), FadeIn(P), FadeIn(tag), run_time=1.0)

        front, net = ValueTracker(XA), [0]
        order = np.random.default_rng(3).permutation(100); y = YS[order]      # shuffled so that losses are spread evenly
        stop = lambda: np.array([GX[f] if f < 10 else XB for f in FALL[net[0]]])
        def path(i, a, b):
            """Points along thread i between x = a and x = b."""
            if b <= XB: return np.array([[a, y[i], 0], [b, y[i], 0]])
            u = np.linspace(max(a, XB), b, 12); w = (u - XB) / (XE - XB); w = w * w * (3 - 2 * w)
            q = np.column_stack([u, y[i] + (YE - y[i]) * w, 0 * u]); return q if a >= XB else np.vstack([[a, y[i], 0], q])
        LOOK = dict(dead=(GOLD, 1.3, .13), live=(GOLD, 1.8, .66), c1=(GOLD, 2.4, .5), c2=("#FFFFFF", 2.6, .55))
        TAIL = dict(c1=.75, c2=.28)
        def strokes(kind):
            f, e = front.get_value(), stop(); m = VMobject()
            for i in range(100):
                through = e[i] >= XB; b = f if through else min(f, e[i]); moving = b == f
                if (kind == "dead" and moving) or (kind == "live" and not moving) or (kind in TAIL and (not moving or f > XE - .02)): continue
                a = max(XA, b - TAIL[kind]) if kind in TAIL else XA
                if b - a > .01: q = path(i, a, b); m.start_new_path(q[0]); m.add_points_as_corners(q[1:])
            return m.set_stroke(*LOOK[kind])
        def lights():
            f, e = front.get_value(), stop(); m = VMobject(stroke_width=0, fill_color="#FFFFFF", fill_opacity=.95)
            if XA + .02 < f:
                for i in range(100):
                    if e[i] >= XB or e[i] > f: m.append_points(Circle(.024).shift(path(i, XA, f)[-1]).points)
            return m
        def sparks():
            f, e = front.get_value(), stop(); m = VMobject(stroke_width=0, fill_color=WRONG, fill_opacity=.95)
            for i in range(100):
                if e[i] < XB and f >= e[i]:
                    m.append_points(Circle(.026 + .07 * np.exp(-(f - e[i]) * 3.5)).shift([e[i], y[i], 0]).points)
            return m
        layers = [always_redraw(lambda k=k: strokes(k)) for k in ("dead", "live", "c1", "c2")] + [always_redraw(lights), always_redraw(sparks)]

        alive = lambda n, k: int((FALL[n] > k).sum())
        def run(n, rt, counts):
            """Send the light through; the tally under each lock appears as the front passes."""
            new = VGroup(*[words(f"{alive(n, k)}", 22, GOLD, "SEMIBOLD").move_to([GX[k], -2.62, 0]) for k in range(10)])
            for k, w in enumerate(new):
                w.set_opacity(0); w.add_updater(lambda w, k=k: w.set_opacity(float(np.clip((front.get_value() - GX[k]) * 5, 0, 1))))
            self.add(new); self.play(front.animate(rate_func=linear).set_value(XE), run_time=rt)
            for w in new: w.clear_updaters()
            return new
        def total(n):
            a = words(f"{alive(n, 9)}", 74, GOLD, "SEMIBOLD").move_to([5.62, .35, 0])
            return VGroup(a, words("of 100", 25, INK).next_to(a, DOWN, buff=.2), words("have no mistakes", 19, DIM).next_to(a, DOWN, buff=.62))
        self.add(*layers); self.until(T["b2"] + .5)
        counts = run(0, self.span(T["b2"] + .5, 5.7) - .55, None); tot = total(0); self.play(FadeIn(tot, scale=1.15), run_time=.5)
        self.until(T["b3"]); fac = VGroup(*[words("× 0.9" if k else "0.9", 19, INK).move_to([GX[k], -3.08, 0]) for k in range(10)]); eq = words("≈ 0.35", 27, INK, "SEMIBOLD").move_to([4.25, -3.08, 0])
        self.play(LaggedStart(*[FadeIn(q, shift=UP * .12) for q in fac], lag_ratio=.35), run_time=2.3); self.play(FadeIn(eq), run_time=.5)

        # ---- better networks, the same hundred numbers
        for n, key, rt in ((1, "c1", 2.6), (2, "c2", 1.7)):
            self.until(T[key] - (.1 if n == 1 else .9)); Q = per(n)
            self.play(FadeOut(tot), FadeOut(counts), *([FadeOut(fac), FadeOut(eq)] if n == 1 else []), FadeOut(P, run_time=.3), front.animate.set_value(XA), run_time=.6)
            net[0] = n; self.play(FadeIn(Q, scale=1.15), run_time=.35); P = Q
            counts = run(n, rt, None); tot = total(n); self.play(FadeIn(tot, scale=1.15), run_time=.4)
        self.until(END - .5)
        for l in layers: l.clear_updaters()
        self.play(*[FadeOut(o) for o in self.mobjects], run_time=.5); print("animations:", self.renderer.num_plays)
