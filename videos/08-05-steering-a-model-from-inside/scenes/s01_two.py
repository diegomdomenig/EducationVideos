"""8.5, scene 1: one sentence with two endings. Turner et al. 2023, GPT-2 XL."""
from kit import *

T = dict(a1=0.5, b1=10.5, c1=20.2, d1=29.0)
END = 45.0
MUSIC = [(0, .45), (9, .5), (15, .9), (21, .7), (30, .45), (44, .6)]
S = {}


def board(m, c, v):
    """8.1's disc on its board, turned over by a gold arrow."""
    water(m, c, 0, 15, bright=.38, seed=5, scale=1.4)
    for i in range(-2, 3):
        for j in range(-1, 2):
            x, y = 2.55 * i, 2.55 * j; box(c, x, y, 2.45, 2.45, .1, "#1F5A44", .95, "#2F7A5E", .04)
            if (i, j) == (0, 0): continue
            if (i + 2 * j) % 3 != 1: k = (i * 5 + j * 3) % 4 < 2; disc(c, x, y, .92, "#F2F2F2" if k else "#10131C"); c.set_line_width(.05); ink(c, "#8A93A8"); c.arc(x, y, .92, 0, 7); c.stroke()
    f = np.cos(np.pi * v["t"]); glow(c, 0, 0, 2.6, GOLD, .8); c.save(); c.scale(1 + .18 * np.sin(np.pi * v["t"]), max(.05, abs(f)) * (1 + .18 * np.sin(np.pi * v["t"]))); disc(c, 0, 0, .98, "#10131C" if f > 0 else "#F2F2F2"); c.set_line_width(.07); ink(c, GOLD); c.arc(0, 0, .98, 0, 7); c.stroke(); c.restore()
    arrow(c, (-6.4 + 1.2 * v["in"], -3.2 + .7 * v["in"]), (-2.4 + 1.3 * v["in"], -1.15 + .55 * v["in"]), .30, GOLD, v["in"], .9, 1.)
def wall(m, c, v):
    """8.3's lamps. far: 0 sees a few, 1 a crowd."""
    k = mix(1.55, .30, v["far"])[()]; nx, ny = int(7.6 / k) + 1, int(4.2 / k) + 1
    for i in range(-nx, nx + 1):
        for j in range(-ny, ny + 1):
            if (i, j) != (0, 0): q = (i * 73 + j * 151) % 97 / 97; lamp(c, i * k, j * k, .36 * k, .13 * q + .1 * v["far"] * (q > .93))
    lamp(c, 0, 0, .36 * k * (1 + .35 * v["on"]) + .10 * v["far"], v["on"])
def two(m, c, v):
    for s, x, n in ((S["l"], -3.9, 0), (S["h"], 3.9, 1)):
        z = sm(0, 1, 1.4 * v["n"] - .4 * n); box(c, x, -.3 * (1 - z), 5.3, 3.5, .35, NODE, z, GOLD if n == 0 else INK, .08); stamp(c, s, x, -.3 * (1 - z), z)
    arrow(c, (1.15, 0), (mix(1.15, -1.15, v["arr"]), 0), .28, GOLD, min(1, 5 * v["arr"]), .8, 1.)


class Two(VoiceScene):
    T, sid = T, "s01_two"
    def construct(self):
        R = Row(HATE, dict(s=SAD, g=GLAD), **FULL, rise=0., sb=-1., gb=-1., zoom=1.5); self.go(FadeIn(R), R.to("rise", .35, rate_func=linear), t=.35); self.play(R.to("rise", 1.), run_time=1.6)
        self.on("a1", "i", d=-.35); self.play(R.to("word", 0.), run_time=.25); self.play(R.to("word", 3.), run_time=.9); self.on("a1", "finish", d=-.5); so = source("Turner et al. 2023, GPT-2 XL"); self.play(R.to("word", 4.), R.to("zoom", 1.), R.to("sg", 1.), FadeIn(so), run_time=1.1); self.on("a1", "what", d=-.5); self.play(R.to("sn", 1., rate_func=linear), run_time=2.3)
        # ---- the same sentence, with an arrow
        self.until(self.T["b1"] - .25); self.play(R.to("sa", 0.), run_time=.3); self.play(R.to("zoom", 1.5), run_time=1.0); self.on("b1", "nothing", d=-.5); self.play(R.to("arr", 1., rate_func=linear), run_time=1.0); self.play(R.to("gold", 1.), run_time=.45); self.play(R.to("light", 1., rate_func=linear), R.to("look", .8), run_time=1.0); self.play(R.to("gg", 1.), R.to("zoom", 1.), run_time=.75); self.on("b1", "you", 1, d=-.25); self.play(R.to("gn", 1., rate_func=linear), R.to("gb", 1.), run_time=2.6)
        self.until(self.T["c1"] - .1); R.set(sa=0., light=0.); self.play(R.to("sa", 1.), run_time=.6); self.on("c1", "river", d=-.5); self.play(R.to("zoom", 1.5), run_time=1.0); self.play(R.to("amp", 1.25), run_time=.4); self.play(R.to("amp", 1.), R.to("light", 1., rate_func=linear), run_time=1.1); self.play(R.to("zoom", 1.), run_time=.8)
        # ---- two older tricks
        self.until(self.T["d1"] - .15); B = Painted(board, t=0., **{"in": 0.}); self.swap([R, so], [B], t=.4); self.play(B.to("in", 1.), run_time=.4); self.play(B.to("t", 1.), run_time=.7); self.on("d1", "weve", 1, d=-.2); L = Painted(wall, far=0., on=.1); self.swap([B], [L], t=.4); self.play(L.to("on", 1.), run_time=1.1); self.on("d1", "dictionary", d=-.3); self.play(L.to("far", 1.), run_time=2.0)
        S["l"], S["h"] = sprite("Love", 124, GOLD), sprite("Hate", 124); P = Painted(two, n=0., arr=0.); self.on("d1", "this", d=-.35); self.swap([L], [P], t=.35); self.play(P.to("n", 1.), run_time=.55); self.play(P.to("arr", 1.), run_time=.5); self.on("d1", "so", d=-.2)
        R2 = Row(HATE, dict(s=SAD, g=GLAD), **FULL, dim=.5, arr=1., gold=1., look=.6, sb=-1., gb=1., sg=1., gg=1., sn=1., gn=1., a=.32); n = VGroup(RoundedRectangle(width=12.4, height=3.1, corner_radius=.25, stroke_color=GOLD, stroke_width=2.5, fill_color=PANEL, fill_opacity=.93).move_to([0, 0, 0]), big("Steering a Model", 0, .62, 84), big("from Inside", 0, -.78, 84, GOLD)).set_z_index(24); self.swap([P], [R2, n], t=.5); self.finish(END)
