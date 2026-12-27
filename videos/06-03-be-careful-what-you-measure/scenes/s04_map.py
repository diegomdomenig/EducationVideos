"""6.3, scene 4: the landscape nobody can see, and a climber who trusts the judge's sheet."""
from kit import *

T = dict(a1=0.4, b1=12.6, c1=25.1, d1=39.1, e1=47.5)
END = 59.3
MUSIC = [(0, .4), (12, .3), (25, .4), (41, .2), (45, .1), (48, .6), (59, .3)]
def height(m, c, v):
    if v["ruler"] > .01: p, q = m.at(-1.2, .2, -1.5, v), m.at(-1.2, .2, 2.45, v); x = 4.6; stroke(c, [(q[0], q[1]), (x, q[1])], .03, SOFT, .6 * v["ruler"]); arrow(c, (x, p[1]), (x, q[1]), .10, INK, v["ruler"], .36)
    if v["long"] > .01: a, b = m.at(-3.2, -2.9, 1.0, v), m.at(3.4, -2.9, 2.0, v); arrow(c, a, mixed(a, b, v["long"]), .12, INK, 1, .45)


class Map(VoiceScene):
    T, sid = T, "s04_map"
    def construct(self):
        H = Hill(extra=height, ruler=0., long=0., tip=88., size=1.10, up=0., tall=.62, yaw=0.); tg = tag(); self.play(FadeIn(H), FadeIn(tg), run_time=.4); hd = label("every possible answer", 0, 2.95, 52, INK, "BOLD").set_z_index(9); self.on("a1", "all", d=-.1); self.go(FadeIn(hd), t=.4); self.play(H.to("yaw", 6.), run_time=self.left("a1", "and", d=-.2, least=1.))
        self.play(FadeOut(hd), H.to("tip", 34.), H.to("yaw", -8.), H.to("up", -.7), H.to("tall", .78), run_time=1.2); self.on("a1", "how", d=-.2); h2 = label("how good it really is", 3.4, 2.75, 46, INK, "BOLD"); self.play(H.to("ruler", 1.), FadeIn(h2), run_time=.5); self.on("a1", "made", d=-.1); self.play(H.to("ruler", 0.), FadeOut(h2), run_time=.4); self.play(H.to("yaw", 8.), run_time=self.left("b1", d=-.1, least=1.5))
        # ---- dark, and a lamp
        self.on("b1", "nobody", d=-.3); self.play(H.to("day", 0.), run_time=.9); self.play(H.to("lamp", 1.), H.to("yaw", 0.), run_time=.9); vt = label("votes", -3.4, -3.35, 52, INK, "BOLD").set_z_index(9); vt.set_x(.2); vt.shift(UP * .1); self.play(H.to("votes", 1.), FadeIn(vt), run_time=1.6)
        self.on("b1", "judge", d=-.2); H.set(gold=1., reach=.01); self.play(H.to("reach", 2.3), run_time=1.5); jl = label("the judge’s map", 3.2, 1.0, 56, GOLD, "BOLD").set_z_index(9); self.go(FadeIn(jl), t=.4); self.on("b1", "mostly", d=-.3); self.play(H.v["gold"].animate(rate_func=there_and_back).set_value(.25), run_time=1.3); self.on("c1", d=.0)
        # ---- the sheet goes on in the dark
        self.play(FadeOut(vt), FadeOut(jl), H.to("votes", 1.), run_time=.4); qs = label("no votes here", 3.2, .4, 58, SOFT, "BOLD").set_z_index(9); self.on("c1", "nobody", d=-.2); self.go(FadeIn(qs), t=.4); self.on("c1", "every", d=-.2); self.play(FadeOut(qs), run_time=.3); self.play(H.to("reach", 11.6, rate_func=smooth), run_time=2.6); H.set(reach=20.)
        self.on("c1", "longer", d=-.2); self.play(H.to("long", 1.), run_time=.9); ll = label("longer answers", 3.6, -2.75, 48, INK, "BOLD").set_z_index(9); self.go(FadeIn(ll), t=.35); self.on("d1", d=-.2)
        # ---- the climber
        self.play(H.to("long", 0.), FadeOut(ll), H.to("man", 1.), run_time=.5); self.play(H.to("walk", .10), run_time=2.6); self.on("d1", "where", d=-.1); q = label("?", 3.1, 2.55, 130, GOLD, "BOLD").set_z_index(9); self.go(FadeIn(q, scale=1.2), t=.4); self.play(H.to("yaw", 4.), run_time=self.left("e1", d=-.15, least=2.))
        self.play(FadeOut(q), run_time=.25); self.play(H.to("walk", .42, rate_func=linear), run_time=self.left("e1", "then", d=.1, least=1.4)); self.play(H.to("walk", 1., rate_func=linear), H.to("yaw", 0.), run_time=self.left("e1", "summit", d=.5, least=2.5)); fs = VGroup(label("only on the", 4.75, 3.2, 40, GOLD, "BOLD"), label("judge’s map", 4.75, 2.6, 40, GOLD, "BOLD")).set_z_index(9); self.go(FadeIn(fs), t=.4)
        self.on("e1", "real", 1, d=-.5); self.play(H.to("day", 1.), H.to("lamp", 0.), H.to("votes", 0.), H.to("tip", 20.), H.to("yaw", 9.), H.to("up", -1.0), H.to("red", 1.), H.to("gold", .72), run_time=1.3); self.play(H.to("drop", 1.), run_time=.7); self.play(H.to("yaw", 14.), run_time=1.5); self.finish(END)
