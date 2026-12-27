"""2.10, scene 1: a machine that reads the whole page again for every word."""
from kit import *

T = dict(a1=0.4, a2=4.7, b1=7.6, b2=13.7, b3=21.6, c1=25.9, c2=32.2)
END = 44.3
MUSIC = [(0, .7), (5, .5), (8, .4), (24, .5), (30, .6), (42, .5)]
W13 = SENT + ["full", "."]


def running(k):
    """The light runs over the page again and again, always from the first line."""
    def rule(t):
        n = k.get_value(); return dict(fill=n, head=((t * 1.9) % 1) * 1.15 * (n + 1), trail=max(3., .22 * n), read=1., wash=.10)
    return rule


class Half(Sc):
    sid, T = "s01", T
    def construct(self):
        k = ValueTracker(24); P = Page(-2.15, 0, 9.5, 7.2, rule=running(k)); cx = 4.95; read = counter(lambda: k.get_value() * (k.get_value() + 1) / 2, cx, .75, 66, GOLD); l1 = label("words read", cx, .1, 30, SOFT); wr = counter(lambda: k.get_value(), cx, -1.35, 46); l2 = label("words written", cx, -1.95, 28, SOFT)
        self.add(P, read, l1, wr, l2); self.play(k.animate(rate_func=lambda t: t ** 1.6).set_value(1000), run_time=self.left("a1", "million", d=.1))
        # ---- the same machine, three words
        self.until(T["a2"] - .2); self.clear(t=.35); m = Tower(**(FOLD | dict(r13=-1., r14=-1., water=0., shell=0.))); self.add(m); F = feet(m, W13); [t.set_opacity(0) for t in F[13:]]; self.play(m.to("water", 1), m.to("shell", 1), *[FadeIn(t) for t in F[:13]], run_time=.6); c = ValueTracker(0); num = counter(c.get_value, -5.35, 3.22, 58, GOLD); nl = typed(["words read"], -4.45, 3.24, 28, 0, SOFT)[0]; self.play(FadeIn(num), FadeIn(nl), run_time=.3)
        X = lambda j: m.at(XS[j], 0)[0]; top = 2.98
        def trip(n, t):
            m.set(pulsey=1.2, pulse=1.); self.play(m.to("pulsey", 9.6), c.animate.set_value(c.get_value() + n), *[q[0].animate(rate_func=there_and_back).set_stroke(GOLD, 4) for q in F[:n]], run_time=t, rate_func=linear); m.set(pulse=0.)
        def answer(j, s, ps):
            b = bars(X(j), top, ps); self.play(LaggedStart(*[GrowFromEdge(q, DOWN) for q in b], lag_ratio=.1), run_time=.35); n = label(s, X(j) + (.95 if j < 14 else -.95), top + .16, 30, GOLD); self.play(FadeIn(n), b[0].animate.set_fill(GOLD), run_time=.25); return b, n
        self.on("b1", "13"); self.play(*[q[0].animate(rate_func=there_and_back).set_stroke(GOLD, 5) for q in F[:13]], run_time=.7); self.on("b1", "rivers"); trip(13, 1.4); self.on("b1", "bars"); b, n = answer(12, "full", (.118, .085, .044, .039, .033)); self.on("b1", "full")
        def drop(b, n, j):
            g = tile(W13[j], X(j), -3.42, GOLD, 21, .54, .80).set_z_index(8); self.play(FadeOut(b), ReplacementTransform(n, g, path_arc=-.5), m.to(f"r{j}", 1), run_time=.6); return g
        g1 = drop(b, n, 13); self.on("b2", "round"); trip(14, 1.5); self.on("b2", "13"); self.play(LaggedStart(*[q[0].animate(rate_func=there_and_back).set_stroke(GOLD, 6) for q in F[:13]], lag_ratio=.05), LaggedStart(*[m.v[f"r{j}"].animate(rate_func=there_and_back).set_value(.35) for j in range(13)], lag_ratio=.05), run_time=1.9)
        self.on("b3", "writes", d=-.3); b, n = answer(13, ".", (.105, .028, .024, .017)); g2 = drop(b, n, 14); self.play(g1[0].animate.set_stroke(INK), g1[1].animate.set_color(INK), run_time=.15); self.on("b3", "reads", d=-.5); trip(15, 1.2)
        # ---- a letter
        self.until(T["c1"] - .35); num.clear_updaters(); [t.clear_updaters() for t in F]; self.clear(t=.35); r = np.random.default_rng(14); pw, ph = 10.6, 6.9; sh = sheet(pw, ph); lines, wds = [], []; y = 2.55; x = -4.75
        for i in range(31):
            wd = r.uniform(.75, 1.75) if i > 1 else (.9, 1.2)[i]
            if x + wd > 4.7 or i == 2: x = -4.75; y -= .93 if i != 2 else 1.0
            q = np.linspace(0, 1, int(wd * 110)); nl_ = max(3, int(wd * 4.6)); tall = np.interp(q * nl_, np.arange(nl_ + 1), r.choice([.62, .72, .8, 1.75], nl_ + 1)); ph_ = q * nl_ * 2 * np.pi; z = .115 * tall * (1 - np.cos(ph_)) - .12; dx = .055 * np.sin(ph_ + .5) + .22 * (z + .12); wds.append((polyline(np.column_stack([x + q * (wd - .1) + dx, y + z]), PENCIL, 4.2), x, y, wd)); x += wd + .34
        ink = VGroup(*[q[0] for q in wds]); s = ValueTracker(0.); first = 24; eye = redraw(lambda: VGroup(*[Rectangle(width=wd * min(1, max(.01, s.get_value() - i)) + .16, height=.62, stroke_width=0, fill_color="#F2C230", fill_opacity=.62 * float(np.clip(1.25 - (s.get_value() - i) / 9, .12, 1))).move_to([x - .08, y, 0], aligned_edge=LEFT) for i, (_, x, y, wd) in enumerate(wds) if s.get_value() > i])); self.play(FadeIn(sh), FadeIn(ink[:first]), run_time=.3); self.add(eye); self.bring_to_front(ink[:first])
        end = self.at("c1", "again", d=.45); trips = 4
        for j in range(trips):
            dt = (end - self.renderer.time) / (trips - j); s.set_value(0); self.play(s.animate.set_value(first + j), run_time=dt * .74, rate_func=linear); self.play(Create(ink[first + j]), run_time=dt * .24)
        # ---- how much of it is needed?
        self.until(T["c2"] - .3); eye.clear_updaters(); self.clear(t=.3); k.set_value(300); P = Page(0, 0, 13.2, 7.2, rule=running(k), level=0.); self.add(P); self.play(P.to("level", 1), run_time=.3); self.play(k.animate.set_value(880), run_time=self.left("c2", "So", d=-.5), rate_func=linear); self.play(P.to("level", .28), run_time=.5); q1, q2 = label("How much of this is needed?", 0, .55, 50, INK), label("And how do they get out of the rest?", 0, -.55, 38, SOFT); [q.set_z_index(5) for q in (q1, q2)]; self.on("c2", "how", 1, -.1); self.play(FadeIn(q1), k.animate.set_value(920), run_time=.5); self.on("c2", "how", 2); self.play(FadeIn(q2), k.animate.set_value(950), run_time=.5); self.play(k.animate.set_value(1000), run_time=max(.5, END - 3.1 - self.renderer.time), rate_func=linear)
        self.play(FadeOut(q1), FadeOut(q2), P.to("level", 0), run_time=.35); t1, t2 = label("Don't Read It Twice", 0, .1, 72, INK), label("The KV Cache", 0, -.95, 38, GOLD); self.play(FadeIn(t1, shift=UP * .1), run_time=.4); self.play(FadeIn(t2), run_time=.3); self.close(END)
