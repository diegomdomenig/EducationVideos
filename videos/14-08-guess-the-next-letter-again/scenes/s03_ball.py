"""14.8, scene 3: the third door. The big ball fogs up and rolls aside, and we go into a small one that's clear."""
from kit import *

T = dict(a1=0.8, b1=7.8, c1=13.0)
END = 30.5
MUSIC = [(0, .3), (4.8, 0), (7.8, .3), (23.4, .9)]
CAMIN = (49.6, 56., .0677)


class Ball(S):
    T, sid = T, "s03_ball"
    def construct(self):
        def paint(m, c, v):
            r, x = v["r"], v["x"]
            if v["dive"] < 1:
                doors(m, c, dict(END2, cx=v["cx"], rr=v["rr"], ry=v["ry"], ring=v["ring"], sy=v["sy"], note=1 - v["ring"], fogn=1 - v["ring"], hnote=1 - v["ring"])); r2 = v["r2"]
                if r2 > .05: ball(m, c, v["x2"], v["y2"], r2, 1., clear=1., inside=lambda c: tower(m, c, CAMIN[0], v["iy"], CAMIN[2], tiles=False, nums=0.))
                r > .05 and x < 13 and ball(m, c, x, v["y"], r, 1., 0., v["th"], v["fg"], None, v["sh"]); v["d3"] > .01 and door(c, v["dx"], v["dy"], "river", v["u3"], .95, v["d3"], .03 * np.sin(2.4 * m.time))
            if v["dive"] > .01: over(c, v["dive"], lambda c: tower(m, c, v["tx"], v["ty"], v["tz"], tiles=False))
            if v["dive"] > .5: x_, y_ = scr((v["tx"], v["ty"], v["tz"]), 97.6, ROOF + 1.4); bars(c, x_, y_, .42, .297, .403, hem=0.)
        B = Painted(paint, cx=NOTEX, rr=2.55, ry=.60, ring=0., sy=-2.45, r=0., x=0., y=.2, th=0., fg=0., sh=0., d3=0., dx=0., dy=.1, u3=0., r2=0., x2=-6., y2=-.2, iy=56., dive=0., tx=50.4, ty=106., tz=.1415); s1, s2 = sign(SIGN[0]), sign(SIGN[1]); home = s2.get_center(); s2.scale(1.8).move_to([0, -3.05, 0]); self.add(B); self.play(FadeIn(s1), B.to("cx", RINGX), B.to("ring", 1), run_time=1.0)
        self.play(B.to("ry", -1.6), B.to("rr", 2.9), B.to("sy", -9.5), B.to("r", 3.3, rate_func=squish_rate_func(smooth, .25, 1)), run_time=1.7); self.on("a1", "know"); self.go(B, .5, d3=1); self.until(self.T["a1"] + 4.2); self.go(B, 1.0, sh=1); self.go(B, .6, sh=.6)
        self.until(self.T["b1"] - .75); self.go(B, .6, u3=1); self.on("b1", "river", d=-.2); self.play(B.to("dx", -5.2), B.to("dy", -1.5), B.to("th", 1), run_time=1.0); self.on("b1", "worked"); self.go(B, 1.2, sh=1)
        self.on("c1", "newer", d=-.4); self.go(B, 1.1, fg=1, d3=0, sh=0); self.on("c1", "gpt2", d=-.9); self.play(B.to("x", 14, rate_func=rush_into), B.to("r2", 3.0), B.to("x2", 0), FadeOut(s1, run_time=.3), run_time=1.3); self.play(FadeIn(s2), run_time=.4)
        self.on("c1", "taken", d=-.1); self.go(B, 1.0, r2=3.25); self.play(s2.animate(rate_func=smooth).scale(1 / 1.8).move_to(home), run_time=.7); self.on("c1", "same"); self.go(B, 1.3, r2=3.4, y2=0); self.on("c1", "numbers", d=-.3); self.play(B.to("r2", 9.2, rate_func=rush_into), B.to("iy", 106., rate_func=rush_into), run_time=1.5); self.go(B, .25, dive=1)
        self.until(self.T["c1"] + 11.4); self.play(B.to("tx", EIGHTH[0]), B.to("ty", EIGHTH[1], rate_func=rate_functions.ease_in_out_quad), B.to("tz", 1., rate_func=rate_functions.ease_in_cubic), run_time=END - self.renderer.time - .3); self.until(END)
