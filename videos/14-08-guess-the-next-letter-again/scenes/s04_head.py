"""14.8, scene 4: the eighth floor. One head of twelve looks back along the strip."""
from kit import *

T = dict(a1=0.4, b1=8.6, c1=18.2, c2=23.7)
END = 35.3
MUSIC = [(0, .4), (5.9, 0), (8.6, .2), (14.8, 0), (18.2, .2), (23.7, .5)]
NEAR = (95.1, 67.55, 1.5)          # the camera in front of head 12
WHERE = Word("where to?", 60, INK)


class Head(S):
    T, sid = T, "s04_head"
    def construct(self):
        def paint(m, c, v):
            cam = v["cx"], v["cy"], v["z"]; tower(m, c, *cam, thin=v["thin"], big=1.25, lamp12=v["lamp"], keys=v["keys"], query=v["query"], first=v["first"], up=0.); eighth(m, c, cam, v["beam"], v["go"], 0.)
            w = v["wand"]
            if w > .01:          # the look of the lantern, going from river to river
                q = 71.6 + 2.2 * np.sin(1.15 * m.time); (x0, y_), x = scr(cam, NICHE - .8, gal(8) + .15), scr(cam, xt(q), 0)[0]; poly(c, [(x0, y_ + .12), (x0, y_ - .12), (x - .5, y_ - .8), (x - .5, y_ + .8)], "#FFE9B0", .22 * w); glow(c, x, y_, 2.1, "#FFF0C4", .9 * w); disc(c, x, y_, .17, "#FFFFFF", w)
            if 0 < v["roll"] < 13:          # twelve places, one after the other
                for k in range(1, 13): b = clip(1.4 - .8 * abs(v["roll"] - k)); x, y_ = scr(cam, NICHE if k == 12 else LASTX - 1.06 * (12 - k) + .33, gal(8) - .1); b > .01 and glow(c, x, y_, 1.3, "#FFE3A0", .95 * b)
            v["d"] > .01 and door(c, v["dx"], v["dy"], "head", v["u"], .95, v["d"], .03 * np.sin(2.4 * m.time))
            if v["q"] > .01: box(c, -4.2, 1.75, WHERE.w + .8, 1.1, .2, NIGHT, .9 * v["q"]); WHERE.draw(c, -4.2, 1.75, 1., v["q"])
            v["bar"] > .01 and footbars(m, c, cam, a=1.) if v["bar"] > .99 else v["bar"] > .01 and bars(c, scr(FOOTCAM, 97.6, 0)[0], lerp(6., scr(FOOTCAM, 0, .98)[1], ease(0, 1, v["bar"])), 1., .297, .403)
        H = Painted(paint, cx=EIGHTH[0], cy=EIGHTH[1], z=1., lamp=0., keys=0., query=0., first=0., beam=0., go=0., wand=0., d=0., dx=0., dy=-.1, thin=1., roll=0., u=0., q=0., bar=0.); sg = sign(SIGN[1]); self.add(H, sg)
        self.on("a1", "12", d=0); self.play(H.to("roll", 13, rate_func=linear), H.to("thin", .62), H.to("first", .5), run_time=1.9); self.on("a1", "one", d=-.5); H.set(dx=scr(NEAR, NICHE, 0)[0]); self.play(H.to("lamp", 1), H.to("cx", NEAR[0]), H.to("cy", NEAR[1]), H.to("z", NEAR[2]), H.to("d", 1, rate_func=squish_rate_func(smooth, .6, 1)), run_time=1.5); self.until(self.T["b1"] - .75); self.go(H, .6, u=1); self.on("b1", "look", d=-.1); self.go(H, .8, d=0, dy=6, first=1); self.on("b1", "which", d=-.3); self.go(H, .7, wand=1)
        self.on("c1", "question", d=-.5); self.go(H, .7, query=1, wand=0); self.on("c1", "all"); self.go(H, 1.8, linear, keys=1); self.until(self.T["c2"] - .55); H.set(beam=1.); self.go(H, .6, rush_into, go=1, query=0); self.on("c2", "outside", d=-.3); self.go(H, .4, q=1); self.on("c2", "leave"); self.go(H, .8, keys=0); self.on("c2", "way", 2, d=0); self.go(H, .5, q=0)
        self.until(self.T["c2"] + 6.5); fall = END - self.renderer.time - 1.; self.play(H.to("cy", FOOTCAM[1], rate_func=smooth), H.to("cx", FOOTCAM[0], rate_func=squish_rate_func(smooth, .45, 1)), H.to("z", FOOTCAM[2], rate_func=squish_rate_func(smooth, .6, 1)), H.to("bar", .985, rate_func=squish_rate_func(smooth, .55, 1)), H.to("lamp", .5), H.to("first", 0), H.to("thin", 1), run_time=fall); H.set(bar=1.); self.until(END)
