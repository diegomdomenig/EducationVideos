"""1.3, scene 5: how prediction pulls words into place. The arrows and starting points are invented; every movement follows the tug rule (data/pull.json)."""
from kit import *
from scipy.ndimage import gaussian_filter1d

T = dict(a1=0.5, a2=4.1, a3=8.4, a4=11.6, b1=17.2, b2=22.0, c1=26.3, d1=33.5, d2=36.7, d3=40.3, d4=42.7, e1=49.8, e2=54.5, e3=58.2, e4=62.3, f1=69.8, f2=75.8, f3=79.9)
END = 87.1
MUSIC = [(0, .3), (15, .3), (25, .5), (34, .6), (50, .3), (64, .1), (67, 1), (74, .7), (84, .5)]
J = json.loads((DATA / "pull.json").read_text()); PATH = {w: np.array(p) for w, p in J["paths"].items()}; ANSW = {w: np.array(v) for w, v in J["answers"].items()}; AM = np.array(list(ANSW.values()))
soft = lambda s: np.exp(s - s.max()) / np.exp(s - s.max()).sum()


class Tug(TimedScene):
    def construct(self):
        ill = tag("our small example: two dimensions, invented arrows"); sway = ValueTracker(0)
        def spot(w): v = ANSW[w]; a = sway.get_value() * .16 * np.sin(self.renderer.time * 1.3 + 2 * len(w)); return np.array([v[0] * np.cos(a) - v[1] * np.sin(a), v[0] * np.sin(a) + v[1] * np.cos(a)])
        M = Plane(self, lambda: [spot(w) for w in ANSW], [LIGHT[w] for w in ANSW]); at = M.at; self.add(M)
        # ---- the whole machine, guessing at random; then it shrinks to a word, its row and its arrow
        rng = np.random.default_rng(6); word = tile("cat", -5.75, 0, INK, 46, 1.15); tab = VGroup(*[VGroup(*[RoundedRectangle(width=.46, height=.46, corner_radius=.08, stroke_width=0, fill_color=INK, fill_opacity=float(rng.uniform(.10, .9)) * (1 if j == 5 else .45)).move_to([-3.95 + .55 * i, 2.75 - .55 * j, 0]) for i in range(4)]) for j in range(11)])
        frame = RoundedRectangle(width=2.4, height=.62, corner_radius=.12, stroke_color=INK, stroke_width=4).move_to(tab[5]); ny = np.linspace(2.5, -2.5, 6); n1, n2 = VGroup(*[node(-.35, y, .36, True) for y in ny]), VGroup(*[node(2.0, y, .36, True) for y in ny]); tip = np.array([3.75, 0, 0])
        wires = VGroup(*[Line([-1.98, 0, 0], [-.71, y, 0], stroke_width=2, color=SOFT, stroke_opacity=.5) for y in ny], *[Line([.01, a, 0], [1.64, b, 0], stroke_width=1.6, color=SOFT, stroke_opacity=.32) for a in ny for b in ny], *[Line([2.36, y, 0], tip, stroke_width=2, color=SOFT, stroke_opacity=.5) for y in ny])
        wild = ValueTracker(1); ang = lambda: .5 + wild.get_value() * (1.5 * np.sin(2.1 * self.renderer.time) + .9 * np.sin(3.7 * self.renderer.time + 1))
        G = always_redraw(lambda: arr(tip, tip + 2.3 * np.array([np.cos(ang()), np.sin(ang()), 0]), "#FFFFFF", 13, .45)); gl = label("the guess", 5.2, -3.1, 40, INK); w1 = arr([-5.05, 0, 0], [-4.35, 0, 0], SOFT, 7, .26)
        self.play(*[FadeIn(o) for o in (word, tab, frame, wires, n1, n2, G, gl, w1)], run_time=.5); sig = lambda: LaggedStart(*[ShowPassingFlash(l.copy().set_stroke(INK, 4, 1), time_width=.5) for l in (*wires[:6], *wires[6:42:4], *wires[42:])], lag_ratio=.03)
        self.until(T["a1"] + .7); self.play(sig(), run_time=1.1); self.until(T["a1"] + 2.1); self.play(sig(), run_time=1.1); self.until(T["a2"] + .6)
        rest = VGroup(*[r for j, r in enumerate(tab) if j != 5]); two = cells([-1.0, 0.0], -1.55, 0, 1.25, 1.05, 42, .12, INK, INK); G2 = arr([2.0, -.55, 0], [4.9, .9, 0], "#FFFFFF", 15, .5)
        self.play(FadeOut(rest, scale=.6), *[FadeOut(o, scale=.2, target_position=[1.2, 0, 0]) for o in (n1, n2, wires)], run_time=1.1); G.clear_updaters()
        self.play(word.animate.scale(1.2).move_to([-4.6, 0, 0]), ReplacementTransform(VGroup(tab[5], frame), two), w1.animate.move_to([-2.95, 0, 0]).scale(1.1), Transform(G, G2), gl.animate.move_to([3.9, -1.35, 0]), run_time=1.2); eq = arr([1.0, 0, 0], [1.75, 0, 0], SOFT, 7, .26); self.play(FadeIn(eq), run_time=.3)
        rn = label("its row", two.get_x(), -1.2, 36, SOFT); self.until(T["a3"] + .1); self.play(pop(word, 1.12), run_time=.6); self.play(pop(two, 1.1), FadeIn(rn), run_time=.6); gl2 = label("its own arrow = the guess", 3.7, -1.35, 36, INK); self.play(pop(G, 1.1), FadeOut(gl), FadeIn(gl2), run_time=.8)

        # ---- three possible next words, and the ground each of them wins
        self.until(T["a4"] - .25); self.play(*[FadeOut(o) for o in (word, two, w1, eq, G, gl2, rn)], M.to("level", 1), FadeIn(ill), run_time=.5); size = 38
        off = {"chased": (.35, .42), "slept": (.35, -.60), "parked": (.85, -.66)}
        def answer(w):
            p = at(spot(w)); seen = float(np.clip((3.2 - abs(p[1])) / .3, 0, 1) * np.clip((p[0] + 7.6) / .5, 0, 1)); dx = off[w][0] - (.32 * np.clip((2.55 - M["U"]) / .6, 0, 1) if w == "parked" else 0)      # a name leaves before the frame cuts it
            return VGroup(arr(at((0, 0)), p, SOFT, 10, .38), *([label(w, p[0] + dx, p[1] + off[w][1], size, INK).set_stroke(BG, 8, background=True).set_opacity(seen)] if seen > 0 else []))
        ans = {w: always_redraw(lambda w=w: answer(w)) for w in ANSW}
        for w, t in zip(ANSW, (1.3, 2.05, 2.7)): self.until(T["a4"] + t); self.play(FadeIn(ans[w]), run_time=.35)
        step = ValueTracker(0); play = ValueTracker(0)      # cat's first step by hand, then all four words together
        def where(w):
            k = play.get_value() if w != "cat" else 1 + play.get_value() * (len(PATH["cat"]) - 2) / (len(PATH["cat"]) - 1); P = PATH[w]
            if w == "cat" and play.get_value() == 0: return P[0] + (P[1] - P[0]) * step.get_value()
            i = min(int(k), len(P) - 2); return P[i] + (P[i + 1] - P[i]) * (k - i)
        # labels keep to the side away from each other: worked out for the whole run beforehand, so that they glide
        DUR = 2.1; ts = np.linspace(0, 1, 401); idx = 399 * ts ** DUR; pc, pf = [np.array([np.interp(idx, range(len(PATH[w])), PATH[w][:, k]) for k in (0, 1)]).T for w in ("cat", "ferret")]
        near = ease(1.15, .75, np.linalg.norm(pc - pf, axis=1)); SIDE = gaussian_filter1d(1 - near + near * np.tanh((pc - pf)[:, 1] / .05), 14, mode="nearest")
        def away(w):      # +1: cat above and ferret below, -1: the other way round, passing each other sideways
            s = float(np.interp((play.get_value() / 399) ** (1 / DUR), ts, SIDE)); m = 1 if w == "cat" else -1; return np.array([m * .95 * np.sqrt(max(0, 1 - s * s)), m * .56 * s, 0])
        clear = lambda t: t.set_stroke(BG, 9, background=True); big = lambda: .8 + .2 * np.clip((M["U"] - 1.9) / .65, 0, 1)
        shine = {w: ValueTracker(0) for w in PATH}
        for w in PATH: M.lights.append((lambda w=w: where(w), GOLD if w == "ferret" else INK, shine[w].get_value))
        self.until(T["b1"] + .3); stem = always_redraw(lambda: Line(at((0, 0)), at(where("cat")), stroke_width=13, color="#FFFFFF", stroke_opacity=.9)); cd = glow_dot(at(where("cat")), .19).add_updater(lambda m: m.move_to(at(where("cat")))); cl = clear(label("cat", 0, 0, 42, INK)).add_updater(lambda m: m.move_to(at(where("cat")) + away("cat")))
        self.play(FadeIn(stem), FadeIn(cd, scale=.2), FadeIn(cl), shine["cat"].animate.set_value(1), run_time=.5); self.until(T["b1"] + 2.8); self.play(ShowPassingFlash(Line(at((0, 0)), at(ANSW["parked"]), stroke_width=26, color=INK, stroke_opacity=.7), time_width=.6), run_time=1.0)
        # what the model expects after "cat"
        bx, by, gap, full = 2.85, 2.05, .74, 1.2; probs = lambda: soft(AM @ where("cat")); pn = VGroup(*[typed([w], bx, by - gap * k - .11, 32, 0, INK)[0] for k, w in enumerate(ANSW)]); head = typed(["next word, after “cat”"], bx, by + .72, 28, 0, SOFT)[0]
        pb = always_redraw(lambda: VGroup(*[VGroup(Rectangle(width=max(.03, full * p), height=.50, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([bx + 1.58, by - gap * k, 0], aligned_edge=LEFT), words(f"{100 * p:.1f}%" if p < .0999 else f"{100 * p:.0f}%", 32, INK, "SEMIBOLD").move_to([bx + 1.72 + full * p, by - gap * k, 0], aligned_edge=LEFT)) for k, p in enumerate(probs())]))
        self.until(T["b2"] + .4); self.play(FadeIn(pn), FadeIn(head), FadeIn(pb), run_time=.5)

        # ---- one real sentence, one nasty surprise: a stack of gold bricks, one per bit
        self.until(T["c1"] + .3); st = strip(["the", "cat", "chased"], 0, -3.0, 38, h=.88); st.move_to([-2.5, -2.95, 0]); self.play(LaggedStart(*[FadeIn(t, shift=LEFT * .3) for t in st], lag_ratio=.5), run_time=1.4)
        rise = ValueTracker(0); sx, sy = 4.2, -2.95; bits = lambda: float(-np.log2(probs()[0])); stack = always_redraw(lambda: bricks(bits() * rise.get_value(), sx, sy, 1.6, .55, .06)); floor = Line([sx - 1.05, sy - .04, 0], [sx + 1.05, sy - .04, 0], stroke_width=3, color=SOFT); sl = label("surprise", sx, sy - .52, 34, INK)
        sv = always_redraw(lambda: words(f"{bits() * rise.get_value():.1f} bits", 34, GOLD, "BOLD").move_to([sx + 1.0, sy + .55 * bits() * rise.get_value() - .15, 0], aligned_edge=LEFT))
        self.until(T["c1"] + 3.8); self.play(FadeIn(floor), FadeIn(sl), FadeIn(stack), FadeIn(sv), run_time=.2); self.play(rise.animate(rate_func=rate_functions.ease_out_back).set_value(1), run_time=.9)

        # ---- blame reaches the word itself
        self.until(T["d1"] + .3); c0 = at(where("cat")); bl = CubicBezier(np.array([sx - .95, -1.4, 0]), np.array([1.4, -1.2, 0]), c0 + np.array([2.4, -1.6, 0]), c0 + np.array([.32, -.30, 0]), stroke_width=8, color=INK); hd = Triangle(fill_color=INK, fill_opacity=1, stroke_width=0).scale(.19).rotate(PI / 4).move_to(c0 + np.array([.30, -.28, 0])); self.play(Create(bl), run_time=1.1); self.play(FadeIn(hd), run_time=.15)
        self.until(T["d2"] + .4); row = cells([-1.0, 0.0], -5.85, -1.32, 1.15, .86, 36, .1, INK, INK); rl = label("the row for “cat”", -5.15, -2.12, 30, SOFT); self.play(FadeOut(bl), FadeOut(hd), FadeIn(row), FadeIn(rl), run_time=.6)
        self.until(T["d2"] + 1.9); self.play(pop(row, 1.12), Flash(c0, color=INK, line_length=.32, line_stroke_width=5, flash_radius=.45), run_time=.9)

        # ---- towards the truth, away from the expectation
        guess = lambda: probs() @ AM; mark = always_redraw(lambda: Circle(.2, stroke_color=INK, stroke_width=5, fill_opacity=0).move_to(at(guess()))); mk = VGroup(label("what it expected", at(guess())[0] + 1.0, at(guess())[1] + 1.55, 36, INK), Line(at(guess()) + UP * .28, at(guess()) + UP * 1.38, stroke_width=4, color=SOFT))
        self.until(T["d4"] + .3); up = arr(c0, c0 + .42 * (at(ANSW["chased"]) - c0), "#FFFFFF", 14, .42); self.play(GrowArrow(up), Circumscribe(st[2], color=INK, buff=.06, stroke_width=5), run_time=.9)
        self.until(T["d4"] + 2.4); self.play(FadeIn(mark), FadeIn(mk), run_time=.35); aw = arr(c0, c0 + .42 * (c0 - at(guess())), "#FFFFFF", 14, .42); self.play(GrowArrow(aw), run_time=.7)
        new = at(PATH["cat"][1]); net = arr(c0, new, "#FFFFFF", 16, .5); self.until(T["d4"] + 4.4); self.play(FadeOut(mk), ReplacementTransform(VGroup(up, aw), VGroup(net)), run_time=.5); tr = comet([c0, new], INK, 4, .5)
        row2 = cells([.4, .5], -5.85, -1.32, 1.15, .86, 36, .1, INK, INK); self.add(tr, net, cd, cl); self.play(step.animate(rate_func=smooth).set_value(1), net.animate.set_opacity(0), FadeTransform(row, row2), run_time=1.5)
        # ---- let the text run
        self.until(T["e1"] - .1); self.play(*[FadeOut(o) for o in (mark, st, row2, rl, tr, stem, stack, sv, floor, sl, pn, head, pb)], *M.look(1.92, to=(-1.45, .05)), run_time=.8); more = ["ferret", "car", "van"]
        N, D = {}, {}; b = lambda w: ease(.5, -.3, where(w)[0]); side = {"ferret": lambda: away("ferret"), "car": lambda: np.array([.75 * np.cos(b("car") * PI / 2), .56 * np.sin(b("car") * PI / 2), 0]), "van": lambda: np.array([.75 * np.cos(b("van") * PI / 2), -.56 * np.sin(b("van") * PI / 2), 0])}
        for w in more:
            c = GOLD if w == "ferret" else INK; D[w] = glow_dot(at(where(w)), .20 if w == "ferret" else .18, c).add_updater(lambda m, w=w: m.move_to(at(where(w)))); N[w] = clear(label(w, 0, 0, 42, c)).add_updater(lambda m, w=w: m.move_to(at(where(w)) + side[w]()))
        self.play(LaggedStart(*[AnimationGroup(FadeIn(D[w], scale=.2), FadeIn(N[w]), shine[w].animate.set_value(1)) for w in more], lag_ratio=.7), run_time=2.0)
        def smoothed(w, lo, hi):      # the path so far, with the smallest jitters evened out for the eye
            P = PATH[w]; return [P[max(0, i - 3):i + 4].mean(0) if 3 < i < hi - 2 else P[i] for i in range(lo, hi)]
        glow = ValueTracker(1)
        def tails():      # comet tails: bright at the word, gone after a while, so that old paths don't cover the map
            k = play.get_value(); g = VGroup()
            for w in PATH:
                n = 150 if w == "ferret" else 70; hi = int(k) + 1; lo = max(1 if w == "cat" else 0, hi - n)
                if hi - lo < 1: continue
                Q = [at(p) for p in smoothed(w, lo, hi)] + [at(where(w))]; c = GOLD if w == "ferret" else INK; m = max(1, len(Q) // 7)
                for a in range(0, len(Q) - 1, m): o = min(1, (a + m) / len(Q)) if lo > 1 else 1; g.add(comet(Q[a:a + m + 1], c, 5 if w == "ferret" else 4, glow.get_value() * o ** 1.6 * (.95 if w == "ferret" else .5)))
            return g
        trails = always_redraw(tails); self.add(trails, *ans.values(), *[D[w] for w in ("car", "van")], cd, D["ferret"], cl, *N.values())
        # the text on the right: which sentence tugs next
        ev = []
        for t in range(399):
            for w in PATH:
                a, z = PATH[w][t], PATH[w][t + 1]
                if np.abs(z - a).max() > 1e-6: d = z - a; ev.append((t, w, max(ANSW, key=lambda x: d @ ((ANSW[x] - soft(AM @ a) @ AM) / np.linalg.norm(ANSW[x] - soft(AM @ a) @ AM)))))
        cache = {}
        def ticker():
            k = play.get_value(); i = sum(e[0] <= k for e in ev); g = VGroup()
            for j in range(8):
                q = i - 1 - j
                if q < 0: break
                if q not in cache: _, w, x = ev[q]; cache[q] = typed([f"the {w} {x}"], 3.15, 0, 37, 0, GOLD if w == "ferret" else INK)[0]
                g.add(cache[q].copy().shift(UP * (-2.75 + .76 * j)).set_opacity((1 - j / 8.5) ** 1.1 * .97))
            return g
        tick = always_redraw(ticker); self.add(tick); self.until(T["e2"]); self.play(play.animate(rate_func=linear).set_value(14), run_time=self.real(T["e4"]) - self.renderer.time)       # a slow start while the voice explains, then a stop for the question
        self.until(T["e4"] + .6); r = Circle(.25, color=GOLD, stroke_width=6).move_to(at(where("ferret"))); q = label("?", at(where("ferret"))[0] + .85, at(where("ferret"))[1] - .15, 70, GOLD); self.play(r.animate.scale(4).set_stroke(opacity=0), FadeIn(q, scale=1.4), run_time=.8); self.remove(r); self.until(T["f1"] - 4.7); self.play(FadeOut(q), run_time=.25)
        t1 = self.real(T["f1"]) - .5 - self.renderer.time; self.play(play.animate(rate_func=lambda t: t ** 2.1).set_value(399), run_time=t1)

        # ---- nobody told them: the camera moves in on the two
        mid = (where("cat") + where("ferret")) / 2; self.until(T["f1"] - .1); self.play(FadeOut(tick), *M.look(5.4, mid, (-1.3, .1)), M.to("edge", 1.0), run_time=1.7); ring = Circle(1.75, color=INK, stroke_width=5).move_to([-1.3, .1, 0]); self.play(Create(ring), run_time=.8)
        self.until(T["f1"] + 3.2); no = VGroup(typed(["the only rule:"], 3.1, 1.75, 32, 0, SOFT)[0], typed(["towards the word", "that came next,", "away from the", "expected one"], 3.1, .95, 33, .68, INK)); self.play(FadeIn(no), run_time=.5)
        self.until(T["f2"] - .9); self.play(FadeOut(ring), FadeOut(no), glow.animate.set_value(0), *M.look(1.92, to=(-1.45, .05)), M.to("edge", 1.3), run_time=1.1); K = ValueTracker(1)
        def replay():
            g = VGroup()
            for w, c in (("cat", "#FFFFFF"), ("ferret", GOLD)): Q = smoothed(w, 0, max(2, int(K.get_value()) + 1)); g.add(comet([at(p) for p in Q], c, 5), glow_dot(at(Q[-1]), .12, c))
            return g
        rp = always_redraw(replay); self.add(rp, cd, cl, D["ferret"], N["ferret"]); con = [VGroup(typed([w], 3.15, y, 46, 0, GOLD if w == "ferret" else INK)[0], typed(["chased, slept,", "chased, slept …"], 3.15, y - .72, 34, .55, SOFT)) for w, y in (("cat", 2.1), ("ferret", -.6))]
        self.play(FadeIn(con[0]), K.animate(rate_func=lambda t: t ** 2).set_value(399), run_time=self.real(T["f2"]) + 2.6 - self.renderer.time); self.play(FadeIn(con[1]), run_time=.4)
        self.until(T["f3"] + 1.6); self.play(*M.look(2.55, to=(-1.45, .05)), run_time=1.6); rr = [Circle(.3, color=c, stroke_width=6).move_to(at(mid)) for c in (INK, GOLD)]; self.play(LaggedStart(*[x.animate.scale(4).set_stroke(opacity=0) for x in rr], lag_ratio=.35), pop(VGroup(*con), 1.05), run_time=1.3); self.remove(*rr)
        self.until(END - .8); keep = (M, ill, cd, cl, *D.values(), *N.values(), *ans.values()); self.play(*[FadeOut(o) for o in self.mobjects if o not in keep], run_time=.5); self.until(END); print("animations:", self.renderer.num_plays)      # the map stays: scene 6 starts on this frame
