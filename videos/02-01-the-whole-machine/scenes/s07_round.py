"""2.1, scene 7: roll, add, run again. Then the whole map."""
from kit import *

T = dict(a1=0.4, a2=3.8, b1=12.2, b2=16.2, b3=23.4, c1=28.7, c2=30.0, c3=35.5, c4=39.4, d1=46.6, d2=49.0, d3=55.1)
END = 63.5
MUSIC = [(0, .6), (5, .8), (14, .6), (26, .5), (30, .8), (44, .5), (52, .3), (62, .6)]


class Round(VoiceScene):
    T, sid = T, "s07_round"
    def construct(self):
        m = Machine(start=start_of(__file__), attx=1., mlpx=1., others=1., att1=1., att2=1., mlp1=1., mlp2=1., a12=1., b12=1., **FINAL); F = feet(m); C = final_chart(); self.add(m, F, C); cam = m["cam"]
        # ---- the bars tip over into the line of 1.4, and the ball drops
        self.until(T["a1"] - .2); y, x0, w = 1.35, -6.2, 12.4; ps = [p for _, p in TOP5]; at = np.r_[0, np.cumsum(ps)]; seg = VGroup(*[Rectangle(width=w * p - .05, height=.6, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([x0 + w * (a + p / 2), y, 0]) for a, p in zip(at, ps)]); q = [p for _, p in BARS["last"]["top"][5:]]; q += [q[-1] * (1 + k / 4) ** -.75 for k in range(1, 60)]; q = np.array(q); left = 1 - at[-1]; q = q / q.sum() * left; b = at[-1] + np.r_[0, np.cumsum(q)[:-1]]
        rest = VGroup(*[Rectangle(width=max(.02, w * p - .03), height=.6, stroke_width=0, fill_color="#A7AEBD", fill_opacity=.55).move_to([x0 + w * (a + p / 2), y, 0]) for a, p in zip(b, q)]); nm = VGroup(*[label(TOP5[k][0], seg[k].get_x(), y - .72, 26) for k in (0, 1)]); self.play(*[ReplacementTransform(a, c) for a, c in zip(C[0], seg)], FadeOut(C[1]), FadeOut(C[2]), FadeIn(rest), run_time=.8); self.play(FadeIn(nm), run_time=.2)
        o = ball(seg[0].get_x() + .15, 3.7, .13); self.add(o); land = y + .43; self.play(o.animate(rate_func=rate_functions.ease_out_bounce).move_to([seg[0].get_x() + .15, land, 0]), run_time=1.0); self.play(seg[0].animate.set_fill(GOLD), nm[0].animate.set_color(GOLD), run_time=.25)
        # ---- "full" falls the whole height of the machine
        xf = XS[-1] + PITCH; new = tile("full", seg[0].get_x(), y, GOLD, 34, .8); self.on("a2", "word", d=-.3); self.play(FadeOut(o), FadeOut(seg), FadeOut(rest), FadeOut(nm), FadeIn(new), *[m.to(f"r{k}", 1) for k in range(12)], run_time=.35); new.set_z_index(8); self.play(m.to("top", 99), m.to("cam", 5.9), m.to("camx", PITCH / 2), new.animate(rate_func=smooth).move_to([6.3, .4, 0]).scale(.8), run_time=2.0, rate_func=rate_functions.ease_in_out_sine); f = tile("full", xf - PITCH / 2, FEET, GOLD, 17, .54, .90).set_z_index(5); self.play(ReplacementTransform(new, f), *gild([F[12]], INK), run_time=.4)
        self.on("a2", "again", d=-.4); self.play(m.to("extra", 1), m.to("a12", 0), m.to("b12", 0), m.to("others", 0), run_time=.5); m.set(pulsey=1.); self.play(m.to("pulse", 1), run_time=.15); m.set(top=cam + .2); self.play(m.to("cam", cam), m.to("pulsey", cam + 1), run_time=1.9, rate_func=rate_functions.ease_in_out_sine); m.set(pulse=0)
        D = chart([(s.strip(), p) for s, p in BARS["after"][:4]], 3.0, .75, 2.2, 1.45, .85, 32, 25); src = high("GPT-2 small"); self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in D[0]], lag_ratio=.1), FadeIn(D[1]), FadeIn(src), run_time=.5); self.play(FadeIn(D[2]), run_time=.2); self.on("a2", "stop", d=-.3); self.play(D[0][0].animate.set_fill(GOLD), D[2][0].animate.set_color(GOLD), run_time=.3)
        # ---- the whole tower
        self.until(T["b1"] - .15); [t.clear_updaters() for t in F]; m.set(foot=2.4); mid = 24.9; Z = dict(zoom=.128, stretch=2.15, merge=.78, cam=mid, camx=0., extra=0., top=47., bright=0.); self.play(FadeOut(F), FadeOut(f), FadeOut(D), FadeOut(src), run_time=.3); self.play(*[m.to(k, v) for k, v in Z.items()], run_time=1.7, rate_func=smooth)
        cx = m.at(0, 0)[0]; base, top = m.at(0, 2.4)[1], m.at(0, 47)[1]; line = "until the cup was full".split(); S = VGroup(*[tile(s, 0, 0, INK, 22, .5) for s in line]).arrange(RIGHT, buff=.08); S.move_to([cx, base - .42, 0]); self.play(FadeIn(S), run_time=.3)
        def trip(word, t, ps=(.3, .16, .1)):
            m.set(pulsey=0.); up = m.to("pulsey", 49.); m.set(pulse=1); self.play(up, run_time=t, rate_func=linear); m.set(pulse=0); g = posts(ps, [cx - .3, cx, cx + .3], top + .08, 1.3, .22); self.play(GrowFromEdge(g, DOWN), run_time=.15); n = tile(word, 0, 0, GOLD, 22, .5); n.next_to(S, RIGHT, buff=.08); r = VGroup(*[s.copy() for s in S], n.copy()); self.play(FadeOut(g), FadeIn(n), run_time=.2); self.remove(n); S.add(n); return n
        self.on("b2", "reads", d=-.3); trip(".", 1.5, (.40, .11, .09)); self.on("b2", "writes", d=-.2); trip("…", 1.1); self.on("b2", "every"); m.set(pulsey=0., pulse=1); self.play(m.to("pulsey", 49.), run_time=1.1, rate_func=linear); m.set(pulse=0)
        self.on("b3", "neat"); kv = plate("2.10", 4.55, 0, 34, GOLD); kl = label("not reading it all twice", 4.55, -.85, 28, SOFT); self.play(FadeIn(kv), FadeIn(kl), run_time=.4)
        # ---- the map: numbers on the building, titles beside it
        self.until(T["c1"] - .2); self.play(FadeOut(kv), FadeOut(kl), m.to("camx", 4.35 / (.128 * 2.15)), S.animate.shift(RIGHT * (-6.75 - S.get_left()[0])), run_time=.95); rgt = m.at(RIGHT_, 0)[0]; Y = lambda w: m.at(0, w)[1]
        pl = [("tokens", "2.11", base - .42, -3.15, S.get_right()[0]), ("word order", "2.8", Y(3.0), -2.1, m.at(XS[12] * .58, 0)[0] + .15), ("attention", "2.2 – 2.4", Y(floor(2) + .85), -1.05, rgt), ("the river", "2.5", Y(floor(5) + 3.3), 0., m.at(XS[12] * .58, 0)[0] + .15), ("MLP", "2.6", Y(floor(8) + 2.3), 1.05, rgt), ("normalisation", "2.7", Y(floor(10) + 1.7), 2.1, rgt), ("the whole flight again", "2.9", top, 3.15, rgt - .35)]
        P = VGroup()
        for s, n, ya, yb, xa in pl: t = label(s, 0, yb - .1, 30); t.shift(RIGHT * (1.0 - t.get_left()[0])); k = label(n, 0, yb - .1, 30, GOLD); k.shift(RIGHT * (6.55 - k.get_right()[0])); P.add(VGroup(polyline(([[xa + .12, ya]] if xa > -1.2 else [[xa + .08, ya], [-.7, ya]]) + [[.1, yb], [.8, yb]], "#7C8496", 2.2), t, k))
        order = [0, 3, 2, 4, 5, 1]; cue = [("c2", "words"), ("c2", "rivers"), ("c2", "gather"), ("c2", "work"), ("c2", "add"), ("c3", None)]
        for i, (a, b) in zip(order, cue): self.on(a, b) if b else self.until(T[a]); self.play(Create(P[i][0]), FadeIn(P[i][1]), FadeIn(P[i][2]), run_time=.4)
        self.on("c4", "boxes"); m.set(pulsey=0., pulse=.8); self.play(m.to("pulsey", 49.), run_time=1.4, rate_func=linear); m.set(pulse=0); self.on("c4", "fly"); self.play(Create(P[6][0]), FadeIn(P[6][1]), FadeIn(P[6][2]), run_time=.5)
        # ---- down into the first gallery
        self.until(T["d1"] - .4); self.play(FadeOut(P), FadeOut(S), run_time=.35); self.remove(S, *S, P); y0 = floor(1) + 1.5; self.play(*[m.to(k, v) for k, v in dict(zoom=1., stretch=1., merge=0., cam=y0, camx=0., mlp1=.1, bright=.8).items()], *[m.to(f"r{k}", .4) for k in range(12)], run_time=1.7, rate_func=smooth); F = feet(m); m.set(foot=-9, top=99); self.play(FadeIn(F), run_time=.3)
        aim = ValueTracker(9.); swing = ValueTracker(1.); aim.add_updater(lambda a, dt: a.set_value(5.6 + 5.2 * np.sin(self.renderer.time * 1.25) * swing.get_value() + .9 * np.sin(self.renderer.time * 3.1) * swing.get_value())); p = m.at(XS[12], floor(1) + G0 + .36)
        def beam(d):
            a = float(np.clip(aim.get_value() + d, 0, 11.2)); x = np.interp(a, range(13), XS); h = .20 + .82 * ((12 - a) / 11) ** .62; t = (1 - np.cos(np.pi * np.linspace(0, 1, 60))) / 2; return polyline(np.column_stack([p[0] + (x - p[0]) * t, p[1] + h * np.sin(np.pi * t) ** .75]), GOLD, 4 if d == 0 else 2.5, stroke_opacity=1 if d == 0 else .4).set_z_index(4)
        B = always_redraw(lambda: VGroup(beam(0), beam(-2.2), beam(1.9))); self.add(aim); self.play(FadeIn(B), run_time=.4)
        self.on("d3", "know"); swing.set_value(1); aim.clear_updaters(); self.until(T["d3"] + 2.95); self.remove(aim); B.clear_updaters(); qm = label("?", 0, 2.2, 96, GOLD).set_z_index(8); self.play(FadeIn(qm, scale=1.2), run_time=.35); self.until(END - 3.7); self.play(*[FadeOut(x) for x in (B, qm, F)], m.to("water", 0), m.to("shell", 0), run_time=.6); self.remove(m)
        nx, ti = label("Next", 0, .65, 27, DIM), label("Queries, Keys and Values", 0, -.25, 58, INK); self.play(FadeIn(nx), FadeIn(ti), run_time=.5); self.until(END - .5); self.play(FadeOut(nx), FadeOut(ti), run_time=.45); print("animations:", self.renderer.num_plays)
