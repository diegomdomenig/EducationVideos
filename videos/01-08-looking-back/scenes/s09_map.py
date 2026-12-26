"""1.8, scene 9: the city from 1.5, with its first district cleared."""
from kit import *
from city import City

T = dict(a1=0.7, a2=4.1)
END = 13.5
MUSIC = [(0, .5), (3, .9), (12, .5)]


class Map(VoiceScene):
    T, sid = T, "s09_map"

    def construct(self):
        C = City(self, {1: "named"}, zoom=2.3, cx=.35, cy=.55, level=0); self.add(C); self.play(C.to("level", 1), run_time=.6); self.play(C.to("zoom", 1), C.to("cx", 0), C.to("cy", 0), run_time=self.left("a1", "district", least=1.)); s = C.sign(1); self.play(C.state(1, "cleared"), C.flash(1), FadeIn(s), run_time=1.0)
        self.until(self.T["a2"] - .3); self.play(FadeOut(s), C.to("zoom", 2.0), C.to("cx", .75), C.to("cy", -.05), run_time=1.0)
        B = VGroup(*[RoundedRectangle(width=.62, height=.2, corner_radius=.045, stroke_width=0, fill_color=GOLD, fill_opacity=.95).shift(UP * .27 * k) for k in range(3)]); bl = blame(A(.55, 0), A(-.55, 0), 4); ar = VGroup(Line(A(-.4, -.35), A(.3, .28), stroke_width=4.5, color=INK), glow_dot(A(.4, .36), .1)); dice = glow_dot(ORIGIN, .2, GOLD); look = VGroup(*[shaft(A(0, -.5), A(x, .5), .05, .34, o) for x, o in ((-.6, .3), (0, .55), (.6, 1.))])
        xs = [-5.4, -2.7, 0, 2.7, 5.4]; bar = Rectangle(width=14.4, height=1.75, stroke_width=0, fill_color=BG, fill_opacity=.82).move_to([0, -3.2, 0]); self.play(FadeIn(bar), run_time=.25); names = ("measure", "pass back", "directions", "roll", "look back")
        # each idea sends a light into the district, where it stays; the view keeps drifting closer
        t0 = self.renderer.time; self.base.add_updater(lambda m, dt: (C.v["zoom"].set_value(2.0 + .05 * (self.renderer.time - t0)), C.v["cx"].set_value(.75 - .012 * (self.renderer.time - t0))) if self.renderer.time < END - .6 else None); go = [ValueTracker(0.) for _ in xs]
        def spark(k):
            c, s = np.cos(np.radians(82 - 11.5 * k)), np.sin(np.radians(82 - 11.5 * k)); r = 1.32 if k % 2 else 1.02; e = go[k].get_value(); a = A(xs[k], -2.6); b = C.at(r * c, r * s); return glow_dot(a + (b - a) * e + LEFT * .9 * np.sin(PI * e), .07 + .05 * e, GOLD)
        for k, (m, x, n, w) in enumerate(zip((B, bl, ar, dice, look), xs, names, ("measure", "pass", "directions", "roll", "look"))): m.move_to([x, -2.85, 0]); self.on("a2", w, d=-.15); self.play(FadeIn(m, shift=UP * .15), FadeIn(label(n, x, -3.75, 24, SOFT)), run_time=.3); d = always_redraw(lambda k=k: spark(k)); self.add(d); self.play(go[k].animate.set_value(1.), C.flash(1, .5), run_time=.5)
        self.on("a2", "carrying", d=-.2); self.play(C.flash(1), look.animate.scale(1.15), run_time=1.0); self.until(END - .5); [m.clear_updaters() for m in self.mobjects if m is not C]; self.play(*[FadeOut(m) for m in self.mobjects if m is not C and m is not self.base], C.to("level", 0), run_time=.45); self.wait(.05); print("animations:", self.renderer.num_plays)
