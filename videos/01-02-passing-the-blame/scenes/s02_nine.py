"""1.2, scene 2: the network with nine weights, worked upwards."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.6, a2=4.5, b1=12.8, b2=18.1, c1=22.0, c2=27.2, d1=32.3, d2=34.6, d3=41.3, e1=45.4, e2=50.6, e3=55.0, f1=59.2, f2=63.7, g1=68.5, g2=75.2, h1=81.4, h2=87.7)
END = 92.7
MUSIC = [(0, .5), (12, .3), (40, .5), (60, .4), (75, .7), (88, .4)]


class Nine(VoiceScene):
    T, sid = T, "s02"

    def construct(self):
        n = Net(); self.play(FadeIn(VGroup(*n.nodes.values()), scale=.9), FadeIn(n.text), *[FadeIn(Circle(R[k], stroke_color=DIM, stroke_width=2, fill_color=NODE, fill_opacity=1).move_to(P[k])) for k in "ab"], run_time=.6); faint = VGroup(*[n.wires[k].copy().set_stroke(opacity=.35) for k in WIRES]); self.play(LaggedStart(*[Create(w) for w in faint], lag_ratio=.12), run_time=1.0)
        off = {k: Net.lamp(k, 0) for k in "ab"}
        self.on("a2", "not"); self.play(FadeIn(n.tiles["a"], off["a"]), run_time=.35); self.on("a2", "un"); self.play(FadeIn(n.tiles["b"], off["b"]), run_time=.35)
        yes = typed(["yes = 1", "no = 0"], 3.2, .4, 34, .65); self.on("a2", "yes"); self.play(FadeIn(yes[0]), run_time=.3); self.on("a2", "no"); self.play(FadeIn(yes[1]), run_time=.3)
        self.on("a2", "both"); self.play(FadeOut(off["a"], off["b"]), FadeIn(n.lamps["a"], n.lamps["b"]), *[Flash(P[k], color=INK, flash_radius=.55, line_length=.14) for k in "ab"], run_time=.5)

        # ---- first node
        def sums(s, x=4.75, y=.1, z=35, c=INK): return words(s, z, c, "SEMIBOLD").move_to([x, y, 0])
        halo = lambda k: Circle(R[k] + .13, color=GOLD, stroke_width=3.5).move_to(P[k])
        self.until(T["b1"] - .3); ring = halo("h"); self.play(FadeOut(yes), Create(ring), FadeIn(n.names["h"]), run_time=.5)
        self.on("b1", "both"); self.play(up([n.wires["ah"], n.wires["bh"]], .7), *[FadeOut(faint[k]) for k in (0, 1)], FadeIn(n.wires["ah"], n.wires["bh"]), run_time=.7)
        self.on("b1", "multiplies"); self.play(*[FadeIn(n.pills[k], scale=1.3) for k in ("ah", "bh")], run_time=.4); s2 = sums("1 × 1  +  1 × 1  =  2"); s1 = VGroup(*s2[:7]); self.on("b1", "adds"); self.play(FadeIn(s1), run_time=.35); ws = sums("a weighted sum", y=-.75, z=28, c="#A7AEBD"); self.on("b1", "sum"); self.play(FadeIn(ws, shift=UP * .1), run_time=.3)
        self.on("b2", "two"); self.play(FadeIn(VGroup(*s2[7:])), FadeIn(n.vals["h"], scale=1.4), *flare("h"), FadeIn(n.wires["hc"], n.pills["hc"]), run_time=.45)
        ct = sums("counts the negatives", y=-.75, z=28, c=GOLD); self.on("b2", "counting"); self.turn([ws], [ct], .4)

        # ---- second node
        self.until(T["c1"] - .2); r2 = halo("k"); self.play(FadeOut(*s2, ct), ReplacementTransform(ring, r2), FadeIn(n.names["k"]), run_time=.45); self.focus(n, "k", "a", "b", "text", t=.25); s4 = sums("1  +  1  −  1  =  1"); s3 = VGroup(*s4[:3])
        self.play(up([n.wires["ak"], n.wires["bk"]], .7), *[FadeOut(faint[k]) for k in (2, 3)], FadeIn(n.wires["ak"], n.wires["bk"]), *[FadeIn(n.pills[k], scale=1.3) for k in ("ak", "bk")], run_time=.7); self.play(FadeIn(s3), run_time=.3)
        self.on("c1", "constant"); n.pills["kc"].save_state(); n.pills["kc"].shift(RIGHT * .5).set_opacity(0); self.play(Restore(n.pills["kc"]), FadeIn(n.wires["kc"]), run_time=.45); self.on("c1", "minus"); self.play(FadeIn(VGroup(*s4[3:])), run_time=.35); self.on("c1", "one", 1); self.play(FadeIn(n.vals["k"], scale=1.4), *flare("k"), run_time=.4)
        s5 = sums("1  +  0  −  1  =  0", y=-.75, c="#A7AEBD"); w5 = sums("one negative", y=-1.35, z=25, c="#A7AEBD"); w4 = sums("both", y=.62, z=25, c=GOLD); self.on("c2", "single"); self.play(FadeIn(s5, w5), run_time=.4); self.on("c2", "only"); self.play(FadeIn(w4), s4.animate.set_color(GOLD), run_time=.4)

        # ---- the score
        self.until(T["d1"] - .25); r3 = halo("s"); self.play(FadeOut(*s4, s5, w5, w4), ReplacementTransform(r2, r3), FadeIn(n.names["s"]), run_time=.45); self.focus(n, "h", "k", "s", low=.3, t=.25)
        X, yy = 4.55, lambda v: -2.95 + (v + 6) * .38; ax = VGroup(Line([X, yy(-6), 0], [X, yy(4), 0], color=DIM, stroke_width=2.5), *[Line([X - .09, yy(v), 0], [X + .09, yy(v), 0], color=DIM, stroke_width=2) for v in range(-6, 5)], *[words(f"{v}".replace("-", "−"), 22, "#A7AEBD").move_to([X - .4, yy(v), 0]) for v in (-6, -4, -2, 0, 2, 4)])
        head = typed(["score for “smiled”"], 0, yy(4) + .35, 26, 0, INK, "SEMIBOLD"); head.shift(RIGHT * (X - head.get_center()[0])); self.play(FadeIn(ax, head), run_time=.4); v = ValueTracker(3.); dot = always_redraw(lambda: VGroup(glow_dot([X, yy(v.get_value()), 0], .11, GOLD), words(f"{round(v.get_value()) + 0:d}".replace("-", "−"), 32, GOLD, "BOLD").move_to([X + .55, yy(v.get_value()), 0])))
        self.on("d2", "three"); self.play(FadeIn(dot), FadeIn(n.wires["sc"], n.pills["sc"]), run_time=.4)
        def leg(a, b): return Arrow([X + 1.55, yy(a), 0], [X + 1.55, yy(b), 0], buff=0, color=INK, stroke_width=4, max_tip_length_to_length_ratio=.12)
        self.on("d2", "loses"); self.play(FadeOut(faint[4]), FadeIn(n.wires["hs"], n.pills["hs"]), run_time=.35); a1 = leg(3, -5); l1 = words("−4 × 2", 25, INK, "SEMIBOLD").move_to([X + 1.55, yy(3) + .25, 0]); self.play(*flare("h"), up([n.wires["hs"]], .8), v.animate.set_value(-5), GrowArrow(a1), FadeIn(l1), run_time=1.5)
        self.on("d2", "wins"); self.play(FadeOut(faint[5]), FadeOut(a1, l1), FadeIn(n.wires["ks"], n.pills["ks"]), run_time=.35); a2 = leg(-5, -2); l2 = words("+3 × 1", 25, INK, "SEMIBOLD").move_to([X + 1.55, yy(-2) + .28, 0]); self.play(*flare("k"), up([n.wires["ks"]], .8), v.animate.set_value(-2), GrowArrow(a2), FadeIn(l2), run_time=1.3)
        s6 = words("3  −  8  +  3  =  −2", 32, INK, "SEMIBOLD").move_to([X + .1, yy(4) + 1.2, 0]); self.on("d3", "three"); self.play(FadeOut(a2, l2), FadeIn(s6), run_time=.4); self.on("d3", "minus", 1); self.play(FadeIn(n.vals["s"], scale=1.4), *flare("s"), run_time=.4)

        # ---- the score becomes a chance
        self.until(T["e1"] - .1); bars = Bars(.5); self.focus(n, "s", t=.3, also=[FadeOut(s6), FadeOut(r3)]); bars.p.clear_updaters(); go = ValueTracker(-2.); self.play(v.animate.set_value(0), FadeIn(bars), run_time=.9); bars.p.add_updater(lambda m: m.set_value(1 / (1 + 2 ** -v.get_value()))); self.add(bars.p)
        od = lambda s: words(s, 29, GOLD, "SEMIBOLD").move_to([6.05, yy(0), 0]); o = od("1 to 1"); self.on("e1", "equally"); self.play(FadeIn(o), run_time=.3)
        def odds(s, val, t=.5):
            nonlocal o; q = od(s); self.play(FadeOut(o), run_time=.12); self.play(FadeIn(q), v.animate.set_value(val), run_time=t - .1); o = q
        self.on("e2", "doubles"); odds("2 to 1", 1); self.on("e2", "down"); odds("1 to 1", 0, .3); self.on("e2", "halves", d=-.2); odds("1 to 2", -1); self.on("e3", "minus"); odds("1 to 4", -2, .7); self.on("e3", "twenty"); self.play(Circumscribe(bars.live[1], color=GOLD, buff=.08), run_time=.8)

        # ---- surprise
        s = surprise(2.3219); self.on("f1", "surprise"); self.play(FadeOut(VGroup(ax, head, o)), FadeOut(dot), LaggedStart(*[FadeIn(q, shift=DOWN * .5) for q in s[0]], lag_ratio=.5), FadeIn(s[2]), run_time=1.0); self.add(s); self.on("f2", "two"); self.play(FadeIn(s[1], shift=LEFT * .1), run_time=.35); lo = words("the loss", 30, GOLD, "SEMIBOLD").move_to([4.7, .3, 0]); ln = words("= surprise at the right word", 25, INK).move_to([4.7, -.25, 0]); self.on("f2", "loss"); self.play(FadeIn(lo, ln), run_time=.4)

        # ---- nine of them
        self.on("g1", "nine"); self.focus(n, t=.3, also=[FadeOut(lo, ln)]); k_ = ValueTracker(0); cnt = always_redraw(lambda: words(str(int(k_.get_value() + .01)), 120, INK, "SEMIBOLD").move_to([4.7, -.35, 0])); self.add(cnt)
        def count(keys, line, word, i):
            self.on(line, word, i)
            for q in keys: n.pills[q].save_state(); self.play(n.pills[q].animate.scale(1.18).set_stroke(GOLD), k_.animate.increment_value(1), run_time=.17)
        count(["ah", "bh", "ak", "bk", "hs", "ks"], "g1", "six", 0); count(["hc", "kc", "sc"], "g1", "three", 0); w = words("weights", 40, GOLD, "SEMIBOLD").move_to([4.7, -1.5, 0]); self.on("g2", "weights"); self.play(FadeIn(w, shift=UP * .1), run_time=.35); self.until(T["h1"] - .5); self.play(FadeOut(w), FadeOut(cnt), *[Restore(n.pills[q]) for q in ORDER], run_time=.4)

        # ---- four sentences
        bars.p.clear_updaters(); names = list(SENT); old = [n.vals, n.lamps, n.text, s]; right = [1, 0, 0, 1]
        for i, nm in enumerate(names):
            self.on("h1", ["happy", "happy", "unhappy"][i], [0, 1, 0][i], -.35) if i < 3 else self.until(T["h2"] - .1)
            f = DATA["forward"][nm]; la = {k: Net.lamp(k, SENT[nm][j]) for j, k in enumerate("ab")}; va, tx, sp = Net.values(nm), Net.sentence(nm), surprise(f["surprise"])
            self.turn([*old[0].values(), *old[1].values(), old[2], old[3]], [*la.values(), tx], .3); self.play(up([wire(*w) for w in WIRES.values()], .45), FadeIn(*va.values(), sp), *flare("h", "k", "s"), bars.p.animate.set_value(f["p_smiled"]), run_time=.45); old = [va, la, tx, sp]
            y = .75 - .75 * i; r = typed([nm], 3.0, y, 28, 0, INK if i < 3 else INK, "MEDIUM"); self.play(FadeIn(r), FadeIn(mark(i < 3, np.array([6.15, y + .1, 0]))), run_time=.3)
        self.on("h2", "two"); self.play(*[Flash(P[k], color=GOLD, flash_radius=.55, line_length=.14) for k in "ab"], run_time=.6)
        self.until(END - .1); print("animations:", self.renderer.num_plays)
