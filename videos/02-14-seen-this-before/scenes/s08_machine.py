"""2.14, scene 8: through the machine of 2.1 once more with the castle and the feather, the second district of the city, and where the numbers came from."""
from kit import *
from city import City

T = dict(a1=0.5, a2=7.5, b1=14.0, b2=21.6, c1=31.3, c2=37.9, d1=42.8, d2=48.7, e1=57.3, f1=63.6, f2=72.3, g1=79.1)
END = 86.3
MUSIC = [(0, .4), (8, .6), (30, .75), (42, .85), (54, .6), (60, 1.0), (70, .3), (80, .5), (92, .35), (99, 0)]
XS, floor, G0 = M.XS, M.floor, M.G0
ROW = "castle feather apple fish bottle pencil needle tent umbrella lamp spoon crown castle".split()      # places 8 to 20 of the list read twice
LAST = 12; FOOT = 2.4
FAR = dict(zoom=.128, stretch=3.4, merge=.78, cam=24.9, camx=0., foot=2.4, top=47., bright=0., gold=1.)


def fixed(m, g, x, y):
    """Hang a group on a point of the building; it travels with the camera and keeps its size."""
    c = np.array([x() if callable(x) else x, y() if callable(y) else y]); p = m.at(*c); g.shift(p); g.old = p
    def go(q): n = m.at(x() if callable(x) else x, y() if callable(y) else y); q.shift(n - q.old); q.old = n
    g.add_updater(go); return g


class Flight(S):
    T, sid = T, "s08_machine"
    def construct(self):
        # ---- from outside, dark
        m = M.Machine(shell=1., water=.55, **FAR); m.set(gold=.3); self.play(FadeIn(m), run_time=.5); r = np.random.default_rng(6); qs = [label("?", *m.at(0, floor(k) + 1.5)[:2] + np.array([5.35 * (1 if k % 2 else -1), -.12]), 44, SOFT) for k in range(1, 13)]; self.play(LaggedStart(*[FadeIn(q) for q in qs], lag_ratio=.1), run_time=1.4)
        self.on("a1", "procedure", d=-.4); lo, hi = m.at(0, floor(5) + 1.5), m.at(0, floor(6) + 1.5); hl = [RoundedRectangle(width=5.85, height=.44, corner_radius=.06, stroke_color=GOLD, stroke_width=6, fill_color=GOLD, fill_opacity=.22).move_to(p) for p in (lo, hi)]; self.play(*[FadeIn(h) for h in hl], *[FadeOut(q) for q in qs], run_time=.5); self.on("a1", "test", d=-.2); self.play(*[pop(h, 1.08) for h in hl], run_time=.8)

        # ---- down to the ground
        self.on("a2", "fly", d=-.6); self.play(*[FadeOut(h) for h in hl], run_time=.3); tiles = VGroup(*[card(n, 0, 0, .78, GOLD if k == LAST else INK) for k, n in enumerate(ROW)]); self.play(*[m.to(k, v) for k, v in dict(zoom=1., stretch=1., merge=0., cam=4.15, water=1., gold=1.).items()], run_time=2.2, rate_func=smooth); m.set(top=99.); [fixed(m, t, XS[k], 1.75) for k, t in enumerate(tiles)]; off = ValueTracker(0.); self.play(LaggedStart(*[FadeIn(t) for t in tiles], lag_ratio=.08), run_time=1.0); self.on("a2", "feather", d=-.3); self.play(tiles[1][0].animate.set_stroke(GOLD, 6), run_time=.3)
        self.on("b1", "place", d=-.4); ch = [VGroup(RoundedRectangle(width=.62, height=.42, corner_radius=.09, stroke_color=GOLD, stroke_width=2.5, fill_color="#0E1017", fill_opacity=1), label(str(8 + k), 0, -.075, 22, GOLD)).set_z_index(5) for k in range(13)]; [fixed(m, c, XS[k], 2.72) for k, c in enumerate(ch)]; self.play(LaggedStart(*[FadeIn(c, shift=UP * .2) for c in ch], lag_ratio=.07), run_time=1.1)
        self.on("b1", "mask", d=-.2); self.play(m.to("att1", 1), run_time=.4); self.play(*[m.to(f"a{k}", 1) for k in range(13)], run_time=1.3)

        # ---- block five
        nx = ValueTracker(floor(5) + .78); self.until(self.T["b2"] - .95); m.set(foot=-9.); self.play(m.to("cam", floor(5) + 1.55), m.to("attx", .8), run_time=1.9, rate_func=rate_functions.ease_in_out_sine); [t.clear_updaters() for t in (*tiles, *ch)]; self.remove(*tiles, *ch, tiles); b5 = plate("block 5", 0, 0, 28, INK); fixed(m, b5, -5.55, floor(5) + 3.35)
        feet = VGroup(*[card(n, 0, 0, .74, GOLD if k in (1, LAST) else INK) for k, n in enumerate(ROW)]); [t.move_to([XS[k], -3.35, 0]).set_z_index(6) for k, t in enumerate(feet)]; self.play(FadeIn(feet), FadeIn(b5), run_time=.35)
        hy = m.at(0, floor(5) + G0 + .36)[1]; HH = [hop(XS[k] - .08, XS[k - 1] + .08 if k else -7.4, hy, .4, w=6) for k in range(13)]; self.on("b2", "asked", d=-.3); self.play(LaggedStart(*[Create(h) for h in HH], lag_ratio=.05), run_time=1.0); NN = [note(ROW[k - 1] if k else "crown", 0, 0, .46, GOLD).set_z_index(5) for k in range(13)]; ny = lambda: nx.get_value(); [fixed(m, n, XS[k] + .47, ny) for k, n in enumerate(NN)]; self.on("b2", "hung", d=-.2); self.play(LaggedStart(*[FadeIn(n, scale=1.8) for n in NN], lag_ratio=.05), run_time=.9)
        self.on("b2", "adds", d=-.6); b6 = plate("block 6", 0, 0, 28, GOLD); fixed(m, b6, -5.55, floor(6) + 3.35); self.add(b6); self.play(*[FadeOut(h) for h in HH], run_time=.25); self.play(m.to("cam", floor(6) + 1.55), nx.animate.set_value(floor(6) + .62), run_time=1.9, rate_func=rate_functions.ease_in_out_sine); self.remove(b5)

        # ---- block six
        p1 = m.at(XS[1] + .47, floor(6) + .62); pl = m.at(XS[LAST], floor(6) + .62); self.until(self.T["c1"] - .1); self.play(*[m.to(f"r{k}", .3) for k in range(1, 12) if k != 1], *[NN[k].animate.set_opacity(.3) for k in range(13) if k != 1], *[feet[k].animate.set_opacity(.3) for k in range(13) if k not in (1, LAST)], run_time=.35); Q = query(pl + A(-.05, .15), pl + A(-1.35, 1.15), ORANGE, 14, .44); qt = left_of("castle?", pl[0] - 2.9, pl[1] + 1.25, 36, ORANGE).set_z_index(6); self.on("c1", "query", d=-.3); self.play(GrowFromPoint(Q, pl), FadeIn(qt), run_time=.45); K = key(p1 + A(0, .25), p1 + A(0, 1.2), "#2CC4B6", 14, .42); self.on("c1", "key", d=-.3); self.play(GrowFromPoint(K, p1), pop(NN[1], 1.5), run_time=.5)
        top = 2.55; bm = arch(pl[0] - .05, pl[1] + .1, p1[0], p1[1] + 1.25, top, 12); self.on("c1", "gave", d=-.3); self.play(FadeOut(Q), FadeOut(qt), Create(bm), run_time=.7); pc = plate("96%", p1[0] + 1.6, p1[1] + 1.05, 38, WARM); self.play(FadeIn(pc), run_time=.25); self.on("c1", "value", d=-.3); path = bm[1].copy().reverse_points(); vv = pack("feather", *path.get_start()[:2], .62); self.play(FadeIn(vv, scale=1.4), run_time=.3); self.play(MoveAlongPath(vv, path), run_time=1.1)
        self.play(FadeOut(vv, target_position=A(pl[0], pl[1] + .6), scale=.4), m.to("bright", .8), run_time=.3); self.until(self.T["c2"] - .05); self.play(FadeOut(pc), FadeOut(K), bm[1].animate.set_stroke(opacity=.6), run_time=.25); more = VGroup(*[arch(pl[0] - .05, pl[1] + .1, p1[0] + d, p1[1] + .35, top + .16 * (k + 1), 3.5) for k, d in enumerate((-.06, .06, .0))]); self.play(Create(more), run_time=.7); oth = VGroup(*[arch(XS[b], pl[1] + .1, XS[a], pl[1] + .1, pl[1] + .35 + .15 * (b - a), 4, SOFT) for a, b in ((2, 5), (3, 10), (6, 9), (7, 8), (4, 11), (0, 3))]); self.on("c2", "others", d=-.3); self.play(LaggedStart(*[Create(o) for o in oth], lag_ratio=.12), m.to("others", 1), run_time=1.0)

        # ---- up to the roof
        self.until(self.T["d1"] - .5); [q.clear_updaters() for q in NN]; self.play(*[FadeOut(o) for o in (*NN, bm, more, oth, b6, feet)], run_time=.3); self.play(m.to("cam", M.ROOF + 1.2), *[m.to(f"r{k}", 1) for k in range(12)], run_time=1.7, rate_func=smooth); m.set(top=M.ROOF + 1.6)
        g, p = SHOWN["shown"]["guess"][20], SHOWN["shown"]["chance"][20]; y0, bx = -.55, 1.3; B = VGroup(*[Rectangle(width=1.15, height=max(.05, 3.0 * q), stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([bx + 1.52 * k, y0, 0], aligned_edge=DOWN) for k, q in enumerate(p)]); nm = [label(s.strip(), bx + 1.52 * k, y0 - .45, 29, GOLD if not k else SOFT) for k, s in enumerate(g)]; back = RoundedRectangle(width=7.1, height=4.7, corner_radius=.2, stroke_color="#59617A", stroke_width=2, fill_color="#0E1017", fill_opacity=.93).move_to([3.4, .9, 0]); src = words("GPT-2 small", 18, DIM).move_to([.05, 3.05, 0], aligned_edge=LEFT).set_z_index(9); self.play(FadeIn(back), *[GrowFromEdge(b, DOWN) for b in B], *[FadeIn(n) for n in nm], FadeIn(src), run_time=.5)
        big = card("feather", -3.4, .75, 2.9, GOLD); self.on("d1", "feather", d=-.35); self.play(FadeIn(big, scale=1.25), B[0].animate.set_fill(GOLD), FadeIn(label("90%", bx, y0 + 3.0 * p[0] + .18, 36, GOLD, "BOLD")), run_time=.45)

        # ---- the whole tower, and one lit way through it
        self.on("d2", "first", d=-.5); everything_out(self, m, t=.3); m.set(top=47.); self.play(*[m.to(k, v) for k, v in FAR.items() if k not in ("foot", "top")], m.to("others", 0), run_time=1.6, rate_func=smooth); m.set(foot=2.4); w = lambda x, y: m.at(x, y); self.on("d2", "single", d=-.2); hq = RoundedRectangle(width=5.85, height=.44, corner_radius=.06, stroke_color=SOFT, stroke_width=5).move_to(w(0, floor(8) + 1.5)); q = label("?", 3.5, w(0, floor(8) + 1.5)[1] - .22, 72, SOFT, "BOLD"); self.play(FadeIn(hq), FadeIn(q), run_time=.35)
        self.on("d2", "Now", d=-.1); xa, xb = -1.3, 1.3; self.play(FadeOut(hq), FadeOut(q), run_time=.3); c0, c1 = card("feather", xa, w(0, 2.4)[1] - .62, .72, GOLD), card("castle", xb, w(0, 2.4)[1] - .62, .72, GOLD); y5, y6, yt = (w(0, z)[1] for z in (floor(5) + 1.5, floor(6) + 1.5, 47.)); glow = lambda *q: VGroup(*[VMobject(stroke_color=GOLD, stroke_width=wd, stroke_opacity=o).set_points_as_corners([A(*z) for z in q]) for wd, o in ((26, .12), (8, 1.))])
        up1, across, up2 = glow((xa, c0.get_top()[1]), (xa, y6)), glow((xa, y6), (xb, y6)), glow((xb, y6), (xb, yt + .1)); up0 = glow((xb, c1.get_top()[1]), (xb, y6)); self.play(FadeIn(c0), FadeIn(c1), run_time=.25); self.play(Create(up1), Create(up0), run_time=1.0, rate_func=linear); dt = Dot(A(xa, y5), .13, color=INK).set_z_index(6); self.add(dt); self.play(Create(across), run_time=.45); self.play(Create(up2), run_time=.7, rate_func=linear); out = card("feather", xb, yt + .62, .82, GOLD).set_z_index(6); self.play(FadeIn(out, scale=1.5), run_time=.35)

        # ---- the second district
        self.until(self.T["e1"] - .45); C = City(self, {1: "cleared", 2: "named"}, zoom=2.3, cx=1.0, cy=-.5, level=0); everything_out(self, t=.35); self.add(C); self.play(C.to("level", 1), run_time=.4); self.play(C.state(2, "cleared"), C.flash(2), run_time=1.0); self.play(C.to("zoom", 1), C.to("cx", 0), C.to("cy", 0), run_time=1.5); sg = C.sign(2); self.play(FadeIn(sg), C.flash(2), run_time=1.1)

        # ---- when it was new
        self.until(self.T["f1"] - .25); self.play(FadeOut(sg), C.to("level", 0), run_time=.4); self.remove(C); rr = np.random.default_rng(12); n = 40
        noise = [rr.random((n, n)) ** 1.6 for _ in range(4)]; T4 = [Attn([z, rr.permutation(z.ravel()).reshape(n, n), rr.permutation(z.ravel()).reshape(n, n)], x, .55, 3.05, night=0) for z, x in zip(noise, (-5.05, -1.68, 1.68, 5.05))]; lb = [label(s, x, -1.6, 32, c) for s, x, c in zip(("queries", "keys", "values", "MLP"), (-5.05, -1.68, 1.68, 5.05), (ORANGE, TEALTEXT, VIOLET, SOFT))]; src = tag("illustration"); self.play(*[FadeIn(t) for t in T4], *[FadeIn(l) for l in lb], FadeIn(src), run_time=.5); self.on("f1", "new", d=-.3); self.play(*[t.to("mix", 2) for t in T4], run_time=1.6, rate_func=linear)
        self.on("f1", "no", 1, d=-.5); self.play(*[FadeOut(t) for t in T4], *[FadeOut(l) for l in lb], run_time=.3); F = Folded(1.75, -2.35, 1.0); self.play(*[FadeIn(c) for c in (*F.A, *F.B[:8])], run_time=.35); wild = [ray(A(X12[k], F.head + .04), A(X12[j], F.foot - .04), .12 + .2 * rr.random(), SOFT) for k in range(8) for j in rr.choice(12, 4, replace=False)]; self.play(LaggedStart(*[Create(z) for z in wild], lag_ratio=.02), run_time=.9); self.on("f1", "repeated", d=-.2); q = card(None, X12[8], -2.35, 1.0, WRONG); qm = label("?", X12[8], -2.58, 56, WRONG, "BOLD"); self.play(FadeIn(q), FadeIn(qm, scale=1.3), run_time=.4)

        # ---- pages out of the dark
        self.until(self.T["f2"] - .1); r2 = np.random.default_rng(9); N = 150; px, py, pz, cut, tint = r2.uniform(-9, 9, N), r2.uniform(-6, 6, N), r2.uniform(0, 14, N), r2.integers(0, 999, N), r2.uniform(.75, 1.05, N)
        def pages(mm, c, v):
            t = v["t"]; z = (pz - t) % 14 + .55
            for k in np.argsort(-z):
                if abs(px[k]) < 1.6 and abs(py[k]) < 1.2: continue
                s = 1 / z[k] * 2.6; a = float(np.clip((14 - z[k]) / 8, 0, 1) * np.clip((z[k] - .55) / .25, 0, 1)) * v["a"]
                if a < .01: continue
                w_, h_ = 1.0 * s, 1.36 * s; X, Y = px[k] * s * .75 - w_ / 2, py[k] * s * .75 - h_ / 2
                if X > 7.3 or X + w_ < -7.3 or Y > 4.2 or Y + h_ < -4.2: continue
                shade = float(np.clip(1.15 - z[k] / 13, .16, 1)) * tint[k]; rect(c, X, Y, w_, h_, np.clip(np.array([.93, .92, .88]) * shade, 0, 1), a); q = np.random.default_rng(int(cut[k])); y = .10
                rect(c, X + .09 * w_, Y + h_ * .87, w_ * q.uniform(.35, .75), h_ * .055, np.array([.12, .14, .2]) * 1.0, a * .85); y = .78; pic = q.random() < .4
                if pic: rect(c, X + .09 * w_, Y + h_ * .52, w_ * .82, h_ * .26, np.array([.40, .45, .55]) * shade, a * .8); y = .45
                while y > .08: rect(c, X + .09 * w_, Y + h_ * y, w_ * (.82 if q.random() < .75 else q.uniform(.3, .7)), h_ * .022, np.array([.25, .28, .36]), a * .7); y -= .058
        Pg = Painted(pages, t=0., a=0.); t0 = self.renderer.time; Pg.v["t"].add_updater(lambda q: q.set_value(1.15 * (self.renderer.time - t0))); self.add(Pg.v["t"]); everything_out(self, Pg.v["t"], src, t=.3); Pg.set(a=1.); veil0 = Rectangle(width=14.6, height=8.2, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(-4); self.add(Pg, veil0); self.play(FadeOut(veil0), run_time=.5)
        st = strip(["the", "next", ""], 0, 46, .16, h=1.05, empty=1.7); veil = RoundedRectangle(width=st.width + .7, height=1.75, corner_radius=.2, stroke_width=0, fill_color=BG, fill_opacity=.86).move_to(st).set_z_index(4); st.set_z_index(5); st[2][0].set_stroke(GOLD, 5); self.on("f2", "guessing", d=-.3); self.play(FadeIn(veil), FadeIn(st), run_time=.35); ww = label("word", *st[2].get_center()[:2] + np.array([0, -.16]), 46, GOLD).set_z_index(6); self.on("f2", "word", d=-.2); self.play(FadeIn(ww, scale=1.3), run_time=.3); self.on("f2", "over", 1, d=-.2)
        for _ in range(3): self.play(FadeOut(ww), run_time=.12); self.play(FadeIn(ww, scale=1.2), run_time=.16)
        self.on("f2", "somebody", d=-.2); self.play(*[FadeOut(o) for o in (veil, st, ww)], run_time=.4); self.until(self.T["g1"] + 2.95); veil0.set_fill(opacity=1).set_z_index(20); self.play(FadeIn(veil0), run_time=.5); Pg.v["t"].clear_updaters(); self.remove(Pg, veil0, src)
        nx_, ti = label("Next", 0, .75, 27, DIM), label("What the Internet Looks Like to a Model", 0, -.25, 50, INK); self.play(FadeIn(nx_), FadeIn(ti), run_time=.5); self.until(END - .55); self.play(FadeOut(nx_), FadeOut(ti), run_time=.45); self.until(END - .02); print("animations:", self.renderer.num_plays)
