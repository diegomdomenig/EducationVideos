"""1.4, scene 5: all the bars end to end, a ball, and the far end of the line. Every landing over the ferret text is where GPT-2's draw really fell."""
from kit import *

T = dict(a1=0.4, a2=1.8, a3=7.4, b1=12.6, b2=20.8, b3=25.3, c1=29.8, c2=35.9, d1=42.5, d2=46.5, e1=53.7, e2=59.1, e3=64.4, f1=70.4, f2=73.2, g1=81.6, g2=87.3, g3=92.1)
END = 96.9
MUSIC = [(0, .5), (14, .7), (24, .4), (30, .8), (43, .1), (47, .3), (60, .5), (75, .3), (88, .4), (100, .6)]
TEXT = "The ferret chased the stationary and aggressive beetles for an open box and to quickly escape the fast moving ones. Eventually afterwards, they peeled the boxes open and started splitting them into matching eggs underneath…"
DROPS = [d for d in PIC["drops"][:33] if d["token"].startswith(" ")]; assert len(DROPS) == len(TEXT.split()) - 4, (len(DROPS), len(TEXT.split()))
CLEAN = [w for w in ("backyard", "rubble", "Simpsons", "username", "triangles", "1993", "willpower", "ixtape", "gigs", "examinations", "obbies", "Circuit", "]),", "requisites", "lakes", "metres", "UME", "drawings") if w in [t.strip() for t in PIC["tail_tokens"]]]


class TheLine(TimedScene):
    def construct(self):
        xs = [-5.4 + 1.55 * k for k in range(4)]; S = strip([*START, ""], 0, 2.95, 32); S.move_to([0, 2.95, 0]); O = opening_bars(xs, -2.55, 3.35 / .0411); src = tag("GPT-2 small, 2019"); self.add(S, O, src); self.wait(.3)
        by = -.55; B = Band(by, h=.72); p = spread(); c = np.r_[0, p.cumsum()]; full = B.x1 - B.x0; ls = rate_functions.ease_in_out_sine
        # ---- bars tip over onto the line
        self.until(T["a2"] - .1); self.play(FadeOut(O[2]), O[1].animate.set_opacity(0), run_time=.3); ins = [Rectangle(width=p[k] * full, height=.72, stroke_width=0, fill_color=INK, fill_opacity=.94).move_to([B.x(c[k]) + p[k] * full / 2, by, 0]) for k in range(4 + 118)]
        self.play(LaggedStart(*[Transform(a, b, path_arc=-1.2) for a, b in zip([*O[0], *O[3]], ins)], lag_ratio=.012), run_time=2.3, rate_func=smooth); B.v["cut"].set_value(c[122]); self.add(B); self.remove(O, *O[0], *O[3]); self.play(B.v["cut"].animate(rate_func=ls).set_value(1), run_time=.9); self.play(B.to("cut", 1.02), FadeIn(E := ends(B)), run_time=.3)
        dog = label("dog", B.mid(0), by - .78, 25); self.play(FadeIn(dog), run_time=.3); y1 = by + .36 + .13
        # ---- one drop
        self.until(T["a3"] + .7); b = ball(B.x(.083), 2.3); self.play(FadeIn(b), run_time=.2); self.play(drop(b, B.x(.083), 2.3, y1), run_time=.8); w = label("animal", B.x(.083) + .35, by - .78, 25, GOLD); self.play(FadeIn(w), dog.animate.shift(LEFT * .12), run_time=.25); self.until(T["a3"] + 2.9); t = label("animal", S[4].get_x(), 2.85, 30, GOLD); self.play(Transform(w, t), run_time=.6)
        # ---- closer, and thousands of drops
        self.until(T["b1"] - .15); self.play(FadeOut(w), FadeOut(b), FadeOut(dog), FadeOut(E), run_time=.25); self.play(B.v["hi"].animate(rate_func=smooth).set_value(c[8]), run_time=1.0); nm = VGroup(*[label(s.strip(), B.mid(k), by - .80, 27 if k < 3 else 22) for k, (s, _) in enumerate(PIC["top40"][:8])]); self.play(FadeIn(nm), run_time=.3)
        rng = np.random.default_rng(6); N = 5000; u = rng.random(N); k = np.searchsorted(c, u, side="right") - 1; prog = ValueTracker(0); tall = 2.55 / (.0411 * N)
        def counts():
            m = int(prog.get_value()); q = np.bincount(np.minimum(k[:m], 8), minlength=9)[:8]; return VGroup(*[Rectangle(width=.42, height=max(.01, v * tall), stroke_width=0, fill_color=GOLD, fill_opacity=.9).move_to([B.mid(j), by + .46 + max(.01, v * tall) / 2, 0]) for j, v in enumerate(q)])
        H = always_redraw(counts); cap = always_redraw(lambda: label(f"{int(prog.get_value()):,} drops", 5.0, 1.75, 30, GOLD)); seen = [q for q in u if q < .162][:70]; rain = VGroup(*[Circle(.055, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([B.x(q), 4.3, 0]) for q in seen]); self.add(H, rain); self.play(FadeIn(cap), S.animate.set_opacity(.0), run_time=.3); D = self.real(T["b2"]) - .2 - self.renderer.time
        pct = VGroup(*[label(f"{100 * p[j]:.1f}%", B.mid(j), by - 1.22, 21, DIM) for j in range(3)])
        self.play(prog.animate(rate_func=rate_functions.ease_in_quad).set_value(N), LaggedStart(*[r.animate(rate_func=rate_functions.ease_in_quad).set_y(by + .4).set_opacity(0) for r in rain], lag_ratio=.05), LaggedStart(FadeIn(pct), Wait(D - .5), lag_ratio=.4), run_time=D)
        self.until(T["b2"] + .3); nme = label("sampling", 5.0, 2.45, 40); self.play(FadeIn(nme, shift=UP * .1), run_time=.4)
        # ---- the ferret, by dice
        self.until(T["b3"] - .1); H.clear_updaters(); cap.clear_updaters(); self.play(*[FadeOut(o) for o in (H, cap, nme, nm, pct, rain)], run_time=.4); self.remove(S); self.play(B.v["hi"].animate(rate_func=smooth).set_value(1), B.animate.shift(DOWN * 2.0), run_time=1.0); by -= 2.0; y1 -= 2.0; E = ends(B); self.play(FadeIn(E), run_time=.2)
        P = passage(TEXT, -6.0, 2.75, 12.2, 37, .78); n = len(P); ts = spoken("s05_line", T, ("c1", "c2"), n); reveal(self, P, ts); self.add(P); draws = tag("GPT-2 small, picked from six draws"); self.play(FadeOut(src), FadeIn(draws), run_time=.3)
        m = ball(0, 0, .12); ball_path(self, ts[4:], [B.x(d["ball"]) for d in DROPS], y1, m); self.until(ts[4] - .5); self.play(FadeIn(m), run_time=.2); self.until(T["c2"] + 5.3); m.clear_updaters(); P.clear_updaters(); self.until(T["d1"] + .2); self.play(P.animate.set_opacity(.45), FadeOut(m), run_time=.6)
        # ---- the far end
        self.until(T["d2"] + 3.0); self.play(P.animate.set_opacity(0), FadeOut(E), FadeOut(draws), B.animate.shift(UP * 1.4), run_time=.5); by += 1.4; y1 += 1.4; self.remove(P); self.play(B.to("red", 1), run_time=.5); self.play(B.v["lo"].animate(rate_func=smooth).set_value(.70), run_time=1.4); self.until(T["e1"] + .2); big = label("50,257 tokens", 0, 1.6, 54); self.play(FadeIn(big), FadeIn(src), run_time=.4)
        self.until(T["e1"] + 2.4); self.play(B.v["lo"].animate(rate_func=smooth).set_value(.0), run_time=1.6); self.until(T["e2"] + .5); self.play(FadeOut(big), B.v["lo"].animate(rate_func=smooth).set_value(.925), run_time=1.6); xa = B.x(c[TAIL]); br = BraceBetweenPoints(A(xa, by + .45), A(6.4, by + .45), UP, color=WRONG); bt = label("44,402 tokens share 5%", (xa + 6.4) / 2, by + 1.0, 34, WRONG); self.play(GrowFromCenter(br), FadeIn(bt), run_time=.5)
        self.until(T["e3"] - .2); G = VGroup(); r2 = np.random.default_rng(9); px = np.linspace(xa + .5, 5.75, 6)
        for j, s in enumerate(CLEAN[:12]): x0 = px[j % 6] + (0 if j < 6 else .0); y0 = by - .95 - .62 * (j // 6); G.add(label(s, x0, y0, 23, "#FF9AA4"))
        for r in range(2):      # spread each row out so that no two words touch
            row = G[6 * r:6 * r + 6]; free = 6.45 - xa - sum(w.width for w in row); x = xa
            for w in row: w.shift(RIGHT * (x - w.get_left()[0])); x += w.width + free / 5
        self.play(LaggedStart(*[FadeIn(w, shift=DOWN * .3) for w in G], lag_ratio=.18), run_time=2.6); self.until(T["f1"] - .3); self.play(FadeOut(G), FadeOut(br), FadeOut(bt), run_time=.35)
        # ---- one ball in twenty
        self.play(B.v["lo"].animate(rate_func=smooth).set_value(0), run_time=1.0); tw = label("5%", B.x(.975), by - .80, 27, WRONG); self.play(FadeIn(tw), run_time=.3); r3 = np.random.default_rng(1); at = np.r_[(np.arange(19) + r3.uniform(.2, .8, 19)) / 20]; at = np.r_[r3.permutation(at), .978]; at = np.r_[at[:13], at[-1], at[13:-1]]; balls = [ball(B.x(q), 3.2, .10) for q in at]; [z.set_opacity(0) for z in balls]
        self.until(T["f2"] + .2)
        def land(q, x): d = q.copy().set_opacity(1); base = ball(x, 3.2, .10); return UpdateFromAlphaFunc(q, lambda o, a: fall(o.become(base), x, 3.2, y1, a) if a > 0 else o, rate_func=linear)
        self.play(LaggedStart(*[land(z, B.x(q)) for z, q in zip(balls, at)], lag_ratio=.22), run_time=3.2); hit = Circle(.2, stroke_color=WRONG, stroke_width=5).move_to(balls[13]); self.play(Create(hit), run_time=.3); one = label("1 in 20", B.x(.975) - .35, y1 + .55, 32, WRONG); self.play(FadeIn(one), run_time=.3)
        self.until(T["f2"] + 4.3); hu = label("a hundred words without one: 0.6%", 0, 2.1, 36); self.play(FadeIn(hu), run_time=.5)
        # ---- where it happened in our story
        self.until(T["g1"] - .35); self.play(*[FadeOut(o) for o in (hu, one, hit, tw, *balls)], B.animate.shift(DOWN * 1.4), run_time=.4); by -= 1.4; y1 -= 1.4; P = passage(TEXT, -6.0, 2.75, 12.2, 37, .78); P.set_opacity(.55); self.play(FadeIn(P), FadeIn(draws), FadeOut(src), run_time=.35); i, j = [k for k, w in enumerate(TEXT.split()) if w.startswith(("afterwards", "underneath"))]
        for q, t in ((i, T["g1"] + 1.7), (j, T["g1"] + 4.3)): self.until(t); d = ball(0, 0, .12); x = B.x(DROPS[q - 4]["ball"]); self.play(P[q].animate.set_opacity(1).set_color(WRONG), drop(d, x, 1.0 - 1.6, y1), run_time=.6); self.play(FadeOut(d), run_time=.15)
        self.until(T["g2"] + 1.4); self.play(LaggedStart(*[w.animate.set_opacity(1) for w in P[i + 1:j]], lag_ratio=.08), run_time=1.8)
        self.until(T["g3"] - .1); self.play(FadeOut(P), FadeOut(draws), B.animate.shift(UP * 2.0), run_time=.5); by += 2.0; y1 += 2.0; b = ball(B.x(.4), 3.0, .13); self.play(FadeIn(b), run_time=.15); self.play(drop(b, B.x(.4), 3.0, y1), B.to("cut", .95), run_time=.9); self.play(B.v["hi"].animate(rate_func=smooth).set_value(.95), run_time=.7)
        self.until(END - .45); self.play(FadeOut(b), B.to("level", 0), run_time=.45); print("animations:", self.renderer.num_plays)
