"""3.5, scene 1: one number in four thousand. After Radford, Jozefowicz & Sutskever 2017. The needle's path over single words is an illustration."""
from kit import *

T = dict(a1=0.6, b1=12.0, c1=21.7, d1=32.7, e1=40.8, f1=52.0, f2=59.8)
END = 68.4
MUSIC = [(0, .4), (12, .5), (18, .3), (22, .6), (33, .55), (41, .4), (52, .6), (60, .8), (66, .7)]


class Number(S):
    T, sid = T, "s01"

    def typing(self, s, y, t0, t1, size=34, wide=52):
        """Letters appear one by one, with the empty place for the next one in front."""
        ls, line = [], ""
        for w in s.split():
            if len(line) + len(w) > wide: ls.append(line); line = ""
            line = (line + " " + w).strip()
        g = typed(ls + [line], -5.6, y, size, .62); L = [c for row in g for c in row]; n = len(L); cur = RoundedRectangle(width=.30, height=.48, corner_radius=.06, stroke_color=GOLD, stroke_width=3.5, fill_color="#2A2618", fill_opacity=1); v = ValueTracker(0)
        def show(m):
            k = int(v.get_value() * n + 1e-6)
            for i, c in enumerate(L): c.set_opacity(1. if i < k else 0.)
            q = L[min(k, n - 1)]; row = next(j for j, r in enumerate(g) if q in r.submobjects); cur.move_to([(q.get_left()[0] if k < n else q.get_right()[0] + .12) + .13, y - .62 * row + .12, 0])
        g.add_updater(show); show(g); return g, cur, v

    def construct(self):
        w = self.w; f = Cells(y=-1.45, case=0., _o=0.); ci = cite_("Radford, Jozefowicz & Sutskever 2017")
        g, cur, v = self.typing("I found this to be a charming adaptation, very lively and full of fun.", 2.25, 0, 0, 40, 38); self.add(f, cur, g); self.play(f.to("_o", 1.), FadeIn(ci), v.animate.set_value(.12), run_time=.45)
        n = label("82,000,000 reviews", 0, .62, 34, GOLD, "BOLD"); self.play(v.animate(rate_func=linear).set_value(.45), run_time=self.left("a1", "82")); self.play(FadeIn(n, scale=.9), v.animate(rate_func=linear).set_value(.52), run_time=.5); self.play(v.animate(rate_func=linear).set_value(1.), run_time=self.left("a1", "exercise", d=.4))
        # the suitcase
        self.on("b1", "network", d=-.3); g.clear_updaters(); self.play(FadeOut(g), FadeOut(cur), FadeOut(n), f.to("y", -.25), run_time=.6); self.on("b1", "suitcase", d=-.3); self.play(f.to("case", 1.), run_time=.6)
        n = label("4,096 numbers", 0, 2.72, 40, INK, "BOLD"); self.on("b1", "4"); self.play(FadeIn(n), run_time=.4); self.on("b1", "looked"); self.play(FadeOut(n), f.to("zoom", 2.6), f.to("cx", -2.2), f.to("cy", .5), run_time=1.2, rate_func=smooth); self.play(f.to("cx", HX), f.to("cy", HY), f.to("zoom", 8.), f.to("y", 0.), run_time=self.left("b1", "one", d=.1)); self.play(f.to("gold", 1.), f.to("dim", .55), run_time=.5); f.time_ = 0
        self.play(f.to("value", 1.), run_time=.35); self.play(f.to("value", .15), run_time=.35); self.play(f.to("value", 1.), run_time=.3); self.play(f.to("value", .3), run_time=.3)
        # the needle over two reviews
        self.until(T["c1"] - .35); self.play(f.to("zoom", 1.), f.to("_o", 0.), run_time=.45); self.remove(f)
        y0 = .15; mid = DashedLine(A(-6.2, y0), A(6.2, y0), color=EDGE, stroke_width=2.5); hi, lo = left(label("happy", 0, y0 + 1.35, 26, SOFT), -6.4), left(label("angry", 0, y0 - 1.65, 26, SOFT), -6.4)
        up = typed(["a charming adaptation, very lively and full of fun"], 0, 2.55, 37)[0]; up.move_to([.3, up.get_center()[1], 0]); dn = typed(["going to this movie was a waste of my time"], 0, 2.55, 37)[0]; dn.move_to([.3, dn.get_center()[1], 0]); tg = tag("illustration, after Figure 4")
        def path(ys, t): xs = np.linspace(t.get_left()[0], t.get_right()[0], len(ys)); return through(list(xs), [y0 + 1.25 * q for q in ys], GOLD, 8)
        pu, pd = path([0, .05, .55, .6, .62, .85, .82, .95, 1.0], up), path([0, .02, .0, -.05, -.1, -.35, -.75, -.9, -1.0], dn)
        self.play(FadeIn(mid), FadeIn(hi), FadeIn(lo), FadeIn(up), FadeIn(tg), run_time=.3); d = glow_dot(pu.get_start(), .13, GOLD); self.add(d); self.play(Create(pu, rate_func=linear), MoveAlongPath(d, pu, rate_func=linear), run_time=self.left("c1", "and", d=-.2))
        self.play(FadeOut(up), FadeOut(pu), FadeOut(d), FadeIn(dn), run_time=.25); d = glow_dot(pd.get_start(), .13, GOLD); self.add(d); self.play(Create(pd, rate_func=linear), MoveAlongPath(d, pd, rate_func=linear), run_time=1.5)
        # a hundred film reviews
        self.on("c1", "on"); self.play(FadeOut(VGroup(mid, hi, lo, dn, pd, d, tg)), run_time=.35); r = np.random.default_rng(8); good = r.permutation([1] * 50 + [0] * 50); wrong = set(r.permutation(100)[:8].tolist())
        cards = VGroup(*[RoundedRectangle(width=.34, height=.42, corner_radius=.05, stroke_width=0, fill_color=PAPER, fill_opacity=1).move_to([(k % 20 - 9.5) * .52, 1.75 - (k // 20) * .62, 0]) for k in range(100)]); self.play(LaggedStart(*[FadeIn(q, scale=.6) for q in cards], lag_ratio=.02), run_time=1.3)
        nl, nr = label("bad", -3.3, -3.42, 32, INK), label("good", 3.3, -3.42, 32, INK); ga = Line(A(0, 2.7), A(0, -3.3), color=GOLD, stroke_width=7); self.on("c1", "one"); self.play(Create(ga), FadeIn(nl), FadeIn(nr), run_time=.6); cnt = [0, 0]; an = []
        for k in range(100):
            side = int(good[k]) ^ (k in wrong); j = cnt[side]; cnt[side] += 1; q = cards[k]; an.append(q.animate.move_to([(1 if side else -1) * (3.3 + (j % 10 - 4.5) * .52), 1.75 - (j // 10) * .72, 0]).set_fill(WRONG if k in wrong else INK))
        self.on("c1", "sort", d=-.1); self.play(LaggedStart(*an, lag_ratio=.012), run_time=1.5); big = plate("92 of 100", 0, -2.6, 44, GOLD); self.on("c1", "92"); self.play(FadeIn(big, scale=.9), run_time=.35); ci2 = cite_("film reviews, Radford et al. 2017"); self.play(FadeOut(ci), FadeIn(ci2), run_time=.3)
        # taking hold of it
        self.until(T["d1"] - .4); self.play(FadeOut(VGroup(cards, nl, nr, ga, big, ci2)), run_time=.35); rail = VGroup(RoundedRectangle(width=.34, height=5.2, corner_radius=.17, stroke_color=EDGE, stroke_width=2.5, fill_color="#1D2230", fill_opacity=1).move_to([-4.6, 0, 0]), label("happy", -4.6, 2.86, 28, SOFT), label("angry", -4.6, -3.14, 28, SOFT)); kb = VGroup(glow_dot(A(-4.6, 0), .30, GOLD), Circle(.36, stroke_color=INK, stroke_width=4).move_to([-4.6, 0, 0])); ci = cite_("Radford et al. 2017, Table 5")
        self.play(FadeIn(rail), FadeIn(kb), FadeIn(ci), run_time=.35); self.on("d1", "take"); self.play(kb.animate.shift(UP * .5), run_time=.35); self.play(kb.animate.shift(DOWN * .9), run_time=.4); self.on("d1", "number"); self.play(kb.animate.move_to([-4.6, 2.2, 0], coor_mask=[0, 1, 0]), run_time=.5)
        a, b = paper(["Best hammock ever!"], 1.4, 1.55, 7.4, 48, h=1.7), paper(["They didn't fit either."], 1.4, -1.55, 7.4, 48, h=1.7)
        def write(p, t): p[1][0].set_opacity(0); self.play(FadeIn(p[0]), run_time=.25); p[1][0].set_opacity(1); self.play(LaggedStart(*[FadeIn(q, run_time=.08) for q in p[1][0]], lag_ratio=.9), run_time=t)
        self.on("d1", "best", d=-.35); write(a, 1.1); self.on("d1", "held", 2, d=-.1); self.play(kb.animate.move_to([-4.6, -2.2, 0], coor_mask=[0, 1, 0]), a.animate.set_opacity(.35), run_time=.5); self.on("d1", "they", 2, d=-.4); write(b, .9)
        # why
        self.until(T["e1"] - .3); self.play(FadeOut(VGroup(rail, kb, a, b, ci)), run_time=.3); f = Cells(y=0., case=1., gold=1., dim=.5, _o=0.); self.add(f); self.play(f.to("_o", 1.), run_time=.45); tk = VGroup(*[plate(s, x, 2.75, 34) for s, x in (("reviews", -3.4), ("letters", 0), ("mood", 3.4))]); self.on("e1", "reviews"); self.play(FadeIn(tk[0]), run_time=.3); self.play(FadeIn(tk[1]), run_time=.3); self.on("e1", "nobody"); tk[2][1].set_color(GOLD); self.play(FadeIn(tk[2]), run_time=.3); self.on("e1", "never" if False else "told"); st = pen([(2.4, 2.6), (3.4, 2.78), (4.5, 2.95)], 7).set_z_index(25); no = label("never mentioned", 3.4, 2.02, 26, WRONG); self.play(Create(st), FadeIn(no), run_time=.5)
        self.on("e1", "if", d=-.35); self.play(f.to("_o", 0.), FadeOut(tk), FadeOut(st), FadeOut(no), run_time=.4); self.remove(f)
        row = left(label("This blender is", 0, -.12, 46, INK), -6.2); bl = blank(-.3, .03, 1.7, .95); tg = tag(); self.play(FadeIn(row), FadeIn(bl), FadeIn(tg), run_time=.4)
        U = VGroup(*[tile(s, 4.6, y, INK, 34) for s, y in (("wonderful", 2.75), ("perfect", 1.85), ("so quiet", .95))]); D_ = VGroup(*[tile(s, 4.6, y, INK, 34) for s, y in (("useless", -.95), ("broken", -1.85), ("going back", -2.75))]); lu, ld = [VGroup(*[Line(bl.get_right() + RIGHT * .1, q.get_left() + LEFT * .1, color=SOFT, stroke_width=3) for q in G]) for G in (U, D_)]
        self.on("e1", "goes"); self.play(LaggedStart(*[AnimationGroup(Create(l), FadeIn(q)) for l, q in zip([*lu, *ld], [*U, *D_])], lag_ratio=.12), run_time=1.0); self.on("e1", "whether"); mood = plate("angry?", -.3, 1.35, 34, GOLD); self.play(FadeIn(mood), run_time=.3); self.on("e1", "angry", d=-.2); self.play(U.animate.set_opacity(.18), lu.animate.set_opacity(.15), *[q[0].animate.set_stroke(GOLD, 4) for q in D_], ld.animate.set_color(GOLD), run_time=.45)
        # the question
        self.until(T["f1"] - .35); self.play(FadeOut(VGroup(U, D_, lu, ld, mood, tg, row)), bl.animate.move_to(ORIGIN).scale(2.6), run_time=.6); names = ["spelling", "grammar", "facts", "French", "moods", "stories", "sums", "jokes"]; an = [2.75, 2.1, 1.0, .35, -.4, -1.05, -2.1, -2.75]; T_ = VGroup(*[tile(s, 4.7 * np.cos(a), 2.7 * np.sin(a), SOFT, 32) for s, a in zip(names, an)])
        self.play(LaggedStart(*[FadeIn(q, shift=-.6 * q.get_center() / np.linalg.norm(q.get_center())) for q in T_], lag_ratio=.2), run_time=2.4); self.on("f1", "enough", d=-.3); self.play(bl.animate(rate_func=there_and_back).scale(1.15), T_.animate.set_opacity(.35), run_time=.7)
        # three papers
        self.until(T["f2"] - .15); self.play(FadeOut(T_), FadeOut(bl), run_time=.3); pages = VGroup()
        for x, nme, yr, k in ((-4.4, "GPT-1", "2018", 0), (0, "GPT-2", "2019", 1), (4.4, "GPT-3", "2020", 2)):
            s = sheet(3.5, 4.5).move_to([x, .55, 0]); L = ink_lines(2.8, 4, .2).move_to([x, 1.45, 0]); bx = VGroup(Line(A(x - 1.3, -1.35), A(x + 1.3, -1.35), color=PENCIL, stroke_width=3), Line(A(x - 1.3, -1.35), A(x - 1.3, .75), color=PENCIL, stroke_width=3)); pages.add(VGroup(s, label(nme, x, 2.2, 32, PENCIL, "BOLD"), L, bx, label(yr, x, -2.25, 30, SOFT)))
        self.play(LaggedStart(*[FadeIn(p, shift=UP * .5) for p in pages], lag_ratio=.45), run_time=1.5); ls = VGroup(*[through([x - 1.25, x - .6, x + .1], [-1.2, -1.0 + .1 * k, -.6 + .15 * k], "#9A6B00", 8) for k, x in enumerate((-4.4, 0, 4.4))]); self.on("f2", "line"); self.play(*[Create(l) for l in ls], run_time=.7); q = VGroup(*[words("?", 60, "#9A6B00", "BOLD").move_to([x + .8, .15, 0]) for x in (-4.4, 0, 4.4)]); self.on("f2", "say", d=-.1); self.play(LaggedStart(*[FadeIn(z, scale=.5) for z in q], lag_ratio=.3), run_time=.7)
        ti = label("Three Papers and a Bet", 0, -3.35, 46, INK, "BOLD"); self.on("f2", "goes", d=.3); self.play(FadeIn(ti), run_time=.4); self.close(END)
