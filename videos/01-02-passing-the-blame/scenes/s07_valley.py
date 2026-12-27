"""1.2, scene 7: blame is not learning. One step for one sentence, a valley for all four, and two hundred steps that fold the sheet."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.4, a2=10.2, b1=18.9, b2=26.3, c1=38.0, c2=47.5, d1=56.7, d2=65.2)
END = 74.4
MUSIC = [(0, .3), (10, .6), (17, .1), (19, .4), (38, .6), (52, 1), (57, .6), (70, .4)]
BIG = dict(size=1.16, cx=0., cy=.75, lift=.55); FINAL = STEPS["200"]


class Valley(VoiceScene):
    T, sid = T, "s07"

    def construct(self):
        n = Net(); bars = Bars(.2); s = surprise(2.3219); tags = {k: n.tags[k] for k in (*ORDER, "s", "h", "k", "a", "b")}; ar = [drop("h", "s", -.17), drop("k", "s", .17), drop("a", "h", -.17), drop("b", "h", .17), drop("a", "k", -.17), drop("b", "k", .17), first_blame()]; self.add(n.all(), s, bars, *ar, *tags.values())
        say = VGroup(label("“backpropagation is how", 4.75, .75, 25), label("a network learns”", 4.75, .3, 25)); self.on("a1", "backpropagation"); self.play(FadeIn(say), run_time=.4); self.on("a1", "nine", d=-.2); self.play(LaggedStart(*[tags[k].animate(rate_func=there_and_back).scale(1.25) for k in ORDER], lag_ratio=.12), run_time=1.3); bx = SurroundingRectangle(bars.live[2], color=WRONG, buff=.07, stroke_width=4); self.on("a1", "frowned"); self.play(FadeIn(bx), run_time=.3); self.on("a1", "nobody"); self.play(*[n.pills[k].animate(rate_func=there_and_back).scale(1.18).set_stroke(GOLD) for k in ORDER], run_time=.9)
        # ---- one step, for our sentence
        self.until(T["a2"] - .2); self.play(FadeOut(bx, say), FadeOut(*ar), *[FadeOut(tags[k]) for k in ("s", "h", "k", "a", "b")], run_time=.35); mv = {k: head(PILLS[k] + (UP if BLAME[k] < 0 else DOWN) * .36, BLAME[k] > 0, .12).set_color(GOLD).set_z_index(5) for k in ORDER}; mv["hc"].move_to(PILLS["hc"] + RIGHT * .44); self.on("a2", "every", d=-.1); self.play(LaggedStart(*[FadeIn(m, scale=2) for m in mv.values()], lag_ratio=.1), run_time=.9); tn = label("a tenth of the blame", 4.75, .35, 28, GOLD); self.on("a2", "tenth", d=-.3); self.play(FadeIn(tn), run_time=.3)
        new = DATA["one_sentence_step_0.1"]; nw = new["weights"]; f = [nw[0] + nw[1] + nw[2], nw[3] + nw[4] + nw[5]]; sc = nw[6] * f[0] + nw[7] * f[1] + nw[8]; np_ = {k: pill(weight(k, v, 2), PILLS[k], GOLD).set_z_index(3) for k, v in zip(ORDER, nw)}; vals = {"h": words(f"{f[0]:.2f}", 27, INK, "BOLD").move_to(P["h"]), "k": words(f"{f[1]:.2f}", 27, INK, "BOLD").move_to(P["k"]), "s": words(f"{sc:.1f}", 32, INK, "BOLD").move_to(P["s"])}; [m.set_z_index(4) for m in vals.values()]
        self.on("a2", "smiled", d=-.5); self.play(*[FadeOut(n.pills[k], shift=UP * .12 * np.sign(-BLAME[k])) for k in ORDER], *[FadeOut(tags[k]) for k in ORDER], *[FadeOut(m) for m in mv.values()], *[FadeOut(n.vals[k]) for k in "hks"], run_time=.22); self.play(*[FadeIn(np_[k], shift=UP * .12 * np.sign(-BLAME[k])) for k in ORDER], run_time=.3); s2 = surprise(new["surprise"]); self.play(up([wire(*WIRES[k]) for k in ("ah", "bh", "ak", "bk")], .35), FadeIn(vals["h"], vals["k"]), *flare("h", "k"), FadeOut(s), run_time=.35); self.play(up([wire(*WIRES[k]) for k in ("hs", "ks")], .5), FadeIn(vals["s"], s2), *flare("s"), bars.p.animate.set_value(.954), run_time=.8); tk = mark(True, np.array([4.7, -.9, 0]), .45); self.on("a2", "are"); self.play(FadeOut(tn), FadeIn(tk, scale=1.5), run_time=.35); self.play(tk.animate(rate_func=there_and_back).scale(1.15), run_time=1.0)
        # ---- ... and the others
        self.until(T["b1"] - .15); self.play(FadeOut(tk), run_time=.15); ps = new["smiled"]; rows = VGroup(); hs = typed(["smiled"], 5.3, 1.3, 23, 0, "#A7AEBD")
        for i, nm in enumerate(("not unhappy", "happy", "not happy", "unhappy")):
            y = .72 - .8 * i; ok = nm in ("happy", "not unhappy"); rows.add(VGroup(typed([nm], 2.85, y, 28, 0), typed([f"{ps[nm]:.0f}%"], 5.38, y, 28, 0, INK, "SEMIBOLD"), mark(ok, np.array([6.5, y + .1, 0]), .16)))
        self.play(FadeIn(hs), LaggedStart(*[FadeIn(r, shift=UP * .1) for r in rows], lag_ratio=.4), run_time=1.3); self.on("b1", "smiles"); self.play(Indicate(rows[3], color=WRONG, scale_factor=1.12), run_time=.9); self.on("b1", "one"); hb = SurroundingRectangle(rows[0], color=GOLD, buff=.13, corner_radius=.1, stroke_width=3.5); self.play(Create(hb), run_time=.5)
        # ---- the curve becomes a valley
        self.until(T["b2"] - .3); self.clear_all(.35); ch = Chart(); ly, lx = typed(["surprise, in bits"], ch.x0 - .3, 3.12, 28, 0, GOLD, "SEMIBOLD"), typed(["the weight that is −4"], 0, ch.y0 - .98, 27, 0); lx.shift(RIGHT * (ch.x1 - lx.get_right()[0])); one = label("our sentence", 2.6, 1.9, 40); self.add(ch.line, ch.ball); self.play(FadeIn(ch.axes_, ly, lx, ch.line, ch.ball), run_time=.35); self.play(FadeIn(one), run_time=.25)
        self.on("b2", "up", d=-.8); self.play(ch.at.animate(rate_func=lambda x: x ** 1.3).set_value(-.25), run_time=2.2); four = label("average of all four", 2.0, 2.4, 40, GOLD); self.on("b2", "but", d=-.1); self.play(ch.at.animate.set_value(-4), FadeOut(one), run_time=.8); pull = Arrow([1.9, .4, 0], [-.6, .4, 0], buff=0, color=INK, stroke_width=8, max_tip_length_to_length_ratio=.14); pt = label("“not happy”, “unhappy”", 1.6, .8, 32); self.on("b2", "single", d=-.2); self.play(GrowArrow(pull), FadeIn(pt), run_time=.5)
        self.on("b2", "average", d=-.2); self.play(FadeOut(pull, pt), run_time=.2); self.play(ch.mix.animate.set_value(1), FadeIn(four), run_time=self.t("b2", "valley") - self.renderer.time + .3); self.play(ch.line.animate(rate_func=there_and_back).set_opacity(1) if False else four.animate(rate_func=there_and_back).scale(1.08), run_time=.6)
        # ---- rolling down it
        self.on("c1", "average", d=-.1); tg = ch.tangent(half=1.1); self.play(GrowFromCenter(tg), run_time=.4); roll = DATA["valley"]["roll"]; dots = VGroup(); self.add(dots); marks = [self.t("c1", "small")] + [self.t("c1", "work")]; self.on("c1", "small", d=-.2)
        def step(w, t):
            nonlocal tg; d_ = Dot(ch.on(), .07, color=GOLD).set_z_index(2); dots.add(d_); self.play(FadeOut(tg), run_time=.12); self.play(ch.at.animate.set_value(w), run_time=t); tg = ch.tangent(half=1.1); self.play(GrowFromCenter(tg), run_time=.2)
        step(roll[1], .6); self.on("c1", "changed", d=-.7); step(roll[2], .5); self.on("c1", "roll", d=-.4)
        for w in roll[3:8]: step(w, .3)
        # ---- all nine at once: the sheet folds
        self.until(T["c2"] - .25); self.clear_all(.35); self.remove(ch.line, ch.ball); st, al, cr, az = ValueTracker(0.), ValueTracker(0.), ValueTracker(.55), ValueTracker(float(AZ) - .10)
        def W_(x):
            i = min(199, int(x)); u = np.array(STEPS[str(i)]["weights"]); v = np.array(STEPS[str(i + 1)]["weights"]); r = u + (v - u) * (x - i)
            if x > 13:                      # exact up to the crossing at step 12; after that the small zigzag of the steps is smoothed for the eye, and the end is exact
                lo, hi_ = max(0, i - 6), min(200, i + 7); k = min(1, (x - 13) / 8, (200 - x) / 8); r = (1 - k) * r + k * np.mean([STEPS[str(j)]["weights"] for j in range(lo, hi_)], 0)
            return tuple(np.round(r, 5))
        SH = dict(BIG); view = Pixels(draw_sheet, lambda: dict(heights=("net", *W_(st.get_value())), alpha=al.get_value(), crease=cr.get_value(), at=min(1.02, max(.88, -W_(st.get_value())[5] / W_(st.get_value())[3])), az=az.get_value(), **SH)); self.add(view)
        val = lambda c: float(score_sheet(W_(st.get_value()))(*map(float, CORNER[c]))); pt = lambda c: place(*CORNER[c], val(c), az=az.get_value(), **BIG); base = {c: label(c, 0, 0, 29).set_stroke(BG, 9, 1, background=True) for c in CORNER}; want = {"happy": 1, "not unhappy": 1, "not happy": -1, "unhappy": -1}
        def put(m, c):
            x, y = pt(c); w = m.width / 2; return m.move_to([x + .3 + w, y + .08, 0] if c == "not happy" else [x - .25 - w, y + .42, 0] if c == "unhappy" else [min(x, 6.6 - w) if x > 0 else max(x, -6.65 + w), y + .42, 0])

        def lab(c):
            def d():
                m = put(base[c].copy(), c); ok = val(c) * want[c] > 0; k = mark(ok, m.get_center() + (LEFT if c in ("not unhappy", "unhappy") else RIGHT) * (m.width / 2 + .38), .17); return VGroup(m, k)
            return always_redraw(d)
        FAR = "not unhappy"; labs = {c: lab(c) for c in CORNER if c != FAR}; cn = always_redraw(lambda: VGroup(typed(["step"], -6.6, -3.3, 30, 0, "#A7AEBD"), typed([f"{int(st.get_value() + .001)}"], -5.7, -3.3, 50, 0, INK, "BOLD")))
        def below():                        # while its answer is wrong, the far corner hangs under the floor, and so does its name
            x, y = pt(FAR); m = base[FAR].copy(); m.move_to([min(x + .1, 6.85 - m.width / 2), y - .5, 0]); return VGroup(m, mark(False, m.get_center() + DOWN * .5, .17))
        zero = lambda: np.array([*place(1, 1, 0, az=az.get_value(), **BIG), 0]); lit = ValueTracker(0.); zc = lambda: interpolate_color(ManimColor("#C9CDD6"), ManimColor(GOLD), lit.get_value())
        zt = typed(["zero"], 0, 0, 25, 0, INK, "SEMIBOLD"); zl = always_redraw(lambda: VGroup(Line(zero() + LEFT * .16, zero() + RIGHT * .42, color=zc(), stroke_width=5), zt.copy().shift(zero() + np.array([.52, -.09, 0])).set_color(zc())).set_z_index(3))
        lo_ = always_redraw(below); self.play(al.animate.set_value(1), run_time=.35); self.add(*labs.values(), lo_, cn, zl); self.play(*[FadeIn(m) for m in (*labs.values(), lo_, zl)], run_time=.3)
        self.on("c2", "two", d=0); t0 = self.renderer.time; room = T["d1"] - .8 - t0; self.play(st.animate(rate_func=lambda x: x ** 1.5).set_value(12), az.animate(rate_func=linear).set_value(float(AZ)), cr.animate.set_value(1), run_time=room * .45)
        self.play(FadeOut(lo_, scale=.9), lit.animate.set_value(1), Flash(zero(), color=GOLD, flash_radius=.6, line_length=.3, line_stroke_width=5), run_time=.25); labs[FAR] = lab(FAR); up_ = labs[FAR].copy().clear_updaters(); self.play(FadeIn(up_[0]), FadeIn(up_[1], scale=3.2), run_time=.3); self.remove(up_, *up_); self.add(labs[FAR]); self.wait(.35)
        self.play(st.animate(rate_func=lambda x: x ** 1.5).set_value(200), az.animate(rate_func=smooth).set_value(float(AZ) + .12), lit.animate.set_value(0), run_time=max(1, T["d1"] - .6 - self.renderer.time)); self.play(Flash([*pt(FAR), 0], color=GOLD, flash_radius=.5, line_length=.25), FadeOut(zl), run_time=.5)
        # ---- the little one had to go up
        self.on("d1", "little", d=-.7); self.clear_all(.35); end = FINAL["weights"]; m = Net(); fp = {k: pill(weight(k, v, 2), PILLS[k], INK).set_z_index(3) for k, v in zip(ORDER, end)}; [x.set_opacity(0) for x in ()]; fv = STEPS["200"]["smiled"]["not unhappy"]; h_, k_ = end[0] + end[1] + end[2], end[3] + end[4] + end[5]; sc = end[6] * h_ + end[7] * k_ + end[8]; ev = {"h": words(f"{h_:.1f}", 32, INK, "BOLD").move_to(P["h"]), "k": words(f"{k_:.1f}", 32, INK, "BOLD").move_to(P["k"]), "s": words(f"{sc:.1f}", 32, INK, "BOLD").move_to(P["s"])}; [x.set_z_index(3) for x in ev.values()]
        b2 = Bars(fv / 100); s3 = surprise(-np.log2(fv / 100)); self.play(FadeIn(*m.wires.values(), *m.nodes.values(), *m.names.values(), *m.tiles.values(), *m.lamps.values(), m.text, *fp.values(), *ev.values(), b2, s3), run_time=.4); r = ring("ah").stretch(1.12, 0); self.play(FadeIn(r, scale=1.6), run_time=.3); was = VGroup(pill("×1", [3.45, -.4, 0]).scale(1.5), Arrow([4.15, -.4, 0], [5.05, -.4, 0], buff=0, color=INK, stroke_width=6, max_tip_length_to_length_ratio=.25), pill(weight("ah", end[0], 2), [5.85, -.4, 0], GOLD, GOLD).scale(1.5)); self.on("d1", "wanted"); self.play(FadeIn(was[0]), run_time=.3); self.on("d1", "higher", d=-.4); self.play(GrowArrow(was[1]), FadeIn(was[2], scale=1.2), run_time=.5); self.on("d1", "other"); self.play(up([stem("ah")], .9), run_time=.9)
        # ---- two jobs, on the valley
        self.until(T["d2"] - .3); self.clear_all(.35); ch = Chart(y1=2.3); ch.mix.set_value(1); ch.at.set_value(-5.1); self.play(FadeIn(ch.line, ch.ball), run_time=.35); hd = label("two separate jobs", 0, 3.15, 38); self.on("d2", "separate", d=-.2); self.play(FadeIn(hd), run_time=.3); tg = ch.tangent(half=1.3); self.on("d2", "backpropagation", d=-.2); p = ch.on(); u = tg.get_end() - tg.get_start(); u = u / np.linalg.norm(u); go = Arrow(p + UP * .35, p + UP * .35 + u * 1.9, buff=0, color=GOLD, stroke_width=9, max_tip_length_to_length_ratio=.2); w1 = VGroup(label("which way?", -1.35, 1.0, 38, GOLD), label("backpropagation", -1.35, .5, 27, "#A7AEBD")); self.play(GrowFromCenter(tg), FadeIn(w1[1]), run_time=.4); self.on("d2", "way", d=-.2); self.play(GrowArrow(go), FadeIn(w1[0]), run_time=.4)
        w2 = VGroup(label("how far?", 2.75, 1.0, 38), label("the optimiser", 2.75, .5, 27, "#A7AEBD")); self.on("d2", "something", d=-.1); self.play(FadeIn(w2[1]), run_time=.3); self.on("d2", "decides"); self.play(FadeIn(w2[0]), FadeOut(tg), ch.at.animate.set_value(-4.5), run_time=.4); self.play(ch.at.animate.set_value(-1.3), FadeOut(go), run_time=.55); self.play(ch.at.animate.set_value(-3.4), run_time=.45)
        self.until(END - .4); self.clear_all(.35); print("animations:", self.renderer.num_plays)
