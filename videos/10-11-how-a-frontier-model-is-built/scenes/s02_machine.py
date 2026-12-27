"""10.11, scene 2: the parts of GPT-2, then the building grows. 12 floors and 768 numbers against 93 floors and 7,168; 124 million weights against 2.8 trillion."""
from kit import *

T = dict(a1=0.4, b1=20.2)
END = 31.6
MUSIC = [(0, .5), (19, .6), (28.5, .8)]


class Grow(Canvas):
    """u: from 12 floors to 93. The small tower keeps its real size beside the large one."""
    base = dict(u=0., apart=0.)
    @staticmethod
    def floors(u): return int(round(12 * (93 / 12) ** u))
    def draw(self, g, v, t):
        n = self.floors(v["u"]); f = 12 * (93 / 12) ** v["u"]; s = 7.3 / f; p = v["apart"]; w = 1.62; r = mix(w * 768 / 7168, w, v["u"])
        wall(g, (mix(-3.4, -1.55, p), -3.65, mix(3.4, 6.7, p), -3.65 + s * n), np.ones(n, bool), t, 1., 0., 0., r)
        if p > .01: x = mix(-1.6, -4.75, p); h = 1.55; wall(g, (x - h, -3.65, x + h, -3.65 + 12 * s), np.ones(12, bool), t, p, 0., 0., w * 768 / 7168)


class Machine_(S):
    sid, T = "s02", T
    def part(self, b, on, off, text, x, y, size=58, shot=None, t=.5):
        """The camera goes to a part, which glows and is named."""
        old = getattr(self, "now", None); self.now = n = plate(text, x, y, size, INK); d = t
        if old: self.play(FadeOut(old), *[b.to(k, 0) for k in off], run_time=.15); self.remove(old); d = max(.2, t - .15)
        self.play(FadeIn(n), *[b.to(k, 1) for k in on], *(cam(b, shot) if shot else []), run_time=d)
    def construct(self):
        b = Build(cx=2.15); self.play(b.come(.18), run_time=.2); self.part(b, ["hs"], [], "tokens", 0, -.35, 64, FOOT, .8); self.on("a1", "row", d=-.3); self.part(b, ["hw"], ["hs"], "word table", 0, -.35, 64); self.on("a1", "second", d=-.3); self.part(b, ["hp"], ["hw"], "place table", -3.9, .75, 60, (.2, -2.3, 2.6), .9)
        self.on("a1", "every", d=-.35); self.play(b.to("hp", 0), FadeOut(self.now), run_time=.15); self.now = None; b.set(light=.24); self.play(b.to("light", .8), *cam(b, WHOLE), run_time=.8); b.set(light=-1.); self.on("a1", "gallery", d=-.35); self.part(b, ["hg", "hot"], [], "gallery", -.9, 3.05, 64, (-.2, -.5, 2.3), .7); self.on("a1", "earlier", d=-.3); self.part(b, [], [], "gallery: looks back", -.9, 3.05, 60, t=.35)
        self.on("a1", "room", d=-.4); self.part(b, ["hr"], ["hg", "hot"], "room", 1.0, 3.05, 64, (4.4, -.5, 2.3), .7); self.on("a1", "by", d=-.2); self.part(b, [], [], "room: each word by itself", 1.0, 3.05, 58, t=.35)
        self.on("a1", "added", d=-.5); self.part(b, ["hv"], ["hr"], "river", -3.6, 0, 70, (2.15, -.5, 1.5), .7); self.on("a1", "roof", d=-.35); b.set(bars=.05); self.part(b, ["ht"], ["hv"], "chances for the next word", 0, .1, 58, ROOF, .7); self.play(b.to("bars", 1), run_time=.8); self.on("a1", "word", 2, d=.45); self.play(*cam(b, WHOLE), b.to("ht", 0), FadeOut(self.now), run_time=.6)
        # ---- it grows
        self.until(T["b1"] - .35); g = Grow(); self.swap(g, t=.45); self.on("b1", "12", d=-.3); self.play(g.to("apart", 1), run_time=.6); self.on("b1", "to", 1, -.3); n = count(lambda: Grow.floors(g["u"]), -4.75, 2.75, 96, INK); fl = label("floors", -4.75, 2.05, 42, SOFT); self.play(g.to("u", .55, rate_func=rate_functions.ease_in_sine), run_time=.8); gp = label("GPT-2", -4.75, -2.45, 36, SOFT); self.add(n); self.play(g.to("u", 1, rate_func=rate_functions.ease_out_sine), FadeIn(fl), FadeIn(gp), run_time=.7)
        self.on("b1", "river", d=-.1); a = VGroup(label("river", -4.75, 1.1, 42, SOFT), label("768 → 7,168", -4.6, .4, 47, INK)); self.show(a, t=.3); self.on("b1", "more", d=-.1); a2 = VGroup(label("weights", -4.75, -.6, 42, SOFT), label("× 20,000", -4.75, -1.4, 64, GOLD)); self.show(a2, t=.3); self.close(END, .35)
