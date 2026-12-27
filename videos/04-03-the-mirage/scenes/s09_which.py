"""4.3, scene 9: the networks or the ruler? Two questions to keep, and the next video."""
from kit import *

T = dict(a1=0.3, b1=12.4, c1=24.2, c2=33.1)
END = 42.3
MUSIC = [(0, .4), (5, .5), (12, .6), (22, .8), (25, .3), (31, .5), (34, .5), (38, .9), (44, .9)]
_r = np.random.default_rng(8); LAZY = _r.uniform(0, 1, (12, 7, 6, 6))
U = np.linspace(0, 1, 120); JUMP = 1 / (1 + np.exp(-(U - .62) * 34)); CALM = .12 + .74 * (1 - np.exp(-U * 3.2))


def chips(m, c, v):
    """Row after row of chips. Most of their cells are dark at any moment."""
    on = v["on"]; t = m.time
    for i in range(12):
        for j in range(7):
            a = float(np.clip(on * 20 - i - j, 0, 1)); x, y = -6.55 + 1.19 * i, -3.45 + 1.15 * j
            if a < .01: continue
            rect(c, x - .5, y - .5, 1.0, 1.0, "#1B1F2B", a); c.rectangle(x - .5, y - .5, 1.0, 1.0); ink(c, "#4A5268", a); c.set_line_width(.025); c.stroke()
            for p in range(6):
                for q in range(6):
                    s = np.sin(2.2 * t + 40 * LAZY[i, j, p, q]); b = v["busy"] * ease(.72, .98, s) + (1 - v["busy"]) * .95; rect(c, x - .43 + .147 * p, y - .43 + .147 * q, .115, .115, "#2D3344", a); rect(c, x - .43 + .147 * p, y - .43 + .147 * q, .115, .115, GOLD, a * b)


class Which(VoiceScene):
    T, sid = T, "s09_which"
    def construct(self):
        # ---- the networks or the ruler?
        def axes(c, w, h): return VGroup(Line([c[0] - w / 2, c[1] - h / 2, 0], [c[0] + w / 2, c[1] - h / 2, 0], color=DIM, stroke_width=1.8), Line([c[0] - w / 2, c[1] - h / 2, 0], [c[0] - w / 2, c[1] + h / 2, 0], color=DIM, stroke_width=1.8))
        W, H = 4.15, 4.7; at = lambda k: np.array([(k - 1) * 4.62, .05]); lx = (LX - LX[0]) / (LX[-1] - LX[0]); q = np.linspace(0, 1, 140)
        def own(c, w, h, m): v = WHOLE + (DIGIT - WHOLE) * m; col = interpolate_color(ManimColor(GOLD), ManimColor(INK), m); f = PchipInterpolator(lx, v); X = lambda a: c[0] + (a * .92 - .46) * w; Y = lambda b: c[1] + (b * .95 - .5) * h; return VGroup(polyline(np.column_stack([X(q), Y(f(q))]), col, 5), *[glow_dot([X(a), Y(b), 0], .055, col) for a, b in zip(lx, v)])
        c0 = np.array([0, .2]); ax = axes(c0, 9.6, 4.9); g = own(c0, 9.6, 4.9, 0); self.until(.02); self.play(FadeIn(ax), FadeIn(g), run_time=.4)
        wn, wr = words("the networks?", 50, GOLD, "SEMIBOLD").move_to([-2.4, 2.0, 0]), words("or the ruler?", 50, INK, "SEMIBOLD").move_to([-2.4, 1.15, 0]); self.on("a1", "networks"); self.play(FadeIn(wn), run_time=.35); self.on("a1", "ruler", d=-.2); self.play(FadeIn(wr), run_time=.35)
        self.on("a1", "for", d=.1); ghost = own(c0, 9.6, 4.9, 0)[0].set_stroke(width=2, opacity=.35); self.add(ghost, g); self.play(Transform(g, own(c0, 9.6, 4.9, 1)), FadeOut(wn), FadeOut(wr), run_time=1.1); small = VGroup(axes(at(0), W, H), own(at(0), W, H, 0)[0].set_stroke(width=2, opacity=.35), own(at(0), W, H, 1)); t0 = VGroup(label("our fifty digits", at(0)[0], 2.72, 40), label("it was the ruler", at(0)[0], -3.0, 38, GOLD))
        self.on("a1", "ruler", 1, d=-.4); self.play(ReplacementTransform(ax, small[0]), ReplacementTransform(ghost, small[1]), ReplacementTransform(g, small[2]), FadeIn(t0), run_time=.8)
        d = FIG["mirage_fig3_addition"]; l = np.log10(d["params"]); xs = at(1)[0] + ((l - l[0]) / (l[-1] - l[0]) * .84 - .42) * W; Y = lambda b: at(1)[1] + (np.asarray(b) * .95 - .5) * H; ac = np.array(d["accuracy"]); ed = 1 - np.array(d["edits"]) / 6
        g1 = VGroup(polyline(list(zip(xs, Y(ac))), GOLD, 2.5, stroke_opacity=.45), polyline(list(zip(xs, Y(ed))), INK, 5), *[glow_dot([x, y, 0], .075, INK) for x, y in zip(xs, Y(ed))]); t1 = VGroup(label("GPT-3’s sums", at(1)[0], 2.72, 40), label("it hid progress", at(1)[0], -3.0, 38, GOLD))
        self.on("a1", "gpt", d=-.2); self.play(FadeIn(axes(at(1), W, H)), FadeIn(g1), FadeIn(t1[0]), run_time=.6); self.on("a1", "hidden", d=-.1); self.play(FadeIn(t1[1]), LaggedStart(*[Indicate(o, 1.5, INK) for o in g1[2:5]], lag_ratio=.25), run_time=1.1)
        p2 = [VMobject(stroke_width=0, fill_color=c, fill_opacity=.9) for c in (INK, "#C39BFF", "#5FC8BE")]; Xd = lambda s: at(2)[0] + W / 2 - (s - 1.72) / 1.08 * W; Yd = lambda b: at(2)[1] - H / 2 + (b - .2) / .4 * H
        for s, b, n in FIG["du_fig4_mmlu"][1]["points"]: p2[["1.5B", "6B", "32B"].index(n)].append_points(Circle(.045).shift([Xd(s), Yd(b), 0]).points)
        th = DashedLine([Xd(2.2), at(2)[1] - H / 2, 0], [Xd(2.2), at(2)[1] + H / 2, 0], color=GOLD, stroke_width=3, dash_length=.1); t2 = VGroup(label("hard exams", at(2)[0], 2.72, 40), label("threshold stays", at(2)[0], -3.0, 38, GOLD)); src = cite("Schaeffer et al. 2023, Fig. 3; Du et al. 2024, Fig. 4")
        self.on("a1", "some", d=-.2); self.play(FadeIn(axes(at(2), W, H)), FadeIn(VGroup(*p2)), FadeIn(t2[0]), FadeIn(src), run_time=.6); self.on("a1", "stay", d=-.1); self.play(Create(th), FadeIn(t2[1]), run_time=.6)

        # ---- the two questions
        P = lambda v, c, w=5.4, h=3.1: np.column_stack([c[0] + (U - .5) * w, c[1] + (v - .5) * h]); L, R_ = np.array([-3.45, .8]), np.array([3.45, .8])
        box = lambda x: RoundedRectangle(width=6.65, height=6.9, corner_radius=.22, stroke_color=EDGE, stroke_width=2, fill_color=PANEL, fill_opacity=.6).move_to([x, 0, 0]); a, b = polyline(P(CALM, L), INK, 5), polyline(P(JUMP, R_), GOLD, 5); h1, h2 = label("a harsh ruler creates a jump", L[0], 2.8, 34, GOLD), label("an average hides one", R_[0], 2.8, 34, INK)
        self.on("b1", d=-.3); self.swap(box(-3.45), axes(L, 5.6, 3.3), a, tag(), t=.5); self.on("b1", "create", d=-.3); self.add(polyline(P(CALM, L), INK, 2, stroke_opacity=.35), a); self.play(Transform(a, polyline(P(JUMP, L), GOLD, 6)), FadeIn(h1), run_time=1.0)
        self.on("b1", "an", d=-.2); self.play(FadeIn(box(3.45)), FadeIn(axes(R_, 5.6, 3.3)), FadeIn(b), run_time=.4); self.on("b1", "hide", d=-.2); self.add(polyline(P(JUMP, R_), GOLD, 2, stroke_opacity=.4), b); self.play(Transform(b, polyline(P(CALM, R_), INK, 6)), FadeIn(h2), run_time=1.0)
        q1 = VGroup(label("What does", L[0], -1.85, 50, INK, "BOLD"), label("the ruler reward?", L[0], -2.75, 50, INK, "BOLD")); q2 = VGroup(label("What has", R_[0], -1.85, 50, INK, "BOLD"), label("been averaged?", R_[0], -2.75, 50, INK, "BOLD")); self.on("b1", "ask"); self.play(FadeIn(q1, shift=UP * .15), run_time=.5); self.on("b1", "ask", 1); self.play(FadeIn(q2, shift=UP * .15), run_time=.5)

        # ---- the line can be forecast, the abilities can't
        S = Painted(road, n=8., ring=0., land=0.); ly = plate("average surprise", 3.5, 2.85, 40, GOLD, GOLD); lx_ = label("bigger models, more text", 0, -3.5, 36, SOFT); self.on("c1", d=-.3); self.swap(S, ly, lx_, tag(), t=.5); self.on("c1", "surprise", d=-.2); self.play(S.to("ring", 1.), run_time=.5); self.on("c1", "before", d=.1); self.play(S.to("land", 1.), run_time=.6, rate_func=rate_functions.ease_in_quad)
        lamps = VGroup(*[VGroup(RoundedRectangle(width=1.5, height=.95, corner_radius=.14, stroke_color=INK, stroke_width=2.5, fill_color=PANEL, fill_opacity=.95), words("?", 52, INK, "BOLD")).move_to([-4.3 + 1.75 * k, -2.05, 0]) for k in range(4)]); ab = plate("its abilities", -3.2, -.85, 42, INK); self.on("c1", "abilities", d=-.8); self.play(FadeIn(ab), LaggedStart(*[FadeIn(o, scale=1.4) for o in lamps], lag_ratio=.25), run_time=1.0); self.on("c1", "build"); self.play(LaggedStart(*[Indicate(o, 1.15, GOLD) for o in lamps], lag_ratio=.2), run_time=1.1)

        # ---- thousands of chips, mostly waiting
        C = Painted(chips, on=0., busy=0.); i3 = tag(); i3 = VGroup(BackgroundRectangle(i3, color=BG, fill_opacity=.95, buff=.09), i3); self.on("c2", d=-.25); self.swap(C, i3, t=.3); self.play(C.to("on", 1.), run_time=1.3); self.on("c2", "busy", d=.4); self.play(C.to("busy", 1.), run_time=1.4)
        nxt = plate("Next: The Chef and the Pantry", 0, .3, 60, GOLD, GOLD); cr = plate("Wei et al. 2022 · Schaeffer et al. 2023 · Du et al. 2024", 0, -.9, 30, SOFT); self.until(self.t("c2") + 4.3); self.play(FadeIn(nxt), run_time=.5); self.play(FadeIn(cr), run_time=.4)
        self.finish(END, .6)
