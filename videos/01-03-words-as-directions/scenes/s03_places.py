"""1.3, scene 3: give words places, and one sentence informs sixty-four. The sentence is from Bengio et al. 2003, p. 1139."""
from kit import *

T = dict(a1=0.5, b1=2.9, b2=5.5, c1=13.0, c2=16.8, d1=24.6, d2=29.4, d3=35.7, e1=39.2, e2=41.5, f1=46.3, f2=47.7, f3=50.7, g1=54.8, g2=57.7)
END = 62.1
MUSIC = [(0, .5), (6, .6), (12, .3), (20, .2), (28, .3), (35, .9), (41, .6), (46, .2), (52, .1), (55, .8), (60, .6)]


class Places(TimedScene):
    def construct(self):
        # ---- points come loose and find neighbours
        sky = Sky(self, u=.0, level=0, dust=.8); sky.show[:] = 0; self.add(sky)
        a, b, c = ValueTracker(0), ValueTracker(0), ValueTracker(0); t0 = lambda: self.renderer.time
        track = {"cat": ([-2.65, -1.63, 0], [-.55, .35, 0]), "ferret": ([2.65, -1.63, 0], [.55, -.15, 0]), "Tuesday": ([0, 2.96, 0], [5.0, 2.5, 0])}
        pos = lambda w: (lambda p, q: p + (q - p) * a.get_value() + np.array([.05 * np.sin(t0() * 1.1 + len(w)), .05 * np.cos(t0() * .9 + len(w)), 0]))(*map(np.array, track[w]))
        D = {w: glow_dot(pos(w), .12, GOLD if w == "ferret" else INK).add_updater(lambda m, w=w: m.move_to(pos(w))) for w in track}
        N = {w: label(w, 0, 0, 28, GOLD if w == "ferret" else INK).add_updater(lambda m, w=w: m.move_to(pos(w) + UP * .48)) for w in track}
        ill = tag("illustration: invented word positions"); self.play(sky.to("level", 1), FadeIn(ill), *[FadeIn(m) for m in (*D.values(), *N.values())], run_time=.5)
        self.until(T["b1"]); self.play(a.animate(rate_func=rate_functions.ease_in_out_sine).set_value(1), run_time=3.6)
        halo = lambda: VGroup(*[Circle(.2 + 1.75 * b.get_value() * f, stroke_width=0, fill_color=INK, fill_opacity=.026 * min(1, 2 * b.get_value()) * (1 - c.get_value())) for f in np.linspace(.15, 1, 12)]).move_to(pos("cat"))
        H = always_redraw(halo); self.add(H, *D.values(), *N.values()); self.until(T["b2"] + 3.0); self.play(b.animate(rate_func=smooth).set_value(1), run_time=2.0)
        self.play(D["ferret"][-1].animate.scale(1.5), rate_func=there_and_back, run_time=1.0)

        # ---- the 2003 paper
        self.until(T["c1"] + 1.0); page = sheet(8.6, 6.6).move_to([0, 0, 0]); ink = lambda s, y, z, w="MEDIUM", col=PENCIL: label(s, 0, y, z, col, w)
        rows = VGroup(ink("Journal of Machine Learning Research 3 (2003) 1137–1155", 2.75, 16, col="#6B675C"), ink("A Neural Probabilistic Language Model", 1.95, 31, "SEMIBOLD"), ink("Yoshua Bengio   Réjean Ducharme   Pascal Vincent   Christian Jauvin", 1.40, 18),
                      ink_lines(7.2, 6).move_to([0, .55, 0]), ink("“The cat is walking in the bedroom”", -.62, 27, "SEMIBOLD"), ink("should help us with", -1.12, 19, col="#6B675C"), ink("“A dog was running in a room”", -1.62, 27, "SEMIBOLD"), ink_lines(7.2, 5).move_to([0, -2.45, 0]))
        rows[5].become(ink("…", -1.08, 24, col="#6B675C")); G = VGroup(page, rows); src = cite("Bengio et al. 2003, p. 1137 and p. 1139, redrawn")
        self.play(FadeIn(G, shift=UP * .5), sky.to("level", .35), *[FadeOut(m) for m in (*D.values(), *N.values(), H)], FadeIn(src), run_time=.9)
        self.until(T["c2"] + 2.0); hl = highlight(rows[2]); G.add(hl); self.add(page, hl, rows); self.play(swipe(hl), run_time=.9)
        self.until(T["c2"] + 6.0); h1 = highlight(rows[4]); self.add(page, hl, h1, rows); self.play(swipe(h1), run_time=.7)

        # ---- two words for every place
        top, bot = "The cat is walking in the bedroom".split(), "a dog was running in a room".split(); self.until(T["d1"] + .3)
        wid = [max(label(p, 0, 0, 31).width, label(q, 0, 0, 31).width) + .42 for p, q in zip(top, bot)]; tot = sum(wid) + .14 * 6; x, xs = -tot / 2, []
        for w in wid: xs.append(x + w / 2); x += w + .14
        A = VGroup(*[tile(s, x, 2.75, INK, 31, .74, w) for s, x, w in zip(top, xs, wid)]); B = VGroup(*[tile(s, x, 1.85, SOFT, 31, .74, w) for s, x, w in zip(bot, xs, wid)])
        self.play(FadeOut(VGroup(page, hl, h1, *[r for k, r in enumerate(rows) if k != 4])), rows[4].animate.scale(1.5).move_to(A).set_opacity(0), FadeOut(src), run_time=.6); self.remove(G, rows, *rows)
        self.play(LaggedStart(*[FadeIn(t, shift=UP * .15) for t in A], lag_ratio=.12), run_time=.9)
        P = VGroup(); spot = {1: (-4.3, -1.0), 3: (0, -1.9), 6: (4.0, -.8)}
        def near(k):
            """The two words as neighbouring stars."""
            if k not in spot: return
            x, y = spot[k]; g = VGroup(glow_dot([x, y, 0], .10), label(top[k], x - .1, y + .3, 26), glow_dot([x + .75, y - .55, 0], .10), label(bot[k], x + .95, y - 1.05, 26, SOFT)); P.add(g); self.play(FadeIn(g, scale=.85), run_time=.6)
        for ks, t in (((1,), .4), ((3,), 2.26), ((6,), 3.96), ((0, 2, 5), 4.96)): self.until(T["d2"] + t - .4); self.play(*[FadeIn(B[k], shift=DOWN * .25) for k in ks], run_time=.5); near(ks[0])

        # ---- one thread becomes sixty-four
        slots = [0, 1, 2, 3, 5, 6]; Y = np.linspace(.75, -3.45, 64); node = lambda l, i: Y[i * 2 ** (6 - l):(i + 1) * 2 ** (6 - l)].mean(); X = [xs[s] for s in slots]; Xn = X[1:] + [6.55]
        def seg(x0, y0, x1, y1, w, o, col=INK):
            m = (x1 - x0) * .55; return CubicBezier([x0, y0, 0], [x0 + m, y0, 0], [x1 - m, y1, 0], [x1, y1, 0], stroke_width=w, color=col, stroke_opacity=o)
        root = Line([-6.7, node(0, 0), 0], [X[0], node(0, 0), 0], stroke_width=5, color=INK); levels = []
        for l in range(6): levels.append(VGroup(*[seg(X[l], node(l, i // 2), Xn[l], node(l + 1, i), max(1.1, 4.4 - .6 * l), max(.45, .95 - .09 * l)) for i in range(2 ** (l + 1))]))
        self.until(T["e1"] - .6); self.play(FadeOut(P), run_time=.4); self.play(Create(root), run_time=.4); num = None; step = (T["e2"] + 2.2 - T["e1"] - .3) / 6
        for l in range(6):
            n = label(f"{2 ** (l + 1)}", 6.05, 1.12, 40, INK, "BOLD"); old = [FadeOut(num, run_time=.1)] if num else []; num = n
            self.play(*[Create(s) for s in levels[l]], Succession(Wait(step * .45), FadeIn(n, run_time=.15)), *old, *[pop(t[slots[l]]) for t in (A, B)], run_time=step, rate_func=linear)
        sen = label("sentences", 6.05, .86, 19, DIM); self.play(FadeIn(sen), run_time=.3)

        # ---- the one we didn't read
        self.until(T["e2"] + 2.9); path = VGroup(root.copy(), *[levels[l][2 ** (l + 1) - 1].copy().set_stroke(INK, 6, 1) for l in range(6)])
        self.play(*[g.animate.set_stroke(opacity=.13) for g in levels], A.animate.set_opacity(.35), num.animate.set_opacity(.3), sen.animate.set_opacity(.3), run_time=.5); self.play(LaggedStart(*[Create(p) for p in path], lag_ratio=.5), LaggedStart(*[AnimationGroup(t[0].animate.set_stroke(INK, 3.5), t[1].animate.set_color("#FFFFFF")) for t in B], lag_ratio=.3), run_time=1.5)

        # ---- who places the words?
        self.until(T["f2"]); gone = [o for o in self.mobjects if o is not sky and o is not ill]; self.play(*[FadeOut(o) for o in gone], sky.to("level", .8), run_time=.6); sky.show[:] = 0
        p = {"cat": np.array([-1.6, .7, 0]), "dog": np.array([4.6, -2.0, 0])}; dc, dd = [VGroup(glow_dot(p[w], .11), label(w, p[w][0], p[w][1] + .30, 27)) for w in ("cat", "dog")]
        ring = Circle(.30, color=INK, stroke_width=3.5).move_to(p["dog"]); self.play(FadeIn(dc), FadeIn(dd), run_time=.4); self.play(FadeIn(ring, scale=1.8), run_time=.3); goal = np.array([-.55, .35, 0]) - p["dog"]
        self.play(VGroup(dd, ring).animate(path_arc=.5).shift(goal), run_time=1.3); self.play(ring.animate.scale(1.5).set_stroke(opacity=0), run_time=.3)
        k1, k2 = label("2 words placed", 0, -2.35, 29, INK), label("16,381 to go", 0, -2.85, 29, SOFT); src = cite("vocabulary of 16,383: Bengio et al. 2003, p. 1147")
        self.until(T["f3"] + .3); self.play(FadeIn(k1), run_time=.3); self.play(FadeIn(k2), FadeIn(src), run_time=.4)

        # ---- nobody: they start at random
        self.until(T["g1"] - .1); self.play(FadeOut(k1), FadeOut(k2), FadeOut(src), run_time=.4); some = ["ferret", "cat", "truck", "fox", "sad", "Sunday", "soup", "tractor", "calm", "bedroom", "van"]
        self.until(T["g2"] - .1); L = [sky.follow(w, 23) for w in some]; self.add(*L); on = ValueTracker(0); sky.add_updater(lambda m, dt: m.show.fill(on.get_value()))
        self.play(on.animate(rate_func=rate_functions.ease_out_quad).set_value(1), sky.to("level", 1), dc.animate.move_to(sky.at("cat")).set_opacity(0), dd.animate.move_to(sky.at("dog")).set_opacity(0), *[t.on.animate.set_value(1) for t in L], run_time=1.1)
        self.until(END - .5); self.play(sky.to("level", 0), *[t.on.animate.set_value(0) for t in L], FadeOut(ill), run_time=.5); print("animations:", self.renderer.num_plays)
