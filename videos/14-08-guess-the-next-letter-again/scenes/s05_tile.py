"""14.8, scene 5: the tile, and the two bars over it."""
from kit import *

T = dict(a1=0.5, b1=12.2, c1=20.6, d1=23.9)
END = 35.2
MUSIC = [(0, 0)]
W = {r["answer"]: r for r in STRIP["wordings"] if r["note"] == "So the thief was not the butler." and not r["answer"].startswith("No. ")}
OTHERS = [(Word(a.split(".")[0] + ". …", 52, "#3A2632", "SEMIBOLD"), r[" it"], r[" not"]) for a, r in W.items()]; IT, NO = Word("it", 44, "#3A2632"), Word("not", 44, "#3A2632")


class Tile(S):
    T, sid = T, "s05_tile"
    def construct(self):
        def paint(m, c, v):
            z = v["z"]; cam = 97.5 - v["tx"] / z, -v["ty"] / z, z; tower(m, c, *cam, up=v["up"], gold=v["gold"], hot={75: v["gl"]}, pulse=v["pl"]); q = v["br"]; footbars(m, c, cam, .297 * (1 + .022 * q * np.sin(1.9 * m.time)), .403 * (1 + .018 * q * np.sin(1.6 * m.time + 2)), names=v["nm"], pct=("30%", "40%"), glow_=(v["g0"], v["g1"]), gold=v["gold"])
            for i, (w, a, b) in enumerate(OTHERS):
                u = clip(v["oth"] - i)
                if u > .01:
                    y = 2.75 - 1.62 * i; x = -2.35 - 10 * (1 - ease(0, 1, u)); box(c, x + .07, y - .1, 9.0, 1.44, .1, "#120A12", .4); box(c, x, y, 9.0, 1.44, .1, "#F3E7CE"); w.draw(c, x - 4.2, y, min(1, 4.75 / max(q[0].w for q in OTHERS)), left=True)
                    for (W_, q, dy) in ((IT, a, .33), (NO, b, -.33)): W_.draw(c, x + 1.32, y + dy, 1.); box(c, x + 2.12 + q * 2.0, y + dy, q * 4.0, .46, .06, "#B5793F" if W_ is IT else "#8C7A72")
        B = Painted(paint, up=0., gold=0., gl=.0, nm=0., g0=0., g1=0., oth=0., z=FOOTCAM[2], tx=4.2, ty=-2.35, br=0., pl=0.); sg = sign(SIGN[1]); self.add(B, sg)
        self.on("a1", "only"); self.go(B, .7, gl=1); self.on("a1", "two"); self.go(B, .6, g0=1, g1=1); self.on("a1", "one", d=0); self.go(B, 1., g0=.35, g1=.35, br=1)
        # ---- the pause: slowly in on the closed tile, while light runs down the rivers to it
        self.play(B.to("z", 2.12, rate_func=rate_functions.ease_in_out_sine), B.to("tx", 3.2, rate_func=rate_functions.ease_in_out_sine), B.to("ty", -2.2, rate_func=rate_functions.ease_in_out_sine), B.to("pl", 5.6, rate_func=lambda u: u), run_time=self.left("b1", "guessing"))
        B.set(pl=0.); self.go(B, .7, gl=.4, g0=.6, g1=.6); self.until(self.T["b1"] + 4.2); self.go(B, .8, nm=.5, br=0); self.until(self.T["b1"] + 5.7); self.go(B, .7, nm=1); self.until(self.T["b1"] + 7.0); self.play(B.to("up", 1), B.to("gold", 1), B.to("gl", 1), B.to("g0", 0), B.to("z", 2.32), B.to("tx", 2.9), B.to("ty", -2.1), run_time=.9)
        # ---- its own moment: the five tiles, and nothing else
        def alone(m, c, v):
            fade(c, 0, 0, 15, 9, [(0, "#4A2834", 1), (.55, "#8A5140", 1), (1, "#4A2834", 1)]); glow(c, 1.5, .2, 8.5, "#FFB95E", .62); motes(m, c, 80); glow(c, 5.2, 0, 3.4, "#FFD65A", .85 * v["g"])
            for i, s in enumerate(("The", "but", "ler", "did", "not")): q = max(0, 1 - abs(v["n"] - i - 1) * 1.1) if i < 4 else clip(v["n"] - 4); tile(c, -5.2 + 2.6 * i, .15 * q, 2.36, 1.95, s, 1., 1. if i == 4 else 0., 1., 0. if i < 4 else .02 * np.sin(2 * m.time))
        F = Painted(alone, n=0., g=.3); self.until(self.T["c1"] - .45); self.play(FadeOut(sg), run_time=.1); self.swap([B], [F], .35); self.play(F.to("n", 5, rate_func=linear), F.to("g", 1, rate_func=squish_rate_func(smooth, .6, 1)), run_time=1.5)
        B.set(z=FOOTCAM[2], tx=4.2, ty=-2.35); self.until(self.T["d1"] - .5); self.swap([F], [B], .4); self.play(FadeIn(sg), run_time=.1)
        self.on("d1", d=.1); self.go(B, .8, g0=.7, g1=.7); self.on("d1", "picked", d=-.1); self.go(B, .6, g1=1, g0=0)
        for i, w in enumerate(("in", "all", "came")): self.on("d1", w, d=-.2); self.go(B, .5, oth=i + 1)
        self.on("d1", "so", d=-.1); self.go(B, .6, oth=0, g1=0, gl=.5); self.on("d1", "holding"); self.go(B, .6, g0=1, g1=1); self.until(END - .7); self.go(B, .5, g0=1, g1=0); self.until(END)
