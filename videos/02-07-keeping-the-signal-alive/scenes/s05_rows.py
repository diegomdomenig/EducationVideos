"""2.7, scene 5: batch norm goes down a column, layer norm along a row."""
from kit import *

T = dict(a1=0.5, a2=6.8, a3=8.7, a4=14.3, a5=18.7)
END = 23.6
MUSIC = [(0, .4), (12, .4), (24, .4)]


class Rows(TimedScene):
    def construct(self):
        w = cues("s05_rows", T); r = np.random.default_rng(6); n, m = 5, 9; V = r.normal(size=(n, m)); cx = lambda j: -3.1 + j * .92; cy = lambda i: 1.75 - i * .96; s = .84; you = 2
        shade = lambda v: mixc("#1F2432", WARM, float(np.clip(.42 + .26 * v, .04, 1)))
        cell = lambda i, j, v: RoundedRectangle(width=s, height=s, corner_radius=.09, stroke_width=0, fill_color=shade(v), fill_opacity=1).move_to([cx(j), cy(i), 0])
        rows = [VGroup(*[cell(i, j, V[i, j]) for j in range(m)]) for i in range(n)]; names = ["ship", "ferret", "cup", "lock", "sun"]; nm = [label(q, -4.55, cy(i) - .09, 28, GOLD if i == you else INK) for i, q in enumerate(names)]; top = label("the numbers in the signal", cx(4), 2.6, 27, DIM); side = label("tokens from different texts", -4.55, -2.35, 21, DIM); src = tag(); yo = label("yours", -5.95, cy(you) - .09, 25, GOLD); self.add(*rows, *nm, top, src, yo)
        t1, t2 = label("batch norm", cx(4) - 1.6, 3.3, 34, DIM), label("layer norm", cx(4) + 1.6, 3.3, 34, DIM); self.until(w("a1", "layer", d=-.1)); self.play(FadeIn(t2), run_time=.3); self.until(w("a1", "batch", d=-.1)); self.play(FadeIn(t1), run_time=.3); self.until(w("a2", "different", d=-.3)); self.play(FadeOut(t2), t1.animate.set_x(cx(4)).set_color(GOLD), run_time=.35)
        # down a column
        J = 5; fr = RoundedRectangle(width=s + .16, height=s + .16, corner_radius=.12, stroke_color=GOLD, stroke_width=6).move_to([cx(J), cy(0), 0]); full = RoundedRectangle(width=s + .16, height=cy(0) - cy(n - 1) + s + .16, corner_radius=.12, stroke_color=GOLD, stroke_width=6).move_to([cx(J), (cy(0) + cy(n - 1)) / 2, 0]); self.play(FadeIn(fr), run_time=.2); self.until(T["a3"]); self.play(Transform(fr, full), run_time=.7)
        z = lambda M, j: (M[you, j] - M[:, j].mean()) / M[:, j].std(); bx = 5.75; ax = VGroup(Line(A(bx - .65, cy(you)), A(bx + .65, cy(you)), stroke_width=2.5, color=DIM), label("your result", bx, cy(n - 1) - .85, 25, DIM)); h = ValueTracker(z(V, J)); bar = redraw(lambda: Rectangle(width=.7, height=max(.03, abs(h.get_value()) * 1.15), stroke_width=0, fill_color=GOLD, fill_opacity=.95).move_to([bx, cy(you) + h.get_value() * 1.15 / 2, 0])); self.play(FadeIn(ax), FadeIn(bar), run_time=.35)
        def swap(i, name, seed, x=None):
            q = np.random.default_rng(seed).normal(size=m)
            if x is not None: q[J] = x
            V[i] = q; new = VGroup(*[cell(i, j, q[j]) for j in range(m)]); nn = label(name, -4.55, cy(i) - .09, 28, INK); old, on = rows[i], nm[i]; rows[i], nm[i] = new, nn; return [FadeOut(old, shift=LEFT * .4), FadeOut(on), FadeIn(new, shift=LEFT * .4), FadeIn(nn)]
        self.until(w("a3", "result", d=-.1)); a = swap(1, "bottle", 21, 2.6) + swap(3, "dog", 22, 2.2); self.play(*a, h.animate.set_value(z(V, J)), run_time=.9); a = swap(0, "man", 23, -2.4) + swap(4, "garden", 24, -2.0); self.until(w("a3", "batch", 2, d=-.6)); self.play(*a, h.animate.set_value(z(V, J)), run_time=.9)
        # along a row
        lay = RoundedRectangle(width=cx(m - 1) - cx(0) + s + .16, height=s + .16, corner_radius=.12, stroke_color=GOLD, stroke_width=6).move_to([cx(4), cy(you), 0]); self.until(T["a4"] - .1); t3 = label("layer norm", cx(4), 3.3, 34, GOLD); zz = (V[you, J] - V[you].mean()) / V[you].std(); self.play(Transform(fr, lay), FadeOut(t1), FadeIn(t3), h.animate.set_value(zz if abs(zz) > .4 else .8), run_time=.8); self.bring_to_front(fr)
        self.until(w("a5", "texts", d=-.3)); self.play(*(swap(1, "castle", 31) + swap(3, "paper", 32)), run_time=.7); self.play(*(swap(0, "moon", 33) + swap(4, "door", 34)), run_time=.7); self.until(w("a5", "words", d=-.2)); eq = label("no change", bx, cy(3) + .25, 26, GOLD); self.play(FadeIn(eq), *(swap(1, "river", 35) + swap(3, "key", 36)), run_time=.6); self.until(END - .4); everything_out(self, t=.3); self.until(END - .05); print("animations:", self.renderer.num_plays)
