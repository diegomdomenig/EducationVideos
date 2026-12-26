"""1.4, scene 6: dividing the scores by T before the softmax. First three words from 1.3, then GPT-2's own bars and text."""
from kit import *

T = dict(a1=0.4, a2=7.9, b1=14.5, b2=19.4, c1=25.6, d1=34.6, d2=38.1, d3=41.9, e1=44.8, e2=52.8, f1=58.2, g1=65.3, h1=71.5, h2=77.6, h3=83.4, h4=85.9)
END = 92.5
MUSIC = [(0, .3), (15, .4), (22, .15), (26, .6), (42, .4), (46, .7), (60, .5), (72, .3), (82, .5), (94, .3)]
SC = np.array([2., 1., -2.]); TX7 = "The ferret chased the bull on its way to the nest, but hit its prey with the back of its hand. He then stole the three pairs of feet from the ferret and ran away."; TX15 = "The ferret chased the account frequent against its milk crate moist."
minus = lambda v: f"{v:.1f}".rstrip("0").rstrip(".").replace("-", "−").replace("−0", "0" if abs(v) < .05 else "−0")


class Dial(TimedScene):
    def construct(self):
        t = ValueTracker(1.); ys = [2.45, 1.45, .45]; zx, u, px, full = -1.6, .42, 2.35, 3.3; nm = VGroup(*[typed([w], -6.45, y - .1, 32, 0)[0] for w, y in zip(("mouse", "ball", "parliament"), ys)])
        z = Line([zx, 2.95, 0], [zx, -.05, 0], stroke_width=2.5, color=DIM); sc = lambda: SC / t.get_value()
        left = always_redraw(lambda: VGroup(*[VGroup(Rectangle(width=max(.02, abs(v) * u), height=.40, stroke_width=0, fill_color="#B9C0D0" if v > 0 else "#6F788C", fill_opacity=1).move_to([zx + v * u / 2, y, 0]), words(minus(v), 28).move_to([zx + v * u + (.18 if v > 0 else -.18), y, 0], aligned_edge=LEFT if v > 0 else RIGHT)) for v, y in zip(sc(), ys)]))
        def right():
            e = np.exp(sc()); e /= e.sum(); return VGroup(*[VGroup(Rectangle(width=max(.015, full * v), height=.40, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([px, y, 0], aligned_edge=LEFT), words(f"{100 * v:.0f}%", 28).move_to([px + full * v + .18, y, 0], aligned_edge=LEFT)) for v, y in zip(e, ys)])
        h1, h2 = label("score", zx, 3.3, 25, DIM), label("probability", px + .75, 3.3, 25, DIM); ar = VGroup(Arrow(A(.0, 1.45), A(1.85, 1.45), buff=0, color=DIM, stroke_width=4, tip_length=.2), label("softmax", .92, 1.68, 25, INK)); self.play(FadeIn(nm), FadeIn(h1), Create(z), run_time=.5); self.add(left); self.play(FadeIn(left), run_time=.3)
        self.until(T["a1"] + 2.4); self.play(GrowArrow(ar[0]), FadeIn(ar[1]), run_time=.5); self.until(T["a1"] + 5.3); R = always_redraw(right); kids = right(); self.play(FadeIn(h2), run_time=.2); self.until(T["a2"] + 1.9)
        for k, s in enumerate((1.9, 3.7, 4.9)): self.until(T["a2"] + s); self.play(GrowFromEdge(kids[k][0], LEFT), FadeIn(kids[k][1]), run_time=.45)
        self.remove(*kids.get_family()); self.add(R)
        # ---- the dial
        self.until(T["b1"] + .9); d, hand = dial(-.2, -2.1, .82, t, 3); fx = VGroup(label("e", 3.1, -2.4, 64), label("score / T", 0, 0, 29)); fx[1].move_to(fx[0].get_corner(UR) + A(.06, -.04), aligned_edge=DL); Tn = always_redraw(lambda: label(f"T = {t.get_value():.1f}", -3.15, -2.25, 36, GOLD)); self.play(FadeIn(d, scale=.9), FadeIn(hand), run_time=.5); self.until(T["b1"] + 2.6); self.play(FadeIn(fx), FadeIn(Tn), run_time=.4)
        self.until(T["b2"] + 2.4); half = label("½ ?", -5.35, -2.25, 40, INK); self.play(FadeIn(half), run_time=.4)
        self.until(T["c1"] - .1); self.play(FadeOut(half), run_time=.2); self.play(t.animate(rate_func=smooth).set_value(.5), run_time=2.6); self.until(T["c1"] + 4.0); f = right()[0][0].copy().set_fill(GOLD, .8); self.play(FadeIn(f, rate_func=there_and_back), run_time=1.0); self.remove(f); self.until(T["c1"] + 6.2); self.play(nm[2].animate(rate_func=there_and_back).set_color(GOLD), run_time=.8)
        self.until(T["d1"]); self.play(t.animate(rate_func=smooth).set_value(2), run_time=2.8); self.until(T["d2"] + 2.0); self.play(nm[2].animate(rate_func=there_and_back).set_color(GOLD), run_time=.8); self.until(T["d3"] + .6); tn = label("temperature", -3.15, -3.0, 30, GOLD); self.play(FadeIn(tn, shift=UP * .1), run_time=.35)
        # ---- GPT-2's own bars
        self.until(T["e1"] - .4); left.clear_updaters(); R.clear_updaters(); Tn.clear_updaters(); hand.clear_updaters(); everything_out(self, t=.4); t.set_value(1.); n = 9; xs = [-5.85 + 1.06 * k for k in range(n)]; fl = .15; top = [s.strip() for s, _ in PIC["top40"][:n]]
        prob = lambda: spread(t.get_value()); high = lambda: 3.2 / (.14 ** 5 + prob()[0] ** 5) ** .2      # units per whole: the scale zooms out when a bar would leave the frame
        rule = always_redraw(lambda: VGroup(Line(A(-6.4, fl + .1 * high()), A(3.05, fl + .1 * high()), stroke_width=2.5, color="#4A5268"), label("10%", 3.42, fl + .1 * high() - .07, 20, DIM))); names = VGroup(*[label(w, x, fl - .36, 21) for w, x in zip(top, xs)]); Bz = always_redraw(lambda: posts(prob()[:n], xs, fl, high(), .66)); pc = always_redraw(lambda: VGroup(*[label(f"{100 * v:.0f}%" if v >= .0995 else f"{100 * v:.1f}%" if v >= .00995 else f"{100 * v:.2f}%" if v >= .00005 else "0%", x, fl - .72, 18, DIM) for v, x in zip(prob()[:n], xs)]))
        B = Band(-1.45, h=.5); link = t; B.v["T"].add_updater(lambda m: m.set_value(t.get_value())); self.add(B.v["T"]); d, hand = dial(5.15, 2.25, .78, t, 3); Tn = always_redraw(lambda: label(f"T = {t.get_value():.1f}", 5.15, .68, 28, GOLD)); src = tag("GPT-2 small, 2019"); self.add(rule, Bz, pc); self.play(FadeIn(rule), FadeIn(names), FadeIn(Bz), FadeIn(pc), FadeIn(B), FadeIn(d), FadeIn(hand), FadeIn(Tn), FadeIn(src), run_time=.45)
        self.until(T["e1"] + 1.1); self.play(t.animate(rate_func=smooth).set_value(.12), run_time=3.0); loop = label("The dog was taken to the hospital and is in stable condition.", 0, -2.75, 29); self.until(T["e1"] + 5.0); self.play(FadeIn(loop), run_time=.4)
        self.until(T["e2"]); self.play(FadeOut(loop, run_time=.5), t.animate(rate_func=lambda a: smooth(a) ** .8).set_value(2.2), B.to("level", 1.9), run_time=self.span(T["e2"], 4.4))
        # ---- seven tenths
        self.until(T["f1"] - .35); draws = tag("GPT-2 small, picked from six draws"); self.play(t.animate(rate_func=smooth).set_value(.7), B.to("level", 1), FadeOut(src), FadeIn(draws), run_time=.9); P = passage(TX7, -6.3, -2.3, 12.8, 28, .50); ws = TX7.split(); i = ws.index("stole") - 1; ts = np.r_[np.linspace(T["f1"] + .6, T["f1"] + 2.5, i), spoken("s06_dial", T, ("f1",), 24)[-(len(ws) - i):]]
        ts = np.r_[np.linspace(T["f1"] + .6, T["f1"] + 2.6, i), np.linspace(T["f1"] + 3.2, T["f1"] + 6.0, len(ws) - i)]; reveal(self, P, ts); self.add(P); self.until(T["f1"] + 6.35); P.clear_updaters()
        # ---- one and a half
        self.until(T["g1"] - .3); self.play(FadeOut(P), t.animate(rate_func=smooth).set_value(1.5), run_time=.9); rng = np.random.default_rng(3); Q = passage(TX15, -5.9, -2.55, 13, 34, .5); [w.rotate(rng.uniform(-.16, .16)).shift(UP * rng.uniform(-.16, .16)) for w in Q[4:]]; heard = HEARD["s06_dial"]["g1"]; tq = [T["g1"] + b for _, b in heard][-len(Q):]; reveal(self, Q, tq); self.add(Q); self.until(T["g1"] + 5.6); Q.clear_updaters()
        # ---- a label that falls off
        self.until(T["h1"] - .1); self.play(FadeOut(Q), FadeOut(draws), FadeIn(src), run_time=.35); an = A(5.15, .45); sw = ValueTracker(0); sign = lambda: VGroup(Line(an, an + DOWN * .32, stroke_width=2.5, color=DIM), RoundedRectangle(width=2.0, height=.52, corner_radius=.08, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to(an + DOWN * .56), label("creativity", an[0], an[1] - .64, 26, PENCIL)).rotate(sw.get_value(), about_point=an)
        G = always_redraw(sign); self.add(G); self.play(FadeOut(Tn), FadeIn(G), run_time=.4); self.play(sw.animate(rate_func=lambda a: np.sin(a * 4 * PI) * (1 - a)).set_value(.22), run_time=2.2)
        self.until(T["h2"] + .1); o = VGroup(*[label(str(k + 1), x, fl - 1.08, 18, GOLD) for k, x in enumerate(xs)]); self.play(FadeOut(pc), run_time=.2); [w.shift(UP * .36) for w in o]; self.play(FadeIn(o), run_time=.3); self.play(t.animate(rate_func=smooth).set_value(.35), run_time=1.5); self.play(t.animate(rate_func=smooth).set_value(1.7), run_time=1.5); self.play(t.animate(rate_func=smooth).set_value(.7), run_time=1.0)
        self.until(T["h3"] + .5); G.clear_updaters(); self.play(G.animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * 6).rotate(.9), run_time=.9); self.remove(G)
        self.until(T["h4"]); far = always_redraw(lambda: VGroup(Line(A(B.x0, -1.95), A(B.x(.9), -1.95), stroke_width=4, color=GOLD))); self.play(t.animate(rate_func=smooth).set_value(.3), run_time=1.2); self.play(t.animate(rate_func=smooth).set_value(1.6), run_time=1.9)
        fin = VGroup(label("daring?", -1.2, -2.75, 34), label("wrong?", 1.4, -2.75, 34)); self.until(T["h4"] + 3.5); self.play(FadeIn(fin), run_time=.4); self.until(END - .5); self.play(*[FadeOut(q) for q in self.mobjects if q is not B.v["T"]], run_time=.5); print("animations:", self.renderer.num_plays)
