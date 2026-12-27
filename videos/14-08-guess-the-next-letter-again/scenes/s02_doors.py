"""14.8, scene 2: down through the glass. The first two doors, the loop and the notes."""
from kit import *
from hand import hand

T = dict(a1=1.4, b1=10.5, c1=21.4, d1=27.2)
END = 47.9
MUSIC = [(0, .7), (3, .3), (7.6, 0), (10.4, .3), (24.2, 0), (27.2, .3)]
PX = xt(56.5) - RINGX - 3.2          # where the fetched page lies, when the ring stands at the left
WHY = Word("the whole reason?", 46, "#4A2A3E")


class Doors(S):
    T, sid = T, "s02_doors"
    def construct(self):
        def paint(m, c, v):
            doors(m, c, v); X = RINGX - v["cx"]
            if v["hd"] > .01:
                x, y = lerp(11, v["hx"], ease(0, 1, v["hd"])), lerp(-1.2, v["hy"], ease(0, 1, v["hd"])); v["carry"] > .5 and folded(c, x - 1.7, y, 1.55); hand(c, m.px, (x, y), base=(15, y - 2.5), pose="press", a=1.)
            g = v["g"]
            if g > .01: over(c, clip(g * 1.4), lambda c: view.__enter__(w := view(c, 0, 0, 1 + 2.4 * (1 - g))) or (glass(c), titlecard(m, c, 1.), w.__exit__()))
            v["why"] > .01 and (box(c, 3.2, -.75, WHY.w + .7, .85, .2, "#E9DCE4", .95 * v["why"]), WHY.draw(c, 3.2, -.75, 1., v["why"]))
        D = Painted(paint, g=1., cx=91.3, ring=0., spark=-1., d1=0., u1=0., d1x=0., d2=0., u2=0., hask=0., ask=0., askgo=0., page=0., hpage=0., code=0., lines=0., note=0., ny=0., hnote=0., prac=0., score=0., fogn=0., hd=0., hx=0., hy=0., carry=0., why=0.); sg = sign(SIGN[0]); self.add(D); self.until(.35); self.play(D.to("g", 0, rate_func=rush_into), run_time=1.5); self.play(FadeIn(sg), run_time=.3)
        self.on("a1", "but", d=-.1); self.play(D.to("cx", RINGX), D.to("ring", 1, rate_func=squish_rate_func(smooth, .5, 1)), D.to("d1", 1, rate_func=squish_rate_func(smooth, .75, 1)), run_time=2.9)
        self.until(self.T["a1"] + 6.3); D.set(spark=0.); self.go(D, 1.7, linear, spark=1); D.set(spark=-1.); self.go(D, .6, u1=1); self.on("b1", "model", d=-.3); self.go(D, .5, d1x=-9.5, hask=1); self.on("b1", "asked", d=.2); self.go(D, .4, ask=1)
        self.on("b1", "program", d=-.35); D.set(hx=3.4, hy=.5); self.go(D, .5, hd=1); self.play(D.to("hd", 0), D.to("askgo", 1), D.to("d1", 0), D.to("cx", RINGX + 3.2), run_time=.6); D.set(ask=0., carry=1., hx=PX + 1.7, hy=-.70); self.on("b1", "put", d=-.5); self.go(D, .6, hd=1); D.set(page=1., carry=0.); self.play(D.to("hd", 0), D.to("hpage", 1), D.to("hask", 0), run_time=.5)
        self.on("b1", "called", d=-.5); D.set(spark=0.); self.go(D, 1.1, linear, spark=1); D.set(spark=-1.); self.on("b1", "people", d=-.1); self.go(D, .4, code=1, hpage=0); self.go(D, 1.9, linear, lines=3)
        self.until(self.T["c1"] - .3); self.go(D, .4, code=0); self.play(D.to("cx", NOTEX), D.to("d2", 1, rate_func=squish_rate_func(smooth, .5, 1)), run_time=1.6); self.until(self.T["d1"] - .8); self.go(D, .6, u2=1); self.until(self.T["d1"] + .3); self.go(D, .6, d2=0, hnote=1, note=1)
        self.on("d1", "real", d=-.1); self.go(D, 1.6, ny=.35); self.on("d1", "practiced", d=-.7); self.go(D, .5, prac=1); self.on("d1", "paid", d=-.2); self.go(D, .8, score=1); self.on("d1", "whether", d=0); self.go(D, .7, prac=0, ny=0); self.on("d1", "another"); self.go(D, .4, why=1); self.on("d1", "ill", d=-.8); self.go(D, 2.0, fogn=1); self.until(END - .5); self.play(D.to("why", 0), FadeOut(sg), run_time=.4); self.until(END)
