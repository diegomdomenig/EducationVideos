"""2.10, scene 4: the note is a key and a value. The shot to remember: one river rises alone through twelve floors of notes. Beams and weights are invented."""
from kit import *

T = dict(a1=0.5, a2=10.3, b1=19.5, c1=28.4, d1=48.8)
END = 52.2
MUSIC = [(0, .3), (10, .4), (19, .2), (24, .5), (34, .6), (44, .95), (51, .6)]
DRY = {f"r{k}": -1. for k in range(15)} | dict(r13=1.)


class Notes(Sc):
    sid, T = "s04", T
    def construct(self):
        m = Tower(**(FOLD | dict(r14=-1.))); F = feet(m, SENT + ["full"], gold=(13,)); X = lambda j: m.at(XS[j], 0)[0]; r = np.random.default_rng(3); B = VGroup(*[bars(X(j), 2.98, np.sort(r.dirichlet(np.ones(3) * .8))[::-1] * .11, 6., .11, .04) for j in range(14)]); self.play(FadeIn(m), FadeIn(F), run_time=.4); self.on("a1", "only", d=-.3); self.play(LaggedStart(*[GrowFromEdge(b, DOWN) for b in B], lag_ratio=.04), run_time=.7); self.on("a1", "last", d=-.3); self.play(B[:13].animate.set_opacity(0), B[13].animate.set_color(GOLD), *[m.to(f"r{j}", .15) for j in range(13)], run_time=.6)
        self.on("a1", "looks", d=-.4); self.play(m.to("a13", 1), run_time=1.0)
        # ---- three lists
        self.until(T["a2"] - .35); [t.clear_updaters() for t in F]; self.clear(t=.3); xs = [-4.15, -1.8, .55, 2.9]; xn = 5.75; ys = dict(q=1.95, k=.35, v=-1.25); old = VGroup(*[tile(s, x, -3.15, INK, 32, .78, 1.5) for s, x in zip(("the", "cup", "was", "full")[:4], xs)]); old = VGroup(*[tile(s, x, -3.15, INK, 32, .78, 1.5) for s, x in zip(("until", "the", "cup", "was"), xs)]); new = tile("full", xn, -3.15, GOLD, 32, .78, 1.5)
        beds = VGroup(*[VGroup(Rectangle(width=.5, height=6.2, stroke_width=0, fill_color="#1C202C", fill_opacity=1), *[Line(A(d, -3.1), A(d, 3.1), stroke_width=2, color="#3A4154") for d in (-.25, .25)]).move_to([x - .38, .4, 0]) for x in xs]); R = stream(xn, -2.7, 3.4, self, .5, 1.)
        ang = [.9, .3, -.5, 1.2]; an2 = [.35, .95, .62, 1.35]; vec = lambda a, l=.82: A(l * np.cos(a), l * np.sin(a)) / 2 * 1.7; Q = VGroup(*[query(A(x + .5, ys["q"]) - vec(a), A(x + .5, ys["q"]) + vec(a), ORANGE, 8) for x, a in zip(xs, ang)]); K = VGroup(*[key(A(x + .5, ys["k"]) - vec(a), A(x + .5, ys["k"]) + vec(a), TEAL, 9) for x, a in zip(xs, an2)]); V = VGroup(*[block(x + .5, ys["v"], .62) for x in xs]); lb = VGroup(*[typed([s], -6.7, ys[c] - .1, 34, 0, col)[0] for s, c, col in (("query", "q", ORANGE), ("key", "k", TEALTEXT), ("value", "v", VIOLET))])
        self.play(FadeIn(old), FadeIn(new), FadeIn(beds), FadeIn(R), run_time=.45)
        for c, g, l, s in (("query", Q, lb[0], 0), ("key", K, lb[1], 0), ("value", V, lb[2], 0)): self.on("a2", c, d=-.2); self.play(FadeIn(l), LaggedStart(*[FadeIn(q, scale=.7) for q in g], lag_ratio=.12), run_time=.45)
        self.until(self.at("a2", "need") + .2); q = label("?", xn - 1.12, .1, 72, GOLD); self.play(FadeIn(q), run_time=.3); t = (T["b1"] - .3 - self.renderer.time) / 3
        for g, l in ((Q, lb[0]), (K, lb[1]), (V, lb[2])): self.play(*[p.animate(rate_func=there_and_back).scale(1.22) for p in (*g, l)], run_time=max(.3, t * .92))
        # ---- ask, compare, collect
        self.play(FadeOut(q), run_time=.2); th = ValueTracker(2.35); o = A(xn - .42, ys["k"]); me = redraw(lambda: query(o, o + 1.0 * A(np.cos(th.get_value()), np.sin(th.get_value())), ORANGE, 11, .32).set_z_index(5)); self.on("b1", "query", d=-.3); self.play(FadeIn(me), run_time=.35); self.on("b1", "against", d=-.3); dt = self.left("b1", "key", d=.5) / 4
        for i in (3, 2, 1, 0): bm = Line(o + A(-.2, 0), A(xs[i] + .9, ys["k"]), stroke_width=3 + 9 * (.2, .5, .9, .3)[i], color=ORANGE, stroke_opacity=.75); self.play(th.animate.set_value(np.pi + (.35, .12, -.12, -.3)[i]), ShowPassingFlash(bm, time_width=.9), K[i].animate(rate_func=there_and_back).set_color("#7FF3E8").scale(1.3), run_time=dt)
        self.on("b1", "collects", d=-.3); w_ = (.35, .6, 1.25, .45); cp = VGroup(*[v.copy() for v in V]).set_z_index(6); self.play(LaggedStart(*[c.animate(path_arc=-.5).scale(w).move_to([xn, ys["v"] + .5, 0]) for c, w in zip(cp, w_)], lag_ratio=.15), run_time=1.3); self.play(cp.animate.set_opacity(0).shift(UP * .9), run_time=.35)
        self.on("b1", "nobody", d=-.3); self.play(*[q.animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * 6).rotate(.7).set_opacity(0) for q in Q], FadeOut(lb[0]), run_time=.9)
        # ---- the cache
        self.until(T["c1"] - .35); me.clear_updaters(); self.clear(t=.3); D = {f"r{k}": -1. for k in range(15)}; m = Tower(**(D | dict(cam=floor(1) + 1.5, zoom=1.03, camx=.27, foot=2.4, top=99., bed=1., notes=1., count=0., solid=.6))); self.play(FadeIn(m), run_time=.35); self.on("c1", "leaves", d=-.3); self.play(m.to("count", 13), run_time=1.6, rate_func=linear); self.play(m.to("cam", floor(3) + 1.5), run_time=1.5, rate_func=smooth)
        self.on("c1", "called", d=0.); nm = label("KV cache", 0, -.32, 92, INK); nm[0].set_color(TEALTEXT); nm[1].set_color(VIOLET); bx = RoundedRectangle(width=nm.width + 1.0, height=1.9, corner_radius=.2, stroke_color=EDGE, stroke_width=2.5, fill_color="#0E1017", fill_opacity=.94); g = VGroup(bx, nm).set_z_index(8); self.play(FadeIn(g, scale=.95), run_time=.35); sub = VGroup(label("key", -.95, -1.75, 38, TEALTEXT), label("value", .95, -1.75, 38, VIOLET)).set_z_index(9); sb = RoundedRectangle(width=4.2, height=.85, corner_radius=.15, stroke_width=0, fill_color="#0E1017", fill_opacity=.94).move_to([0, -1.62, 0]).set_z_index(8)
        self.on("c1", "key", 2, -.15); self.play(FadeIn(sb), FadeIn(sub[0]), nm[0].animate(rate_func=there_and_back).scale(1.25), run_time=.4); self.on("c1", "value", 2, -.15); self.play(FadeIn(sub[1]), nm[1].animate(rate_func=there_and_back).scale(1.25), run_time=.4); self.on("c1", "place", d=0.); self.play(m.v["solid"].animate(rate_func=there_and_back).set_value(1.3), run_time=1.5)
        # ---- the shot to remember
        self.until(T["d1"] - 9.4); self.play(FadeOut(g), FadeOut(sub), FadeOut(sb), m.to("cam", floor(1) + .3), m.to("zoom", .95), m.to("solid", .15), run_time=.7); m.set(top=2.45, r13=1.); il = tag(); self.add(il); go = lambda t: (.30 * t + .70 * t ** 2.1); far = dict(zoom=.150, stretch=5.0, cam=24.6, camx=.27)
        self.play(m.v["head"].animate(rate_func=go).set_value(47.6), m.v["top"].animate(rate_func=go).set_value(47.6), m.v["cam"].animate(rate_func=lambda t: max(0., (go(t) * 45.2 - 2.0) / 43.2)).set_value(floor(1) + .3 + 41.3), run_time=6.3); self.play(*[m.to(k, z) for k, z in far.items()], m.to("solid", 1), run_time=1.5, rate_func=smooth); b = bars(m.at(XS[13], 0)[0], 3.43, (.075, .05, .03, .02), 6., .12, .05, GOLD); self.play(LaggedStart(*[GrowFromEdge(q, DOWN) for q in b], lag_ratio=.1), run_time=.35)
        self.on("d1", "one", d=-.3); c = plate("1 climb", m.at(XS[6], 0)[0], 0, 64, GOLD); self.play(FadeIn(c, scale=1.1), run_time=.35); m.set(count=14.); self.close(END)
