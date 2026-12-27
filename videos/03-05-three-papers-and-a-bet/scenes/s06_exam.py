"""3.5, scene 6: had it read the exam? Brown et al. 2020, sections 2.2 and 4 and Table C.1."""
from kit import *

T = dict(a1=0.5, a2=6.4, a3=14.7, b1=18.9, c1=29.1, c2=39.6, d1=44.6)
END = 49.6
MUSIC = [(0, .5), (6, .35), (15, .3), (19, .4), (27, .1), (29, .5), (36, .7), (40, .4), (45, .3)]
O = P["coqa_overlap_few_shot"]; N, DIRTY = O["all_count"], O["dirty_count"]; GX, GY = 137, 59
SPOT = [(13, 26), (20, 33), (15, 51), (21, 53), (17, 42)]


class Exam(S):
    T, sid = T, "s06"

    def construct(self):
        w = self.w
        def lit(m, L):
            c, r = np.meshgrid(np.arange(web.COLS), np.arange(web.ROWS)); d = ((c - m["sx"]) ** 2 * .62 + (r - m["sy"]) ** 2) / 14; return L * (.34 + .9 * np.exp(-d) * m["on"])
        W = Wall(extra=lit, zoom=2.1, level=0., sx=27., sy=14., on=0.); self.add(W); ci = cite_("Brown et al. 2020"); self.play(W.to("level", 1.), FadeIn(ci), run_time=.45); self.play(W.to("on", 1.), run_time=.6); self.play(W.to("sx", 52.), W.to("sy", 20.), run_time=self.left("a1", "exam", d=-.55), rate_func=smooth)
        def ex(x, y, k=1.): return VGroup(sheet(2.6, 3.3), label("EXAM", 0, 1.05, 34, PENCIL, "BOLD"), ink_lines(2., 3, .2).move_to([0, .55, 0]), typed(["Q:", "A:"], -1., -.35, 30, .6, "#7A5600", "BOLD")).scale(k).move_to([x, y, 0])
        self.on("a1", "exam", d=-.35); big = ex(0, 0, 1.55); self.play(FadeIn(big, scale=.3), W.to("on", .2), run_time=.5)
        # searching, and the bug
        self.until(T["a2"] - .1); sm = VGroup(*[ex(W.at(r, c)[0], W.at(r, c)[1], .30) for r, c in SPOT]); self.play(FadeOut(big, scale=.3), FadeIn(sm), W.to("on", 1.), W.to("sx", 20.), W.to("sy", 14.), run_time=.45); self.on("a2", "searched", d=-.1); hit = [0, 1, 3]
        for j in hit:
            r, c = SPOT[j]; self.play(W.to("sx", c), W.to("sy", r), run_time=.6); x = sm[j]; cr = VGroup(pen([x.get_corner(DL), x.get_corner(UR)], 7), pen([x.get_corner(UL), x.get_corner(DR)], 7)).set_z_index(25); self.play(Create(cr), run_time=.25); self.play(FadeOut(cr), FadeOut(x), run_time=.2)
        q = quote("a bug in the filtering caused us to ignore some overlaps", 2.35, 33, "ignore some overlaps"); q[1].set_opacity(0); self.on("a2", "bug", d=-.35); self.play(FadeIn(q[0]), FadeIn(q[2]), W.to("on", .3), run_time=.35); gl = VGroup(*[SurroundingRectangle(sm[j], color=WRONG, stroke_width=6, buff=.06) for j in (2, 4)]); self.on("a2", "ignore", d=-.1); mark(self, q, Create(gl), t=.6)
        q2 = quote("due to the cost of training it was not feasible to retrain the model", -2.55, 29, "not feasible"); q2[1].set_opacity(0); self.on("a3", "they", d=-.3); self.play(FadeIn(q2[0]), FadeIn(q2[2]), run_time=.35); mark(self, q2, t=.5)
        # every question of the reading test
        self.until(T["b1"] - .55); self.clear_all(t=.3); self.remove(*self.mobjects); rk = np.random.default_rng(9).permutation(N); red = rk < DIRTY; gx, gy = np.arange(N) % GX, np.arange(N) // GX; X, Y = (gx - (GX - 1) / 2) * .0935, ((GY - 1) / 2 - gy) * .078 + .55; ph = np.random.default_rng(3).uniform(0, 1, N); fall = np.random.default_rng(5).uniform(0, 1, N)
        slot = np.zeros(N, int); slot[np.argsort(np.where(red, 10 ** 6, gx * GY + gy), kind="stable")] = np.arange(N); CX = (slot // GY - (N - DIRTY) / GY / 2) * .096; CY = ((GY - 1) / 2 - slot % GY) * .078 + .55
        def field(m, c, v):
            e = ease(0, 1, np.clip(v["open"] * 1.35 - .35 * ph, 0, 1)); R = red & (rk < v["red"] * DIRTY); g = v["go"]; f = np.clip(g * 1.6 - .6 * fall, 0, 1) ** 2; k = ease(0, 1, v["pack"])
            x, y = X * e, .55 + (Y - .55) * e; x = np.where(red, x, x + (CX - x) * k); y = np.where(red, y - 9 * f, y + (CY - y) * k); s = .062
            for mask, col in ((~R, INK), (R, WRONG)):
                c.new_path(); [c.rectangle(a, b, s, s) for a, b in zip(x[mask], y[mask]) if b > -4.2]; ink(c, col, .92); c.fill()
        F = Painted(field, live=False, open=0., red=0., go=0., pack=0.); self.add(F); cb = cite_("Brown et al. 2020, Table C.1"); d0 = glow_dot(A(0, .55), .15, GOLD); self.add(d0); self.play(FadeIn(cb), FadeIn(d0, scale=2), run_time=.25); al = label("7,983 questions", 0, -2.75, 36, INK); self.play(FadeOut(d0), F.to("open", 1.), run_time=1.1, rate_func=smooth); self.play(FadeIn(al), run_time=.25)
        self.on("b1", "two", d=-.4); n1, n2 = label("5,107 share a run of words with its text", -2.3, -2.75, 31, WRONG), label("2,876 don't", 4.8, -2.75, 32, INK); self.play(F.to("red", 1., rate_func=linear), run_time=1.6); self.play(FadeOut(al), FadeIn(n1), FadeIn(n2), run_time=.35); self.on("b1", "so"); qm = plate("85?", 0, .55, 80, GOLD); self.play(FadeIn(qm, scale=.7), run_time=.4)
        # only the clean ones
        self.on("c1", "score", d=-.5); self.play(FadeOut(qm), run_time=.25); self.on("c1", "only", d=-.2); self.play(F.to("go", 1., rate_func=linear), FadeOut(n1), run_time=1.3); self.play(F.to("pack", 1.), n2.animate.move_to([0, -2.66, 0]), run_time=.9)
        self.on("c1", "86", d=-.8); self.play(F.to("_o", 0.), FadeOut(n2), run_time=.3); self.remove(F); H = 4.2; bar = lambda x, v, col: Rectangle(width=2.2, height=H * v / 100, stroke_width=0, fill_color=col, fill_opacity=1).move_to([x, -2.3 + H * v / 200, 0]); base = Line(A(-4.5, -2.3), A(4.5, -2.3), color=EDGE, stroke_width=3.5); b1, b2 = bar(-2.1, 86, GOLD), bar(2.1, 87.1, INK); t1, t2 = label("whole test", -2.1, -2.85, 32, INK), label("clean part", 2.1, -2.85, 32, INK); v1, v2 = label("86", -2.1, 1.5, 54, GOLD, "BOLD"), label("87", 2.1, 1.54, 54, INK, "BOLD")
        self.play(FadeIn(base), FadeIn(t1), FadeIn(t2), GrowFromEdge(b1, DOWN), run_time=.45); self.play(FadeIn(v1), run_time=.2); self.on("c1", "87", d=-.45); self.play(GrowFromEdge(b2, DOWN), run_time=.45); self.play(FadeIn(v2), run_time=.2); self.on("c1", "cheated", d=-.5); ok = polyline([(5.0, -.2), (5.4, -.65), (6.2, .5)], GOLD, 14); self.play(Create(ok), run_time=.4)
        # stories, not answers
        self.until(T["c2"] - .2); self.clear_all(t=.3); cc = cite_("Brown et al. 2020, section 4"); G = VGroup(*[VGroup(sheet(3.6, 4.6), ink_lines(2.8, 9, .24).move_to([0, .95, 0]), typed(["Q:  ...?", "A:"], -1.4, -.95, 34, .72, "#7A5600", "BOLD")).move_to([x, .35, 0]) for x in (-4.4, 0, 4.4)]); self.play(LaggedStart(*[FadeIn(g, shift=UP * .4) for g in G], lag_ratio=.25), FadeIn(cc), run_time=.8); self.on("c2", "stories", d=-.3); hs = VGroup(*[Rectangle(width=3.1, height=2.3, stroke_color=WRONG, stroke_width=5, fill_color=WRONG, fill_opacity=.16).move_to(g[1]) for g in G]); fd = label("found in its text", 0, -2.75, 34, WRONG); self.play(LaggedStart(*[FadeIn(h) for h in hs], lag_ratio=.15), FadeIn(fd), run_time=.5)
        self.on("c2", "not", d=-.1); bs = VGroup(*[blank(g.get_center()[0] + .35, -1.20, 1.9, .58) for g in G]); self.play(LaggedStart(*[FadeIn(b, scale=.8) for b in bs], lag_ratio=.12), run_time=.5)
        # two asterisks
        self.until(T["d1"] - .15); self.clear_all(t=.3); H = 4.3; Y0 = -1.95; B = lambda x, v, col: Rectangle(width=1.65, height=H * v / 100, stroke_width=0, fill_color=col, fill_opacity=1).move_to([x, Y0 + H * v / 200, 0]); one, two, st = VGroup(), VGroup(), VGroup(); base = VGroup()
        for x, n, u, v in ((-3.4, "everyday physics", 82.3, 79.3), (3.4, "pronouns", 88.6, 86.2)):
            nm = label(n, x, -3.12, 36, INK, "BOLD"); base.add(Line(A(x - 2.4, Y0), A(x + 2.4, Y0), color=EDGE, stroke_width=3.5), nm); xs = x - 1.05, x + 1.05; top = lambda q: Y0 + H * q / 100
            one.add(VGroup(B(xs[0], u, GOLD), label(f"{u}", xs[0], top(u) + .16, 40, GOLD, "BOLD"), label("whole test", xs[0], Y0 - .42, 26, SOFT))); two.add(VGroup(B(xs[1], v, INK), label(f"{v}", xs[1], top(v) + .16, 40, INK, "BOLD"), label("clean part", xs[1], Y0 - .42, 26, SOFT), DashedLine(A(xs[1] - .82, top(u)), A(xs[1] + .82, top(u)), color=WRONG, stroke_width=5, dash_length=.1))); st.add(label("*", nm.get_right()[0] + .28, -3.12, 60, WRONG, "BOLD"))
        [q[1].shift(UP * (H * (a - b) / 100)) for q, a, b in zip(two, (82.3, 88.6), (79.3, 86.2))]
        cd = cite_("Brown et al. 2020, Table C.1 and section 4"); self.play(FadeIn(base), *[GrowFromEdge(q[0], DOWN) for q in one], *[FadeIn(q[1:]) for q in one], FadeIn(cd), run_time=.45); self.on("d1", "drop", d=-.45); self.play(*[GrowFromEdge(q[0], DOWN) for q in two], *[FadeIn(q[1:]) for q in two], run_time=.6); self.on("d1", "asterisk", d=-.3); self.play(LaggedStart(*[FadeIn(s, scale=2.5) for s in st], lag_ratio=.4), run_time=.6); self.close(END)
