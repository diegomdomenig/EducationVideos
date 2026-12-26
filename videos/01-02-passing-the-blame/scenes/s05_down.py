"""1.2, scene 5: blame comes down the network, one local slope at a time."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.4, a2=6.2, a3=11.9, b1=15.7, c1=20.2, c2=28.2, c3=31.8, d1=35.0, e1=40.9, e2=44.6, f1=49.1, f2=53.9, g1=61.2, g2=67.9, g3=70.7, h1=78.1, h2=85.0, i1=91.4, j1=97.6, j2=102.8, k1=108.7, k2=116.1, l1=122.1, l2=129.1)
END = 132.8
MUSIC = [(0, .3), (14, .5), (35.5, .2), (41, .5), (70, .4), (82, .8), (95.5, .3), (115, .7)]
A = [4.68, -.25, 0]


F = .5 / 1.05                              # the single node: how far the camera goes in, and where it looks
LOOK = np.array([-.58, 1.72 - .1 * F, 0])


class Down(VoiceScene, MovingCameraScene):
    T, sid = T, "s05"

    def view(self, width=14.2222, at=ORIGIN): return self.camera.frame.animate.set(width=width).move_to(at)

    def construct(self):
        n = Net(); bars = Bars(.2); s = surprise(2.3219); self.add(n.all(), s, bars); low = VGroup(*n.wires.values(), *n.pills.values(), *n.lamps.values(), n.nodes["h"], n.nodes["k"], n.names["h"], n.names["k"], *n.tiles.values(), n.vals["h"], n.vals["k"], n.text); low.save_state(); low.set_opacity(.18)
        gold = lambda k: [n.pills[k][0].animate.set_stroke(GOLD, 3), n.pills[k][1].animate.set_color(GOLD)]; plain = lambda k: [n.pills[k][0].animate.set_stroke(DIM, 1.8), n.pills[k][1].animate.set_color(INK)]
        calc = lambda m, z=36, y=A[1]: words(m, z, INK, "SEMIBOLD").move_to([A[0], y, 0]); note = lambda m, y, z=25, c="#A7AEBD": label(m, A[0], y, z, c)
        tags = dict(n.tags); fly = lambda c, k: AnimationGroup(FadeIn(tags[k], scale=1.25), run_time=.4)
        # ---- the score's own blame
        self.on("a1", "itself"); self.play(Circumscribe(n.nodes["s"], Circle, color=GOLD, buff=.12), run_time=.8); b0 = drop([-1.75, 2.02, 0], [-1.75, 2.6, 0], 0, 0) if False else VGroup(Line([-2.2, 2.6, 0], [-2.2, 2.36, 0], stroke_width=3, color="#FFFFFF"), Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(.1).rotate(PI).move_to([-2.2, 2.31, 0]))
        self.on("a1", "falls"); self.play(s[0].animate(rate_func=there_and_back).stretch(.9, 1, about_edge=DOWN), run_time=.7); self.on("a1", "point"); self.play(grow(b0, .4), run_time=.4); self.play(fly(None, "s"))
        w80 = bars.live[2]; box = always_redraw(lambda: SurroundingRectangle(bars.live[2], color=GOLD, buff=.07, stroke_width=4)); self.on("a2", "eighty"); self.play(FadeIn(box), run_time=.3); lk = calc("0.8  =  80%", 36, .55); self.play(FadeIn(lk), run_time=.4); wd = note("went to the wrong word", -.1); self.on("a2", "wrong"); self.play(FadeIn(wd), run_time=.3)
        self.on("a3", "certain"); no = VGroup(tag("0", [0, 0, 0], 28), typed(["certain and right"], .4, -.09, 25, 0)).move_to([A[0], -1.1, 0]); self.play(FadeIn(no), run_time=.4)
        self.until(T["b1"] - .1); self.remove(box); self.play(FadeOut(lk, wd, no), Restore(low), run_time=.5); self.on("b1", "minus"); self.play(tags["s"].animate(rate_func=there_and_back).scale(1.25), *flare("s", o=.07), run_time=.7)
        # ---- down the two upper wires: the camera goes in, and the arithmetic sits between the two nodes
        self.on("b1", "passes", d=-.3); self.play(FadeOut(bars), self.view(10.2, [-2.2, .98, 0]), fall([wire(a, "s") for a in "hk"], 1.0, .15), run_time=1.1); M = -2.2; row = lambda a, y=.2: VGroup(words(a, 40, GOLD, "SEMIBOLD"), words("×", 34, DIM), words("−0.8", 40, INK, "SEMIBOLD")).arrange(RIGHT, buff=.25).move_to([M, y, 0]); res = lambda m, y=-.48: words(m, 42, INK, "BOLD").move_to([M, y, 0])
        a1, a2 = drop("h", "s", -.17), drop("k", "s", .17); arr = {"hs": a1, "ks": a2}; foc = lambda *k, **o: self.focus(n, *k, arrows=arr, **o)
        foc("s", "hs", "h", t=.35, also=gold("hs")[:0]); self.on("c1", "minus"); self.play(*gold("hs"), run_time=.3); q1, q2, lc = label("first  +1", M, .52, 29), label("score  −4", M, .05, 29), label("local slope: −4", M, -.5, 26, GOLD)
        self.on("c1", "node", 1); self.play(FadeIn(q1), *flare("h"), run_time=.5); self.play(up([wire("h", "s")], .5), run_time=.5); self.play(FadeIn(q2), *flare("s"), run_time=.4); self.on("c1", "local"); self.play(FadeIn(lc), run_time=.35)
        self.until(T["c2"] - .1); self.play(FadeOut(q1, q2, lc), run_time=.25); c1 = row("−4", -.03); nt = VGroup(label("local slope", c1[0].get_x() - .4, -.49, 19, "#A7AEBD"), label("blame from above", c1[2].get_x() + .35, -.49, 19, "#A7AEBD")); self.on("c2", "minus"); self.play(FadeIn(c1[0], nt[0]), run_time=.3); self.on("c2", "minus", 1); self.play(FadeIn(c1[1:], nt[1]), run_time=.3); self.play(fall([wire("h", "s")], .8), grow(a1, .8), run_time=.8)
        r1 = res("= +3.2", -.88).scale(.85); self.on("c3", "plus"); self.play(FadeIn(r1, shift=UP * .1), FadeIn(tags["h"], scale=1.3), *flare("h", o=.07), run_time=.5); lo = label("too loud", -5.95, .82, 26, GOLD); self.on("c3", "loud", d=-.4); self.play(FadeIn(lo), n.nodes["h"].animate(rate_func=there_and_back).scale(1.2), run_time=.6)
        self.until(T["d1"] - .2); self.play(FadeOut(c1, nt, r1, lo), *plain("hs"), run_time=.2); foc("s", "ks", "k", t=.3); self.on("d1", "three"); self.play(*gold("ks"), run_time=.3); em = tag("?", TAGS["k"], 23).set_z_index(4); self.on("d1", "what's"); c2, qm = row("3"), res("= ?"); self.play(FadeIn(em), run_time=.35); self.until(T["d1"] + 2.9); self.play(FadeIn(c2, qm), run_time=.35); self.play(fall([wire("k", "s")], 1.2), grow(a2, 1.2), run_time=1.2)
        r2 = res("= −2.4"); self.on("e1", "minus", 1, d=-.2); self.play(FadeOut(qm, em), run_time=.18); self.play(FadeIn(r2), FadeIn(tags["k"], scale=1.3), *flare("k", o=.07), run_time=.45); self.on("e2", "both"); self.play(*[Flash(P[k], color=GOLD, flash_radius=.55, line_length=.14) for k in "ab"], run_time=.5); hi = label("should be louder", 1.5, .82, 25, GOLD); self.on("e2", "louder", d=-.4); self.play(FadeIn(hi), n.nodes["k"].animate(rate_func=there_and_back).scale(1.2), run_time=.6)

        # ---- the bend is a gate
        self.until(T["f1"] - .2); self.play(FadeOut(c2, r2, hi), *plain("ks"), run_time=.2); foc("h", "k", "s", "hs", "ks", t=.7, also=[self.view(), FadeIn(bars)]); G = lambda x, on: VGroup(polyline([[x - 1.0, -.9], [x, -.9], [x + .95, .05]], INK, 5), Line([x, -1.05, 0], [x, -.75, 0], color=DIM, stroke_width=2)); L_, R_ = 3.65, 5.75
        op, sh = G(L_, 1), G(R_, 0); seg1 = Line([L_, -.9, 0], [L_ + .95, .05, 0], color=GOLD, stroke_width=9); seg2 = Line([R_ - 1.0, -.9, 0], [R_, -.9, 0], color=GOLD, stroke_width=9); tx = [label("open", L_, .55, 28), label("slope 1", L_, -1.6, 28, GOLD), label("shut", R_, .55, 28), label("slope 0", R_, -1.6, 28, GOLD)]
        arrow_in = lambda x, stop: VGroup(Line([x, -1.95, 0], [x, -2.35 if stop else -3.05, 0], color="#FFFFFF", stroke_width=5), (Line([x - .3, -2.42, 0], [x + .3, -2.42, 0], color=WRONG, stroke_width=6) if stop else Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(.14).rotate(PI).move_to([x, -3.1, 0])))
        self.on("f1", "bend"); self.play(FadeIn(op), run_time=.35); self.on("f1", "open"); self.play(FadeIn(tx[0]), Create(seg1), run_time=.4); self.on("f1", "one"); self.play(FadeIn(tx[1]), run_time=.3); y1, y2 = arrow_in(L_, 0), arrow_in(R_, 1); self.on("f1", "straight", d=-.3); self.play(Create(y1[0]), FadeIn(y1[1]), run_time=.5)
        self.on("f2", "shut"); self.play(FadeIn(sh, tx[2]), Create(seg2), run_time=.4); self.on("f2", "zero"); self.play(FadeIn(tx[3]), run_time=.3); self.on("f2", "stops", d=-.3); self.play(Create(y2[0]), FadeIn(y2[1], scale=1.4), run_time=.5); self.on("f2", "both"); self.play(*[Circumscribe(n.nodes[k], Circle, color=GOLD, buff=.1) for k in "hk"], run_time=1.0)

        # ---- a weight's own share
        self.until(T["g1"] - .3); self.play(FadeOut(op, sh, seg1, seg2, *tx, y1, y2), run_time=.35); X = 4.3; w_ = Line([X, -2.6, 0], [X, 1.0, 0], color="#59617A", stroke_width=5); vb = VGroup(Circle(.4, stroke_color=INK, stroke_width=2.8, fill_color=NODE, fill_opacity=1), words("2", 32, INK, "BOLD")).move_to([X, -2.7, 0]); wb = pill("×−4", [X, -.8, 0]).scale(1.35); pb = VGroup(Circle(.4, stroke_color=INK, stroke_width=2.8, fill_color=NODE, fill_opacity=1), words("−8", 30, INK, "BOLD")).move_to([X, 1.05, 0])
        wb.set_z_index(3); vb.set_z_index(3); foc("h", "hs", "s", t=.25); self.play(*gold("hs"), FadeIn(w_, wb), run_time=.35); self.on("g1", "value"); self.play(FadeIn(vb), run_time=.3); self.play(up([w_, wire("h", "s")], .7), run_time=.7); self.play(FadeIn(pb), run_time=.3); vl = typed(["value: 2"], X + .65, -2.8, 28, 0, GOLD, "SEMIBOLD"); self.on("g1", "local"); self.play(vb[0].animate.set_stroke(GOLD, 4), vb[1].animate.set_color(GOLD), FadeIn(vl), run_time=.4)
        ab = VGroup(Line([X + .3, .75, 0], [X + .3, -.3, 0], color="#FFFFFF", stroke_width=4), Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(.11).rotate(PI).move_to([X + .3, -.34, 0])); bt = tag(-.8, [X + .95, .3, 0], 27); self.on("g2", "blame"); self.play(grow(ab, .5), FadeIn(bt), run_time=.5); self.on("g2", "value"); self.play(vb.animate(rate_func=there_and_back).scale(1.2), run_time=.6)
        ow = words("2 × −0.8", 30, INK, "SEMIBOLD").move_to([X + 1.65, -.8, 0]); self.on("g3", "two", 1); self.play(FadeIn(ow, shift=LEFT * .1), run_time=.4); rt = tag(-1.6, [X + 1.65, -1.4, 0], 30); self.on("g3", "minus", 1); self.play(FadeIn(rt, scale=1.2), run_time=.4); self.play(ReplacementTransform(rt, tags["hs"]), run_time=.55)
        # ---- everything below
        self.until(T["h1"] - .55); self.play(FadeOut(w_, vb, wb, pb, vl, ab, bt, ow), *plain("hs"), run_time=.25); foc("s", "hs", "ks", "sc", "h", "k", t=.25); self.play(FadeIn(tags["ks"], scale=1.3), FadeIn(tags["sc"], scale=1.3), run_time=.35)
        self.on("h1", "inputs", d=-.4); foc("h", "k", "a", "b", "ah", "bh", "ak", "bk", "hc", "kc", t=.3); self.play(*[Flash(P[k], color=GOLD, flash_radius=.55, line_length=.14) for k in "ab"], run_time=.5); self.on("h1", "constant"); self.play(*[Circumscribe(n.pills[k], RoundedRectangle if False else Rectangle, color=GOLD, buff=.08) for k in ("hc", "kc")], run_time=.8)
        ar = {k: drop(*k, sd) for k, sd in (("ah", -.17), ("bh", .17), ("ak", -.17), ("bk", .17))}; self.on("h1", "arrives"); arr |= ar; self.play(fall([wire(*k) for k in ar], .9), *[grow(a, .9) for a in ar.values()])
        big = {k: words(num(v), 60, INK, "BOLD").move_to([A[0], .2, 0]) for k, v in (("h", 3.2), ("k", -2.4))}; ti = words("× 1", 34, "#A7AEBD").move_to([A[0], -.6, 0])
        self.on("h2", "three"); self.play(*flare("h", o=.07), FadeIn(big["h"], ti), LaggedStart(*[FadeIn(tags[k], scale=1.4) for k in ("ah", "bh", "hc")], lag_ratio=.35), run_time=1.0); self.on("h2", "minus"); self.play(FadeOut(big["h"]), *flare("h"), run_time=.15); self.play(FadeIn(big["k"]), *flare("k", o=.07), LaggedStart(*[FadeIn(tags[k], scale=1.4) for k in ("ak", "bk", "kc")], lag_ratio=.35), run_time=1.0)
        self.until(T["i1"] - .3); foc(t=.35, also=[FadeOut(big["k"], ti)]); nine = VGroup(label("9 answers", A[0], .35, 40, INK), label("1 trip", A[0], -.35, 40, GOLD)); self.play(FadeIn(nine[0]), run_time=.35); self.on("i1", "one"); self.play(FadeIn(nine[1]), run_time=.35)
        # ---- checked by nudging
        ck = VGroup(label("checked by nudging", A[0], -1.35, 27, "#A7AEBD")); self.on("i1", "check"); self.play(FadeIn(ck), run_time=.3); per = max(.3, (T["j1"] - .55 - self.renderer.time) / 9)
        ticks = VGroup()
        for i, k in enumerate(ORDER):
            m = mark(True, np.array([A[0] + (i - 4) * .4, -1.95, 0]), .13); ticks.add(m); self.play(n.pills[k].animate(rate_func=there_and_back).shift(UP * .07).set_stroke(GOLD), tags[k].animate(rate_func=there_and_back).scale(1.22), FadeIn(m), run_time=per)
        # ---- one node, alone
        self.until(T["j1"] - .3); hid = [s, bars, b0, a1, a2, tags["s"], n.vals["s"], n.names["s"]]; arr = dict(ar); self.play(FadeOut(nine, ck, ticks, *hid), run_time=.25); self.focus(n, "s", "hs", low=.035, arrows=arr, t=.9, also=[self.view(14.2222 * F, LOOK), FadeOut(tags["hs"])])
        def Z(m):                           # drawn for the full frame, then placed inside the close-up
            m.scale(F, about_point=ORIGIN).shift(LOOK); return m.set_z_index(6)
        C = np.array([-3.4, .1, 0]); w3 = P["h"] - P["s"]; w3 = w3 / np.linalg.norm(w3); arrow = lambda a, b: VGroup(Line(a, b, color="#FFFFFF", stroke_width=3.2), Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(.17).rotate(np.arctan2((b - a)[1], (b - a)[0]) - PI / 2).move_to(b))
        sl = Z(VGroup(label("local slope", C[0], .28, 25, "#A7AEBD"), words("−4", 44, GOLD, "BOLD").move_to(C + DOWN * .3))); self.on("j1", "own"); self.play(FadeIn(sl), *gold("hs"), run_time=.4)
        ain = Z(arrow(C + UP * 3.6, C + UP * 1.25)); tin = Z(VGroup(tag(-.8, [C[0] + .85, 2.4, 0], 32), typed(["blame from above"], C[0] + 1.62, 2.28, 28, 0))); self.on("j1", "blame"); self.play(fall([Line(P["s"] + UP * .5, P["s"] + UP * 1.7)], .6), grow(ain, .6), FadeIn(tin), *flare("s", o=.06), run_time=.6)
        aout = Z(arrow(C + w3 * 1.15, C + w3 * 2.25)); tout = Z(VGroup(tag(3.2, [C[0] + .55, -1.75, 0], 32), typed(["blame passed down"], C[0] + 1.32, -1.87, 28, 0))); self.on("j2", "multiply"); self.play(Indicate(sl[1], color=GOLD), tin[0].animate(rate_func=there_and_back).scale(1.2), run_time=.5); self.on("j2", "pass"); self.play(fall([wire("h", "s")], .6), grow(aout, .6), FadeIn(tout), run_time=.6)
        f = Z(VGroup(label("blame below", 4.1, .95, 32), label("=", 4.1, .42, 32, DIM), label("local slope", 4.1, -.1, 32, GOLD), label("× blame above", 4.1, -.65, 32))); fm = MathTex(r"\frac{\partial L}{\partial x}", "=", r"\frac{\partial y}{\partial x}", r"\cdot", r"\frac{\partial L}{\partial y}", color="#A7AEBD").scale(.8).move_to([4.1, -1.65, 0]); fm[2].set_color(GOLD); Z(fm); self.on("j2", "knows"); self.play(FadeIn(f, shift=UP * .05), run_time=.5); self.play(FadeIn(fm), run_time=.4)

        # ---- two wires meet
        self.until(T["k1"] - .35); self.play(FadeOut(sl, ain, tin, aout, tout, f, fm), *plain("hs"), run_time=.2); arr = dict(ar, hs=a1, ks=a2); self.focus(n, arrows=arr, t=.7, also=[self.view(), FadeIn(*hid, tags["hs"])])
        self.on("k1", "not"); self.focus(n, "a", "ah", "ak", "h", "k", low=.15, arrows=arr, t=.6, also=[Circumscribe(n.lamps["a"], Circle, color=GOLD, buff=.1)])
        self.on("k1", "two", d=-.5); m1, m2 = tags["h"].copy(), tags["k"].copy(); self.play(m1.animate.move_to(P["a"] + np.array([-.75, .62, 0])), m2.animate.move_to(P["a"] + np.array([1.0, .62, 0])), fall([wire("a", q) for q in "hk"], 1.1), run_time=1.1)
        su = calc("3.2  −  2.4  =  +0.8", 34); self.on("k1", "adds"); self.play(FadeIn(su), run_time=.35); self.on("k1", "plus"); self.play(FadeOut(m1, target_position=TAGS["a"]), FadeOut(m2, target_position=TAGS["a"]), FadeIn(tags["a"], scale=1.4), run_time=.5)
        self.on("k2", "change", d=-.2); lock = note("“not” is fixed, for now", -1.1, 27); self.play(FadeIn(lock), run_time=.4); self.on("k2", "remember"); self.play(FadeOut(lock), Circumscribe(tags["a"], color=GOLD, buff=.1), run_time=.9); self.play(FadeIn(tags["b"], scale=1.3), run_time=.35)

        # ---- the name
        self.until(T["l1"] - .3); self.focus(n, arrows=arr, t=.45, also=[FadeOut(su)]); r = [label("multiply on the way down", A[0], .75, 25), label("add where wires meet", A[0], .15, 25)]
        cas = [[wire(x, "s") for x in "hk"], [wire(x, y) for x in "ab" for y in "hk"]]; self.on("l1", "multiply"); self.play(FadeIn(r[0]), run_time=.3)
        for ws in cas: self.play(fall(ws, .35), run_time=.35)
        self.on("l1", "add"); self.play(FadeIn(r[1]), run_time=.3); cr = label("the chain rule", A[0], -.95, 36, GOLD); self.on("l1", "chain"); self.play(FadeIn(cr, shift=UP * .1), run_time=.4); bp = label("backpropagation", A[0], -1.85, 35, GOLD); self.on("l2", "top"); self.play(fall([wire(x, "s") for x in "hk"], .5), *flare("s", "h", "k", o=.06), run_time=.6); self.on("l2", "backpropagation"); self.play(FadeIn(bp, scale=1.1), fall([wire(x, y) for x in "ab" for y in "hk"], .7), run_time=.7)
        self.until(END - .5); self.play(*[FadeOut(m) for m in (*r, cr, bp)], run_time=.35); self.until(END - .05); print("animations:", self.renderer.num_plays)
