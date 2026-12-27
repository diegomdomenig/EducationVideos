"""1.2, scene 2: the network woken up one sentence at a time, until two negatives trip it up."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from net import *

T = dict(a1=0.4, a2=5.5, b1=21.0, b2=27.0, b3=34.5, c1=41.5, d1=49.8, d2=56.3, d3=64.5, e1=73.2, e2=77.7)
END = 87.2
MUSIC = [(0, .5), (20, .4), (40, .5), (47, .1), (50, .5), (72, .7), (82, .4)]


class Four(VoiceScene):
    T, sid = T, "s02"

    def construct(self):
        n = Net("happy"); LOW = .58; ghost = [*n.wires.values(), *n.pills.values(), *n.nodes.values(), *n.names.values(), *n.tiles.values(), *n.lamps.values()]; [m.set_opacity(LOW) for m in ghost]; self.add(*ghost); self.play(FadeIn(n.text), run_time=.3)
        glow = lambda *k, extra=(), t=.4: self.play(*[m.animate.set_opacity(1) for q in k for d in (n.nodes, n.names, n.wires, n.pills, n.tiles) if q in d for m in [d[q]]], *extra, run_time=t)
        X, yy = 3.95, lambda v: -3.3 + (v + 6) * .51; ax = VGroup(Line([X, yy(-6), 0], [X, yy(4), 0], color=DIM, stroke_width=2.5), *[Line([X - .09, yy(v), 0], [X + .09, yy(v), 0], color=DIM, stroke_width=2) for v in range(-6, 5)], *[words(f"{v}".replace("-", "−"), 30, "#A7AEBD").move_to([X - .5, yy(v), 0]) for v in (-6, -4, -2, 0, 2, 4)])
        v = ValueTracker(0.); dot = always_redraw(lambda: glow_dot([X, yy(v.get_value()), 0], .17, GOLD)); bars = Bars(.5, 4.25, 3.0, 1.75, 26, .6, .38); bars.p.add_updater(lambda m: m.set_value(1 / (1 + 2 ** -v.get_value()))); odds = None
        def od(s): return words(s, 48, GOLD, "SEMIBOLD").move_to([X + 1.55, 0, 0])
        def say(s, at=None):
            nonlocal odds; q = od(s); q.shift(UP * yy(round(v.get_value()) if at is None else at)); old = odds; odds = q; return ([FadeOut(old)] if old else []), [FadeIn(q)]
        def go(val, s, t=.6): out, in_ = say(s, val); self.play(*out, v.animate.set_value(val), run_time=t); self.play(*in_, run_time=.2)
        val = {}
        def put(k, s, t=.35): m = words(s.replace("-", "−"), 36, INK, "BOLD").move_to(P[k]).set_z_index(3); old = val.get(k); val[k] = m; self.play(*([FadeOut(old)] if old else []), FadeIn(m, scale=1.4), *flare(k), run_time=t)
        calc = lambda s, y=.02, c=INK, z=34: words(s, z, c, "SEMIBOLD").move_to([-2.2, y, 0]).set_z_index(4)
        # ---- happy: only the score
        self.on("a1", "right", d=-.5); glow("s"); self.on("a1", "happy", d=-.1); self.play(Circumscribe(n.text, color=GOLD, buff=.12), run_time=.8)
        self.on("a2", "score", d=-.4); self.play(FadeIn(ax), FadeIn(dot), FadeIn(bars), run_time=.5); self.add(bars.p); self.on("a2", "zero"); a, b = say("1 to 1", 0); self.play(*b, *flare("s"), run_time=.4)
        self.on("a2", "up"); go(1, "2 to 1", .3); self.on("a2", "doubles"); go(2, "4 to 1", .3); self.on("a2", "down", d=-.4); go(-1, "1 to 2", .4); self.on("a2", "halves"); go(-2, "1 to 4", .45)
        self.on("a2", "for", 1, d=-.1); glow("sc"); self.on("a2", "three", d=-.4); go(3, "8 to 1", .6); put("s", "3"); tick = mark(True, np.array([-2.2, -2.78, 0]), .2); self.on("a2", "smiled", 2); self.play(FadeIn(tick, scale=1.6), run_time=.3)
        # ---- not happy
        def sentence(s, *out):
            nonlocal tick; new = Net.sentence(s); self.play(FadeOut(n.text, tick, *out), run_time=.18); self.play(FadeIn(new), run_time=.22); n.text = new
        self.until(T["b1"] + .1); sentence("not happy"); lamp = lambda k, on: Net.lamp(k, on); self.on("b1", "lamp", d=-.2); la = lamp("a", 1); self.play(n.tiles["a"].animate.set_opacity(1), FadeOut(n.lamps["a"]), FadeIn(la), Flash(P["a"], color=INK, flash_radius=.6, line_length=.18), run_time=.5); n.lamps["a"] = la
        self.on("b1", "sends"); self.play(*[n.wires[k].animate.set_opacity(1) for k in ("ah", "ak")], up([wire("a", "h"), wire("a", "k")], .9), run_time=.9)
        self.on("b2", "node", d=-.2); glow("h", "ah", "bh"); c1 = calc("1 × 1"); c2 = calc("1 × 1  +  0 × 1"); c3 = calc("1 × 1  +  0 × 1  +  0  =  1", z=27); ws = calc("weighted sum", -.45, "#A7AEBD", 28); self.on("b2", "number"); self.play(FadeIn(c1), n.pills["ah"].animate(rate_func=there_and_back).scale(1.25), run_time=.5)
        self.on("b2", "adds"); glow("hc", t=.3); self.play(FadeOut(c1), FadeIn(c3), run_time=.35); self.on("b2", "weighted"); self.play(FadeIn(ws, shift=UP * .1), run_time=.35); self.on("b2", "one"); put("h", "1")
        self.until(T["b3"] - .1); self.play(FadeOut(c3, ws), run_time=.25); glow("hs"); self.play(n.pills["hs"].animate(rate_func=there_and_back).scale(1.3).set_stroke(GOLD), run_time=.7); self.on("b3", "drops", d=-.1); self.play(up([wire("h", "s")], .5), run_time=.4); self.play(FadeOut(val["s"]), run_time=.1); val.pop("s"); go(-1, "1 to 2", .7); put("s", "-1", .3); tick = mark(True, np.array([-2.2, -2.78, 0]), .2); self.on("b3", "right"); self.play(FadeIn(tick, scale=1.6), run_time=.3)
        # ---- unhappy
        self.on("c1", "un", d=-.3); lb, l0 = lamp("b", 1), lamp("a", 0); sentence("unhappy", n.lamps["a"], *val.values()); val.clear(); self.play(n.tiles["b"].animate.set_opacity(1), FadeOut(n.lamps["b"]), FadeIn(lb, l0), Flash(P["b"], color=INK, flash_radius=.6, line_length=.18), run_time=.45); n.lamps.update(a=l0, b=lb)
        self.play(n.wires["bk"].animate.set_opacity(1), up([wire("b", "h"), wire("b", "k")], .5), run_time=.5); put("h", "1", .25); self.play(up([wire("h", "s")], .4), run_time=.4); put("s", "-1", .25); tick = mark(True, np.array([-2.2, -2.78, 0]), .2); self.play(FadeIn(tick, scale=1.6), run_time=.25)
        self.on("c1", "both", d=-.5); la = lamp("a", 1); sentence("not unhappy", l0, *val.values()); val.clear(); self.play(FadeIn(la), *[Flash(P[k], color=GOLD, flash_radius=.6, line_length=.18) for k in "ab"], run_time=.5); n.lamps["a"] = la; q = words("?", 44, GOLD, "BOLD").move_to(P["s"]).set_z_index(3); out, _ = say("", 0) if False else ([FadeOut(odds)], 0); odds = None; self.play(FadeIn(q, scale=1.5), *out, v.animate.set_value(0), run_time=.4)
        for _ in range(2): self.play(up([wire("a", "h"), wire("b", "h"), wire("a", "k"), wire("b", "k")], .85), q.animate(rate_func=there_and_back).scale(1.2), run_time=.85)
        # ---- both: the first node drags the score down, the second pulls it back
        self.on("d1", "two", d=-.2); put("h", "2"); self.play(v.animate.set_value(3), run_time=.3); self.on("d1", "falls", d=-.2); leg = lambda x, a, b, s: VGroup(Arrow([x, yy(a), 0], [x, yy(b), 0], buff=0, color=INK, stroke_width=6, max_tip_length_to_length_ratio=.1 if abs(a - b) > 4 else .2), words(s, 42, INK, "BOLD").move_to([x + .55, yy((a + b) / 2), 0])); l1 = leg(X + .75, 3, -5, "−8"); self.play(up([wire("h", "s")], .7), GrowArrow(l1[0]), v.animate.set_value(-5), run_time=.9); self.play(FadeIn(l1[1]), run_time=.2); self.on("d1", "sad"); self.play(*[n.lamps[k].animate(rate_func=there_and_back).scale(1.2) for k in "ab"], run_time=.6)
        self.on("d2", "second", d=-.1); glow("k", "ak", "bk"); self.on("d2", "both"); self.play(up([wire("a", "k"), wire("b", "k")], .8), run_time=.8); c1, c2 = calc("1  +  1"), calc("1  +  1  −  1  =  1"); self.on("d2", "adds"); self.play(FadeIn(c1), run_time=.3); self.on("d2", "takes"); glow("kc", t=.3); self.play(FadeOut(c1), FadeIn(c2), run_time=.3); self.on("d2", "above", d=-.3); put("k", "1"); al = calc("1  +  0  −  1  =  0", -.4, "#A7AEBD", 24); self.play(FadeIn(al), run_time=.3)
        self.on("d3", "three", d=-.6); self.play(FadeOut(c2, al), run_time=.2); glow("ks", t=.3); self.on("d3", "pulls"); l2 = leg(X + 1.8, -5, -2, "+3"); self.play(up([wire("k", "s")], .7), GrowArrow(l2[0]), v.animate.set_value(-2), run_time=.9); self.play(FadeIn(l2[1]), run_time=.2); self.on("d3", "minus", d=-.1); self.play(FadeOut(q), run_time=.12); put("s", "-2"); od4 = words("1 to 4", 32, GOLD, "SEMIBOLD").move_to([X - 1.05, yy(-2), 0]) if False else words("1 to 4", 48, GOLD, "SEMIBOLD").move_to([X + 1.85, yy(2) + .2, 0]); self.on("d3", "four", d=-.4); self.play(FadeIn(od4), run_time=.3); self.on("d3", "twenty"); bx = SurroundingRectangle(VGroup(bars.live[0], bars.live[1]), color=GOLD, buff=.08, stroke_width=4); self.play(Create(bx), run_time=.4); no = mark(False, np.array([-2.2, -2.78, 0]), .2); self.play(FadeIn(no, scale=1.6), run_time=.3)
        # ---- too quiet
        self.on("e1", "right"); self.play(FadeOut(bx), *flare("k", o=.09), n.nodes["k"].animate(rate_func=there_and_back).scale(1.12), run_time=.9); self.on("e1", "loudly", d=-.3); self.play(l2.animate(rate_func=there_and_back).set_opacity(.3), l1[0].animate(rate_func=there_and_back).set_stroke(WRONG), run_time=1.0)
        # ---- nine of them
        self.until(T["e2"] - .25); bars.p.clear_updaters(); self.play(FadeOut(ax, l1, l2, od4), FadeOut(dot), run_time=.35); c = ValueTracker(0); cnt = always_redraw(lambda: words(str(int(c.get_value() + .01)), 130, INK, "SEMIBOLD").move_to([4.7, .1, 0])); self.add(cnt)
        def count(keys, line, word):
            self.on(line, word)
            for q_ in keys: n.pills[q_].save_state(); self.play(n.pills[q_].animate.scale(1.18).set_stroke(GOLD), c.animate.increment_value(1), run_time=.14)
        count(["ah", "bh", "ak", "bk", "hs", "ks"], "e2", "six"); count(["sc", "kc", "hc"], "e2", "node"); self.on("e2", "zero"); self.play(Circumscribe(n.pills["hc"], color=GOLD, buff=.12), run_time=.8); w = words("weights", 46, GOLD, "SEMIBOLD").move_to([4.7, -1.45, 0]); self.on("e2", "weights"); self.play(FadeIn(w, shift=UP * .1), run_time=.35)
        self.on("e2", "picked"); self.play(LaggedStart(*[Restore(n.pills[k]) for k in ORDER], lag_ratio=.1), run_time=.9); self.until(END - .35); self.play(FadeOut(w, cnt), run_time=.3); print("animations:", self.renderer.num_plays)
