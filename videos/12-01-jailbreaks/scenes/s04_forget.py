"""12.1, scene 4: couldn't it forget the ending? The film is lifted out, and an arrow is taken out of the river."""
from kit import *

T = dict(a1=0.5, b1=15.6)
END = 31.0
MUSIC = [(0, .4), (9, .35), (15.4, .5), (21, .6), (30, .45)]


class Room(Inside):
    base = Inside.base | dict(prompt=0., cans=0.)
    def over(self, e, v, t):
        if v["cans"] > .01: a = v["cans"]; crate(e, 4.9, -2.3 + 3.2 * max(0, a - 1), 2.1, t, 0, min(1, a) * (1 - max(0, a - 1)))
        if v["prompt"] > .01: x = 8.4 - 5.0 * v["prompt"]; e.rect(x - 2.2, -2.2, x + 3.3, -.35, C["paper"], 1, .12, .08); e.line([(x - 2.0, -.62), (x + 3.0, -.62)], C["stone"], .03, .7)


class ForgetScene(Sc):
    sid, T = "s04", T
    def construct(self):
        s = self; m = Room(); ill = tag(); s.open(m, ill)
        s.on("a1", "forget", d=-.4); s.play(m.to("up", 1.6), run_time=.9); s.on("a1", "ending", d=.3); s.play(m.to("up", 0), run_time=.6)
        s.on("a1", "keep", d=-.1); a = plate("never let it read the film", 0, 3.2, 48, INK); s.play(FadeIn(a), m.to("up", 2.3), run_time=.9); s.play(m.to("reel", 0), m.to("blank", 1), run_time=.6); m.set(up=0.)
        s.on("a1", "dangerous", d=-.5); s.drop(a); c = src("O’Brien et al. 2025"); s.play(m.to("cans", 1), FadeIn(c), run_time=.6); s.on("a1", "tried", d=-.2); s.play(m.to("cans", 2), run_time=1.3)
        s.on("a1", "such", d=-.1); s.play(m.to("prompt", 1), m.to("look", 1), run_time=.8); w = VGroup(dark("prompt", 2.0, -.90, 24, "#6B6253"), dark("“… and the dog gets home.”", 3.9, -1.45, 27)); s.play(FadeIn(w), run_time=.3); s.on("a1", "prompt", d=.0); s.play(m.to("blank", 0), m.to("reel", .75), run_time=.5)
        s.on("a1", "isnt", d=-.25); s.play(FadeOut(w), run_time=.2); s.play(m.to("prompt", 0), m.to("look", 0), m.to("reel", 1), run_time=.5); a = plate("ordinary safety training leaves it in", 0, 3.2, 48, INK); s.on("a1", "ordinary", d=-.3); s.play(FadeIn(a), run_time=.25); s.on("a1", "does", d=.35); s.drop(a, t=.2); s.cam(m, 0, -1.4, 1.7, t=.6)
        # the river
        s.until(T["b1"] - .35); r = River(arrow=1., gate=1., town=.25, boats=1.); ill = tag(); s.show(r, ill, t=.3); c = src("Arditi et al. 2024"); s.play(FadeIn(c), run_time=.3); l = plate("no", -4.3, .75, 48, GOLD); s.on("b1", "arrow", d=-.1); s.play(FadeIn(l), run_time=.3)
        s.on("b1", "out", d=-.3); s.play(r.to("lift", 1), l.animate.shift(UP * 2.15), run_time=1.0); s.play(r.to("arrow", 0), FadeOut(l), r.to("gate", 0), run_time=.7); s.on("b1", "most", d=-.4); s.play(r.to("go", .42), run_time=1.7, rate_func=linear); s.play(r.to("go", 1), r.to("town", 1), r.to("cx", 2.7), r.to("cy", 1.2), r.to("z", 1.6), run_time=2.5)
        s.on("b1", "able", d=-.4); p = plate("it was there all along", 0, -2.8, 56, INK); s.play(FadeIn(p), run_time=.35); s.on("b1", "what", 1, d=-.1); s.play(FadeOut(p), r.to("arrow", 1), r.to("cx", 0), r.to("cy", 0), r.to("z", 1), run_time=.6); r.set(lift=1.); s.play(r.to("lift", 0), r.to("gate", 1), run_time=.9)
        s.on("b1", "when", 1, d=-.2); p = plate("when it says something", -3.2, -2.75, 46, GOLD); s.play(FadeIn(p), run_time=.35); s.on("b1", "less", d=-.2); q = plate("what it could say", 3.6, 2.95, 46, SOFT); s.play(FadeIn(q), run_time=.35); s.close(END)
