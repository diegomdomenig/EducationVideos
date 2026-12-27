"""13.4, scene 1: the same static becomes a fox or a lighthouse, and only the two words beside it have changed."""
from kit import *

T = dict(a1=0.5, b1=11.1, c1=18.9, d1=32.5)
END = 36.3
MUSIC = [(0, .35), (6, .75), (10.8, .35), (15.3, .75), (19, .4), (32, .5), (35.5, .4)]


class Fly(Shore):
    """One tray whose static turns into a picture that nobody asked for: the static keeps blowing in from the left. u: the trip; hold: a question about it."""
    base = Shore.base | dict(u=0., hold=0., blow=1.6)
    def over(self, g, v, t): tray(g, 0, -.65, 5.4, flight(1, LIGHT40, v["u"]))


class WordsScene(Sc):
    sid, T = "s01", T
    def construct(self):
        m = Twice(on=.35, blow=.5); i = tagr(); self.add(m, i); self.play(m.to("on", 1), run_time=self.left("a1", "written", d=-1.6), rate_func=linear); self.on("a1", "watch", d=-.1); self.go(m, 1., blow=1.9); self.go(m, 3.3, linear, u=1.); self.go(m, .5, blow=.8)
        self.on("b1", "every", d=-.2); self.go(m, 1.2, smooth, u=0., blow=.3); self.on("b1", "change", d=-.35); self.go(m, .45, linear, on=0.); m.set(which=1.); self.go(m, .9, linear, on=1.); self.until(T["b1"] + 3.9); self.go(m, .5, blow=1.9); self.go(m, 3.1, linear, u=1.)
        self.until(T["c1"] - .1); self.go(m, .6, linear, both=1., blow=.8); self.on("c1", "must", d=-.2); self.go(m, .9, bent=1.)
        n = Fly(); i = tag(); self.on("c1", "last", d=-.3); self.show(n, i); self.play(n.to("u", 1, rate_func=linear), run_time=self.left("c1", "but", d=.3)); self.go(n, .4, hold=1.)
        self.on("c1", "how", 1, d=-.45); m = Twice(which=1., tray=0., blow=1.1, on=1.); self.show(m, tagr()); self.until(T["d1"] - .15); m.set(gull=-7.6); c = card(["Painting with Words", "Latents and Guidance"], [56, 36], .9, colors=[INK, GOLDEN]).shift(RIGHT * 2.45); self.play(FadeIn(c), m.to("gull", -4.6, rate_func=linear), run_time=1.4); self.play(m.to("gull", 1.2, rate_func=linear), run_time=END - self.renderer.time - .5); self.hold(END, c)
