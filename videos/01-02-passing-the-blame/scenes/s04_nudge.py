"""1.2, scene 4: one nudge, one slope. Then nine of them, all sharing the last stretch."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.4, a2=5.6, b1=9.8, c1=15.8, c2=21.8, d1=31.0, d2=36.7, e1=41.9)
END = 45.1
MUSIC = [(0, .4), (14, .5), (30, .3), (38, .7)]


class Nudge(VoiceScene):
    T, sid = T, "s04"

    def construct(self):
        n = Net(); bars = Bars(.2); s = surprise(2.3219); self.add(n.all(), s, bars); d = DATA["nudge_on_screen"]
        gold = lambda p: [p[0].animate.set_stroke(GOLD, 3).set_fill("#3A3726"), p[1].animate.set_color(GOLD)]
        self.focus(n, "k", "ks", "s", "text", t=.35); self.on("a1", "this"); self.play(*gold(n.pills["ks"]), n.pills["ks"].animate.scale(1.25), run_time=.45); self.on("a1", "second"); self.play(Circumscribe(n.nodes["k"], Circle, color=GOLD, buff=.12), run_time=.9)
        new = pill("×3.01", PILLS["ks"], GOLD, GOLD).scale(1.25).set_z_index(3); new[0].set_fill("#3A3726"); self.on("a2", "hundredth", d=-.3); self.turn([n.pills["ks"]], [new], .4)
        self.on("a2", "run"); self.play(up([wire("k", "s")], .5), *flare("k"), run_time=.5); v2 = words("−1.99", 23, INK, "BOLD").move_to(P["s"]).set_z_index(4); self.turn([n.vals["s"]], [v2], .5, *flare("s"), up([Line(P["s"] + UP * .5, [-2.2, 2.62, 0])], .3))
        # ---- the lens over the top brick
        L, r = np.array([4.75, -.35, 0]), 1.45; top = np.array([-2.2, s[0].get_top()[1], 0]); lens = Circle(r, stroke_color=INK, stroke_width=5, fill_color="#1B1D26", fill_opacity=1).move_to(L); small = Circle(.16, stroke_color=INK, stroke_width=3).move_to(top + RIGHT * .3)
        beams = VGroup(*[Line(small.get_center() + a, L + b, color=DIM, stroke_width=1.8) for a, b in ((np.array([.1, .14, 0]), np.array([-.35, 1.41, 0])), (np.array([-.02, -.16, 0]), np.array([-1.38, -.45, 0])))])
        lvl = ValueTracker(.42); half = lambda y: np.sqrt(max(0, (r - .04) ** 2 - y ** 2)); brick = always_redraw(lambda: Intersection(Circle(r - .035).move_to(L), Rectangle(width=4, height=3).move_to(L + UP * (lvl.get_value() - 1.5)), stroke_width=0, fill_color=GOLD, fill_opacity=.95)); old = DashedLine(L + [-half(.42), .42, 0], L + [half(.42), .42, 0], color=INK, stroke_width=3)
        self.until(T["b1"] - .35); self.play(FadeIn(beams), FadeIn(lens), Create(small), run_time=.45); self.add(brick); t1 = words(f"{d['before']:.3f} bits", 27, INK, "SEMIBOLD").move_to(L + UP * .72); self.play(FadeIn(t1), FadeIn(old), run_time=.3)
        t2 = words(f"{d['after']:.3f}", 30, "#1B1D26", "BOLD").move_to(L + DOWN * .72); self.on("b1", "falls"); self.play(lvl.animate.set_value(-.28), run_time=.9); self.play(FadeIn(t2), run_time=.3)
        ratio = words("−0.008  ÷  0.01  =  −0.8", 26, INK, "SEMIBOLD").move_to([4.65, -2.4, 0]); self.on("b1", "per"); self.play(FadeIn(ratio, shift=UP * .1), run_time=.4); tg = tag(-.8, [4.65, -3.15, 0], 30); self.on("b1", "point"); self.play(FadeIn(tg, scale=1.2), run_time=.4)
        # ---- the slope
        self.until(T["c1"] - .1); inside = VGroup(Line(L + [-1.0, .8, 0], L + [1.0, -.8, 0], color=GOLD, stroke_width=7), DashedLine(L + [-1.0, -.8, 0], L + [1.0, -.8, 0], color=DIM, stroke_width=2.5), DashedLine(L + [-1.0, -.8, 0], L + [-1.0, .8, 0], color=DIM, stroke_width=2.5)); nm = label("slope", 5.2, .25, 30, GOLD)
        self.remove(brick); self.play(FadeOut(t1, t2, old, beams, small), Create(inside[0]), FadeIn(inside[1:]), run_time=.6); self.on("c1", "slope"); self.play(FadeIn(nm), run_time=.3); gr = label("gradient", 5.3, -.12, 22, "#A7AEBD"); self.on("c1", "gradient"); self.play(FadeIn(gr), run_time=.3); lx, ly = label("loss", 4.05, -.7, 21, "#A7AEBD"), label("weight", 4.9, -1.44, 21, "#A7AEBD"); lx.shift(RIGHT * .12); self.on("c1", "loss"); self.play(FadeIn(lx, ly), run_time=.35)
        self.on("c2", "blame"); goal = n.tags["ks"]; bl = label("blame", 4.65 + 1.28, -3.25, 32, GOLD); bl.align_to(tg[1], DOWN); self.play(FadeIn(bl), FadeOut(ratio), run_time=.35)
        self.on("c2", "plus", d=-.35); g = VGroup(lens, inside, nm, gr, lx, ly); self.play(FadeOut(g), FadeOut(bl), tg.animate.move_to(goal.get_center() + np.array([.35, .12, 0])).scale(23 / 30), run_time=.5); rows = VGroup()
        for w, a, b, y in (("plus", "+", "raise it: worse", .75), ("minus", "−", "raise it: better", -.15), ("size", "0.8", "how strongly", -1.05)):
            m = VGroup(tag(a, [3.35, y, 0], 30), typed([b], 4.0, y - .1, 27, 0)); rows.add(m); self.on("c2", w); self.play(FadeIn(m, shift=LEFT * .1), run_time=.35)
        # ---- nine nudges
        self.until(T["d1"] - .2); n.pills["ks"] = pill("×3", PILLS["ks"]).set_z_index(3); self.play(FadeOut(rows, tg, new, v2), run_time=.2); self.play(FadeIn(n.pills["ks"], n.vals["s"]), run_time=.2); self.focus(n, t=.25)
        stem = Line(P["s"] + UP * .52, [-2.2, 2.6, 0], color=INK, stroke_width=3); heat = ValueTracker(0); last = always_redraw(lambda: Line(P["s"] + UP * .52, [-2.2, 2.6, 0], color=GOLD, stroke_width=2 + 1.6 * heat.get_value(), stroke_opacity=min(1, .15 + heat.get_value() / 9))); self.add(last)
        path = lambda k: {"ah": "hs", "bh": "hs", "hc": "hs", "ak": "ks", "bk": "ks", "kc": "ks"}.get(k); cnt = always_redraw(lambda: words(f"{int(heat.get_value() + .01)}", 96, INK, "SEMIBOLD").move_to([4.7, -.4, 0])); cl = label("nudges, one run each", 4.7, -1.55, 26, "#A7AEBD"); self.on("d1", "nine"); self.add(cnt); self.play(FadeIn(cl), run_time=.2)
        def seg(k):
            pts = [PILLS[k]]
            if k in ("hs", "ks", "sc"): pts += [P["s"]]
            else: pts += [P["h" if path(k) == "hs" else "k"], P["s"]]
            return polyline([*pts, [-2.2, 2.62, 0]], "#FFF3BF", 9).set_z_index(1)
        room = (self.t("d2", "score") - .3 - self.renderer.time) / 9
        for k in ORDER: self.play(n.pills[k].animate(rate_func=there_and_back).scale(1.2).set_stroke(GOLD), up([seg(k)], max(.3, room), color="#FFF3BF"), heat.animate.increment_value(1), run_time=max(.3, room))
        ring = Ellipse(width=1.0, height=.62, color=GOLD, stroke_width=4).move_to([-2.2, 2.42, 0]); self.on("d2", "again", d=-1.0); self.play(ShowPassingFlash(Line(P["s"], [-2.2, 2.7, 0], color="#FFF3BF", stroke_width=14), time_width=.9), run_time=.8)
        # ---- once
        self.on("e1", "once", d=-.4); dimmed = VGroup(*n.wires.values(), *n.pills.values(), n.nodes["h"], n.nodes["k"], n.names["h"], n.names["k"], *n.tiles.values(), *n.lamps.values(), n.vals["h"], n.vals["k"], n.text); self.remove(last); st = last.copy().clear_updaters(); self.add(st); self.play(FadeOut(cnt), FadeOut(cl), FadeOut(st), dimmed.animate.set_opacity(.18), run_time=.6); self.play(Circumscribe(n.nodes["s"], Circle, color=GOLD, buff=.12), run_time=.9)
        self.until(END - .05); print("animations:", self.renderer.num_plays)
