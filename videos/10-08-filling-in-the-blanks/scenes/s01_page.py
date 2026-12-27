"""10.8, scene 1: the typewriter and the crossword. The words on both pages and the order in which they settle are invented. Seven times, 88 and 69: Google DeepMind, DiffusionGemma report, August 2026."""
from kit import *

T = dict(a1=0.4, b1=8.3, c1=24.2, d1=41.3)
END = 49.9
MUSIC = [(0, .4), (8, .7), (22, .5), (30, .7), (36, .4), (42, .8)]


class PageScene(Sc):
    sid, T = "s01", T
    def construct(self):
        m = Duo(z=1., n=2., right=0., r=-1.); ill = tag("both pages: illustration"); self.play(m.come(.25), FadeIn(ill), run_time=.3); self.play(m.to("n", 44), run_time=self.left("b1", d=-.35), rate_func=linear)
        # ---- the other way
        m2 = Duo(near=1., n=44., r=-1.); self.play(m2.come(.45), run_time=.45); self.remove(m); m = m2; self.on("b1", "over", d=-.3); R = ValueTracker(0.); m.v["r"].add_updater(lambda q: q.set_value(np.floor(R.get_value()) + min(1, 2.2 * (R.get_value() % 1)))); self.add(m.v["r"]); n = count(lambda: np.floor(R.get_value()), 3.6, -3.6, 40, GOLD, "round {:.0f}"); self.play(FadeIn(n), run_time=.2); L = self.left("b1", "solves", d=-.1); back = .52 * L; self.play(R.animate(rate_func=linear).set_value(12.), m.to("n", 68, rate_func=linear), Succession(Wait(back), m.to("near", 0, run_time=.6)), run_time=L); m.v["r"].clear_updaters(); m.set(r=13.)
        # ---- one of Google's
        self.on("c1", "google", d=-.3); g1 = plate("DiffusionGemma", 3.6, .9, 60, INK, GOLD); g2 = plate("Google, June 2026", 3.6, -.25, 38, SOFT); self.play(FadeOut(n), FadeIn(g1), FadeIn(g2), m.to("right", .3), run_time=.35); self.on("c1", "one", d=-.2); o = plate("the original", -3.6, .9, 60, INK, EDGE); self.play(FadeIn(o), m.to("left", .3), run_time=.35); self.on("c1", "retrained", d=-.2); c = plate("a retrained copy", 3.6, .9, 56, INK, GOLD); self.play(FadeOut(g1), FadeOut(g2), run_time=.2); self.play(FadeIn(c), run_time=.3)
        self.on("c1", "on", d=-.1); m.set(n=0., r=0.); s = src("Google DeepMind, DiffusionGemma, 2026 · own model, own tests · one text at a time · words = tokens"); self.play(m.to("left", 1), m.to("right", 1), o.animate.move_to([-2.4, -3.3, 0]).scale(.46), c.animate.move_to([4.9, -3.3, 0]).scale(.46), FadeOut(ill), FadeIn(s), run_time=.4); self.play(m.to("r", 13), m.to("n", 256 / CLASH["google: times as fast"]), run_time=self.left("c1", "seven", d=0), rate_func=linear); x = plate("7 ×", 3.6, .3, 150, GOLD, GOLD); self.play(FadeIn(x, scale=.8), run_time=.3)
        # ---- 88 and 69
        self.on("c1", "but", d=.2); b = Score((88.3, 69.1), (-3.5, 3.5), 2.); s2 = src("AIME 2026 · Google DeepMind, DiffusionGemma, 2026, Table 3 · own model, own tests"); h = label("a maths contest, solved", 0, 3.42, 40, INK); self.swap(b, h, s2, grown(b, 0), b.foot(0, "the original"), t=.7); t0 = b.top(0, "88%"); self.play(FadeIn(t0), run_time=.25); self.on("c1", "copy", 2, -.1); self.play(grown(b, 1), run_time=.6); t1 = b.top(1, "69%"); self.play(FadeIn(t1), FadeIn(b.foot(1, "the copy")), run_time=.25)
        # ---- so what is lost?
        self.until(T["d1"] - .2); w = Wide(dark=1., r=1.); self.swap(w, tag("illustration"), t=.5); self.play(w.to("r", 9), run_time=self.left("d1", "lose", d=-.1), rate_func=linear); self.play(w.to("err", 1), w.to("r", 12.5), run_time=.9); self.until(T["d1"] + 4.75); self.play(w.to("dim", .16), w.to("err", 0), run_time=.4); a, z = label("Filling In the Blanks", 0, .35, 92, INK), label("Diffusion Language Models", 0, -.75, 46, GOLD); self.play(FadeIn(a), run_time=.35); self.play(FadeIn(z), run_time=.3); self.close(END, .35)
