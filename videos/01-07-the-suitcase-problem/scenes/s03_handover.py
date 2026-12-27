"""1.7, scene 3: pack, hand over, unpack. The licence sentence, its French and the curve are real (Cho et al. 2014, Table 2 and Figure 4a); what happens inside the case is an illustration."""
from kit import *

T = dict(a1=0.5, a2=3.4, a3=6.6, b1=16.1, b2=19.4, c1=23.1, c2=31.0, c3=34.0, d1=38.8, e1=54.8, e2=57.2, f1=63.5, f2=66.0, f3=70.7, g1=74.6, g2=81.2, g3=86.1)
END = 96.8
MUSIC = [(0, .4), (14, .5), (20, .3), (33, .4), (44, .8), (50, .9), (53, 0), (55, .3), (66, .2), (72, .5)]
OUT = "There are preventive questions about the balance of the rights of the child, within the limits of a blood collection company.".split()
FRENCH = "Il y a des questions préventives qui se posent quant à l'équilibre des droits de l'enfant dans les limites d'une entreprise de collecte de sang."


class Handover(VoiceScene):
    T, sid = T, "s03_handover"

    def construct(self):
        # ---- two packers and a counter
        L, R, yS, yP, yC = -3.55, 3.55, 2.75, 1.35, -.95; en = strip(EN, L, yS, 25, .09, h=.6, center=True); fr = strip(FR, R, yS, 25, .09, h=.6, center=True); P1, P2 = packer(L, yP), packer(R, yP); cnt = Line(A(-7, -1.75), A(7, -1.75), stroke_width=4, color=WIRE); c = Case(L, yC, [.0] * 7, 1, 5.0, 1.2)
        dn = lambda x: Line(A(x, yP - .45), A(x, yC + 1.62), stroke_width=3, color=WIRE); w1, w2 = dn(L), dn(R); e1, e2 = label("encoder", L, -2.45, 28, SOFT), label("decoder", R, -2.45, 28, SOFT); g1, g2 = VGroup(P1, w1), VGroup(P2, w2)
        self.play(FadeIn(cnt, g1, g2), run_time=.45); self.on("a2", "first", d=-.3); self.play(FadeIn(en, e1, c), run_time=.35); self.on("a2", "reads"); v = np.zeros(7); r = rng(5); tr = lambda t, p: Line(t.get_bottom(), p[0].get_top(), stroke_width=3, color=WIRE)
        for k, t in enumerate(en): v = np.clip(v * .8 + r.uniform(0, .75, 7), 0, 1); self.play(t[0].animate.set_stroke(GOLD), beam(tr(t, P1), w1, lag=.4), c.glow(v), run_time=.55); self.play(t.animate.set_opacity(.5), run_time=.08)
        self.on("a3", "hands", d=-.3); self.play(c.to(lid=-1), run_time=.5); self.play(c.to(x=R), run_time=1.1); self.play(c.to(lid=1), FadeIn(e2), run_time=.5); self.on("a3", "writing", d=-.4); up = Line(w2.get_end(), w2.get_start(), stroke_width=3)
        for t in fr: self.play(beam(up, tr(t, P2).reverse_points(), lag=.4), run_time=.32); self.play(FadeIn(t, shift=UP * .12), run_time=.2)
        # ---- the wall
        self.on("b1", "never", d=-.3); wall = VGroup(Rectangle(width=.5, height=5.75, stroke_color=WIRE, stroke_width=2, fill_color=SHELL, fill_opacity=1), *[Line([-.25, y, 0], [.25, y, 0], stroke_width=2, color="#48506A") for y in np.arange(-2.5, 2.8, .48)]).move_to([0, 1.12, 0]).set_z_index(5); wall.shift(UP * 6)
        self.play(wall.animate.shift(DOWN * 6), run_time=.5, rate_func=rush_into); self.play(en.animate.set_opacity(1), *[t[0].animate.set_stroke(INK) for t in en], g1.animate.set_opacity(.25), e1.animate.set_opacity(.25), run_time=.4)
        self.on("b2", "suitcase", d=-.5); h = RoundedRectangle(width=5.5, height=2.7, corner_radius=.2, stroke_color=GOLD, stroke_width=4).move_to([R, yC + .42, 0]); self.play(Create(h), run_time=.6)
        # ---- Montreal: short sentences
        self.until(self.T["c1"] - .4); self.out(); cit = cite("Cho et al. 2014, Table 2"); mo = label("Montreal, 2014", 0, 3.1, 34); c = Case(0, -.2, some(24, 8), 0, 11.0, 2.0); self.play(FadeIn(mo, c, cit), run_time=.4); self.play(c.to(lid=1), run_time=.7); self.on("c1", "suitcase", d=-.2); th = label("1,000 numbers", 0, -2.6, 42, GOLD); self.play(FadeIn(th), run_time=.35)
        self.on("c2", "short", d=-.3); self.play(FadeOut(mo, th), c.to(y=-.05, w=6.6, h=1.15), run_time=.5); s1 = flow("There is still no agreement as to which election rules to follow.".split(), 0, 2.6, 13.3, 23, .56); s2 = flow("Il n'y a pas encore d'accord sur les règles électorales.".split(), 0, -2.1, 12.8, 25, .58); self.play(FadeIn(s1, shift=DOWN * .1), run_time=.4); self.on("c3", "came", d=-.3); self.play(c.to(lid=-1), run_time=.3); self.play(c.to(lid=1), run_time=.3); self.play(LaggedStart(*[FadeIn(t, shift=DOWN * .15) for t in s2], lag_ratio=.12), run_time=1.0)
        # ---- the licence sentence
        self.until(self.T["d1"] - .4); self.out(cit); S = flow(LONG, 0, 3.35, 12.9, 22, .5, .08, .6); d1, d2 = self.T["d1"], self.T["e1"]; n = len(S); talk = d2 - 5.9; c = Case(0, -2.2, np.zeros(14), 1, 9.4, 1.65)
        self.play(LaggedStart(*[FadeIn(t, shift=LEFT * .3) for t in S], lag_ratio=.35), Succession(Wait(.8), FadeIn(c, run_time=.6)), run_time=max(4, talk - 2.4 - self.renderer.time)); self.until(talk - .9); ill = note(); self.play(FadeIn(ill), run_time=.25)
        t0 = self.renderer.time + .15; rr = rng(4); order = np.arange(n); when = t0 + 3.1 * (order / (n - 1)) ** .82; slot = rr.integers(0, 14, (n, 3)); xs = np.linspace(-1, 1, 14) * ((9.4 - .34) / 2 - .3); add = rr.uniform(.35, 1.0, (n, 3)); hurt = rr.uniform(.30, .97, (n, 14))
        ev = [(when[k] + .75, slot[k], add[k], hurt[k]) for k in range(n)]
        def light():          # every new word adds light to three slots and disturbs all the others, some much more than others
            now, v = self.renderer.time, np.zeros(14)
            for t, s, a, q in ev:
                if now > t: p = float(np.clip((now - t) / .18, 0, 1)); v = v * (1 - p * (1 - np.maximum(q, .55))); v[s] = np.clip(v[s] + a * p * .8, 0, 1)
            busy = float(np.clip((now - t0) / 1.5, 0, 1) * np.clip((t0 + 5.0 - now) / 1.2, 0, 1)); return np.clip(v * (1 + .25 * busy * np.sin(now * 31 + np.arange(14) * 2.4)) + .05 * busy * np.sin(now * 23 + np.arange(14)), 0, 1)
        c.live = light; sp = Sparks(self, melt(S, when, lambda k, r: A(xs[slot[k][r.integers(3)]], -2.15), gold=(26,))); sp.set_z_index(6); self.remove(*S); self.add(S); vanish(self, S, when); self.add(sp); self.until(t0 + 4.05); self.remove(S); c.live = None; c.a = c.b = light(); final = c.a.copy()
        self.play(c.to(lid=-1), rate_func=rush_into, run_time=.55); self.play(c.to(y=-2.27), rate_func=there_and_back, run_time=.14); self.until(d2 - .75 - .35); self.remove(sp)
        # across the counter: the floor and the wall pass by, the case stays in the middle of the frame
        cnt = Line(A(-7.2, -3.2), A(7.2, -3.2), stroke_width=4, color=WIRE); wall = wall.copy().set_opacity(1).set_z_index(-1).move_to([9, .35, 0]).stretch_to_fit_height(7.1); self.play(FadeIn(cnt), run_time=.2); self.play(wall.animate.shift(LEFT * 18), run_time=1.3, rate_func=smooth); self.remove(wall)
        self.on("e1", "came", d=-.2); self.play(c.to(lid=1), run_time=.5); real = words(FRENCH, 19, SOFT); real.scale_to_fit_width(min(real.width, 12.6)).move_to([0, 3.45, 0]); lab = label("the network's real output, and below it our translation", 0, 2.96, 21, SOFT); self.play(FadeIn(real, lab), run_time=.35)
        O = flow(OUT, 0, 2.25, 12.0, 30, .68, .1, .82, color=WRONG, text=INK); W = WORDS[self.sid]["e2"]; ts = [self.T["e2"] + x for x in np.interp(np.linspace(0, 1, len(O)), np.linspace(0, 1, len(W)), [s for _, s in W])]; self.until(self.T["e2"] - .25)
        for t, m in zip(ts, O):
            if self.real(t) - self.renderer.time > .12: self.until(t - .08)
            self.play(FadeIn(m, shift=UP * .4, scale=.8), run_time=.12)
        # ---- what survived
        self.until(self.T["f1"] - .3); self.play(FadeOut(c, cnt, real, lab, ill), O.animate.shift(UP * .75), run_time=.45); S = flow(LONG, 0, -.75, 12.9, 22, .5, .08, .6); self.play(FadeIn(S), run_time=.35); ot = label("our translation", 5.9, O.get_bottom()[1] - .38, 18, DIM); self.add(ot)
        f = lambda ws, s, n=0: [k for k, w in enumerate(ws) if w.strip(".,“”") == s][n]; pairs = [("questions", "questions", "question"), ("balance", "balance", "balanced"), ("child", "child", "child")]
        def wire(a, b): return CubicBezier(a.get_top() + UP * .03, a.get_top() + UP * .8, b.get_bottom() + DOWN * .8, b.get_bottom() + DOWN * .03, stroke_color=GOLD, stroke_width=4).set_z_index(-1)
        ki, kj = [f(LONG, a) for a, _, _ in pairs] + [f(LONG, "marijuana")], [f(OUT, b) for _, b, _ in pairs] + [f(OUT, "blood")]; self.until(self.t("f2", "question", d=-.65)); self.play(*[t.animate.set_opacity(.28) for k, t in enumerate(S) if k not in ki], *[t.animate.set_opacity(.28) for k, t in enumerate(O) if k not in kj], run_time=.4)
        for a, b, w in pairs: i, j = f(LONG, a), f(OUT, b); self.on("f2", w, d=-.2); self.play(Create(wire(S[i], O[j])), S[i][0].animate.set_stroke(GOLD, 3.5), O[j][0].animate.set_stroke(GOLD, 3.5), run_time=.5)
        self.on("f3", "marijuana", d=-.2); m = S[f(LONG, "marijuana")]; q = Line(m.get_left() + LEFT * .1 + DOWN * .02, m.get_right() + RIGHT * .1 + UP * .02, stroke_width=6, color=WRONG); self.play(m[0].animate.set_stroke(WRONG, 4), Create(q), run_time=.45)
        self.on("f3", "blood", d=-.2); b = O[f(OUT, "blood")]; self.play(b[0].animate.set_fill(WRONG, .35), Flash(b, color=WRONG, flash_radius=.8, line_length=.2), run_time=.5)
        # ---- the curve
        self.until(self.T["g1"] - .35); self.out(); C = {int(k): v for k, v in NUM["cho_fig4a_by_eye"].items()}; x0, y0, sx, sy = -5.0, -2.05, .13, .238; X, Y = lambda n: x0 + sx * n, lambda v: y0 + sy * v; ax = VGroup(Line(A(x0, y0), A(X(82), y0), stroke_width=2.5, color=SOFT), Line(A(x0, y0), A(x0, Y(21)), stroke_width=2.5, color=SOFT), *[label(str(k), X(k), y0 - .42, 22, SOFT) for k in range(0, 81, 20)], *[label(str(k), x0 - .38, Y(k) - .08, 22, SOFT) for k in (5, 10, 15, 20)], *[Line(A(x0, Y(k)), A(X(82), Y(k)), stroke_width=1, color=FAINT) for k in (5, 10, 15, 20)])
        ct = cite("Cho et al. 2014, Figure 4a, read off the figure, smoothed by the authors"); self.play(FadeIn(ax, ct), run_time=.4); self.on("g1", "length", d=-.2); self.play(FadeIn(xl := label("words in the sentence", X(41), y0 - .92, 24)), run_time=.3); self.on("g1", "translation", d=-.2); self.play(FadeIn(label("translation score (BLEU)", x0 + 1.75, Y(21) + .42, 26)), run_time=.3)
        cv = through([X(k) for k in C], [Y(v) for v in C.values()], INK, 6); self.until(self.T["g2"] - .5); self.play(Create(cv), run_time=2.0); D = lambda n, s, dx, dy: VGroup(glow_dot(A(X(n), Y(C[n])), .1, GOLD), label(s, X(n) + dx, Y(C[n]) + dy, 26, GOLD)); self.play(FadeIn(D(15, "15 words", 0, -.62)), run_time=.35); self.on("g2", next(w for w, _ in WORDS[self.sid]["g2"] if w in ("fifty", "50")), d=-.1); self.play(FadeIn(D(50, "50 words", .55, .42)), run_time=.35)
        self.on("g3", "trained", d=-.2); z = Rectangle(width=sx * 30, height=sy * 20.4, stroke_width=0, fill_color=GOLD, fill_opacity=.10).move_to([X(15), Y(10.2), 0]).set_z_index(-1); zl = label("trained on up to 30 words", X(15), Y(1.4), 20, GOLD); self.play(FadeIn(z, zl), run_time=.4); self.until(self.T["g3"] + WORDS[self.sid]["g3"][-1][1] - .5); z2 = Rectangle(width=sx * 20, height=sy * 20.4, stroke_width=0, fill_color=GOLD, fill_opacity=.05).move_to([X(40), Y(10.2), 0]).set_z_index(-1); self.play(FadeIn(z2, label("up to 50: similar", X(40), Y(17.6), 20, GOLD)), run_time=.4)
        self.until(END - .4); self.out(t=.4); print("animations:", self.renderer.num_plays)
