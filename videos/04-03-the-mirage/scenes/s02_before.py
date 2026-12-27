"""4.3, scene 2: why a sudden start mattered. 4.1's line, GPT-3's arithmetic, eight plots with a name, water that freezes."""
from kit import *

T = dict(a1=0.4, b1=13.1, c1=21.4, d1=32.8, d2=42.6, e1=47.2, e2=54.2)
END = 59.4
MUSIC = [(0, .4), (12, .6), (15, .3), (20, .3), (32, .8), (36, .5), (45, .5), (47, .9), (51, .5), (58, .3), (64, .6)]

_r = np.random.default_rng(4); SITE = np.array([[(i + .5 * (j % 2)) * .52 - 7.4, j * .45 - 4.0] for j in range(19) for i in range(30)]); PH, FR, OFF, R0 = _r.uniform(0, TAU, (len(SITE), 4)), _r.uniform(1.3, 3.2, (len(SITE), 4)), _r.normal(0, .19, (len(SITE), 2)), np.hypot(*SITE.T)
NEAR = [(i, j) for i in range(len(SITE)) for j in range(i + 1, min(i + 32, len(SITE))) if np.hypot(*(SITE[i] - SITE[j])) < .56]


def water(m, c, v):
    """Jostling drops lock into a crystal, from the centre outwards."""
    t, k = m.time, 1 / (1 + np.exp((R0 - v["ice"]) * 4.5)); w = OFF + .20 * np.column_stack([np.sin(FR[:, 0] * t + PH[:, 0]) + .6 * np.sin(FR[:, 1] * 1.7 * t + PH[:, 1]), np.cos(FR[:, 2] * t + PH[:, 2]) + .6 * np.sin(FR[:, 3] * 1.7 * t + PH[:, 3])]); p = SITE + (1 - k)[:, None] * w
    for i, j in NEAR: stroke(c, [p[i], p[j]], .028, INK, .6 * max(0, min(k[i], k[j]) - .8) * 5)
    for i in range(len(p)): disc(c, *p[i], .085, INK if k[i] > .5 else "#9AA3B8", .95 if k[i] > .5 else .75)


SHORT = ("Modified sums", "Transliteration", "Unscrambling", "Persian", "Truthfulness", "Mapping", "Exams", "Word meaning")


class Before(VoiceScene):
    T, sid = T, "s02_before"
    def construct(self):
        # ---- the fifty digits, then the line that can be forecast
        big = fifty(1.15, 10, 1.25, 1.28, 2.56); self.play(LaggedStart(*[FadeIn(d, scale=.7, run_time=.4) for d in big], lag_ratio=.03), run_time=1.0)
        self.on("a1", "nobody"); self.play(LaggedStart(*[d.animate(rate_func=there_and_back, run_time=.6).set_fill(DIM) for d in big], lag_ratio=.03), run_time=1.5)
        L = Painted(road, n=0., ring=0., land=0.); ly = plate("average surprise", 3.5, 2.85, 40, GOLD, GOLD); lx = label("bigger models, more text", 0, -3.5, 36, SOFT); ill = tag()
        self.on("a1", "but"); self.swap(L, ly, lx, ill, t=.6); self.on("a1", "grow", d=-.5); self.play(L.to("n", 8.), run_time=self.left("a1", "steadily"), rate_func=linear)
        self.on("a1", "say"); f = plate("forecast", 2.55, -2.45, 38, GOLD, GOLD); self.play(L.to("ring", 1.), FadeIn(f), run_time=.5); self.on("a1", "land", d=-.45); self.play(L.to("land", 1.), run_time=.6, rate_func=rate_functions.ease_in_quad)

        # ---- but what can they do?
        def card(title, body, x):
            box = RoundedRectangle(width=6.0, height=4.0, corner_radius=.2, stroke_color=GOLD, stroke_width=2.5, fill_color=FAINT, fill_opacity=.35)
            return VGroup(box, words(title, 38, INK).move_to([0, 1.42, 0]), body).move_to([x, .1, 0])
        sumq = words("347 + 518 = ?", 56, INK, "SEMIBOLD").move_to([0, -.3, 0])
        opts = VGroup(*[VGroup(Circle(.15, stroke_color=INK, stroke_width=2.5), Line(ORIGIN, RIGHT * w, stroke_width=7, color=DIM).shift(RIGHT * .32)).arrange(RIGHT, buff=.28) for w in (3.0, 2.3, 3.4, 2.6)]).arrange(DOWN, buff=.3, aligned_edge=LEFT).move_to([0, -.35, 0])
        c1, c2 = card("Can it add?", sumq, -3.3), card("Can it pass an exam?", opts, 3.3)
        self.on("b1", "add", d=-.55); self.swap(c1, t=.5); self.on("b1", "pass"); self.play(FadeIn(c2, shift=UP * .25), run_time=.45)

        # ---- last time's sum and its dark chart, which turns out to be GPT-3's
        P = FIG["wei_fig2"]; bx = lambda v: -5.1 + (v - 20) / 4 * 11.6; by_ = lambda v: -2.4 + max(0, v - .7) / 40 * 4.9
        g3 = P[0]["points"]["GPT-3"]; pts = [(bx(a), by_(b)) for a, b in g3]
        dots = VGroup(*[glow_dot([*p, 0], .14, GOLD) for p in pts]); flat = through(*zip(*pts[:6]), GOLD, 6); rise = through(*zip(*pts[5:]), GOLD, 7)
        cd = label("47 + 38 = ?", 0, -.2, 110, INK, "BOLD"); self.on("b1", "last"); self.swap(cd, t=.5)
        base = Line([-5.23, -2.4, 0], [6.5, -2.4, 0], color=DIM, stroke_width=1.6); gr = VGroup(*[Line([-5.23, by_(v + .7), 0], [6.5, by_(v + .7), 0], color=FAINT, stroke_width=1) for v in (10, 20, 30, 40)])
        self.on("b1", "chart", d=-.35); self.play(cd.animate.scale(.72).move_to([-.2, .75, 0]), Create(base), FadeIn(gr), run_time=.6); self.play(LaggedStart(*[FadeIn(d, scale=2.5) for d in dots[:6]], lag_ratio=.3), run_time=1.5)
        rul = ruler(GOLD, "Arithmetic problems solved (%)", -5.35, -2.4, 2.5, marks=("0", "10", "20", "30", "40")); xl = words("computing power used in training", 32, SOFT).move_to([6.5, -2.87, 0], aligned_edge=RIGHT); src = cite("Wei et al. 2022, Fig. 2A · GPT-3")
        self.on("c1", "this", d=-.3); self.play(FadeIn(rul, shift=RIGHT * .4), FadeIn(xl), FadeIn(src), FadeOut(cd), run_time=.6)
        self.on("c1", "larger"); self.play(LaggedStart(*[Indicate(d, 1.4, GOLD) for d in dots[:6]], lag_ratio=.25), run_time=1.6)
        self.on("c1", "small"); self.play(Create(flat), run_time=1.6)
        mark = DashedLine([pts[6][0], -2.4, 0], [pts[6][0], 1.2, 0], color=INK, stroke_width=2, dash_length=.1); tg = words("13 billion parameters", 38, INK, "SEMIBOLD").move_to([pts[6][0] - .9, 1.65, 0])
        self.on("c1", "13"); self.play(Create(mark), FadeIn(tg), run_time=.7); self.on("c1", "score", d=-.05)
        self.play(Create(rise), LaggedStart(FadeIn(dots[6], scale=3), FadeIn(dots[7], scale=3), lag_ratio=.7), run_time=1.3)

        # ---- eight of them, and a name
        colors = {"GPT-3": GOLD, "LaMDA": INK, "Gopher": "#C39BFF", "Chinchilla": "#FF9F43", "PaLM": "#5FC8BE"}
        def small(k):
            p = P[k]; w, h = 2.95, 1.6; c = np.array([(k % 4 - 1.5) * 3.45, 1.02 - 2.6 * (k // 4), 0]); lo = 18 if k < 4 else 20
            q = lambda a, b: c + np.array([(a - lo) / (24.6 - lo) * w - w / 2, b / p["top"] * h - h / 2, 0])
            g = VGroup(Line(c + [-w / 2, -h / 2, 0], c + [w / 2, -h / 2, 0], color=DIM, stroke_width=1.4), Line(c + [-w / 2, -h / 2, 0], c + [-w / 2, h / 2, 0], color=DIM, stroke_width=1.4), label(SHORT[k], c[0], c[1] + h / 2 + .16, 31, INK))
            for f_, v in p["points"].items():
                z = [q(a, b) for a, b in v]; g.add(polyline(z, colors[f_], 4), *[Dot(x, .055, color=colors[f_]) for x in z])
            return g
        panels = VGroup(*[small(k) for k in range(8)])
        name = words("emergent abilities", 52, GOLD, "SEMIBOLD").move_to([0, 3.3, 0])
        keyrow = VGroup(*[VGroup(Dot(radius=.09, color=c), words(n, 30, INK)).arrange(RIGHT, buff=.14) for n, c in colors.items()]).arrange(RIGHT, buff=.6).move_to([0, -3.05, 0])
        self.on("d1", "16", d=-.3); big = VGroup(rul, base, xl, gr, flat, rise, dots, mark, tg); self.play(FadeOut(src, run_time=.3), FadeOut(big, scale=.28, target_position=panels[0].get_center()), Succession(Wait(.4), FadeIn(panels[0], run_time=.5)), run_time=.9)
        s2 = cite("Wei et al. 2022, Fig. 2"); self.play(LaggedStart(*[FadeIn(p, shift=UP * .2) for p in panels[1:]], lag_ratio=.16), FadeIn(keyrow), FadeIn(s2), run_time=1.6)
        self.on("d1", "emergent", d=-.2); self.play(Write(name), run_time=1.0)

        # ---- a phase transition
        W = Painted(water, ice=-.8); self.until(self.t("d2") - .35); self.swap(W, t=.45); self.on("d2", "phase", d=.1); self.play(W.to("ice", 10.), run_time=2.3, rate_func=rate_functions.ease_in_quad)

        # ---- what would the next model be able to do?
        xs = [-5.75, -3.6, -.95, 2.15]; n = [6, 28, 95, 260]; know = [0, 0, 1, 3]
        fams = VGroup(*[sunflower(a, .062, .028).move_to([x, .8, 0]) for a, x in zip(n, xs)])
        def slots(x, k): return VGroup(*[RoundedRectangle(width=.38, height=.38, corner_radius=.08, stroke_width=1.8, stroke_color=GOLD if j < k else DIM, fill_color=GOLD, fill_opacity=.85 if j < k else 0).move_to([x + (j - 1.5) * .48, -1.4, 0]) for j in range(4)])
        rows = VGroup(*[slots(x, k) for x, k in zip(xs, know)]); lab = words("abilities", 36, SOFT).move_to([xs[0] + .12, -2.2, 0])
        nxt = DashedVMobject(Circle(1.15, stroke_color=INK, stroke_width=3), num_dashes=34).move_to([5.25, .8, 0]); q = words("?", 84, INK, "SEMIBOLD").move_to(nxt); qs = VGroup(*[words("?", 29, INK, "SEMIBOLD").move_to([5.25 + (j - 1.5) * .48, -1.4, 0]) for j in range(4)])
        i2 = tag(); self.until(self.t("e1") - .3); self.swap(i2, lab, fams[0], rows[0], t=.4); self.play(LaggedStart(*[AnimationGroup(FadeIn(a, scale=.5), FadeIn(b)) for a, b in zip(fams[1:], rows[1:])], lag_ratio=.5), run_time=1.7)
        self.on("e1", "next", d=-.4); self.play(Create(nxt), FadeIn(q, scale=.6), run_time=.6); self.play(LaggedStart(*[FadeIn(x, scale=1.8) for x in qs], lag_ratio=.25), run_time=.7)
        bad = words("something dangerous?", 42, WRONG, "SEMIBOLD").move_to([3.55, -2.45, 0])
        self.on("e1", "something"); self.play(FadeIn(bad, shift=UP * .15), nxt.animate.set_color(WRONG), q.animate.set_color(WRONG), qs.animate.set_color(WRONG), run_time=.5)

        # ---- what can a ruler do on its own?
        self.on("e2", "lets", d=-.3); b = wide_ruler(); self.swap(t=.3); self.play(FadeIn(b, shift=RIGHT * 3), run_time=.7, rate_func=rush_from)
        shine = Line(b[0].get_corner(UL) + RIGHT * .15, b[0].get_corner(UR) + LEFT * .15, color="#FFFFFF", stroke_width=7); self.play(ShowPassingFlash(shine, time_width=.3), run_time=1.0)
        self.finish(END)
