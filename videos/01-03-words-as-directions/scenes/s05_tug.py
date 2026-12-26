"""1.3, scene 5: how prediction pulls words into place. The arrows and starting points are invented; every movement follows the tug rule (data/pull.json)."""
from kit import *
from scipy.ndimage import gaussian_filter1d

T = dict(a1=0.6, a2=3.0, a3=5.6, a4=8.8, b1=10.3, b2=15.0, b3=17.8, b4=20.3, c1=24.9, c2=26.9, c3=28.2, d1=31.7, d2=33.9, d3=37.5, d4=38.7, e1=42.3, e4=48.7, f1=53.9, g1=57.2, g2=59.9, g3=61.9, h1=68.3, h2=71.2, h3=73.7, h4=77.4, h5=80.2, i1=82.9, i2=85.0, i3=89.6, j1=93.5, j2=96.7)
END = 101.4
MUSIC = [(0, .3), (15, .3), (24, .5), (38, .6), (48, .4), (52, .5), (56, .9), (63, .4), (72, 1), (83, .7), (95, .4)]
J = json.loads((DATA / "pull.json").read_text()); PATH = {w: np.array(p) for w, p in J["paths"].items()}; ANSW = {w: np.array(v) for w, v in J["answers"].items()}; AM = np.array(list(ANSW.values()))
soft = lambda s: np.exp(s - s.max()) / np.exp(s - s.max()).sum()
O, U = np.array([-2.15, .35, 0]), 1.72; at = lambda v: O + U * np.array([v[0], v[1], 0.])


class Tug(TimedScene):
    def construct(self):
        ill = tag("illustration: two dimensions, invented arrows"); sky = Sky(self, level=0, dust=.55, zoom=1.2); sky.show[:] = 0; self.add(sky); cross = VGroup(Line(O + LEFT * 4.2, O + RIGHT * 4.0, stroke_width=1.2, color=FAINT), Line(O + DOWN * 3.2, O + UP * 3.2, stroke_width=1.2, color=FAINT), Dot(O, .05, color=DIM))
        # ---- the machine shrinks to a word, its arrow, and nothing in between
        box = lambda s, x, w: VGroup(RoundedRectangle(width=w, height=1.0, corner_radius=.16, stroke_color=DIM, stroke_width=2, fill_color="#1B1F2B", fill_opacity=1).move_to([x, 0, 0]), label(s, x, -.1, 30, INK))
        big = VGroup(tile("cat", -5.0, 0, INK, 34, .86), box("table", -2.6, 1.9), box("network", .6, 2.6), box("guess", 3.7, 1.9)); ars = VGroup(arr([-4.4, 0, 0], [-3.65, 0, 0], DIM, 4), arr([-1.55, 0, 0], [-.8, 0, 0], DIM, 4), arr([2.0, 0, 0], [2.65, 0, 0], DIM, 4))
        self.play(FadeIn(big), FadeIn(ars), sky.to("level", .7), run_time=.5); self.until(T["a2"] + .3)
        self.play(big[2].animate.scale(.02).set_opacity(0), FadeOut(ars[1:]), big[3].animate.shift(LEFT * 1.7), big[0].animate.shift(RIGHT * 2.1), ars[0].animate.shift(RIGHT * 2.1), big[1].animate.shift(RIGHT * 2.1), run_time=1.5); eq = arr([.55, 0, 0], [.98, 0, 0], DIM, 4)
        self.play(FadeIn(eq), run_time=.3); self.until(T["a3"] + 1.2); self.play(pop(VGroup(big[1], big[3]), 1.07), run_time=.9)

        # ---- three possible next words
        self.until(T["b1"] - .1); self.play(*[FadeOut(o) for o in (big, ars, eq)], FadeIn(cross), FadeIn(ill), run_time=.4); sway = ValueTracker(0)
        def spot(w): v = ANSW[w]; a = sway.get_value() * .16 * np.sin(self.renderer.time * 1.3 + 2 * len(w)); r = 1 + sway.get_value() * .07 * np.sin(self.renderer.time * .9 + len(w)); return r * np.array([v[0] * np.cos(a) - v[1] * np.sin(a), v[0] * np.sin(a) + v[1] * np.cos(a)])
        off = {"chased": (.15, .33), "slept": (.15, -.42), "parked": (.0, -.45)}
        ans = {w: always_redraw(lambda w=w: VGroup(arr(O, at(spot(w)), SOFT, 5, .22), label(w, at(spot(w))[0] + off[w][0], at(spot(w))[1] + off[w][1], 27, SOFT))) for w in ANSW}
        for w, t in zip(ANSW, (1.9, 2.7, 3.4)): self.until(T["b1"] + t); self.play(FadeIn(ans[w]), run_time=.35)
        cat = ValueTracker(0); step = ValueTracker(0); play = ValueTracker(0)      # cat's first step by hand, then all four words together
        def where(w):
            k = play.get_value() if w != "cat" else 1 + play.get_value() * (len(PATH["cat"]) - 2) / (len(PATH["cat"]) - 1); P = PATH[w]
            if w == "cat" and play.get_value() == 0: return P[0] + (P[1] - P[0]) * step.get_value()
            i = min(int(k), len(P) - 2); return P[i] + (P[i + 1] - P[i]) * (k - i)
        # labels keep to the side away from each other: worked out for the whole run beforehand, so that they glide
        DUR = 2.1; ts = np.linspace(0, 1, 401); idx = 399 * ts ** DUR; pc, pf = [np.array([np.interp(idx, range(len(PATH[w])), PATH[w][:, k]) for k in (0, 1)]).T for w in ("cat", "ferret")]
        near = ease(1.15, .75, np.linalg.norm(pc - pf, axis=1)); SIDE = gaussian_filter1d(1 - near + near * np.tanh((pc - pf)[:, 1] / .05), 14, mode="nearest")
        def away(w):      # +1: cat above and ferret below, -1: the other way round, passing each other sideways
            s = float(np.interp((play.get_value() / 399) ** (1 / DUR), ts, SIDE)); m = 1 if w == "cat" else -1; return np.array([m * .60 * np.sqrt(max(0, 1 - s * s)), m * .39 * s, 0])
        clear = lambda t: t.set_stroke(BG, 7, background=True)
        self.until(T["b2"] + .4); stem = always_redraw(lambda: Line(O, at(where("cat")), stroke_width=6, color=INK, stroke_opacity=.75)); cd = glow_dot(at(where("cat")), .12).add_updater(lambda m: m.move_to(at(where("cat")))); cl = clear(label("cat", 0, 0, 29, INK)).add_updater(lambda m: m.move_to(at(where("cat")) + away("cat")))
        self.play(FadeIn(stem), FadeIn(cd, scale=.2), FadeIn(cl), run_time=.5); self.until(T["b3"] + .8); self.play(ShowPassingFlash(Line(O, at(ANSW["parked"]), stroke_width=12, color=INK), time_width=.6), run_time=1.0)
        # what the model expects after "cat"
        bx, by = 2.75, 2.45; probs = lambda: soft(AM @ where("cat")); pn = VGroup(*[typed([w], bx, by - .52 * k - .09, 25, 0, INK)[0] for k, w in enumerate(ANSW)]); head = typed(["after “cat”"], bx, by + .55, 24, 0, DIM)[0]
        pb = always_redraw(lambda: VGroup(*[VGroup(Rectangle(width=max(.02, 1.75 * p), height=.30, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([bx + 1.2, by - .52 * k, 0], aligned_edge=LEFT), words(f"{100 * p:.1f}%" if p < .0999 else f"{100 * p:.0f}%", 22, INK).move_to([bx + 1.32 + 1.75 * p, by - .52 * k, 0], aligned_edge=LEFT)) for k, p in enumerate(probs())]))
        self.until(T["b4"]); self.play(FadeIn(pn), FadeIn(head), FadeIn(pb), run_time=.5)

        # ---- one real sentence, one nasty surprise: a stack of gold bricks, one per bit
        self.until(T["c1"] + .4); st = strip(["the", "cat", "chased"], 0, -3.15, 28, h=.66); st.move_to([-1.2, -3.15, 0]); self.play(LaggedStart(*[FadeIn(t, shift=LEFT * .3) for t in st], lag_ratio=.5), run_time=1.4)
        rise = ValueTracker(0); sx, sy = 4.75, -2.75; bits = lambda: float(-np.log2(probs()[0])); stack = always_redraw(lambda: bricks(bits() * rise.get_value(), sx, sy, 1.05, .52, .06)); floor = Line([sx - .8, sy - .04, 0], [sx + .8, sy - .04, 0], stroke_width=2, color=DIM); sl = label("surprise", sx, sy - .45, 25, INK)
        sv = always_redraw(lambda: words(f"{bits() * rise.get_value():.1f} bits", 25, GOLD, "SEMIBOLD").move_to([sx + 1.25, sy + .52 * bits() * rise.get_value() - .15, 0]))
        self.until(T["c3"]); self.play(FadeIn(floor), FadeIn(sl), FadeIn(stack), FadeIn(sv), run_time=.2); self.play(rise.animate(rate_func=rate_functions.ease_out_back).set_value(1), run_time=.9)

        # ---- blame reaches the word itself
        self.until(T["d1"]); bl = arr([sx - .9, -1.2, 0], at(where("cat")) + np.array([.35, -.25, 0]), INK, 3, .2); self.play(GrowArrow(bl), run_time=1.2)
        self.until(T["d3"]); row = cells([-1.0, 0.0], -5.95, -1.55, .92, .66, 25, .1, INK, INK); rl = label("the row for “cat”", -5.42, -2.3, 22, DIM); self.play(FadeOut(bl), FadeIn(row), FadeIn(rl), run_time=.6)
        self.until(T["d4"] + 1.7); self.play(pop(row, 1.12), Flash(at(where("cat")), color=INK, line_length=.2, flash_radius=.3), run_time=.9)

        # ---- towards the truth, away from the expectation
        guess = lambda: probs() @ AM; mark = always_redraw(lambda: VGroup(Circle(.13, stroke_color=INK, stroke_width=3, fill_opacity=0).move_to(at(guess())))); mk = always_redraw(lambda: VGroup(label("what you expected", at(guess())[0] - .1, at(guess())[1] + 1.0, 24, INK), Line(at(guess()) + UP * .18, at(guess()) + UP * .9, stroke_width=2, color=DIM)))
        c0 = at(where("cat")); self.until(T["e1"] + 2.1); up = arr(c0, c0 + .42 * (at(ANSW["chased"]) - c0), INK, 7, .24); self.play(ans["chased"].animate.set_opacity(1), GrowArrow(up), Circumscribe(st[2], color=INK, buff=.06, stroke_width=3), run_time=.9)
        self.until(T["e1"] + 4.0); self.play(FadeIn(mark), FadeIn(mk), run_time=.35); aw = arr(c0, c0 + .42 * (c0 - at(guess())), INK, 7, .24); self.play(GrowArrow(aw), run_time=.7)
        new = at(PATH["cat"][1]); net = arr(c0, new, "#FFFFFF", 9, .3); self.until(T["e4"] - .5); self.play(FadeOut(mk), ReplacementTransform(VGroup(up, aw), VGroup(net)), run_time=.5); tr = Line(c0, new, stroke_width=3, color=INK, stroke_opacity=.3)
        row2 = cells([.4, .5], -5.95, -1.55, .92, .66, 25, .1, INK, INK); self.add(tr, net, cd); self.play(step.animate(rate_func=smooth).set_value(1), net.animate.set_opacity(0), FadeTransform(row, row2), run_time=2.0)
        self.until(T["f1"] - .9); gap = always_redraw(lambda: arr(at(guess()), at(ANSW["chased"]) + np.array([-.05, -.05, 0]), GOLD, 5, .18)); gt = label("next tug", at(ANSW["chased"])[0] + .85, at(ANSW["chased"])[1] - .55, 22, GOLD); self.play(FadeIn(gap), run_time=.5)
        self.until(T["f1"] + 1.0); self.play(FadeIn(gt), run_time=.4)

        # ---- let the text run
        self.until(T["g1"] - .2); self.play(*[FadeOut(o) for o in (gap, gt, mark, st, row2, rl, tr, stem, stack, sv, floor, sl, pn, head, pb)], run_time=.6); more, dots = ["ferret", "car", "van"], {}
        N, D = {}, {}; side = {"ferret": lambda: away("ferret"), "car": lambda: (lambda b: np.array([.56 * (1 - b), .36 * b, 0]))(ease(.5, -.3, where("car")[0])), "van": lambda: DOWN * .42}
        for w in more:
            c = GOLD if w == "ferret" else INK; D[w] = glow_dot(at(where(w)), .13 if w == "ferret" else .12, c).add_updater(lambda m, w=w: m.move_to(at(where(w)))); N[w] = clear(label(w, 0, 0, 29, c)).add_updater(lambda m, w=w: m.move_to(at(where(w)) + side[w]()))
        self.play(LaggedStart(*[AnimationGroup(FadeIn(D[w], scale=.2), FadeIn(N[w])) for w in more], lag_ratio=.4), run_time=1.2)
        def trail(w, lo=0, width=3, op=.55):
            k = play.get_value(); P = PATH[w][:int(k) + 1]; P = [*P[lo:], where(w)]
            return polyline([at(p) for p in P], GOLD if w == "ferret" else INK, width, stroke_opacity=op)
        glow = ValueTracker(.5); trails = always_redraw(lambda: VGroup(*[trail(w, 1 if w == "cat" else 0, 3, glow.get_value() * (.55 if w in ("car", "van", "cat") else 1)) for w in PATH])); self.add(trails, *ans.values(), cd, cl, *D.values(), *N.values())
        # the text on the right: which sentence tugs next
        rng = np.random.default_rng(4); ev = []
        for t in range(399):
            for w in PATH:
                a, b = PATH[w][t], PATH[w][t + 1]
                if np.abs(b - a).max() > 1e-6: d = b - a; ev.append((t, w, max(ANSW, key=lambda x: d @ ((ANSW[x] - soft(AM @ a) @ AM) / np.linalg.norm(ANSW[x] - soft(AM @ a) @ AM)))))
        lines = []
        def ticker():
            k = play.get_value(); i = sum(e[0] <= k for e in ev); g = VGroup()
            for j in range(9):
                q = i - 1 - j
                if q < 0: break
                if q not in cache: _, w, x = ev[q]; cache[q] = typed([f"the {w} {x}"], 3.0, 0, 27, 0, GOLD if w == "ferret" else INK)[0]
                g.add(cache[q].copy().shift(UP * (-2.3 + .58 * j)).set_opacity((1 - j / 9.5) ** 1.2 * .95))
            return g
        cache = {}; tick = always_redraw(ticker); self.add(tick); self.until(T["g2"]); pull = VGroup()
        t1 = self.real(T["h1"]) - .7 - self.renderer.time; self.play(play.animate(rate_func=lambda t: t ** 2.1).set_value(399), run_time=t1)

        # ---- nobody told them
        self.until(T["h1"]); self.play(FadeOut(tick), run_time=.5); self.until(T["h1"] + 1.2); ring = Ellipse(2.3, 1.7, color=INK, stroke_width=2.5).move_to((at(where("cat")) + at(where("ferret"))) / 2); self.play(Create(ring), run_time=.9)
        self.until(T["h2"]); no = VGroup(typed(["the only rule:"], 3.0, 1.95, 24, 0, DIM)[0], typed(["towards the word", "that came next,", "away from the", "expected one"], 3.0, 1.4, 27, .52, INK)); self.play(FadeIn(no), run_time=.5)
        self.until(T["h3"] - .1); run = always_redraw(lambda: VGroup()); self.play(FadeOut(ring), glow.animate.set_value(.16), run_time=.3); K = ValueTracker(1)
        def replay():
            g = VGroup()
            for w, c in (("cat", "#FFFFFF"), ("ferret", GOLD)):
                P = PATH[w][:max(2, int(K.get_value()) + 1)]; Q = np.array([PATH[w][max(0, i - 7):i + 8].mean(0) if i > 3 else PATH[w][i] for i in range(len(P))]); g.add(polyline([at(p) for p in Q], c, 3, stroke_opacity=.9), glow_dot(at(Q[-1]), .07, c))
            return g
        rp = always_redraw(replay); self.add(rp, cd, cl, D["ferret"], N["ferret"]); self.play(K.animate(rate_func=lambda t: t ** 2).set_value(399), run_time=self.real(T["h5"]) - self.renderer.time)
        con = VGroup(typed(["the cat chased / slept", "the ferret chased / slept"], 3.0, -1.3, 25, .52, INK)); con[0][1].set_color(GOLD); self.play(FadeIn(con), run_time=.5); self.until(T["h5"] + .95); h = Circle(.9, stroke_width=0, fill_color=INK, fill_opacity=.12).move_to((at(where("cat")) + at(where("ferret"))) / 2); self.play(FadeIn(h, scale=.3), run_time=.8)
        self.until(T["i2"]); h2 = Circle(.9, stroke_width=0, fill_color=INK, fill_opacity=.12).move_to((at(where("car")) + at(where("van"))) / 2); self.play(FadeIn(h2, scale=.3), FadeOut(rp), run_time=.8)
        self.until(T["i3"]); self.play(FadeOut(no), FadeOut(con), run_time=.4); m = VGroup(typed(["the map", "is a by-product"], 3.0, .55, 36, .62, GOLD)); self.play(FadeIn(m, shift=UP * .1), run_time=.5)

        # ---- the answer arrows move too
        self.until(T["j1"] - .3); self.play(FadeOut(m), run_time=.4); self.until(T["j1"] + .4); self.play(*[ShowPassingFlash(Line(O, at(ANSW[w]), stroke_width=12, color=INK), time_width=.6) for w in ANSW], run_time=1.0); am = typed(["these arrows", "learn as well"], 3.0, .55, 34, .6, SOFT); self.play(FadeIn(am, shift=UP * .1), run_time=.5); self.until(T["j2"])
        self.play(sway.animate.set_value(1), run_time=1.0); self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects if o is not sky], sky.to("level", 0), run_time=.5); print("animations:", self.renderer.num_plays)
