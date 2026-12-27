"""11.2, scene 1: one result, two verdicts, and nothing changed in between."""
from kit import *

T = dict(a1=0.4, b1=12.3, c1=21.8, d1=27.2)
END = 40.8
MUSIC = [(0.0, 0.5), (11.8, 0.4), (21.0, 0.6), (26.5, 0.4), (35.2, 0.1), (37.2, 0.9), (40.0, 0.5)]


class Tops(Canvas):
    """Two plain bars whose tops won't keep still."""
    base = dict(up=0.)
    def draw(self, g, v, t):
        for x, p, hue, k in ((-3.4, 80, C["a"], 0), (3.4, 77, C["b"], 1)):
            h = p * .054 * v["up"]; y0 = -3.6; w = .30 * v["up"]; y = y0 + h + w * np.sin(t * 1.7 + 2 * k) * .6; g.rect(x - 2.6, y0, x + 2.6, y, hue * .62, 1, .2, .1)
            for q in range(9): z = y + w * 1.5 * np.sin(t * (1.1 + .13 * q) + q * 2 + k); g.line([(x - 2.6, z), (x + 2.6, z)], hue, .05, .45, .2)


class VerdictsScene(Sc):
    sid, T = "s01", T
    def construct(self):
        m = Sheets(mark=0.); tg = tag(); LA, LB = label("A", -6.2, -2.95, 62, AT), label("B", .9, -2.95, 62, BT); na = count(lambda: m.score("a"), -3.9, -2.95, 62, AT); nb = count(lambda: m.score("b"), 3.2, -2.95, 62, BT); self.add(m, na, nb); self.play(FadeIn(LA), FadeIn(LB), FadeIn(tg), run_time=.3)
        self.play(m.to("mark", 1), run_time=self.left("a1", "385", d=.2), rate_func=linear); pa, pb = label("80%", -1.35, -2.95, 62, AT), label("77%", 5.75, -2.95, 62, BT); self.on("a1", "80"); self.play(FadeIn(pa, shift=UP * .15), run_time=.3); self.on("a1", "77"); self.play(FadeIn(pb, shift=UP * .15), run_time=.3); self.on("a1", "looks"); self.play(bump(pa, 1.25), run_time=.7)
        self.until(T["b1"] + .2); self.play(m.to("bright", .5), m.to("z", 1.12), m.to("py", .62), run_time=.8); s1 = stamp("1 in 4", 0, .85, 108); w1 = plate("two equally good models:", 0, 3.05, 42); w2 = plate("how often would luck alone do this?", 0, -1.42, 42); self.on("b1", "equally", d=-.2); self.play(FadeIn(w1), run_time=.3); self.on("b1", "luck", d=-.4); self.play(FadeIn(w2), run_time=.3); self.play(m.to("z", 1.3), m.to("py", .36), run_time=self.left("b1", "one", d=-.3), rate_func=linear); self.on("b1", "one", d=-.25); self.play(slam(s1)); self.play(m.to("knock", 1), rate_func=there_and_back, run_time=.3)
        self.until(T["c1"] + .1); self.play(FadeOut(w1), FadeOut(w2), s1.animate.move_to([-3.55, .85, 0]), m.to("bright", .75), m.to("z", 1), m.to("py", .81), run_time=.7); s2 = stamp("1 in 20", 3.55, .85, 112, GOLD, 5); self.on("c1", "one", d=-.25); self.play(m.to("bright", .5), slam(s2)); self.play(m.to("knock", 1), rate_func=there_and_back, run_time=.3)
        self.until(T["d1"]); low = VGroup(LA, LB, pa, pb, na, nb); na.clear_updaters(); nb.clear_updaters()
        # ---- close to the sheets: along A's answers and over to B's
        self.play(m.to("bright", 1), m.to("z", 2.15), m.to("px", -3.9), FadeOut(low), s1.animate.scale(.55).move_to([-5.5, 3.05, 0]), s2.animate.scale(.55).move_to([5.4, 3.05, 0]), run_time=1.1); self.on("d1", "same", d=-.4); self.play(m.to("px", 3.9), m.to("sweep", 1), run_time=self.left("d1", "key", d=.1), rate_func=smooth); self.play(m.to("z", 1), m.to("px", 0), m.to("bright", .75), FadeIn(low), s1.animate.scale(1 / .55).move_to([-3.55, .85, 0]), s2.animate.scale(1 / .55).move_to([3.55, .85, 0]), run_time=.9); self.on("d1", "second"); self.play(bump(s2, 1.1), run_time=.7); self.on("d1", "first"); self.play(bump(s1, 1.1), run_time=.7)
        self.until(T["d1"] + 10.3); bye(self); b = Tops(); ti = label("Where Are the Error Bars?", 0, 2.0, 74, INK); self.play(b.come(.25), b.to("up", 1), FadeIn(ti), run_time=.8); self.close(END, .3)
