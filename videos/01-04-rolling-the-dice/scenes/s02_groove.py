"""1.4, scene 2: the line comes round again, likelier each time. Laps are measured with GPT-2 small, shares of stuck passages are from Holtzman et al. 2020."""
from kit import *

T = dict(a1=0.4, a2=5.0, b1=11.8, b2=16.1, b3=20.7, c1=26.9, d1=32.8, d2=39.3, e1=48.0, e2=54.4, e3=59.1, f1=65.2, f2=69.6, f3=75.3, f4=79.4, f5=82.3)
END = 86.3
MUSIC = [(0, .35), (10, .5), (24, .8), (30, .4), (45, .3), (60, .5), (75, .2), (82, .1)]
LAPS = G2["greedy"]["chance_of_the_whole_line_per_lap"]


class Groove(TimedScene):
    def construct(self):
        ws = LOOP[:-1].split() + ["."]; row = strip(ws, 0, 0, 23, .08, (), h=.58); row.scale_to_fit_width(12.7).move_to([0, .1, 0]); src = tag("measured with GPT-2 small"); self.play(FadeIn(row, shift=UP * .1), run_time=.45)
        O = A(-3.1, .1); gx = gy = 2.1; ang = lambda k: PI / 2 - TAU * k / 13; seat = lambda k: (lambda c, s: O + (gx + .25 + row[k].width / 2 * abs(c) + row[k].height / 2 * abs(s)) * A(c, s))(np.cos(ang(k)), np.sin(ang(k)))      # every tile sits just outside the groove
        self.until(T["a1"] + .9)
        self.play(*[row[k].animate(path_arc=.5).move_to(seat(k)) for k in range(13)], run_time=1.5)
        track = lambda op, w: Ellipse(width=2 * gx, height=2 * gy, stroke_color=INK, stroke_width=w, stroke_opacity=op).move_to(O)
        depth, turn, base = ValueTracker(0), ValueTracker(0), track(.12, 3); at = lambda u: O + A(gx * np.cos(PI / 2 - TAU * u), gy * np.sin(PI / 2 - TAU * u))
        groove = always_redraw(lambda: VGroup(*[track(min(1, .05 + .11 * depth.get_value()), w * (.35 + .35 * depth.get_value())) for w in (14, 9, 4)][:3]))
        light = glow_dot(at(0), .12).add_updater(lambda m: m.move_to(at(turn.get_value()))); self.play(FadeIn(base), FadeIn(light), run_time=.4); self.add(groove, light)
        X = (1.05, 2.35, 6.4); head = VGroup(label("chance of the same line", 3.75, 2.75, 27)); R = []
        def line(k, s):
            y = 1.95 - .82 * k; v = LAPS[k]; g = VGroup(typed([f"lap {k + 1}"], X[0], y, 25, 0, DIM)[0], typed([s], X[1], y, 31, 0)[0]); b = Rectangle(width=max(.02, 3.9 * v), height=.10, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([X[1], y - .23, 0], aligned_edge=LEFT); return g, b
        def lap(k, s, t, rt):
            self.until(t); self.play(turn.animate(rate_func=linear if k > 1 else smooth).set_value(k + 1), depth.animate.set_value(k + 1), run_time=rt); g, b = line(k, s); fr = VGroup(Rectangle(width=3.9, height=.10, stroke_width=0, fill_color=FAINT, fill_opacity=1).move_to([X[1], b.get_y(), 0], aligned_edge=LEFT)); self.play(FadeIn(g, shift=LEFT * .15), FadeIn(fr), GrowFromEdge(b, LEFT), run_time=.3); R.append(VGroup(g, fr, b))
        self.until(T["a2"] + .2); self.play(FadeIn(head), FadeIn(src), run_time=.4); lap(0, "1 in 13,000,000", T["a2"] + 1.6, 2.5)
        self.until(T["b1"] + .2); gl = VGroup(*[t[0].copy().set_fill(opacity=0).set_stroke(GOLD, 3.5, 0) for t in row]); self.play(LaggedStart(*[q.animate.set_stroke(opacity=1) for q in gl], lag_ratio=.06), run_time=1.3); self.play(FadeOut(gl), run_time=.5)
        lap(1, "1 in 260,000", T["b2"] - .7, 1.6); self.until(T["b2"] + 2.6); fif = label("×50", 5.95, 1.13, 28, GOLD); self.play(FadeIn(fif), run_time=.3)
        lap(2, "1 in 62", T["b3"] - .45, 1.3); lap(3, "29%", T["b3"] + 2.15, 1.0); lap(4, "65%", T["b3"] + 3.85, .85)
        self.until(T["c1"] - .1); self.play(turn.animate(rate_func=linear).set_value(12), depth.animate.set_value(5.5), run_time=self.span(T["c1"], 5.2))
        # ---- how often: a hundred passages
        self.until(T["d1"] - .3); light.clear_updaters(); groove.clear_updaters(); everything_out(self, t=.4)
        rng = np.random.default_rng(2)
        def grid(x, y, s, stuck, short=False):
            order = set(rng.permutation(100)[:stuck].tolist()); g = VGroup()
            for k in range(100):
                q = A(x + (k % 10 - 4.5) * s, y - (k // 10 - 4.5) * s); w = (.36 if not short else rng.uniform(.10, .20)) * s
                l = VMobject(stroke_color="#AEB5C6", stroke_width=5 * s / .5).set_points_smoothly([q + A(w * (u - .5) * 2, .07 * s * np.sin(9 * u + k)) for u in np.linspace(0, 1, 7)]); l.to_ring = k in order; l.q = q; g.add(l)
            return g
        ring = lambda l, s: Circle(.27 * s, stroke_color=INK, stroke_width=6.5 * s / .5).rotate(1.2).move_to(l.q); G = grid(0, .1, .60, 74); cap = label("100 passages by GPT-2 Large, always the top word", 0, -3.35, 25, DIM); cit = cite("Holtzman et al. 2020, Table 1")
        self.play(LaggedStart(*[Create(l) for l in G], lag_ratio=.01), FadeIn(cit), run_time=1.6); self.until(T["d2"] + .4); self.play(FadeIn(cap), run_time=.4); self.until(T["d2"] + 3.9)
        ro = [l for l in G if l.to_ring]; self.play(LaggedStart(*[Transform(l, ring(l, .60)) for l in ro], lag_ratio=.02), *[l.animate.set_stroke(opacity=.4) for l in G if not l.to_ring], run_time=2.0); n74 = label("74 stuck", 5.0, 0, 44); self.play(FadeIn(n74, shift=LEFT * .2), run_time=.4)
        # ---- looking ahead
        self.until(T["e1"] - .2); keep = VGroup(G, n74, cap); self.play(FadeOut(keep), FadeOut(cit), run_time=.4); ill = tag("illustration: invented chances"); root = tile("the ferret chased the", -4.95, 0, INK, 25); xs = [-2.0, 1.0, 4.0]
        ways = [([2.2, 2.6, 2.75], [.50, .10, .05]), ([.45, .75, .95], [.30, .24, .20]), ([-1.05, -1.0, -.85], [.15, .12, .08]), ([-2.4, -2.55, -2.65], [.05, .01, .002])]; self.play(FadeIn(root), FadeIn(ill), run_time=.35); E, N = [], []
        for ys, ps in ways:
            q = [root.get_right(), *[A(x, y) for x, y in zip(xs, ys)]]; e, d = VGroup(), VGroup()
            for k in range(3):
                a, b = q[k] + RIGHT * (.0 if k == 0 else .16), q[k + 1] + LEFT * .16; ratio = ps[k] / (1 if k == 0 else ps[k - 1]); e.add(CubicBezier(a, a + RIGHT * 1.0, b + LEFT * 1.0, b, stroke_color=INK, stroke_width=1.5 + 11 * ratio, stroke_opacity=.25 + .7 * ratio)); d.add(VGroup(glow_dot(q[k + 1], .09), label(f"{100 * ps[k]:g}%", q[k + 1][0], q[k + 1][1] + .27, 23)))
            E.append(e); N.append(d)
        E0, N0 = [e.copy() for e in E], [d.copy() for d in N]
        self.play(*[Create(E[j][0]) for j in range(4)], run_time=.7); self.play(*[FadeIn(N[j][0]) for j in range(4)], run_time=.3); self.until(T["e1"] + 2.2); r1 = Circle(.2, stroke_color=INK, stroke_width=4).move_to(A(xs[0], 2.2)); self.play(r1.animate.scale(2.4).set_stroke(opacity=0), run_time=.6)
        for k in (1, 2): self.play(Create(E[0][k]), run_time=.55); self.play(FadeIn(N[0][k]), run_time=.25)
        self.until(T["e2"] + .5); 
        for k in (1, 2): self.play(*[Create(E[j][k]) for j in (1, 2, 3)], run_time=.6); self.play(*[FadeIn(N[j][k]) for j in (1, 2, 3)], run_time=.25)
        self.until(T["e2"] + 2.8); self.play(*[o.animate.fade(.8) for o in (E[0], N[0], E[2], N[2], E[3], N[3])], N[1][2][1].animate.set_color(GOLD).scale(1.35), run_time=.6)
        self.until(T["e3"] + 1.0); bs = label("beam search", 1.0, -3.45, 30); self.play(FadeIn(bs), *[FadeOut(VGroup(E[j], N[j])) for j in range(4)], run_time=.4); E, N = E0, N0
        for k in range(3): self.play(*[Create(E[j][k].set_stroke(opacity=.9, width=5)) for j in (0, 1, 2)], run_time=.6); self.play(*[FadeIn(N[j][k]) for j in (0, 1, 2)], run_time=.2)
        # ---- three hundreds
        self.until(T["f1"] - .3); everything_out(self, t=.35); s = .385; rng = np.random.default_rng(2); Gs = [grid(-4.45, .25, s, 74), grid(0, .25, s, 29, True), grid(4.45, .25, s, 0)]; names = ("always the top word", "beam search", "written by people"); num = ("74%", "29%", "0.28%")
        heads = VGroup(*[label(w, 4.45 * (k - 1), 2.55, 25) for k, w in enumerate(names)]); nums = [label(w, 4.45 * (k - 1), -2.65, 40) for k, w in enumerate(num)]; stuck = label("share stuck in a loop", 0, -3.25, 22, DIM)
        for l in Gs[0]:
            if l.to_ring: l.become(ring(l, s))
            else: l.set_stroke(opacity=.4)
        self.play(FadeIn(Gs[0]), FadeIn(heads[0]), FadeIn(nums[0]), FadeIn(cit), FadeIn(stuck), run_time=.4); full = grid(0, .25, s, 0); full.set_stroke(opacity=.9); self.play(LaggedStart(*[Create(l) for l in full], lag_ratio=.006), FadeIn(heads[1]), run_time=.8); self.remove(*full); self.add(full); self.until(T["f1"] + 1.8)
        rr = [k for k in range(100) if Gs[1][k].to_ring]; self.play(LaggedStart(*[Transform(full[k], ring(Gs[1][k], s)) for k in rr], lag_ratio=.03), FadeIn(nums[1]), run_time=1.2)
        self.until(T["f2"] + 1.5); self.play(*[Transform(full[k], Gs[1][k]) for k in range(100) if k not in rr], run_time=1.0); self.until(T["f3"]); self.play(LaggedStart(*[Create(l) for l in Gs[2]], lag_ratio=.006), FadeIn(heads[2]), run_time=1.0); self.until(T["f3"] + 2.3); self.play(FadeIn(nums[2]), run_time=.4)
        self.until(T["f4"] + .1); self.play(VGroup(full, Gs[0], heads[:2], *nums[:2]).animate.fade(.8), run_time=.6); self.until(T["f5"]); self.play(FadeOut(cit), FadeOut(stuck), *[o.animate.fade(f) for o, f in ((full, .5), (Gs[0], .5), (Gs[2], .88), (heads[:2], .5), (heads[2], .88), (VGroup(*nums[:2]), .5), (nums[2], .88))], run_time=.5); z = label("the most probable text", 0, 0, 48); self.play(FadeIn(z), run_time=.4); self.until(T["f5"] + 1.9); st = Line(z.get_left() + LEFT * .1, z.get_right() + RIGHT * .1, stroke_width=5, color=INK); self.play(Create(st), z.animate.set_opacity(.5), run_time=.5)
        self.until(END - .4); self.play(*[FadeOut(o) for o in self.mobjects], run_time=.4); print("animations:", self.renderer.num_plays)
