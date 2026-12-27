"""3.6, scene 5: the last river as a point on a map. Examples carry it to an island; the weights never move."""
from kit import *

T = dict(a1=0.5, b1=8.3, c1=25.2, d1=41.6, e1=50.4)
END = 62.7
MUSIC = [(0, .35), (9, .6), (22, .95), (28, .5), (44, .45), (56, .6), (68, .35)]


class Map(S):
    T, sid = T, "s05_map"
    def construct(self):
        # ---- the river from above
        R = River(0, -4.1, 4.1, gold=True, w=.9, seed=4); m = sea(1.12); m.set_opacity(0); self.add(m); self.play(FadeIn(R), run_time=.4); self.on("a1", "flatten", d=-.3); p0 = A(-2.25, .05); b = boat(A(0, 0)); self.play(R.to("level", 0), FadeIn(b, scale=2.2), run_time=.6); self.remove(R)
        N = {k: island_name(k) for k in ISLANDS}; ill = tag(); C = counter(); self.play(m.animate.set_opacity(1), b.animate.move_to(p0), LaggedStart(*[FadeIn(n) for n in N.values()], lag_ratio=.1), FadeIn(ill), FadeIn(C), run_time=1.6)
        ring = lambda c="#9CC2FF": Circle(.2, stroke_color=c, stroke_width=5).move_to(b).set_z_index(4)
        def ripple(t=.7): r = ring(); self.add(r); self.play(r.animate.scale(4).set_stroke(opacity=0), run_time=t); self.remove(r)
        self.on("a1", "sea", d=-.5); ripple(.9)
        # ---- three pairs
        v = ValueTracker(.04); bx, by, bh = -6.2, -.55, 0; gauge = redraw(lambda: VGroup(RoundedRectangle(width=3.3, height=.34, corner_radius=.08, stroke_color=EDGE, stroke_width=2.4, fill_color="#0E1017", fill_opacity=.9).move_to([-4.95, 3.12, 0]), Rectangle(width=max(.03, 3.14 * v.get_value()), height=.20, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([-6.52, 3.12, 0], aligned_edge=LEFT)).set_z_index(6)); gl = left_of("says the opposite", -6.58, 3.45, 24, INK).set_z_index(6)
        self.until(self.T["b1"] - .1); self.play(FadeIn(gl), FadeIn(gauge), run_time=.3); pairs = [("tall", "short"), ("old", "young"), ("wet", "dry")]; path = [A(-2.25, .05), A(-.35, .95), A(1.55, .15), A(2.95, .28)]; vals = (.38, .72, .93); feet = [plate(f"{a} : {c}", -3.6 + 3.0 * k, -3.35, 30, GOLD) for k, (a, c) in enumerate(pairs)]; trail = VGroup(); self.add(trail)
        cue = [("pair", 1), ("second", 1), ("third", 1)]
        for k in range(3):
            self.on("b1", cue[k][0], d=-.25); self.play(FadeIn(feet[k], shift=UP * .4), run_time=.35)
            if k == 0: self.on("b1", "poured", d=-.3)
            seg = ArcBetweenPoints(path[k], path[k + 1], angle=(-.7, .8, -.5)[k]); tr = VMobject(stroke_color="#7FB2FF", stroke_width=4, stroke_opacity=.55).set_z_index(3); tr.set_points(seg.points); self.play(MoveAlongPath(b, seg), Create(tr), v.animate.set_value(vals[k]), run_time=1.35, rate_func=rate_functions.ease_in_out_sine); self.play(C.animate(rate_func=there_and_back).scale(1.08), run_time=.35)
        isl = Circle(1.25, stroke_color=GOLD, stroke_width=5).stretch(1.2, 0).move_to([3.55, .75, 0]); self.on("b1", "opposites", 2, d=-.4); self.play(Create(isl), pop(N["opposites"], 1.25), run_time=.7)
        # ---- another list, another island (no narration)
        self.until(self.T["b1"] + DUR["b1"] + .15); fr = [plate(f"{a} : {c}", -3.6 + 3.0 * k, -3.35, 30, GOLD) for k, (a, c) in enumerate((("cat", "chat"), ("sun", "soleil"), ("bread", "pain")))]; self.play(FadeOut(isl), *[FadeOut(f, shift=DOWN * .3) for f in feet], run_time=.25); self.play(*[FadeIn(f, shift=UP * .4) for f in fr], run_time=.35)
        seg = CubicBezier(path[3], A(2.0, -1.2), A(-1.6, 1.2), A(-3.45, .85)); tr = VMobject(stroke_color="#7FB2FF", stroke_width=4, stroke_opacity=.55).set_z_index(3); tr.set_points(seg.points); self.play(MoveAlongPath(b, seg), Create(tr), v.animate.set_value(.05), run_time=1.7, rate_func=rate_functions.ease_in_out_sine); self.play(pop(N["French"], 1.25), run_time=.5)
        # ---- the published islands
        self.until(self.T["c1"] - .05); self.on("c1", "islands", d=-.2); self.play(*[pop(n, 1.2) for n in N.values()], run_time=.6); self.on("c1", "colleagues", d=-.5); gauge.clear_updaters(); big = Group(m, b); self.play(*[FadeOut(q) for q in (m, b, *N.values(), *[x for x in self.mobjects if isinstance(x, VMobject) and x.get_z_index() == 3], *fr, gl, gauge, ill, C)], run_time=.5)
        src = cite("redrawn after Hendel et al. 2023, Figure 5"); tl = tower(-4.7, .1, 12, 2.3, 5.2); RV = River(-4.05, -2.8, 3.9, gold=True, w=.36, seed=7); RV.set_z_index(1); ln = label("Llama, 7 billion weights", -4.7, -3.25, 24, SOFT); self.play(FadeIn(tl), FadeIn(RV), FadeIn(src), FadeIn(ln), run_time=.4); self.on("c1", "whole", d=-.2); sl = slice_(mixture(3), -4.05, .55, .5, .3).set_z_index(3); self.play(FadeIn(sl), run_time=.25); self.play(sl.animate.stretch_to_fit_width(6.6).move_to([2.5, .55, 0]), run_time=.6)
        cs = [(0, 46), (-15, 28), (18, 26), (-2, 22), (12, 14), (30, 8), (-32, 15), (-13, 4), (-40, -3), (-25, -5), (0, -3), (15, -4), (45, -4), (30, -16), (-2, -19), (-18, -28), (11, -32), (-10, -39)]; col = ["#AFC6EA", "#9BE08E", "#FF9F43", "#5C9BD6", "#FFC98A", "#DDE08A", "#46B45C", "#A0A6B4", "#CDB8E4", "#B07A6C", "#A886D8", "#C9C23A", "#35C4D6", "#A5DEEA", "#FF9C96", "#D0A59C", "#D2D5DC", "#EE86CF"]; at = lambda x, y: A(2.45 + x * .088, .12 + y * .0705); r = np.random.default_rng(2)
        self.on("c1", "18", d=-.5); ax = RoundedRectangle(width=8.7, height=7.25, corner_radius=.12, stroke_color=EDGE, stroke_width=2).move_to([2.45, .25, 0]); self.play(FadeOut(sl), FadeIn(ax), run_time=.3); G = []; pts = r.normal(0, 1, (18, 50, 2))
        for (cx, cy), c, pp in zip(cs, col, pts):
            d = VMobject(stroke_width=0, fill_color=c, fill_opacity=.92)
            for px, py in pp: d.append_points(Circle(.052).shift(at(cx, cy) + .105 * A(np.clip(px, -2, 2), np.clip(py, -2, 2))).points)
            G.append(d)
        self.play(LaggedStart(*[FadeIn(g.set_z_index(2), scale=.2, target_position=None) for g in G], lag_ratio=.1), run_time=self.left("c1", "heaps", d=-.6, least=2.)); self.play(*[pop(g, 1.35) for g in G], run_time=.7)
        # ---- put one of them into an empty run
        self.until(self.T["d1"] - .05); pick = G[2]; h = Circle(.42, stroke_color=GOLD, stroke_width=5).move_to(at(18, 26)).set_z_index(4); self.play(Create(h), run_time=.3); q = boat(at(18, 26), .13); self.add(q); self.on("d1", "put", d=-.2); self.play(q.animate.move_to([-4.05, .55, 0]), run_time=.7); self.play(FadeOut(q), RV.to("bright", 1), run_time=.25)
        self.play(*[FadeOut(g) for g in (*G, ax, h)], FadeOut(src), run_time=.35); s2 = cite("Hendel et al. 2023, Figure 4"); y0 = -2.1; B = [VGroup(Rectangle(width=1.35, height=4.4 * p, stroke_width=0, fill_color=c, fill_opacity=o).move_to([x, y0 + 2.2 * p, 0]), label(s, x, y0 - .42, 25, SOFT), label(s_, x, y0 - .78, 25, SOFT)) for x, p, c, o, s, s_ in ((.1, .15, INK, .55, "without", "examples"), (2.5, .87, GOLD, 1, "one river", "put in"), (4.9, 1., INK, .95, "with", "examples"))]; base = Line(A(-.9, y0), A(5.9, y0), color=EDGE, stroke_width=3); sk = label("score, compared with the usual run", 2.5, 2.75, 25, SOFT)
        self.play(FadeIn(s2), FadeIn(base), FadeIn(sk), FadeIn(B[0]), FadeIn(B[2]), run_time=.35); self.on("d1", "kept", d=-.3); self.play(GrowFromEdge(B[1][0], DOWN), FadeIn(B[1][1:]), run_time=.6); self.play(FadeIn(label("80 to 90%", 2.5, y0 + 4.4 * .87 + .15, 30, GOLD, "BOLD")), run_time=.25)
        # ---- back on the map, over the weights
        self.until(self.T["e1"] - .55); self.play(*[FadeOut(x) for x in self.mobjects], run_time=.4); m = sea(1.12); N = {k: island_name(k) for k in ISLANDS}; b = boat(p0); C = counter(); ill = tag(); self.play(FadeIn(m), *[FadeIn(n) for n in N.values()], FadeIn(b), FadeIn(C), FadeIn(ill), run_time=.5)
        self.on("e1", "map", d=-.6); W = Wall(0, 0, 14.2, 8, .125, 9, 0.); W.set_z_index(-5); self.add(W); self.play(W.to("level", .55), run_time=.6); self.play(W.to("level", 0), run_time=.7); self.on("e1", "move", d=-.3); self.play(b.animate(path_arc=-.5).move_to([2.95, .28, 0]), run_time=1.2)
        st = stamp(False, 0, 0, 1.15, WRONG, PI + .07).set_z_index(7); st.move_to([.6, .2, 0]); self.on("e1", "upside", d=-.5); self.play(FadeIn(st, scale=1.3), run_time=.35); go = VMobject().set_points_smoothly([A(.6, .2), A(-1.6, .6), A(-2.6, -.4), A(1.2, .3), A(1.9, -1.4)]); self.play(MoveAlongPath(st, go), run_time=self.left("e1", "tell", d=.4, least=1.8)); q = label("?", 1.9, -2.35, 60, GOLD, "BOLD").set_z_index(7); self.play(FadeIn(q, scale=1.4), run_time=.3); self.close(END)


HEAR = json.loads((DATA / "word_times.json").read_text())["s05_map"]; DUR = {k: v[-1][1] + .5 for k, v in HEAR.items()}
