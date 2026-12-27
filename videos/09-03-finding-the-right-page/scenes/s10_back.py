"""9.3, scene 10: what went right, what goes wrong, and a strip that only grows."""
from kit import *

T = dict(a1=0.5, a2=8.8, b1=14.2, c1=21.2)
END = 36.5
MUSIC = [(0, .5), (9, .35), (15, .4), (24, .5), (36, .6)]
Q = "How do I get my money back?".split()


class Back(S):
    T, sid = T, "s10_back"
    def construct(self):
        QT = [Word(w, 54) for w in Q]; WD = [w.w + .4 for w in QT]; k = 13.0 / (sum(WD) + .72); XS = [k * (sum(WD[:i]) + .12 * i + WD[i] / 2) - 6.5 for i in range(7)]; R = DOTS[GOT]
        def melt(m, c, v):
            u = v["melt"]; g = m.at(*Q0); goal = np.array([g[0], g[1]])
            if u < 1:
                for i, w in enumerate(QT): z = clip(u * 1.7 - .1 * i); e = bend(z); p = np.array([XS[i], 1.6]) * (1 - e) + goal * e; paint_tile(c, w, p[0], p[1] + .9 * np.sin(np.pi * e), WD[i], 1.05, 1 - z ** 6, k * (1 - .9 * e), mix(rgb(INK), rgb(GOLD), min(1, 2 * z)), warm=.8 * z)
        W = Space(extra=melt, a=0., dots=.55, melt=0., q=0., tx=R[0], ty=R[1]); self.add(W); self.play(W.to("a", 1), run_time=.35); self.on("a1", "found", d=-.3); self.play(W.to("melt", 1, rate_func=linear), W.to("dots", 1), Succession(Wait(1.1), W.to("q", 1, run_time=.4)), run_time=1.6); W.extra = None; self.play(*W.many(cx=(Q0[0] + R[0]) / 2, cy=(Q0[1] + R[1]) / 2, dist=.85, _rate=rate_functions.ease_in_out_cubic), run_time=max(1.2, self.t("a1", "trained") - self.renderer.time)); self.play(W.to("th", 1), run_time=.5); at = W.at(*R); n = plate("Refunds", at[0] + 2.2, at[1] + 1.25, 56, INK); self.play(FadeIn(n), run_time=.3)
        # ---- the two ways to go wrong
        TM = Word("Thoros of Myr", 60, GOLD); L1, L2 = Word("a rare name", 54, INK), Word("no answer", 54, INK); r = np.random.default_rng(4); CL = r.normal(0, 1, (900, 2)) * [.75, 1.1] + [1.75, .1]; CL = CL[(CL[:, 0] < 3.6) & (CL[:, 0] > .75) & (abs(CL[:, 1] - .1) < 2.5)]; PK = Word("Parking", 40, INK); edge = CL[np.argmin(np.hypot(*(CL - [6.0, -.6]).T))]
        def wrong(m, c, v):
            for x, a, t_ in ((-3.5, v["l"], L1), (3.5, v["r"], L2)): box(c, x, .3, 6.6, 6.3, .2, PANEL if x < 0 else "#0D1018", a, EDGE, .035); t_.draw(c, x, -3.45, 1., a)
            a = v["l"]
            if a > .01:
                slip(c, -5.1, -.15, 2.6, 3.9, a * (1 - .5 * v["press"]), 3, 9); u = v["press"]; arrow(c, (-2.9, -1.9), np.array([-2.9, -1.9]) + np.array([1.7, 4.0]) * max(.02, u), .15, INK, a * clip(3 * u), .8); f = ease(.3, 1, u); TM.draw(c, -3.5, 2.75 - 1.0 * f * 0, .95, a * (1 - .78 * f)); stroke(c, [(-3.5 - TM.w * .48, 2.75), (-3.5 - TM.w * .48 + TM.w * .96 * f, 2.75)], .07, WRONG, a * f)
            b = v["r"]
            if b > .01: splat(m, c, CL[:, 0], CL[:, 1], np.ones(len(CL)), .03, INK, b); P = np.array([6.0, -.6]); e = v["thr"]; stroke(c, [P, P + (edge - P) * e], .055, GOLD, b); glow(c, *P, 1.0, GOLD, .9 * b); disc(c, *P, .15, "#FFF6CF", b); PK.draw(c, 3.4, 1.9, 1., 0)
        X = Painted(wrong, l=0., r=0., press=0., thr=0.); self.until(self.T["a2"] - .3); self.play(FadeOut(n), run_time=.12); self.swap([W], [X], t=.4); self.on("a2", "rare", d=-.7); self.play(X.to("l", 1), X.to("r", 1), run_time=.4); self.play(X.to("press", 1), run_time=1.0); self.on("a2", "no", d=-.2); self.play(X.to("thr", 1), run_time=.8)
        # ---- searching again in other words
        ROW = [(Word("dog", 58, GOLD), Word("Parking", 46, PENCIL)), (Word("animals in the shop", 58, GOLD), Word("Opening hours", 46, PENCIL))]; AN = Word("The handbook doesn't say.", 62, INK)
        def again(m, c, v):
            for i, (q, p) in enumerate(ROW):
                a = clip(v["n"] * 2 - 2 * i); b = clip(v["n"] * 2 - 2 * i - 1); y = 2.45 - 2.2 * i; w = 6.3; box(c, -3.45, y, w, 1.5, .7, "#F4F5F8", a); q.draw(c, -3.45, y, min(1, 5.5 / q.w), a, PENCIL); b > .01 and arrow(c, (-.1, y), (-.1 + 1.15 * b, y), .10, GOLD, 1., .5); e = 1 - (1 - b) ** 3; b > .01 and stamped(c, p, 4.05 + 5 * (1 - e), y, 5.3, 1.6, 1., 1., .02)
            q = v["say"]
            if q > .01: halo(c, 0, -2.35, AN.w + .9, 1.75, WARM, 1.4 * q, .5); paint_tile(c, AN, 0, -2.35, AN.w + .9, 1.75, q)
        Y = Painted(again, n=0., say=0.); self.until(self.T["b1"] - .3); self.swap([X], [Y], t=.4); il = tag(); self.play(Y.to("n", 1, rate_func=linear), FadeIn(il), run_time=1.2); self.on("b1", "other", d=-.3); self.play(Y.to("n", 1.5, rate_func=linear), run_time=.6); self.on("b1", "opening", d=-.3); self.play(Y.to("n", 2, rate_func=linear), run_time=.6); self.on("b1", "handbook", d=-.3); self.play(Y.to("say", 1), run_time=.45)
        # ---- the strip only grows
        rr = np.random.default_rng(9); IT = []; x = y = 0.; WR = 24.; FQ = Word("Can I bring my dog?", 50, INK); i = 0
        while y < 7:
            kind = 0 if i == 0 else int(rr.choice([1, 2, 3], p=[.22, .40, .38])); w = FQ.w + .5 if i == 0 else {1: 2.7, 2: 2.7, 3: rr.uniform(1.2, 3.4)}[kind]
            if x + w > WR: x = 0.; y += 1
            IT.append((kind, x, y, w, rr.uniform(.45, 1, 4))); x += w + .16; i += 1
        ends = np.array([e[1] + e[3] if e[2] == 0 else WR for e in IT]); NW = Word("?", 60, GOLD)
        def grow(m, c, v):
            n = v["n"]; i = int(min(n, len(IT) - 1)); right = ends[i] + (ends[min(i + 1, len(IT) - 1)] - ends[i]) * (n - i) + 1.7; kz = min(2.1, 13.5 / min(right, WR + .6)); kd, X, Y, w, _ = IT[i]; top = min(3.1, (Y + min(1, X / WR) * (Y > 0)) * 1.72 * kz / 2); f = lambda X, Y: (-6.75 + X * kz, top - Y * 1.72 * kz)
            for j, (kd, X, Y, w, q) in enumerate(IT[:i + 1]):
                o = clip(n - j) if j else 1.; a, b = f(X + w / 2, Y); W_, H_ = w * kz, 1.45 * kz
                if kd == 0: paint_tile(c, FQ, a, b, w, 1.45, 1., kz, GOLD, warm=.0); continue
                if kd == 3: box(c, a, b, W_, H_, .13 * kz, "#262C3E", o, "#7C86A0", .035 * kz); [rect(c, a, b + (.25 - .5 * l) * kz, W_ * .72 * q[l], .14 * kz, "#9AA4BC", o) for l in range(2)]
                else: t_ = PAPER if kd == 1 else "#6E695E"; rect(c, a, b, W_, H_, t_, o); [rect(c, a - W_ * .42 + W_ * .42 * q[l], b + (.45 - .30 * l) * kz, W_ * .84 * q[l], .12 * kz, "#5F594B" if kd == 1 else "#47443D", o) for l in range(4)]
            kd, X, Y, w, _ = IT[i]; a, b = f(X + w + .9, Y); u = .5 + .5 * np.sin(4 * m.time); glow(c, a, b, 1.6 * max(kz, .45), GOLD, .5 + .3 * u); ink(c, GOLD, 1.); c.set_line_width(.05); rounded(c, a, b, 1.3 * kz, 1.45 * kz, .1 * kz); c.stroke()
        Z = Painted(grow, n=1.); self.until(self.T["c1"] - .35); self.swap([Y, il], [Z], t=.45); a = self.renderer.time; t1 = self.t("c1", "what") - a; self.play(Z.to("n", 8, rate_func=rate_functions.ease_in_sine), run_time=t1 * .5); self.play(Z.to("n", int(.42 * len(IT)), rate_func=linear), FadeIn(il), run_time=t1 * .5); self.play(Z.to("n", len(IT) - 1, rate_func=rate_functions.ease_in_out_sine), run_time=self.t("c1", "hours") + .3 - self.renderer.time)
        e1, e2 = label("Next", 0, .95, 36, SOFT).set_z_index(70), label("Why Agents Lose the Thread", 0, -.35, 70, INK, "BOLD").set_z_index(70); v_ = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=.90).set_z_index(65); self.until(self.t("c1", "hours") + .9); self.play(FadeIn(v_), FadeIn(e1), FadeIn(e2), run_time=.6); self.until(END)
