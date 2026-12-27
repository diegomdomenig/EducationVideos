"""2.7, scene 5: batch norm goes down a column, layer norm along a row."""
from kit import *

T = dict(a1=0.5, a2=6.8, a3=8.7, a4=14.3, a5=18.7)
END = 23.6
MUSIC = [(0, .4), (12, .4), (24, .4)]


class Rows(TimedScene):
    def construct(self):
        w = cues("s05_rows", T); r = np.random.default_rng(6); n, m = 5, 9; V = r.normal(size=(n, m)); V[2, 5] = 1.1; cx = lambda j: -3.1 + j * .92; cy = lambda i: 1.75 - i * .96; s = .84; you = 2
        shade = lambda v: mixc("#1F2432", WARM, float(np.clip(.42 + .26 * v, .04, 1)))
        cell = lambda i, j, v: RoundedRectangle(width=s, height=s, corner_radius=.09, stroke_width=0, fill_color=shade(v), fill_opacity=1).move_to([cx(j), cy(i), 0])
        rows = [VGroup(*[cell(i, j, V[i, j]) for j in range(m)]) for i in range(n)]; names = ["ship", "ferret", "cup", "lock", "sun"]; nm = [label(q, -4.55, cy(i) - .09, 28, GOLD if i == you else INK) for i, q in enumerate(names)]; top = label("the numbers in the signal", cx(4), 2.6, 27, DIM); side = label("tokens from different texts", -4.55, -2.35, 21, DIM); src = tag(); yo = label("yours", -5.95, cy(you) - .09, 25, GOLD); self.add(*rows, *nm, top, src, yo)
        t1, t2 = label("batch norm", cx(4) - 1.6, 3.3, 34, DIM), label("layer norm", cx(4) + 1.6, 3.3, 34, DIM); J = 5
        box = lambda wd, h, x, y: RoundedRectangle(width=wd + .16, height=h + .16, corner_radius=.12, stroke_color=GOLD, stroke_width=6).move_to([x, y, 0]); along = lambda: box(cx(m - 1) - cx(0) + s, s, cx(4), cy(you)); down = lambda: box(s, cy(0) - cy(n - 1) + s, cx(J), (cy(0) + cy(n - 1)) / 2); fr = along(); fr.set_z_index(4)
        z = lambda: (V[you, J] - V[:, J].mean()) / V[:, J].std(); zz = (V[you, J] - V[you].mean()) / V[you].std(); bx = 5.75; ax = VGroup(Line(A(bx - .65, cy(you)), A(bx + .65, cy(you)), stroke_width=2.5, color=DIM), label("your result", bx, cy(n - 1) - .85, 25, DIM)); h = ValueTracker(0.); bar = redraw(lambda: Rectangle(width=.8, height=max(.03, abs(h.get_value()) * 1.1), stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([bx, cy(you) + h.get_value() * 1.1 / 2, 0]))
        pool = iter("bottle dog man garden castle paper moon door river key tree lamp horse glass road apple chair storm piano candle bread engine letter winter spoon island tiger window coin forest".split())
        def swap(which, x=None):
            """Other texts take over some rows. x: their numbers in the marked column."""
            out = []
            for a, i in enumerate(which):
                q = r.normal(size=m)
                if x is not None: q[J] = x[a]
                V[i] = q; new = VGroup(*[cell(i, j, q[j]) for j in range(m)]); nn = label(next(pool), -4.55, cy(i) - .09, 28, INK); old, on = rows[i], nm[i]; rows[i], nm[i] = new, nn; out += [FadeOut(old, shift=LEFT * .4), FadeOut(on), FadeIn(new, shift=LEFT * .4), FadeIn(nn)]
            return out
        def jump(which, x, t=.45): a = swap(which, x); self.play(*a, h.animate.set_value(z()), run_time=t)
        def turn(f, on, off, t=.5): self.play(Transform(fr, f), on.animate.set_color(GOLD), off.animate.set_color(DIM), run_time=t)
        # both, named and shown at once
        self.until(w("a1", "layer", d=-.1)); self.play(FadeIn(t2.set_color(GOLD)), FadeIn(fr), run_time=.35); self.until(w("a1", "batch", d=-.1)); t1.set_color(GOLD); self.play(FadeIn(t1), t2.animate.set_color(DIM), Transform(fr, down()), run_time=.5); h.set_value(z()); self.play(FadeIn(ax), FadeIn(bar), run_time=.3)
        self.until(4.5); jump((1, 3), (2.6, 2.3)); self.until(5.5); jump((0, 4), (-1.4, -1.1)); self.until(w("a2", "different", d=-.2)); turn(along(), t2, t1, .45); self.until(8.0); turn(down(), t1, t2, .45)
        # down a column: the neighbours decide
        self.until(w("a3", "down", d=-.1)); self.play(fr.animate(rate_func=there_and_back).set_stroke(width=13), run_time=.6); self.until(w("a3", "your", d=-1.)); jump((1, 3), (-.9, -.4)); self.until(w("a3", "your", d=0)); jump((0, 1, 4), (2.5, 2.0, 2.2)); self.until(w("a3", "depends", d=.35)); jump((0, 3, 4), (-1.2, -.8, -.6)); self.until(w("a3", "share", d=-.05)); jump((0, 1, 3, 4), (2.2, 2.6, 1.9, 2.4)); self.until(w("a3", "with", d=.15)); jump((1, 4), (-1.6, -1.9))
        # along a row: they can't
        self.until(w("a4", "along", d=-.35)); self.play(Transform(fr, along()), t2.animate.set_color(GOLD), t1.animate.set_color(DIM), h.animate.set_value(zz), run_time=.6)
        for k, t in enumerate((16.2, 17.2, 18.3, 19.2, 20.2, 21.1)): self.until(t); self.play(*swap(((0, 3), (1, 4))[k % 2]), run_time=.45)
        self.until(w("a5", "any", d=-.1)); eq = label("no change", bx, cy(3) + .25, 26, GOLD); self.play(FadeIn(eq), run_time=.3); self.until(END - .4); everything_out(self, t=.3); self.until(END - .05); print("animations:", self.renderer.num_plays)
