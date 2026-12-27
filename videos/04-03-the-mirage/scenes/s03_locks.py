"""4.3, scene 3: ten locks. Each thread is a real ten-digit number, read by a real network."""
from kit import *

T = dict(a1=0.3, a2=5.7, b1=15.3, c1=24.3, d1=33.5, d2=41.5)
END = 45.7
MUSIC = [(0, .4), (9, .4), (11, .05), (15, .1), (17, .7), (24, .6), (30, .6), (37, .8)]

H = json.loads((DATA / "hundred_numbers.json").read_text()); FALL = np.array(H["first_mistake"])
GX = np.array([-4.55 + .86 * k for k in range(10)]); XA, XB, XE, YE = -6.35, 3.45, 4.62, .35   # threads run from XA to XB, then survivors gather at (XE, YE)
YS = np.linspace(-2.15, 2.0, 100)[np.random.default_rng(3).permutation(100)]                   # shuffled so that losses are spread evenly


def threads(m, c, v):
    """A hundred threads up to the front f. Those of network n that meet a mistake end there in red."""
    f, a = v["f"], v["a"]; stop = [GX[k] if k < 10 else XB for k in FALL[int(round(v["n"]))]]
    if f < XA + .02 or a < .01: return
    def at(i, x):
        w = np.clip((x - XB) / (XE - XB), 0, 1); return x, YS[i] + (YE - YS[i]) * w * w * (3 - 2 * w)
    def way(i, a_, b): return [at(i, x) for x in ([a_, b] if b <= XB else [min(a_, XB), *np.linspace(max(a_, XB), b, 12)])]
    for i in range(100):
        dead = stop[i] < XB and f >= stop[i]; b = stop[i] if dead else f; stroke(c, way(i, XA, b), .018 if dead else .025, GOLD, a * (.15 if dead else .66))
        if not dead and f < XE - .02: stroke(c, way(i, max(XA, b - .75), b), .034, GOLD, .5 * a); stroke(c, way(i, max(XA, b - .28), b), .036, "#FFFFFF", .6 * a); disc(c, *at(i, b), .03, "#FFFFFF", .95 * a)
    for i in range(100):
        if stop[i] < XB and f >= stop[i]: q = np.exp(-(f - stop[i]) * 3.5); glow(c, stop[i], YS[i], .1 + .22 * q, WRONG, .5 * a); disc(c, stop[i], YS[i], .032 + .07 * q, WRONG, a)


class Locks(VoiceScene):
    T, sid = T, "s03_locks"
    def construct(self):
        # ---- one digit, right nine times in ten
        o = np.array([0, .45, 0]); d0 = ink_shape(IMG["ten"][0], 2.5).move_to(o)
        track = Circle(1.95, stroke_color=FAINT, stroke_width=9).move_to(o)
        part = Arc(1.95, PI / 2, -TAU * .9, arc_center=o, stroke_color=GOLD, stroke_width=9); miss = Arc(1.95, PI / 2 - TAU * .9, -TAU * .1, arc_center=o, stroke_color=WRONG, stroke_width=9)
        pct = words("90%", 54, GOLD, "SEMIBOLD").move_to([4.15, .45, 0]); cap = words("of single digits", 34, SOFT).next_to(pct, DOWN, buff=.18)
        who = words("a network with 818 parameters", 34, SOFT).move_to([0, -2.4, 0])
        self.until(.05); self.play(FadeIn(d0, scale=.85), FadeIn(who), run_time=.6); self.play(Create(track), run_time=.5)
        self.on("a1", "correctly", d=0); self.play(Create(part), FadeIn(pct), FadeIn(cap), run_time=1.2); self.play(Create(miss), run_time=.35)

        # ---- ten digits, one mark
        self.on("a2", d=.1); row = [np.array([(k - 4.5) * 1.12, .75, 0]) for k in range(10)]
        digs = VGroup(*[ink_shape(im, .92).move_to(p) for im, p in zip(IMG["ten"], row)])
        self.play(*[FadeOut(x) for x in (track, part, miss, pct, cap)], Transform(d0, digs[0]), run_time=.6)
        self.play(LaggedStart(*[FadeIn(d, shift=LEFT * .4) for d in digs[1:]], lag_ratio=.1), run_time=1.0); self.remove(d0); self.add(digs)
        frame = RoundedRectangle(width=11.6, height=1.5, corner_radius=.14, stroke_color=GOLD, stroke_width=2.5).move_to([0, .75, 0]); self.on("a2", "all", d=-.3); self.play(Create(frame), run_time=.8)

        # ---- your guess
        self.on("a2", "how"); G0, G1, gy = -4.2, 4.2, -1.45; gx = lambda q: G0 + (G1 - G0) * q
        bar = VGroup(RoundedRectangle(width=G1 - G0 + 1.3, height=.78, corner_radius=.09, stroke_color=DIM, stroke_width=1.6, fill_color=FAINT, fill_opacity=.4).move_to([0, gy - .39, 0]))
        for k in range(51): bar.add(Line([gx(k / 50), gy, 0], [gx(k / 50), gy - (.2 if k % 5 == 0 else .1), 0], stroke_width=1.3, color=DIM))
        for k in range(0, 11, 2): bar.add(words(f"{k * 10}%", 27, INK).move_to([gx(k / 10), gy - .5, 0]))
        g = ValueTracker(.5); tip = Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1).scale(.15).rotate(PI).add_updater(lambda m: m.move_to([gx(g.get_value()), gy + .16, 0]))
        ask = words("?", 40, GOLD, "SEMIBOLD").add_updater(lambda m: m.move_to([gx(g.get_value()), gy + .62, 0]))
        self.play(FadeOut(who), FadeIn(bar), FadeIn(tip), FadeIn(ask), run_time=.6)
        self.play(g.animate.set_value(.82), run_time=1.5); self.play(g.animate.set_value(.12), run_time=1.9); self.play(g.animate.set_value(.6), run_time=1.5)
        self.on("b1", d=-.2); self.play(g.animate.set_value(.35), run_time=.6); self.remove(ask); ans = words("35%", 44, GOLD, "SEMIBOLD").move_to([gx(.35), gy + .62, 0]); self.play(FadeIn(ans, scale=1.4), run_time=.3)

        # ---- the locks
        self.on("b1", "see")
        gates = VGroup(*[Line([x, -2.3, 0], [x, 2.2, 0], stroke_width=1.6, color=DIM, stroke_opacity=.7) for x in GX])
        heads = VGroup(*[RoundedRectangle(width=.6, height=.68, corner_radius=.08, stroke_color=DIM, stroke_width=1.6).move_to([x, 2.72, 0]) for x in GX])
        per = lambda n: VGroup(p := words(f"{H['per_digit'][n]:.0%}", 42, GOLD, "SEMIBOLD").move_to([-6.02, 2.84, 0]), words("per digit", 27, SOFT).next_to(p, DOWN, buff=.1))
        P = per(0); note = words("each thread: one ten-digit number", 26, SOFT).move_to([-6.75, -3.7, 0], aligned_edge=LEFT); W = Painted(threads, f=XA, a=1., n=0)
        self.play(*[FadeOut(x) for x in (bar, tip, ans, frame)], *[d.animate.scale(.52).move_to([GX[k], 2.72, 0]) for k, d in enumerate(digs)], FadeIn(P), run_time=.9)
        self.on("b1", "100", d=-.2); self.add(W); self.play(FadeIn(note), W.to("f", -4.95, rate_func=linear), run_time=1.6)
        self.on("b1", "lock"); self.play(LaggedStart(*[Create(q) for q in gates], lag_ratio=.1), LaggedStart(*[FadeIn(h, scale=1.2) for h in heads], lag_ratio=.1), run_time=1.6)

        alive = lambda n, k: int((FALL[n] > k).sum())
        def run(n, rt):
            """Send the light through; the tally under each lock appears as the front passes."""
            new = VGroup(*[words(f"{alive(n, k)}", 34, GOLD, "SEMIBOLD").move_to([GX[k], -2.6, 0]) for k in range(10)])
            for k, w in enumerate(new): w.set_opacity(0); w.add_updater(lambda w, k=k: w.set_opacity(float(np.clip((W["f"] - GX[k]) * 5, 0, 1))))
            self.add(new); self.play(W.to("f", XE, rate_func=linear), run_time=rt)
            for w in new: w.clear_updaters()
            return new
        def total(n):
            a = words(f"{alive(n, 9)}", 84, GOLD, "SEMIBOLD").move_to([5.72, .35, 0]); return VGroup(a, words("of 100", 38, INK).next_to(a, DOWN, buff=.2), words("without", 31, SOFT).next_to(a, DOWN, buff=.78), words("a mistake", 31, SOFT).next_to(a, DOWN, buff=1.18))
        self.on("c1", "lock", d=-.1); counts = run(0, 4.6); tot = total(0)
        fac = VGroup(*[VGroup(words("0.9", 28, INK).move_to([GX[k], -3.12, 0]), *([words("×", 25, SOFT).move_to([GX[k] - .43, -3.12, 0])] if k else [])) for k in range(10)]); eq = words("≈ 0.35", 38, INK, "SEMIBOLD").move_to([4.7, -3.12, 0])
        self.on("c1", "9", d=-.2); self.play(FadeIn(tot, scale=1.15, run_time=.5), LaggedStart(*[FadeIn(q, shift=UP * .12) for q in fac], lag_ratio=.35), run_time=2.0); self.on("c1", "roughly"); self.play(FadeIn(eq), run_time=.5)

        # ---- better networks, the same hundred numbers
        for n, at, rt in ((1, .1, 2.35), (2, 4.75, 1.15)):
            self.on("d1", d=at); Q = per(n); self.play(FadeOut(tot), FadeOut(counts), *([FadeOut(fac), FadeOut(eq)] if n == 1 else []), FadeOut(P, run_time=.3), W.to("a", 0.), run_time=.45)
            W.set(f=XA, a=1., n=n); self.play(FadeIn(Q, scale=1.15), run_time=.3); P = Q; counts = run(n, rt); tot = total(n); self.play(FadeIn(tot, scale=1.15), run_time=.35)
        self.on("d2", "small"); self.play(Indicate(P[0], 1.35, INK), run_time=.8); self.on("d2", "large"); self.play(Indicate(tot[0], 1.3, INK), run_time=.9)
        self.finish(END)
