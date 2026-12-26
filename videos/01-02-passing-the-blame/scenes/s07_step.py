"""1.2, scene 7: blame is not learning. One step for one sentence, then two hundred small ones for all four, and the sheet folds."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.5, a2=5.3, b1=10.8, b2=16.8, c1=20.3, d1=24.8, e1=27.1, e2=30.7, f1=36.8, f2=43.6, g1=54.9, g2=57.1, g3=60.6, h1=65.2, h2=71.3)
END = 77.8
MUSIC = [(0, 0.3), (15, 0.6), (21, 0.1), (24, 0.3), (36, 0.4), (41, 0.6), (47, 1), (57.6, 0.8), (63.6, 0.4)]
BIG = dict(size=1.16, cx=0., cy=.75, lift=.55); FINAL = STEPS["200"]


class Step(VoiceScene):
    T, sid = T, "s07"

    def construct(self):
        n = Net(); bars = Bars(.2); s = surprise(2.3219); tags = {k: n.tags[k] for k in (*ORDER, "s", "h", "k", "a", "b")}; b0 = VGroup(Line([-2.2, 2.6, 0], [-2.2, 2.36, 0], stroke_width=3, color="#FFFFFF"), Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(.1).rotate(PI).move_to([-2.2, 2.31, 0])); ar = [drop("h", "s", -.17), drop("k", "s", .17), drop("a", "h", -.17), drop("b", "h", .17), drop("a", "k", -.17), drop("b", "k", .17), b0]
        self.add(n.all(), s, bars, *ar, *tags.values()); say = label("“backpropagation is how", 4.68, .55, 25); say2 = label("a network learns”", 4.68, .1, 25); self.on("a1", "backpropagation"); self.play(FadeIn(say, say2), run_time=.4); self.on("a1", "look"); self.play(FadeOut(say, say2), run_time=.3)
        self.on("a2", "nine"); self.play(LaggedStart(*[tags[k].animate(rate_func=there_and_back).scale(1.25) for k in ORDER], lag_ratio=.12), run_time=1.2); bx = SurroundingRectangle(bars.live[2], color=WRONG, buff=.07, stroke_width=4); self.on("a2", "frowned"); self.play(FadeIn(bx), run_time=.3); self.on("a2", "weight"); self.play(*[n.pills[k].animate(rate_func=there_and_back).scale(1.15).set_stroke(GOLD) for k in ORDER], run_time=.8)
        # ---- one step
        self.on("b1", "blame"); self.play(FadeOut(bx), FadeOut(*ar), *[FadeOut(tags[k]) for k in ("s", "h", "k", "a", "b")], run_time=.4)
        def arrow(k):
            up_ = BLAME[k] < 0; q = PILLS[k] + np.array([-.52 if k in ("ks", "sc", "ak", "bk", "kc") and k not in ("sc", "kc") else .52, 0, 0]); q = PILLS[k] + UP * .36; return Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1).scale(.11).rotate(0 if up_ else PI).move_to(q).set_z_index(5)
        mv = {k: arrow(k) for k in ORDER}; self.on("b1", "every"); self.play(LaggedStart(*[FadeIn(m, scale=2) for m in mv.values()], lag_ratio=.12), run_time=1.1); x0, x1, y = 3.2, 6.2, -.2; sv = ValueTracker(0.); track = Line([x0, y, 0], [x1, y, 0], color=DIM, stroke_width=5); knob = always_redraw(lambda: Circle(.17, stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([x0 + (x1 - x0) * sv.get_value(), y, 0])); sl = label("step size", 4.7, .35, 29); en = VGroup(label("0", x0, y - .62, 22, "#A7AEBD"), label("1", x1, y - .62, 22, "#A7AEBD"))
        self.on("b2", "how"); self.play(FadeIn(track, knob, sl, en), run_time=.4); vv = always_redraw(lambda: words(f"{sv.get_value():.1f}", 40, GOLD, "BOLD").move_to([4.7, -1.45, 0])); self.on("b2", "try", d=-.1) if False else self.on("b2", "tenth", d=-.5); self.add(vv); self.play(sv.animate.set_value(.1), run_time=.5)
        new = DATA["one_sentence_step_0.1"]; nw = new["weights"]; f = [nw[0] + nw[1] + nw[2], nw[3] + nw[4] + nw[5]]; sc = nw[6] * f[0] + nw[7] * f[1] + nw[8]; np_ = {k: pill(weight(k, v, 2), PILLS[k], GOLD).set_z_index(3) for k, v in zip(ORDER, nw)}; vals = {"h": words(f"{f[0]:.2f}", 27, INK, "BOLD").move_to(P["h"]), "k": words(f"{f[1]:.2f}", 27, INK, "BOLD").move_to(P["k"]), "s": words(f"{sc:.1f}", 32, INK, "BOLD").move_to(P["s"])}; [m.set_z_index(4) for m in vals.values()]
        self.on("c1", "smiled", d=-.55); self.play(*[FadeOut(n.pills[k], shift=UP * .12 * np.sign(-BLAME[k])) for k in ORDER], *[FadeOut(tags[k]) for k in ORDER], *[FadeOut(m) for m in mv.values()], *[FadeOut(n.vals[k]) for k in "hks"], run_time=.22); self.play(*[FadeIn(np_[k], shift=UP * .12 * np.sign(-BLAME[k])) for k in ORDER], run_time=.3); s2 = surprise(new["surprise"]); self.play(up([wire(*WIRES[k]) for k in ("ah", "bh", "ak", "bk")], .35), FadeIn(vals["h"], vals["k"]), *flare("h", "k"), FadeOut(s), run_time=.35); self.play(up([wire(*WIRES[k]) for k in ("hs", "ks")], .5), FadeIn(vals["s"], s2), *flare("s"), bars.p.animate.set_value(.954), run_time=.6)
        # ---- ... and the others
        self.on("e1", "now", d=-.25); self.play(FadeOut(track, sl, en), FadeOut(knob), FadeOut(vv), run_time=.3); rows = VGroup(); ps = new["smiled"]
        for i, nm in enumerate(("not unhappy", "happy", "not happy", "unhappy")):
            yy = .75 - .8 * i; ok = nm in ("happy", "not unhappy"); r = VGroup(typed([nm], 2.85, yy, 26, 0), typed([f"{ps[nm]:.0f}%"], 5.25, yy, 26, 0, INK, "SEMIBOLD"), mark(ok, np.array([6.4, yy + .1, 0]), .15)); rows.add(r)
        hs = typed(["smiled"], 5.15, 1.25, 21, 0, "#A7AEBD"); self.play(FadeIn(hs), run_time=.15)
        self.play(LaggedStart(*[FadeIn(r, shift=UP * .1) for r in rows], lag_ratio=.5), run_time=1.5); self.on("e1", "she"); self.play(Indicate(rows[2], color=WRONG, scale_factor=1.08), run_time=.9)
        self.on("e2", "one"); hb = SurroundingRectangle(rows[0], color=GOLD, buff=.13, corner_radius=.1, stroke_width=3.5); self.play(Create(hb), run_time=.5); self.on("e2", "expense"); self.play(*[r[2].animate(rate_func=there_and_back).scale(1.7) for r in rows[2:]], run_time=.8)

        # ---- ask all four
        self.until(T["f1"] - .45); self.play(FadeOut(rows, hb, hs), *[FadeOut(m) for m in (*np_.values(), *vals.values(), s2)], run_time=.2); self.play(FadeIn(*n.pills.values()), FadeIn(*n.vals.values()), FadeIn(s), bars.p.animate.set_value(.2), run_time=.25); bk = label("back to the old weights", 4.7, 1.35, 22, "#A7AEBD"); bp = pill("+3", [4.7, .55, 0]).scale(1.7); lk = DashedLine(PILLS["sc"] + RIGHT * .45, [3.95, .75, 0], color=DIM, stroke_width=2); self.play(FadeIn(bk, bp, lk), n.pills["sc"][0].animate.set_stroke(GOLD, 3.5), run_time=.25)
        old = [n.vals, n.lamps, n.text, s]; four = VGroup()
        for i, nm in enumerate(("happy", "not happy", "unhappy", "not unhappy")):
            fw = DATA["forward"][nm]; y_ = 1 if i in (0, 3) else 0; va, la, tx, sp = Net.values(nm), {k: Net.lamp(k, SENT[nm][j]) for j, k in enumerate("ab")}, Net.sentence(nm), surprise(fw["surprise"]); tg = tag(fw["p_smiled"] - y_, [3.2 + 1.0 * i, -.55, 0], 22, 2); four.add(tg)
            self.play(FadeOut(*old[0].values(), *old[1].values(), old[2], old[3]), run_time=.1); self.play(FadeIn(*va.values(), *la.values(), tx, sp), bars.p.animate.set_value(fw["p_smiled"]), FadeIn(tg, shift=DOWN * .15), run_time=.2); old = [va, la, tx, sp]
        av = np.mean([DATA["forward"][nm]["p_smiled"] - (nm in ("happy", "not unhappy")) for nm in SENT]); at = tag(float(av), [4.7, -1.4, 0], 30, 2); self.on("f1", "average", d=0.1); eq = Line([3.6, -.95, 0], [5.8, -.95, 0], color=DIM, stroke_width=2.5); self.play(Create(eq), FadeIn(at, shift=DOWN * .2), run_time=.5); ll = label("average", 4.7, -2.1, 24, "#A7AEBD"); self.play(FadeIn(ll), run_time=.2)
        q = pill("+3.01", [4.7, .55, 0], GOLD).scale(1.7); self.on("f1", "step", d=-.2); self.turn([bp], [q], .35); self.on("f1", "again", d=-.2); self.play(LaggedStart(*[fall([wire(a, b)], .4) for a, b in (("h", "s"), ("k", "s"), ("a", "h"), ("b", "h"), ("a", "k"), ("b", "k"))], lag_ratio=.12), run_time=.9)

        # ---- the sheet folds
        self.until(T["f2"] - .25); self.clear_all(.35); st, al, cr, az = ValueTracker(0.), ValueTracker(0.), ValueTracker(.55), ValueTracker(float(AZ) - .10)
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
        FAR = "not unhappy"; labs = {c: lab(c) for c in CORNER if c != FAR}; cn = always_redraw(lambda: VGroup(typed(["step"], -6.6, -3.3, 28, 0, "#A7AEBD"), typed([f"{int(st.get_value() + .001)}"], -5.75, -3.3, 44, 0, INK, "BOLD")))
        def below():                        # while its answer is wrong, the far corner hangs under the floor, and so does its name
            x, y = pt(FAR); m = base[FAR].copy(); m.move_to([min(x + .1, 6.85 - m.width / 2), y - .5, 0]); return VGroup(m, mark(False, m.get_center() + DOWN * .5, .17))
        zero = lambda: np.array([*place(1, 1, 0, az=az.get_value(), **BIG), 0]); lit = ValueTracker(0.); zc = lambda: interpolate_color(ManimColor("#C9CDD6"), ManimColor(GOLD), lit.get_value())
        zl = always_redraw(lambda: VGroup(Line(zero() + LEFT * .16, zero() + RIGHT * .42, color=zc(), stroke_width=5), typed(["zero"], zero()[0] + .52, zero()[1] - .09, 25, 0, zc(), "SEMIBOLD")).set_z_index(3))
        lo_ = always_redraw(below); self.play(al.animate.set_value(1), run_time=.35); self.add(*labs.values(), lo_, cn, zl); self.play(*[FadeIn(m) for m in (*labs.values(), lo_, zl)], run_time=.3)
        # the first twelve steps get as long as the other 188 together: the far corner climbs to zero, stops for a breath, and its tick lands
        t0 = self.renderer.time; room = T["g1"] - 1.0 - t0; self.play(st.animate(rate_func=lambda x: x ** 1.7).set_value(12), az.animate(rate_func=linear).set_value(float(AZ)), cr.animate.set_value(1), run_time=room * .50)
        self.play(FadeOut(lo_, scale=.9), lit.animate.set_value(1), Flash(zero(), color=GOLD, flash_radius=.6, line_length=.3, line_stroke_width=5), run_time=.25); labs[FAR] = lab(FAR); up_ = labs[FAR].copy().clear_updaters(); self.play(FadeIn(up_[0]), FadeIn(up_[1], scale=3.2), run_time=.3); self.remove(up_, *up_); self.add(labs[FAR]); self.wait(.45)
        self.play(st.animate(rate_func=lambda x: x ** 1.5).set_value(200), az.animate(rate_func=smooth).set_value(float(AZ) + .12), lit.animate.set_value(0), run_time=T["g1"] - 1.0 - self.renderer.time); self.play(Flash([*pt(FAR), 0], color=GOLD, flash_radius=.5, line_length=.25), run_time=.5)
        pc = {c: words(f"{t_} {FINAL['smiled'][c] if want[c] > 0 else 100 - FINAL['smiled'][c]:.0f}%", 25, GOLD if want[c] > 0 else "#C9CDD6", "SEMIBOLD").set_stroke(BG, 9, 1, background=True) for c, t_ in (("happy", "smiled"), ("not happy", "frowned"), ("unhappy", "frowned"), ("not unhappy", "smiled"))}
        self.play(FadeOut(zl), run_time=.2)
        for c, m in pc.items(): q_ = put(base[c].copy(), c); m.move_to(q_.get_center() + (RIGHT * (q_.width / 2 + .75 + m.width / 2) if c == "not happy" else UP * .46)); m.shift(RIGHT * (q_.get_right()[0] - m.get_right()[0]) if c == "unhappy" else ORIGIN); m.shift(RIGHT * max(0, -6.7 - m.get_left()[0]))
        self.on("g1", "all"); self.play(LaggedStart(*[FadeIn(m, shift=UP * .1) for m in pc.values()], lag_ratio=.2), run_time=.8); self.on("g2", "fold"); self.play(cr.animate(rate_func=there_and_back).set_value(.25), run_time=1.2); self.on("g2", "strong"); self.play(Indicate(pc["not unhappy"], color=GOLD, scale_factor=1.3), run_time=.8)

        # ---- two jobs
        self.until(T["h1"] - .35); self.clear_all(.4); B = [RoundedRectangle(width=5.7, height=4.2, corner_radius=.25, stroke_color=c, stroke_width=3, fill_color=NODE, fill_opacity=.6).move_to([x, 0, 0]) for x, c in ((-3.2, GOLD), (3.2, DIM))]
        w1 = VGroup(label("Which way,", -3.2, 1.2, 34), label("and how steeply?", -3.2, .65, 34)); ic = VGroup(*[Line([-4.6 + 1.4 * k, .1, 0], [-4.6 + 1.4 * k, .1 - l, 0], color="#FFFFFF", stroke_width=5) for k, l in enumerate((.95, .5, .75))]); tip = VGroup(*[Triangle(stroke_width=0, fill_color="#FFFFFF", fill_opacity=1).scale(.14).rotate(PI).move_to(l_.get_end()) for l_ in ic]); n1 = label("backpropagation", -3.2, -1.65, 32, GOLD)
        self.on("h1", "separate"); self.play(Create(B[0]), Create(B[1]), run_time=.6); self.on("h1", "backpropagation"); self.play(FadeIn(n1), run_time=.35); self.on("h1", "way"); self.play(FadeIn(w1[0]), LaggedStart(*[AnimationGroup(Create(a), FadeIn(b)) for a, b in zip(ic, tip)], lag_ratio=.2), run_time=.7); self.on("h1", "steeply", d=-.3); self.play(FadeIn(w1[1]), run_time=.3)
        w2 = label("How far?", 3.2, 1.0, 34); tr = Line([1.7, -.35, 0], [4.7, -.35, 0], color=DIM, stroke_width=5); kn = Circle(.17, stroke_width=0, fill_color=INK, fill_opacity=1).move_to([2.0, -.35, 0]); n2 = label("the optimiser", 3.2, -1.65, 32); self.on("h2", "far", d=-.2); self.play(FadeIn(w2, tr, kn), B[1].animate.set_stroke(INK), run_time=.4); self.play(kn.animate(rate_func=there_and_back).shift(RIGHT * 2.2), run_time=1.3); self.on("h2", "optimiser"); self.play(FadeIn(n2), run_time=.35)
        self.until(END - .45); self.clear_all(.4); print("animations:", self.renderer.num_plays)
