"""9.3, scene 3: the laziest reader gives every text the same dot."""
from kit import *

T = dict(a1=0.6, a2=7.2, b1=17.5, c1=24.1, c2=28.4, d1=38.4)
END = 42.4
MUSIC = [(0, .35), (15, .45), (22, 0), (25.5, .95), (31, .5), (40, .2)]
R0 = np.load(DATA / "race.npz"); QA, PA = R0["q0"] * [2.35, 1.15] + [0, -.35], R0["p0"] * [2.35, 1.15] + [0, -.35]
near = lambda x, y: DOTS[int(np.argmin(np.hypot(*(DOTS - [x, y]).T)))]


class Collapse(S):
    T, sid = T, "s03_collapse"
    def construct(self):
        R, K, H = DOTS[GOT], near(-2.3, .75), near(-1.55, -1.35); wrong = (K + H) / 2 + [.15, .0]
        def extra(m, c, v):
            t = m.time; o = v["named"]
            for p in (R, K, H):
                X, Y, _ = m.at(*p); glow(c, X, Y, .6, "#DDE6FF", .7 * o); disc(c, X, Y, .12, INK, o)
            if v["prs"] > .01:
                f = clip(v["fall"] * 1.3 - .25); e = f * f * (3 - 2 * f); an = .9 * f; rot = np.array([[np.cos(an), np.sin(an)], [-np.sin(an), np.cos(an)]]); s_ = v["prs"]
                for i in range(8):
                    q, p = QA[i] @ rot * (1 - e), PA[i] @ rot * (1 - e); sh = .16 * v["pull"] * (.6 + .4 * np.sin(3.1 * t + i)); q, p = q + (p - q) * sh, p + (q - p) * sh; b = clip(s_ * 3 - .22 * i); g = clip(s_ * 3 - .22 * i - .5)
                    if e < .97: stroke(c, [q, q + (p - q) * g], .16, GOLD, .16 * b); stroke(c, [q, q + (p - q) * g], .05, GOLD, .9 * b); glow(c, *q, .62, GOLD, .7 * b); disc(c, *q, .15, "#FFF0B0", b); glow(c, *p, .5, "#DDE6FF", .5 * g); disc(c, *p, .15, INK, g)
        W = Space(extra=extra, a=0., cx=.8, dist=8.4, q=1., named=0., prs=0., pull=0.); self.add(W); lab = lambda s, p, dx, dy=.62: plate(s, W.at(*p)[0] + dx, W.at(*p)[1] + dy, 40, INK, EDGE); n = [lab("Refunds", R, .65), lab("Parking", K, .6, -.65), lab("Opening hours", H, -.2, -.65)]
        self.play(W.to("a", 1), W.to("named", 1), *[FadeIn(x) for x in n], run_time=.45); self.on("a1", "learned", d=-.3); gx = VGroup(*[plate(s, x, 3.05, 42, INK, EDGE) for s, x in (("The shop is open from", -2.55), ("to six.", 3.75))]); gap = RoundedRectangle(width=1.7, height=1.16, corner_radius=.14, stroke_color=GOLD, stroke_width=5, fill_color=PANEL, fill_opacity=.96).move_to([1.72, 3.05, 0]).set_z_index(20); nine = label("nine", 1.72, 2.9, 42, GOLD, "BOLD").set_z_index(22)
        self.play(FadeIn(gx), FadeIn(gap), run_time=.35); self.on("a1", "blanks", d=0.); self.play(FadeIn(nine, scale=1.4), run_time=.35); self.on("a1", "nobody", d=0.); self.play(FadeOut(gx), FadeOut(gap), FadeOut(nine), run_time=.35)
        self.play(W.to("qh", 1.2), run_time=.5); self.play(W.to("qx", wrong[0], rate_func=rate_functions.ease_in_out_sine), W.to("qy", wrong[1], rate_func=rate_functions.ease_in_out_sine), run_time=1.5); self.play(W.to("qh", 0, rate_func=rate_functions.ease_in_quad), run_time=.45)
        # ---- pairs and the natural rule
        self.on("a2", "examples", d=-1.0); self.play(*[FadeOut(x) for x in n], W.to("named", 0), W.to("q", 0), *W.many(cx=0, dist=16, dots=.30), run_time=.8); il = tag(); k = VGroup(Dot([-2.55, -3.62, 0], .11, color=GOLD), label("question", -1.55, -3.73, 28, GOLD), Dot([.35, -3.62, 0], .11, color=INK), label("its answer", 1.45, -3.73, 28, INK)).set_z_index(24); kb = BackgroundRectangle(k, color=BG, fill_opacity=.8, buff=.12).set_z_index(23); self.play(W.to("prs", 1, rate_func=linear), FadeIn(kb), FadeIn(k), FadeIn(il), run_time=1.4)
        self.on("a2", "natural", d=-.1); rule = plate("Rule: make every thread shorter", 0, 3.1, 52, GOLD); self.play(FadeIn(rule, shift=DOWN * .3), run_time=.4); self.on("a2", "pull", d=-.1); self.play(W.to("pull", 1), run_time=1.0)
        self.on("b1", "laziest", d=0.); q = VGroup(Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=.6).set_z_index(19), big("?", 0, -.6, 300, GOLD)); self.play(FadeIn(q), run_time=.4)
        # ---- everything falls into one point
        self.until(self.T["c1"] - .35); self.play(FadeOut(q), FadeOut(rule), FadeOut(k), FadeOut(kb), FadeOut(il), W.to("dots", 1), run_time=.35); self.play(W.to("fall", 1, rate_func=linear), run_time=3.2); self.remove(W); W.set(prs=0.)
        names = [("a question", -4.3, 1.15, "question"), ("its answer", 4.3, 1.15, "answer"), ("parking rules", -4.05, -1.75, "parking"), ("opening hours", 4.05, -1.75, "opening")]; shown = [ValueTracker(0) for _ in names]
        def point(m, c, v):
            t = m.time; j = .04 * np.sin(2.1 * t); glow(c, 0, 0, 4.2 + 4 * j, WARM, .55); glow(c, 0, 0, 1.7 + j, "#FFFFFF", .9)
            for (s, x, y, _), a in zip(names, shown): a = a.get_value(); d = np.array([x, y]) * .80; stroke(c, [d, d * (1 - .87 * a)], .05, INK, .9 * a)
            disc(c, 0, 0, .20, "#FFFFFF")
        P = Painted(point); self.add(P); s = src("Seen in practice, with pictures: Chen & He 2020"); self.play(FadeIn(s), run_time=.3); pl = VGroup()
        for (n_, x, y, w), a in zip(names, shown): self.on("c2", w, d=-.2); p = plate(n_, x, y + (.35 if y > 0 else -.35), 54, INK, EDGE); pl.add(p); self.play(FadeIn(p), a.animate.set_value(1), run_time=.35)
        self.on("c2", "rule", d=-.1); rule = plate("Rule: make every thread shorter", 0, 3.1, 52, GOLD); ok = big("length 0", 0, -1.1, 46, GOLD); self.play(FadeIn(rule), run_time=.3); self.play(FadeIn(ok, scale=1.2), run_time=.3); self.on("c2", "worthless", d=-.2); self.play(*[x[0].animate.set_stroke(WRONG, 5) for x in pl], ok.animate.set_opacity(.0), run_time=.45); self.remove(ok)
        # ---- the empty half of the rule
        self.until(self.T["d1"] - .3); self.play(FadeOut(pl), FadeOut(s), *[a.animate.set_value(0) for a in shown], run_time=.35); r1 = plate("1.  Pull every pair together", 0, 2.2, 66, GOLD); slot = DashedVMobject(RoundedRectangle(width=r1.width, height=2.3, corner_radius=.14, stroke_color=INK, stroke_width=7), 60).move_to([0, -2.2, 0]).set_z_index(20); tw = label("2.  ?", 0, -2.72, 120, INK, "BOLD").set_z_index(22)
        self.play(ReplacementTransform(rule, r1), run_time=.4); self.play(Create(slot), FadeIn(tw), run_time=.6); self.close(END)
