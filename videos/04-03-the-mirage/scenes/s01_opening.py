"""4.3, scene 1: the same answers under two rulers. Every point and every red digit is measured."""
import collections, json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "experiments")]
from style import *
from scipy.interpolate import PchipInterpolator
import read_digits as R

T = dict(a1=1.0, a2=5.3, b1=11.2, b2=13.6, b3=16.4, c1=19.4, c2=23.6, d1=27.0, d2=31.6,
         e1=37.6, e2=40.3, e3=42.6)          # when each line of narration starts, in seconds
END = 48.5
MUSIC = [(0, .35), (10, .35), (11, .1), (19, .1), (23, .8), (27, .3), (32, .3), (36, 1), (40, .6), (42, .05), (44, .1), (45.5, .9), (48.5, .9)]   # sparse, takes off, waits, lifts with the new ruler

by = collections.defaultdict(list)
for r in json.loads((HERE.parent / "data/read_digits.json").read_text())["models"]: by[r["params"]].append(r)
PARAMS = sorted(by)
WHOLE = np.array([np.mean([r["exact"]["50"] for r in by[p]]) for p in PARAMS])
DIGIT = np.array([np.mean([r["digit"] for r in by[p]]) for p in PARAMS])
EX = json.loads((HERE.parent / "data/example_number.json").read_text()); BAD = np.array(EX["wrong"], bool)

X0, X1, Y0, Y1 = -4.55, 5.75, -1.05, 2.95
lx = np.log(PARAMS); XS = X0 + .35 + (lx - lx[0]) / (lx[-1] - lx[0]) * (X1 - X0 - .7)
yv = lambda v: Y0 + v * (Y1 - Y0)
smooth01 = lambda t: t * t * (3 - 2 * t)


def ruler(color, label):
    """The y-axis, drawn as a real ruler."""
    w, x = .70, X0 - .12
    g = VGroup(RoundedRectangle(width=w, height=Y1 - Y0 + .34, corner_radius=.07, stroke_color=color, stroke_width=1.8,
                                fill_color=interpolate_color(ManimColor(BG), ManimColor(color), .10), fill_opacity=1).move_to([x - w / 2, (Y0 + Y1) / 2, 0]))
    for k in range(51):
        l = .22 if k % 10 == 0 else .14 if k % 5 == 0 else .08
        g.add(Line([x - l, yv(k / 50), 0], [x, yv(k / 50), 0], stroke_width=1.8 if k % 10 == 0 else 1, color=color))
    for k in range(6):
        g.add(words(f"{k * 20}", 16, color).move_to([x - .46, yv(k / 5), 0]))
    t = words(label, 25, color, "SEMIBOLD"); t.move_to([x - w + t.width / 2, Y1 + .52, 0]); g.add(t)
    return g


class Opening(Scene):
    def until(self, t):
        d = t - self.renderer.time
        if d > 1 / config.frame_rate: self.wait(d)

    def construct(self):
        # ---- the family: one dot of light per 100 parameters
        fam = VGroup(*[sunflower(max(1, round(p / 100))) for p in PARAMS])
        gaps = .30; w = sum(max(f.width, .1) for f in fam) + gaps * 11; x = -w / 2
        for f in fam:
            fw = max(f.width, .1); f.move_to([x + fw / 2, .55, 0]); x += fw + gaps
        fam.scale(1.45, about_point=[0, .55, 0])
        for f in fam: f.set_color([GOLD, INK]).set_sheen_direction(UR)
        lo, hi = words(f"{PARAMS[0]} parameters", 23, DIM), words(f"{PARAMS[-1]:,}", 23, DIM)
        lo.next_to([fam[0].get_x(), -.95, 0], DOWN, buff=0).align_to(fam[0], LEFT); hi.move_to([fam[-1].get_x(), lo.get_y(), 0])
        key = words("one dot = 100 parameters", 21, DIM).move_to([0, lo.get_y(), 0])
        self.until(.5)
        self.play(LaggedStart(*[FadeIn(f, scale=.3) for f in fam], lag_ratio=.22), run_time=3.6)
        self.play(FadeIn(lo), FadeIn(hi), FadeIn(key), run_time=.7)

        # ---- the job: a real fifty-digit number, first close up, then whole
        imgs = R.load("t10k-images-idx3-ubyte.gz", 16).reshape(-1, 28, 28)
        cell = lambda k: np.array([(k % 25 - 12) * .47, -2.62 - .56 * (k // 25), 0])
        digits = VGroup(*[ink_shape(imgs[i], .50).move_to(cell(k)) for k, i in enumerate(EX["indices"])])
        for d in digits: d.save_state()
        for k, d in enumerate(digits): d.scale(3.1).move_to([(k - 3.2) * 1.5, -2.65, 0])
        big = digits.copy(); self.until(T["a2"] - .5)
        self.play(FadeOut(key), LaggedStart(*[FadeIn(d, shift=LEFT * .8) for d in digits[:9]], lag_ratio=.08), run_time=1.3)
        self.add(digits)
        self.play(digits.animate(rate_func=linear).shift(LEFT * 1.6), run_time=1.5)
        frame = RoundedRectangle(width=12.15, height=1.24, corner_radius=.12, stroke_color=GOLD, stroke_width=2).move_to([0, -2.9, 0])
        self.play(LaggedStart(*[d.animate.restore() for d in digits], lag_ratio=.012), run_time=1.6)
        self.play(Create(frame), run_time=.7)

        # ---- the family condenses into points on a plot
        R1 = ruler(GOLD, "Whole numbers read without a mistake (%)")
        base = Line([X0, Y0, 0], [X1, Y0, 0], color=DIM, stroke_width=1.5)
        axis = words("bigger networks", 21, DIM).move_to([X1 - .55, Y0 - .30, 0], aligned_edge=RIGHT)
        arrow = Arrow([X1 - .42, Y0 - .30, 0], [X1 + .10, Y0 - .30, 0], buff=0, color=DIM, stroke_width=2.5, tip_length=.13)
        grid = VGroup(*[Line([X0, yv(k / 5), 0], [X1, yv(k / 5), 0], stroke_width=1, color=FAINT) for k in range(1, 6)])
        note = words("each point: 3–5 networks, 20,000 numbers each", 18, DIM).move_to([X0, Y0 - .30, 0], aligned_edge=LEFT)
        seats = VGroup(*[Dot([a, Y0, 0], .035, color=DIM) for a in XS])
        self.play(FadeOut(lo), FadeOut(hi), LaggedStart(*[Transform(f, s) for f, s in zip(fam, seats)], lag_ratio=.03),
                  FadeIn(R1, shift=RIGHT * .5), FadeIn(grid), FadeIn(note), Create(base), FadeIn(axis), GrowArrow(arrow), run_time=1.5)
        self.remove(fam); self.add(seats)

        # ---- marking: one mark for the whole number
        m, seen = ValueTracker(0), ValueTracker(-1)          # m: 0 = first ruler, 1 = second. seen: how far the curve is drawn
        gone = ValueTracker(1)
        def vals():
            t = np.array([smooth01(np.clip(m.get_value() * 1.2 - i * .018, 0, 1)) for i in range(12)])
            return WHOLE + (DIGIT - WHOLE) * t
        tint = lambda: interpolate_color(ManimColor(GOLD), ManimColor(INK), m.get_value())
        def curve():
            s = seen.get_value(); c = VMobject(stroke_color=tint(), stroke_width=4.5 , stroke_opacity=gone.get_value())
            if s <= 0.02: return c
            f = PchipInterpolator(np.arange(12), vals()); g = PchipInterpolator(np.arange(12), XS); u = np.linspace(0, s, max(3, int(s * 14)))
            return c.set_points_as_corners(np.column_stack([g(u), yv(f(u)), 0 * u]))
        line = always_redraw(curve)
        def under():
            c = curve(); a = VMobject(stroke_width=0)
            if not len(c.points): return a
            a.set_points_as_corners([[XS[0], Y0, 0], *c.get_anchors(), [c.points[-1][0], Y0, 0], [XS[0], Y0, 0]])
            # fade downwards from the plot's top to its floor, whatever the curve's height
            top = max(.02, (a.get_top()[1] - Y0) / (Y1 - Y0))
            return a.set_fill([tint(), tint()], opacity=[.02, .02 + (.20 - .10 * m.get_value()) * top]).set_sheen_direction(UP)
        area = always_redraw(under)
        dots = VGroup(*[glow_dot([XS[i], Y0, 0], .062, GOLD) for i in range(12)])
        for i, d in enumerate(dots):
            d.add_updater(lambda d, i=i: d.move_to([XS[i], yv(vals()[i]), 0]).set_fill(color=tint()))
        self.add(area, line)

        info = lambda i: words(f"{PARAMS[i]:,} parameters", 22, DIM).move_to([-5.98, -1.93, 0], aligned_edge=LEFT)
        def mark(i):
            n = int(BAD[i].sum())
            t = words("no mistakes" if n == 0 else f"{n} mistake" + "s" * (n > 1), 22, GOLD if n == 0 else WRONG, "SEMIBOLD")
            return t.move_to([5.98, -1.93, 0], aligned_edge=RIGHT)
        cur = [None, None]
        def read(i, rt, sweep=True):
            """Network i reads the number. Digits it got wrong turn red."""
            a, b = info(i), mark(i); col = [WRONG if x else INK for x in BAD[i]]
            old = [FadeOut(o, run_time=.15) for o in cur if o]
            turn = LaggedStart(*[d.animate(run_time=.25).set_fill(c) for d, c in zip(digits, col)], lag_ratio=.05 if sweep else .004)
            ring = Circle(.09, color=GOLD, stroke_width=3).move_to([XS[i], yv(WHOLE[i]), 0])
            self.add(dots[i]); dots[i].update()
            self.play(*old, Succession(Wait(.2), FadeIn(a, run_time=.2)), turn, frame.animate.set_stroke(GOLD if not BAD[i].any() else WRONG),
                      ring.animate.scale(3.6).set_stroke(opacity=0), seen.animate(rate_func=linear).set_value(i), Succession(Wait(.2), FadeIn(b, run_time=.2)), run_time=rt)
            self.remove(ring, seats[i]); cur[:] = [a, b]
        self.until(T["b1"] - .15); read(0, 1.6)
        self.until(T["b2"] - .1); read(1, 1.6)
        self.until(T["b3"] - .1); read(2, 1.0, False); read(3, .9, False)
        self.until(T["c1"] + .2)
        for i in range(4, 12): read(i, .46, False)

        # ---- "an ability switched on"
        self.until(T["c2"] + .1)
        streak = curve().set_stroke("#FFFFFF", 9); lift = [Circle(.09, color=GOLD, stroke_width=3).move_to(dots[i].get_center()) for i in range(3, 12)]
        self.play(ShowPassingFlash(streak, time_width=.35), LaggedStart(*[c.animate.scale(3.4).set_stroke(opacity=0) for c in lift], lag_ratio=.13), run_time=2.0)
        self.remove(*lift)

        # ---- same networks, same answers
        self.until(T["d1"] + 1.4); read_i = 2
        a, b = info(read_i), mark(read_i)
        self.play(*[FadeOut(o) for o in cur], run_time=.25)
        self.play(FadeIn(a), FadeIn(b), *[d.animate.set_fill(WRONG if x else INK) for d, x in zip(digits, BAD[read_i])],
                  frame.animate.set_stroke(WRONG), Indicate(dots[read_i], 1.6, GOLD), run_time=.9)
        cur[:] = [a, b]; self.until(T["d2"])

        # ---- only the marking changes: one frame becomes fifty, one ruler becomes another
        boxes = VGroup(*[RoundedRectangle(width=.41, height=.50, corner_radius=.06, stroke_width=1.6, stroke_color=WRONG if x else INK).move_to(cell(k)) for k, x in enumerate(BAD[read_i])])
        ghost = curve().set_stroke(GOLD, 2, .28); R2 = ruler(INK, "Digits read correctly (%)")
        gdots = VGroup(*[Dot(d.get_center(), .035, color=GOLD, fill_opacity=.35) for d in dots])
        right = words(f"{50 - int(BAD[read_i].sum())} of 50 right", 22, INK, "SEMIBOLD").move_to([5.98, -1.93, 0], aligned_edge=RIGHT)
        self.play(FadeOut(frame, run_time=.5), FadeOut(cur[1], run_time=.4), FadeOut(R1, shift=LEFT * .9, run_time=.9),
                  LaggedStart(*[FadeIn(b, scale=1.5) for b in boxes], lag_ratio=.03), run_time=1.5)
        self.play(FadeIn(R2, shift=RIGHT * .6), FadeIn(right), run_time=.7)
        self.add(ghost, gdots, area, line, dots)
        self.play(m.animate(rate_func=linear).set_value(1), run_time=3.0)

        # ---- did the networks jump, or the ruler?
        self.until(T["e2"] - .1)
        self.play(LaggedStart(*[Indicate(d, 1.5, INK) for d in dots], lag_ratio=.06), run_time=1.5)
        self.until(T["e3"] - .15)
        self.play(m.animate(rate_func=smooth).set_value(0), FadeOut(R2, shift=LEFT * .6, run_time=.6), Succession(Wait(.65), FadeIn(R1, shift=RIGHT * .6, run_time=.75)),
                  FadeOut(boxes), FadeIn(frame), FadeOut(right, run_time=.5), Succession(Wait(.6), FadeIn(cur[1], run_time=.6)), run_time=1.5)
        title = words("The Mirage", 74, INK, "SEMIBOLD").move_to([0, -2.05, 0]); sub = words("Do abilities suddenly emerge?", 27, GOLD).next_to(title, DOWN, buff=.3)
        for d in dots: d.clear_updaters()
        line.clear_updaters(); area.clear_updaters(); self.until(44.9)
        gold = curve(); m.set_value(1); white = curve().set_stroke(opacity=.75); m.set_value(0)
        self.add(gold); self.play(*[FadeOut(x) for x in self.mobjects if x is not gold], gold.animate.set_stroke(opacity=.9), run_time=.9)
        self.play(FadeIn(white), FadeIn(title, shift=UP * .15), run_time=.9); self.play(FadeIn(sub), run_time=.6)
        self.until(END - .5); self.play(*[FadeOut(x) for x in self.mobjects], run_time=.5)
        print("animations:", self.renderer.num_plays)
