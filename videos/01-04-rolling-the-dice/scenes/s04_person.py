"""1.4, scene 4: surprise as bricks, over a sentence by Wilkie Collins and over the loop. Bits measured with GPT-2 small."""
from kit import *

T = dict(a1=0.4, a2=4.4, b1=11.2, c1=22.6, c2=26.7, d1=33.9, d2=41.0, e1=44.2, e2=50.3, f1=56.7, f2=58.0)
END = 63.9
MUSIC = [(0, .3), (10, .6), (20, .7), (30, .4), (38, .1), (45, .3), (58, .5), (66, .7)]
PERSON = joined(G2["skyline"]["person"]); g = G2["greedy"]; FERRET = joined([(t, float(-np.log2(max(c, 1e-4)))) for t, c in zip(g["tokens"], g["chance"])][:12 + 15 * 5])


class Person(TimedScene):
    def construct(self):
        n = len(PERSON); src = tag("surprise measured with GPT-2 small"); cit = cite("Wilkie Collins, The Moonstone, 1868")
        br = bricks(3, -.0, -.6, 1.3, .42, .05); self.play(LaggedStart(*[FadeIn(b, shift=DOWN * .5) for b in br], lag_ratio=.35), run_time=1.1); bl = label("one brick = one bit of surprise", 0, -1.25, 30); self.play(FadeIn(bl), run_time=.35)
        self.until(T["a2"] - .1); self.play(FadeOut(br), FadeOut(bl), run_time=.35)
        # ---- the sentence rolls by, and bricks drop on every word
        fl, h = -2.05, .21; ws, xs, x = VGroup(), [], 0
        for w, _ in PERSON: t = label(w, 0, fl - .48, 34); t.shift(RIGHT * (x - t.get_left()[0])); ws.add(t); xs.append(t.get_x()); x = t.get_right()[0] + .22
        floor = Line([-9, fl - .05, 0], [60, fl - .05, 0], stroke_width=2, color="#4A5268"); times = spoken("s04_person", T, ("b1",), n); real = [self.real(t) for t in times]; stacks = VGroup(*[bricks(b, xx, fl, .62, h, .035) for (_, b), xx in zip(PERSON, xs)]); base = [s.get_center().copy() for s in stacks]
        cam = ValueTracker(xs[0] + 4.5); ws.save_state(); wb = [w.get_center().copy() for w in ws]
        def step_words(_, dt=0):
            now, c = self.renderer.time, cam.get_value()
            for w, p, t in zip(ws, wb, real): w.move_to(p - A(c, 0)).set_opacity(.38 + .62 * float(ease(t - .1, t + .1, now)))
        def step_bricks(_, dt=0):
            now, c = self.renderer.time, cam.get_value()
            for s, p, t in zip(stacks, base, real): a = float(ease(t - .05, t + .30, now)); s.move_to(p - A(c, -(1 - a) * 1.6)).set_opacity(a * .95)
        step_words(0); step_bricks(0); self.play(FadeIn(ws), FadeIn(floor), FadeIn(src), FadeIn(cit), run_time=.6); self.add(stacks)
        self.until(T["b1"] + .2); cam.add_updater(lambda m, dt: m.set_value(max(xs[0] + 4.5, min(xs[-1] - 4.2, float(np.interp(self.renderer.time, real, xs)) - .2)))); self.remove(ws, stacks); self.add(cam, ws, stacks); ws.add_updater(step_words); stacks.add_updater(step_bricks); self.until(T["b1"] + 10.3); [o.clear_updaters() for o in (cam, ws, stacks)]; self.remove(cam)
        # ---- the skyline
        p2, f2, h2 = .345, -1.9, .21; X = lambda k: -6.05 + p2 * k; S2 = VGroup(*[bricks(b, X(k), f2, .27, h2, .035) for k, (_, b) in enumerate(PERSON)]); names = VGroup(*[words(w, 17, "#AEB5C6").rotate(PI / 2).move_to([X(k), f2 - .12, 0], aligned_edge=UP) for k, (w, _) in enumerate(PERSON)])
        self.play(FadeOut(ws), *[Transform(a, b) for a, b in zip(stacks, S2)], floor.animate.put_start_and_end_on(A(-6.4, f2 - .04), A(6.5, f2 - .04)), run_time=.9); self.play(FadeIn(names), run_time=.3)
        ix = lambda w: [k for k, (a, _) in enumerate(PERSON) if a.strip(",.") == w]; low = [*ix("the"), *ix("and")]; self.until(T["c1"] + .5)
        self.play(*[s.animate.set_opacity(.22) for k, s in enumerate(stacks) if k not in low], *[names[k].animate.set_color(GOLD) for k in low], run_time=.4)
        self.until(T["c2"] - .1); D, Z = ix("disturbed")[0], ix("dozing")[0]; self.play(*[s.animate.set_opacity(.22) for k, s in enumerate(stacks) if k != D], stacks[D].animate.set_opacity(1), *[names[k].animate.set_color("#AEB5C6") for k in low], run_time=.3)
        top = lambda k: f2 + PERSON[k][1] * h2; num = lambda w, k, x, y: (lambda g: g.move_to([x, y, 0]))(VGroup(words(w, 30, INK, "SEMIBOLD"), words(f"{PERSON[k][1]:.0f}", 30, GOLD, "SEMIBOLD")).arrange(RIGHT, buff=.16)); a = num("disturbed", D, X(D) - 1.05, top(D) + .24); self.play(FadeIn(a), run_time=.25); self.until(T["c2"] + 1.7); b = num("dozing", Z, X(Z) - .1, top(Z) + .27); self.play(stacks[Z].animate.set_opacity(1), FadeIn(b), run_time=.3); self.until(T["c2"] + 2.6); U = ix("pug-dog")[0]; e = num("pug-dog", U, X(U) + 1.48, top(U) - .2); self.play(stacks[U].animate.set_opacity(1), FadeIn(e), run_time=.3); self.until(T["c2"] + 5.0); self.play(*[s.animate.set_opacity(.95) for s in stacks], run_time=.5)
        # ---- the ferret on the same scale
        self.until(T["d1"] - .35); q, h3, fa, fb = .172, .122, .55, -2.85; Q = lambda k: -6.3 + q * k; N1 = VGroup(*[bricks(v, Q(k), fa, .135, h3, .02) for k, (_, v) in enumerate(PERSON)]); N2 = VGroup(*[bricks(v, Q(k), fb, .135, h3, .02) for k, (_, v) in enumerate(FERRET)])
        lines = VGroup(*[Line([-6.45, y - .03, 0], [6.5, y - .03, 0], stroke_width=2, color="#4A5268") for y in (fa, fb)]); la, lb = label("a person", 2.2, fa + 1.2, 32), label("our ferret story", -4.75, fb + 1.35, 32)
        self.play(*[FadeOut(o) for o in (a, b, e, names, cit)], *[Transform(s, t) for s, t in zip(stacks, N1)], ReplacementTransform(floor, lines[0]), FadeIn(lines[1]), run_time=.6); self.play(FadeIn(la), FadeIn(lb), run_time=.25)
        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * .15) for s in N2], lag_ratio=.05), run_time=2.0); L = VGroup(); k0 = len(joined([(t, 0) for t in g["tokens"][:12]])); m = 12
        for j in range(5): u, v = Q(k0 + m * j) - .06, Q(k0 + m * (j + 1) - 1) + .06; L.add(VGroup(Line([u, fb - .14, 0], [v, fb - .14, 0], stroke_width=2.5, color=DIM), label(f"lap {j + 1}", (u + v) / 2, fb - .46, 20, DIM)))
        self.play(FadeIn(L), run_time=.3); self.until(T["d1"] + 3.6); self.play(L[4].animate.set_color(GOLD), run_time=.4); w5 = label("less than one brick", 4.85, fb + .55, 25, GOLD); self.play(FadeIn(w5), run_time=.3)
        # ---- why people don't
        self.until(T["e1"] - .3); self.play(*[FadeOut(o) for o in (L, w5, la)], lb.animate.move_to([4.75, fb + .5, 0]), *[Transform(s, bricks(v, -6.1 + .339 * k, fa, .27, h3, .02)) for k, (s, (_, v)) in enumerate(zip(stacks, PERSON))], run_time=.6); pg = sheet(10.4, 1.25).move_to([0, -.72, 0]); qt = label("“people optimize against stating the obvious”", 0, -.84, 31, PENCIL); hl = highlight(qt); c2 = cite("Holtzman et al. 2020, p. 7"); self.play(FadeIn(pg, shift=UP * .2), FadeIn(qt, shift=UP * .2), FadeIn(c2), run_time=.5); self.until(T["e1"] + 1.6); self.add(pg, hl, qt); self.play(swipe(hl), run_time=.9)
        self.until(T["e2"] + 1.9); self.play(FadeOut(pg), FadeOut(qt), FadeOut(hl), FadeOut(c2), run_time=.35); run = [v <= 6 for _, v in PERSON]; rule = label("more than 6 bricks: tails", 0, -.55, 28); coins = VGroup(*[Circle(.125, stroke_color=INK if r else "#8791A8", stroke_width=2, fill_color="#EDEFF5" if r else "#1B1F2B", fill_opacity=1).move_to([-6.1 + .339 * k, .24, 0]) for k, r in enumerate(run)]); self.play(LaggedStart(*[FadeIn(c, scale=.5) for c in coins], lag_ratio=.03), run_time=.8)
        self.play(*[c.animate(rate_func=there_and_back).scale(1.4).set_stroke(GOLD, 4) for c, r in zip(coins, run) if not r], FadeIn(rule), run_time=1.0)
        # ---- all the other bars
        self.until(T["f1"] - .35); everything_out(self, t=.35); S = strip([*START, ""], 0, 2.95, 32); S.move_to([0, 2.95, 0]); O = opening_bars([-5.4 + 1.55 * k for k in range(4)], -2.55, 3.35 / .0411); VGroup(O[0][1:], O[1][1:], O[2][1:], O[3]).set_opacity(.16); O[0][0].set_fill(GOLD); self.play(FadeIn(S), FadeIn(O), FadeIn(tag("GPT-2 small, 2019")), run_time=.45)
        self.until(T["f2"] + 1.0); rest = [*O[0][1:], *O[1][1:], *O[3]]; self.play(O[0][0].animate.set_fill(INK), LaggedStart(*[r.animate.set_opacity(.95) for r in rest], lag_ratio=.02), O[2].animate.set_opacity(1), run_time=2.2)
        self.until(END - .1); print("animations:", self.renderer.num_plays)
