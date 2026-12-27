"""13.4, scene 2: a kite as tall as the frame folds into a small tray. The wind only has to put the small code in order."""
from kit import *

T = dict(a1=0.5, b1=19.9)
END = 31.9
MUSIC = [(0, .4), (8, .55), (14, .65), (19.5, .4), (27, .6), (31, .45)]


def whiskers(c, k=0.):
    for s in (-1, 1): [L_(c, [(s * .20, -.38 - .05 * i), (s * (.55 + .03 * k), -.40 - .10 * i + .055 * k * (1 if i else -1)), (s * .82, -.36 - .15 * i - .10 * k * (i - 1))], C["black"], .014) for i in range(3)]
KITE, COPY = sprite(lambda c: (fox(c, .8, .75), whiskers(c)), 900), sprite(lambda c: (fox(c, .8, .75), whiskers(c, 1.)), 900)


class Fold(Shore):
    """fx, fy: the folding; go: the folded kite's way into the tray; code: what lies in the tray; tray: whether it stands there; copy: a second kite that unfolds out of the tray."""
    base = Shore.base | dict(fx=0., fy=0., go=0., code=0., tray=0., copy=0., kite=1., near=1., mid=0.)
    def over(self, g, v, t):
        q = v["go"]; c_ = v["mid"]; X, Y = mixc(4.35, .3, c_), mixc(-1.15, -.75, c_); n_ = v["near"]; v["tray"] > .01 and tray(g, X, Y - 5 * (1 - v["tray"]), mixc(2.7, 4.6, c_), C["woodd"] * .8 + 0 * FOXC if v["code"] < .01 else C["woodd"] * .8 * (1 - v["code"]) + FOXC * v["code"], min(1, 3 * v["tray"]))
        a = 1 - S01(.0, 1., v["code"]); a > .01 and kite(g, mixc(-2.35 + 2.35 * min(1, 2 * n_), X, q), mixc(.35 - .9 * max(0, 2 * n_ - 1), Y, q) + 1.4 * math.sin(math.pi * q) + .06 * math.sin(1.3 * t) * (1 - q), 2.85 - .6 * q + 1.1 * max(0, 2 * n_ - 1), KITE, t, .05 * math.sin(.9 * t) * (1 - q), v["fx"], v["fy"], 1 - v["fx"], a * v["kite"])
        e = v["copy"]
        if e > .01: kite(g, mixc(X, -2.35, e), mixc(Y, .35, e) + .06 * math.sin(1.3 * t), .6 + 2.25 * e, COPY, t, .04 * math.sin(.9 * t), 1 - sm(.3, 1, e), 1 - sm(.0, .7, e), sm(.8, 1, e))


class Lens(Shore):
    """The painting and its copy, and a glass that shows the same place on both, larger. lens: its way over the pictures."""
    base = Shore.base | dict(lens=0., on=0., blow=.7)
    def over(self, g, v, t):
        for s, im in ((-1, KITE), (1, COPY)): kite(g, s * 3.4, .1, 2.65, im, t, 0., 0, 0, 0.)
        if v["on"] > .01:
            u = v["lens"]; lx, ly = -.05 + .52 * u, .12 - .50 * u
            for s, im in ((-1, KITE), (1, COPY)):
                x, y = s * 3.4 + 2.65 * lx, .1 + 2.65 * ly; r = 1.18 * v["on"]; g.line([(x + r * .7, y - r * .7), (x + r * 1.55, y - r * 1.55)], C["woodd"], .20)
                with At(g, x, y, 1.) as c: c.new_path(); c.arc(0, 0, r, 0, 7); c.clip(); c.scale(2.65 * 2.1, 2.65 * 2.1); c.translate(-lx, -ly); pasted(c, im)
                g.disc(x, y, r, C["brass"], 1, .1, .10)


class Order(Shore):
    """The wind puts the small code in order; then the picture is unfolded."""
    base = Shore.base | dict(u=0., out=0., blow=1.6)
    def over(self, g, v, t):
        e = v["out"]; X = mixc(-0., 4.35, sm(0, .6, e)); Y = mixc(-.7, -1.15, sm(0, .6, e)); n = STATIC[2][:20, :20]; tray(g, X, Y, mixc(4.6, 2.7, sm(0, .6, e)), n + (FOXC - n) * v["u"])
        if e > .3: q = sm(.3, 1, e); kite(g, mixc(X, -2.35, q), mixc(Y, .35, q) + .06 * math.sin(1.3 * t), .6 + 2.25 * q, KITE, t, .04 * math.sin(.9 * t), 1 - sm(.3, 1, q), 1 - sm(.0, .7, q), sm(.8, 1, q))


class Pixels(Shore):
    """Last time: the wind pushed the squares of the picture itself around."""
    base = Shore.base | dict(u=0., blow=1.6)
    def over(self, g, v, t): tray(g, 0, -.55, 5.9, flight(1, FOX40, v["u"]))


class TrayScene(Sc):
    sid, T = "s02", T
    def construct(self):
        m = Pixels(); i = tag(); self.show(m, i, t=.3); self.on("a1", "last", d=-.2); self.go(m, 3.2, linear, u=1.); self.on("a1", "most", d=-.35); m = Fold(blow=.8, near=.5); self.show(m, tag()); self.on("a1", "detail", d=-1.6); self.go(m, 2.4, near=1.); self.on("a1", "2", d=-.1); self.go(m, 1.5, near=0., tray=1.)
        self.on("a1", "squeezes", d=-.5); self.go(m, .55, fx=1.); self.go(m, .4, fy=1.); self.go(m, .55, go=1.); self.go(m, .3, code=1.); p = plate("latent code", .3, 2.75, 48, GOLDEN); self.play(m.to("mid", 1), FadeIn(p), run_time=.45); self.on("a1", "unfolds", d=-.05); self.play(FadeOut(p, rate_func=squish_rate_func(smooth, 0, .25)), m.to("mid", 0), m.to("copy", 1), run_time=1.2)
        self.until(T["b1"] - .3); m = Lens(); i = tag(); s = src("Rombach et al., 2021"); self.show(m, i, s); q = VGroup(plate("the original", -3.4, 3.35, 34), plate("the copy", 3.4, 3.35, 34)); self.pop(q); self.go(m, .4, on=1.); self.play(m.to("lens", 1), run_time=1.4)
        self.on("b1", "although", d=-.55); m = Fold(fx=1., fy=1., go=1., code=1., copy=1., tray=1., near=0.); i = tag(); s = src("Rombach et al., 2021"); self.show(m, i, s); a = plate("256 × 256 × 3 numbers", -2.35, -2.55, 38); b = plate("32 × 32 × 4", 4.35, .95, 40, GOLDEN); self.pop(a); self.pop(b); self.on("b1", "only", d=.1); m = Order(); self.show(m, tag()); self.play(m.to("u", 1, rate_func=linear), run_time=self.left("b1", "picture", d=-.1)); self.play(m.to("out", 1), run_time=1.7); self.hold(END)
