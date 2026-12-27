"""Scene 2: an ordinary layer builds its output from scratch, so passing its input on unchanged takes exactly the right weights, and random ones scramble it."""
from kit import *
T = dict(a1=0.4, a2=2.8, b1=7.9, b2=13.5, b3=17.7, b4=21.8, c1=26.4, c2=28.7, c3=32.9, d1=39.9, d2=42.8, d3=49.4, e1=52.9, e2=58.3, f1=64.8, f2=68.2, f3=73.8)
END = 80.2
MUSIC = [(0, 0.5), (14, 0.4), (28, 0.35), (42, 0.6), (52, 0.4), (58, 0.3), (65, 0.5), (74, 0.35)]
class Nothing(VoiceScene):
    T, sid = T, "s02_nothing"
    def construct(self):
        on, t = self.on, self.t; L = Layer(); W = L.weights([["", ""], ["", ""]]); W.set_z_index(6); L.slab.set_z_index(5); ins, outs, wires = L.ins(["", ""]), L.outs(["", ""], edge=GOLD), L.wires(); self.add(wires, L.slab, W, ins, outs); g3 = L.ins(["3", "2"]); want = L.outs(["3", "2"], GOLD, GOLD); w1 = left_of("what comes in", -.9, L.low - .12, 44, SOFT); w2 = left_of("what we want", -.9, L.high - .12, 44, GOLD); w0 = left_of("one small layer", -.9, -.12, 44, SOFT)
        self.play(FadeIn(w0), run_time=.4); on("a2", "three"); self.play(FadeOut(ins), FadeIn(g3), FadeIn(w1), run_time=.5); on("a2", "same"); self.play(*[FadeIn(want[j], target_position=g3[j]) for j in (0, 1)], FadeIn(w2), FadeOut(outs), run_time=1.0)
        # ---- each output is a weighted sum
        X0 = -1.05; on("b1", "ordinary"); self.play(FadeOut(w0), FadeOut(w1), FadeOut(w2), want.animate.set_opacity(0), FadeIn(outs), run_time=.4); self.remove(want)
        q = VGroup(left_of("each output  =", X0, .75, 50, SOFT), left_of("weight × input", X0, -.15, 50, INK), left_of("+  weight × input", X0, -.95, 50, INK)); on("b1", "weighted", d=-.4); self.play(FadeIn(q), run_time=.35)
        now = VGroup(*W); out = VGroup(*outs); sums = VGroup()
        def work(i, vals, sign, res, col, ln, cues, answer=None):
            """Output i: the row lights up, the two products are written, and the result goes up to its cell."""
            hl = L.row(i); y = L.cy(i) - .16; self.play(FadeIn(hl), run_time=.25)
            a, b = vals; parts = fraction([(a, GOLD), ("× 3", INK), (sign, INK), (b, GOLD), ("× 2", INK), ("=", INK), (res, col)], X0, y, 50, .23); new = []
            for j, (v, cue) in enumerate(zip(vals, cues)):
                if cue: on(ln, *cue)
                c = tile(v, L.cx(j), L.cy(i), "#59617A", 48, 1.06, 1.9, "#12151E", GOLD).set_z_index(6); k = i * 2 + j; self.play(FadeOut(now[k]), FadeIn(c), FadeIn(parts[3 * j:3 * j + 2]), FadeIn(parts[2]) if j else Wait(.1), nudge(g3[j], 1.15), run_time=.5); now.submobjects[k] = c
            self.play(FadeIn(parts[5]), FadeIn(parts[6]), run_time=.25); done = tile(res, L.cx(i), L.high, col, 52, 1.06, 1.6, NODE, col); self.play(TransformFromCopy(parts[6], done[1]), FadeIn(done[0]), run_time=.6); self.remove(out[i]); out.submobjects[i] = done; self.add(done); self.play(FadeOut(hl), run_time=.2); return parts
        on("b2", d=-.2); self.play(FadeOut(q), run_time=.25); s1 = work(0, ("1", "0"), "+", "3", GOLD, "b2", (("one",), ("none",)))
        on("b3", d=-.1); s2 = work(1, ("0", "1"), "+", "2", GOLD, "b3", (("none",), ("one",)))
        on("b4", "one"); self.play(*[Indicate(now[k][1], 1.5, GOLD) for k in (0, 3)], run_time=.8); on("b4", "not"); self.play(*[Indicate(now[k][1], 1.5, INK) for k in (1, 2)], run_time=.8)
        # ---- but it starts small and random
        on("c1", d=-.1); blank = L.weights([["", ""], ["", ""]]).set_z_index(6); bo = L.outs(["", ""], SOFT, SOFT); self.play(FadeOut(s1), FadeOut(s2), *[FadeOut(m) for m in now], *[FadeOut(m) for m in out], FadeIn(blank), FadeIn(bo), run_time=.5); self.remove(*now, *out); now.submobjects = list(blank); out.submobjects = list(bo)
        on("c2", "small"); R = L.weights([["0.2", "−0.1"], ["0.1", "0.1"]]).set_z_index(6); self.play(LaggedStart(*[FadeIn(R[k], shift=DOWN * .35) for k in range(4)], lag_ratio=.25), run_time=1.1); self.remove(*blank); now.submobjects = list(R); note = VGroup(left_of("a new layer:", X0, .5, 50, SOFT), left_of("small random weights", X0, -.4, 48, INK)); self.play(FadeIn(note), FadeIn(tag("weights chosen by hand")), run_time=.3)
        on("c3", d=-.1); self.play(FadeOut(note), run_time=.25); s1 = work(0, ("0.2", "−0.1"), "+", "0.4", WRONG, "c3", (None, None)); s2 = work(1, ("0.1", "0.1"), "+", "0.5", WRONG, "c3", (None, None)); on("c3", "nothing", d=-.2); self.play(FadeIn(VGroup(left_of("wanted: 3 and 2", X0, L.high - .15, 44, GOLD))), run_time=.35)
        # ---- 768 numbers
        on("d2", d=-.5); self.clear_but(t=.35); n = ValueTracker(2.); r = np.random.default_rng(4); Z = r.random((768, 768)); PX = 900
        def grid(_):
            k = float(n.get_value()); u = (np.arange(PX) + .5) / PX * k; c = np.minimum(np.floor(u).astype(int), 767); f = u - c; e = np.clip(min(1, 40 / k), 0, 1); edge = np.clip(np.minimum(f, 1 - f) * PX / k / 2.2, 0, 1); edge = 1 - e * (1 - edge); v = .085 + .10 * Z[np.ix_(c, c)]; a = v * edge[:, None] * edge[None]; d = np.clip(1.15 - np.abs(u[:, None] - u[None]) / max(1., k / 230), 0, 1) if k > 60 else (c[:, None] == c[None]) * edge[:, None] * edge[None] * .95; o = np.ones((PX, PX, 4)); g = np.array([1, .902, .502]); o[..., :3] = a[..., None] * np.array([.9, .95, 1.15]) * (1 - d[..., None]) + g * d[..., None]; return o
        big = Pixels(grid, -3.15, 0, 7.5, 7.5, True); self.add(big); num = lambda: f"{int(round(n.get_value()))**2:,}"; cnt = always_redraw(lambda: left_of(num(), 1.0, .35, 84, GOLD)); a1 = left_of("weights", 1.0, -.5, 50, INK); a2 = always_redraw(lambda: left_of(f"{int(round(n.get_value()))} numbers in, {int(round(n.get_value()))} out", 1.0, 2.0, 38, SOFT)); self.play(FadeIn(big), FadeIn(cnt), FadeIn(a1), FadeIn(a2), run_time=.3)
        self.play(UpdateFromAlphaFunc(n, lambda m, a: m.set_value(2 * 384 ** a)), run_time=2.0, rate_func=smooth); a3 = VGroup(left_of("gold: must be 1", 1.0, -1.75, 36, GOLD), left_of("all the rest: must be 0", 1.0, -2.35, 36, SOFT)); on("d2", "land"); self.play(FadeIn(a3), run_time=.35)
        on("d3", "bend", d=-.3); b = VGroup(bend(2.0, -2.1, 1.7, INK, 9), left_of("and a bend", 3.4, -2.25, 40, INK)); self.play(FadeOut(a3), FadeIn(b), run_time=.4)
        # ---- the cup
        self.until(t("e1") - .45); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.3); tw = Tower(36, -4.6, -3.25, .18, 3.0, WALL); cup = Cup("plain", 1.55, 0, 6.2); cap = label("36 extra layers", -4.6, 3.42, 32, SOFT); self.play(FadeIn(tw), FadeIn(cap), run_time=.35)
        marker = always_redraw(lambda: Triangle(stroke_width=0, fill_color=GOLD, fill_opacity=1).scale(.2).rotate(-PI / 2).move_to([-6.45, tw.y(cup.k.get_value()) + .0, 0])); on("e1", "many", d=-.5); bars = cells(np.random.default_rng(1).random(13), 1.9, 0, .55, .55, .08); self.play(FadeIn(bars), run_time=.4); on("e1", "picture"); self.play(FadeIn(cup, scale=.9), FadeOut(bars), FadeIn(marker), FadeIn(tag("illustration: random layers, sizes chosen by hand")), run_time=.6)
        say = lambda k: VGroup(label("after", 5.72, .55, 34, SOFT), label(str(k), 5.72, -.35, 76, INK), label("layer" if k == 1 else "layers", 5.72, -.95, 34, SOFT)); S0 = VGroup(label("what", 5.72, .3, 34, SOFT), label("goes in", 5.72, -.2, 34, SOFT)); self.play(FadeIn(S0), run_time=.3)
        on("e2", "random"); self.play(cup.k.animate.set_value(1), tw.f[0].animate.set_fill(GOLD), run_time=.45); self.play(cup.frame.animate.set_stroke(WRONG, 5), FadeOut(S0), run_time=.2); s = say(1); self.play(FadeIn(s), run_time=.2); on("e2", "every"); self.remove(s); tick = always_redraw(lambda: say(int(round(cup.k.get_value())))); self.add(tick); base = [f.get_fill_color() for f in tw.f]
        light = UpdateFromFunc(tw, lambda m: [f.set_fill(GOLD if abs(cup.k.get_value() - 1 - k) < .6 else WALL) for k, f in enumerate(m.f)]); self.play(cup.k.animate.set_value(36), light, run_time=max(2., self.left("f1") - .5), rate_func=linear)
        # ---- twenty can be put right, and every extra one adds to the work
        self.until(t("f1") - .3); self.play(*[FadeOut(m) for m in self.mobjects], run_time=.3); T2 = Tower(56, -4.4, -3.35, .1165, 4.4); ok = ValueTracker(0.); fl = ValueTracker(0.); rr = np.random.default_rng(8).random((400, 56)); clk = ValueTracker(0.); clk.add_updater(lambda m, dt: m.increment_value(dt)); self.add(clk)
        def lev(): a = np.clip(np.arange(56) + 1 - ok.get_value(), 0, 1); f = rr[int(clk.get_value() * 7) % 400]; g = np.where(np.arange(56) >= 20, 1 - fl.get_value() * .85 * (f > .55), 1); return a * g
        noise = static(-4.4, (T2.y0 + T2.top) / 2, 4.34, T2.top - T2.y0, lev, 56, 40).set_z_index(3); tt = label("56 layers in training", -4.4, 3.42, 32, SOFT); self.play(FadeIn(T2), FadeIn(noise), FadeIn(tt), run_time=.35)
        k = always_redraw(lambda: VGroup(left_of(str(int(ok.get_value())), -1.7, T2.y(10) - .2, 84, INK), left_of("layers put right", -1.7 + (1.05 if ok.get_value() < 10 else 1.75), T2.y(10) - .2, 48, SOFT))); on("f1", "can"); self.add(k); self.play(ok.animate.set_value(20), run_time=2.0, rate_func=linear); k.clear_updaters()
        on("f2", "every"); m = VGroup(left_of("36", -1.7, T2.y(38) - .2, 84, WRONG), left_of("more, all changing", .05, T2.y(38) + .2, 48, SOFT), left_of("at the same time", .05, T2.y(38) - .45, 48, SOFT)); self.play(FadeIn(m), fl.animate.set_value(1), run_time=.5)
        on("f3", "layers", d=-.3); a = Cup("plain", 3.9, -1.8, 3.2); b = Cup("plain", 3.9, 1.8, 3.2, 36, WRONG); la = left_of("given", -1.6, -1.95, 52, SOFT); lb = left_of("passed on", -1.6, 1.65, 52, SOFT); self.play(FadeOut(k), FadeOut(m), FadeIn(a), FadeIn(la), run_time=.35); on("f3", "make"); self.play(FadeIn(b), FadeIn(lb), run_time=.35); self.until(END - .4); clk.clear_updaters(); self.play(*[FadeOut(q) for q in self.mobjects if q is not clk], run_time=.35)
