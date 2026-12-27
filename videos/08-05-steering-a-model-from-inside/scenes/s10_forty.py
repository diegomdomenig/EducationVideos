"""8.5, scene 10: both endings once more, and the forty blocks between the arrow and the words."""
from kit import *

T = dict(a1=0.4, b1=7.7)
END = 22.6
MUSIC = [(0, .7), (7, .5), (14, .7), (18, .5)]
S = {}; STEP = 2.05


def climb(m, c, v):
    """Up the last river. u: how many blocks we've passed. Nothing in them can be seen until one small light comes on."""
    u = v["u"]; water(m, c, 0, 3.0, seed=3, bright=.95, scale=1.3)
    for k in range(int(u) - 3, int(u) + 5):
        y = (k - u) * STEP
        if 0 <= k < 42:
            for s in (-1, 1): box(c, s * 4.25, y, 5.2, 1.62, .25, "#0B0E16", 1., "#2E3850", .05)
            stamp(c, S["n"][k], -5.9, y, .75)
    if u < 4: a = np.array([0, (-1.2 - u) * STEP + 1.2]); arrow(c, a - [6, 1.4], a + [1.0, .5], .55, GOLD, 1., 1.5, 1.3)
    if v["far"] > .01:
        y = (42.1 - u) * STEP; p = Path([(x, y + .55 + .10 * np.sin(x - 2 * m.time)) for x in np.linspace(-10, 7.8, 70)]); ribbon(c, p, [S["for"]], v["far"], GOLD, 1., half=1.05, start=7.4, t=m.time)
def light(m, c, v):
    """Dark blocks, one small light, and a thread that sets off."""
    for i, y in enumerate((-2.75, 0., 2.75)): box(c, 0, y, 13.6, 2.3, .3, "#0B0E16", 1., "#2E3850", .05)
    P = np.array([[-3.6, -2.75], [-.9, 0.], [3.9, 0.35], [5.2, 2.75]]); g = v["l"] * (1 + .06 * np.sin(4 * m.time)); lamp(c, *P[0], .30 * min(1, v["l"] * 2), clip(g)); t = v["th"] * 3
    for i in range(3):
        z = clip(t - i)
        if z > .01: s = np.linspace(0, z, 20)[:, None]; q = P[i] + (P[i + 1] - P[i]) * np.c_[s, s * s * (3 - 2 * s)]; stroke(c, q, .22, GOLD, .18); stroke(c, q, .07, GOLD); lamp(c, *P[i + 1], .26 * clip(3 * z - 2), 1.) if z > .7 else None; glow(c, *q[-1], .8, WARM, .8)


class Forty(VoiceScene):
    T, sid = T, "s10_forty"
    def construct(self):
        R = Row(HATE, dict(s=SAD, g=GLAD), **FULL, arr=1., gold=1., sb=-1., gb=1., sg=0., gg=0.); so = source("Turner et al. 2023, GPT-2 XL"); self.go(FadeIn(R), FadeIn(so), t=.3); self.play(R.to("sg", 1.), R.to("gg", 1.), run_time=.6); self.play(R.to("sn", 1., rate_func=linear), R.to("gn", 1., rate_func=linear), run_time=1.6); self.on("a1", "difference", d=-.2); p = plate("Love − Hate", -4.6, 1.75, 48, GOLD, GOLD); self.play(FadeIn(p), R.to("amp", 1.2), run_time=.4); self.on("a1", "added", d=-.2); self.play(R.to("amp", 1.), R.to("light", 1., rate_func=linear), R.to("look", .8), run_time=1.3)
        # ---- up through the blocks
        S["n"] = [sprite(str(k), 40, "#59617A") for k in range(1, 45)]; S["for"] = lettering("forever.", 96); C = Painted(climb, u=0., far=0.); tg = tag(); self.until(self.T["b1"] - .35); self.swap([R, p, so], [C, tg], t=.4); num = live(lambda: str(max(1, min(42, int(round(C["u"]))))), 5.3, -.55, 110, INK, all=[str(k) for k in range(1, 43)]); self.on("b1", "are", d=-.2); self.go(FadeIn(num), t=.25); self.play(C.to("u", 20., rate_func=rush_into), run_time=2.2); self.play(C.to("u", 37., rate_func=linear), run_time=2.0); self.play(C.to("u", 41.9, rate_func=rush_from), FadeOut(num), run_time=1.6); self.on("b1", "forever", d=-.35); self.play(C.to("far", 1., rate_func=linear), run_time=.8)
        L = Painted(light, l=0., th=0.); self.on("b1", "so", d=-.1); self.swap([C], [L], t=.4); self.play(L.to("l", 1.), run_time=.6); self.play(L.to("th", 1.), run_time=1.7); e = ending("Next", "Tracing a Thought"); self.play(FadeOut(L), FadeOut(tg), run_time=.35); self.go(FadeIn(e), t=.35); self.finish(END)
