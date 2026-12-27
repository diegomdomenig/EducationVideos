"""5.6, scene 8: the gift is gone. But one score counts in full for both moves: which of them deserves it?"""
from kit import *

T = dict(a1=0.5, b1=14.2, c1=25.9)
END = 36.7
MUSIC = [(0, .5), (9, .9), (13, .4), (19, .5), (24, .65), (27, .3), (31, .2), (33, .7), (37, .5)]
KNOTS = ((-4.9, -2.95), (-1.0, -.35), (2.9, 2.2))
def curve(p, q, n=40): s = np.linspace(0, 1, n); k = s * s * (3 - 2 * s); return [(p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * w) for u, w in zip(s, k)]


def path(m, c, v):
    """The golden path from close by, its two moves, and the score that comes down on both of them."""
    a = v["a"]
    if a < .005: return
    for (p, q), ends in (((KNOTS[0], KNOTS[1]), ((-2.2, 1.5), (-3.6, 2.2))), ((KNOTS[1], KNOTS[2]), ((1.2, 2.9), (4.4, .1)))):
        for e in ends: stroke(c, curve(p, e)[:26], .10, "#59617A", .8 * a)
    for k in (0, 1):
        pts = curve(KNOTS[k], KNOTS[k + 1]); on = v["on"]; stroke(c, pts, 1.05, GOLD, (.06 + .22 * on) * a); stroke(c, pts, .52, rgb("#B89A3E") * (1 - on) + rgb("#FFDF6B") * on, a)
        if on > .5: s = (m.time * .45) % 1; light(c, *curve(KNOTS[k + 1], KNOTS[k])[int(s * 39)], .13, INK, a)
    if v["coin"] > .01: y = 3.0 - .8 * min(v["coin"], 1); coin(c, KNOTS[2][0], y if v["coin"] < 1 else KNOTS[2][1], .5, a)


def strip(m, c, v):
    """A thousand tiles, all in the same light."""
    a = v["a"]; n = 40; w = 13.2 / n
    if a < .005: return
    for r in range(25):
        y = 3.55 - .295 * r
        for k in range(n):
            f = float(np.clip(v["n"] * 1.6 - .6 * (r * n + k) / 1000, 0, 1))
            if f > .01: rect(c, -6.6 + k * w + .02, y - .24, w - .04, .235, "#FFDF6B", .78 * f * a)


class Credit(VoiceScene):
    T, sid = T, "s08_credit"
    def construct(self):
        B = Burst(n=200., up=0.); w = plate("+10 for everybody", 0, 3.4, 44, GOLD, GOLD); self.play(FadeIn(B), FadeIn(w), run_time=.4); self.on("a1", "average", d=-.2); self.play(B.to("up", 1.), run_time=.6); self.on("a1", "luck", d=-.2); self.play(B.to("zoom", 1.6), run_time=.8); self.on("a1", "louder", d=-.6); self.play(B.to("zoom", 1.95), run_time=.7); self.on("a1", "measure", d=.1); w2 = plate("minus what you'd expect", 0, 3.4, 44, GOLD, GOLD); self.play(FadeOut(w), FadeIn(w2), B.to("gift", -.45), run_time=1.3); self.play(B.to("zoom", 5.2), B.to("ox", 1.6), B.to("oy", -2.2), run_time=1.2)
        # ---- two moves
        self.until(self.T["b1"] - .15); P = Painted(path, a=0., on=0., coin=0.); self.add(P); self.play(FadeOut(w2), B.to("a", 0.), P.to("a", 1.), run_time=.45); self.remove(B); m1 = card("5 × 3 = 15", -4.0, -.35, 56); m2 = card("15 + 7 = 22", .1, 2.15, 56, GOLD); ds = VGroup(*[glow_dot([*k, 0], .16, INK) for k in KNOTS[:2]]).set_z_index(4); self.go(FadeIn(ds), t=.3)
        self.on("b1", "5", d=-.2); self.go(FadeIn(m1, scale=1.1), t=.35); self.on("b1", "plus", d=-.2); self.go(FadeIn(m2, scale=1.1), t=.35); self.on("b1", "end", d=-.2); self.play(P.to("coin", 1.), run_time=.8); sc = label("1 point", 4.75, 2.05, 52, GOLD, "BOLD"); self.on("b1", "score", d=-.2); self.go(FadeIn(sc), t=.3); self.on("b1", "full", d=-.3); a1 = label("1 point", -1.1, -2.35, 52, GOLD, "BOLD"); a2 = label("1 point", 2.75, .35, 52, GOLD, "BOLD"); self.play(P.to("on", 1.), FadeIn(a1), FadeIn(a2), run_time=.7)
        # ---- a thousand
        self.until(self.T["c1"] - .1); S = Painted(strip, live=False, a=1., n=0.); self.add(S); self.play(*[FadeOut(x) for x in (m1, m2, ds, sc, a1, a2)], P.to("a", 0.), S.to("n", .3), run_time=.5); self.remove(P); self.play(S.to("n", 1.), run_time=self.left("c1", "thousand", d=.5)); self.on("c1", "which", d=-.2); q = plate("which one?", 0, 0, 100, INK, INK); self.go(FadeIn(q, scale=1.1), t=.4); self.until(END - 3.8); e = ending("Next", "Which Move Won the Game?", "critics and credit", 64); self.play(FadeOut(q), S.to("a", .10), FadeIn(e), run_time=.45); self.finish(END)
