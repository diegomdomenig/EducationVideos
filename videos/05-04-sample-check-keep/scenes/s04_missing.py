"""5.4, scene 4: without that one strand, the loop never starts."""
from kit import *

T = dict(a1=0.5, b1=11.9, c1=19.5)
END = 30.6
MUSIC = [(0, .3), (4, .15), (9, .25), (12, .1), (18, .35), (25, .7), (29, .4)]
CUT = np.ones(27); CUT[WIN] = 0; CUT = CUT / 26


class Missing(VoiceScene):
    T, sid = T, "s04_missing"
    def construct(self):
        t = Game(gold=1.); nm, pl, S = t.labels(); self.add(t); self.play(*[FadeIn(m) for m in (nm, pl, S)], run_time=.4); clock = lambda x: t.time + (self.real(x) - self.renderer.time)
        self.on("a1", "strand", d=-.6); t.lit = WIN; self.play(t.to("dim", .7), run_time=.4)
        # the strand is pulled out: it slides away to the lower left and fades
        pts = [t.on(WIN, u) for u in np.linspace(0, 2, 50)]; line = polyline(pts, GOLD, 12).set_z_index(3); self.on("a1", "missing", d=-.25); self.add(line); self.play(t.policy(CUT), t.to("dim", 0.), line.animate.shift(LEFT * 1.6 + DOWN * 3.2).rotate(-.5).set_opacity(0), run_time=1.1); self.remove(line)
        ring = Circle(.17, stroke_color=GOLD, stroke_width=6, fill_color=BG, fill_opacity=1).set_z_index(6); ring.add_updater(lambda m: m.move_to([t.L["leaf"][WIN], Y2, 0])); self.play(Create(ring), run_time=.4)
        # ---- round after round after round
        self.on("a1", "many", d=-.1); r = np.random.default_rng(4); other = [j for j in range(27) if j != WIN]; t.first = len(t.shots); t0 = t.time; t1 = clock(self.T["c1"] - .5); N = 260
        for k in range(N): t.shoot(t0 + (t1 - t0) * (k / N) ** .75, .75, int(r.choice(other)))
        t.most = 96; self.play(t.to("bin", 1.), run_time=.4); cur = None      # full to the rim, so that the label above it stays clear
        for name, at in (("round 1", self.t("a1", "take")), ("round 10", self.T["b1"] - 2.7), ("round 100", self.T["b1"] - 1.8), ("round 1,000", self.T["b1"] - .9), ("round 10,000", self.T["b1"])):
            n = label(name, -4.65, -2.45, 44, INK, "BOLD"); self.until(at)
            if cur: self.remove(cur)
            self.add(n); cur = n; self.wait(.1)
        self.on("b1", "never", d=-.1); z = label("0 wins", -4.65, -3.35, 56, WRONG, "BOLD"); self.play(FadeIn(z, scale=1.2), run_time=.3); self.on("b1", "wrong", d=-.1); wr = plate("wrong", 5.0, -1.92, 38, WRONG, WRONG); self.play(FadeIn(wr, scale=1.1), run_time=.2); self.on("b1", "every", d=0.); self.play(wr.animate(rate_func=there_and_back).scale(1.14), run_time=.5); self.on("b1", "single", d=0.); self.play(wr.animate(rate_func=there_and_back).scale(1.14), run_time=.5)
        self.on("b1", "keep", d=-.3); k = plate("nothing to keep", 4.8, -1.86, 30); self.play(FadeOut(wr), FadeIn(k), run_time=.3)
        # ---- show it, or recognise it
        self.until(self.T["c1"] - .1); v = veil(.97, 7); ring.clear_updaters(); C = Painted(lambda m, c, q: calculator(c, 3.6, -.3, 4.7, q["lamp"], q["a"]), z=9, a=0., lamp=0.); self.add(C); self.play(FadeIn(v), *[FadeOut(m) for m in (k, z, cur)], t.to("bin", 0.), run_time=.4)
        pg = paper(["5 × 3 = 15", "15 + 7 = 22"], -3.6, -.3, 58, 5.4, 4.7, 1.2); h1 = label("show it", -3.6, 2.75, 54, INK, "BOLD").set_z_index(21); self.on("c1", "correct", d=-.5); self.play(FadeIn(pg, shift=UP * .3), FadeIn(h1), run_time=.4)
        self.on("c1", "being", d=-.2); h2 = label("recognise it", 3.6, 2.75, 54, GOLD, "BOLD").set_z_index(21); self.play(pg.animate.set_opacity(.22), h1.animate.set_opacity(.3), C.to("a", 1.), FadeIn(h2), run_time=.4); self.on("c1", "right", d=-.2); self.play(C.to("lamp", 1.), run_time=.25)
        self.on("c1", "long", d=-.3); t.shots = []; self.play(FadeOut(v), FadeOut(ring), *[FadeOut(m) for m in (pg, h1, h2)], C.to("a", 0.), t.policy(UNIFORM), run_time=.8); self.remove(C); t.shoot(t.time + .1, 1.6, WIN); e = plate("now and then, by itself", 4.2, -2.3, 32, GOLD, GOLD); self.on("c1", "itself", d=-.2); self.play(FadeIn(e), t.to("dim", .5), run_time=.35); self.finish(END)
