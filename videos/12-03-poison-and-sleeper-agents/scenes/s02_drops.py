"""12.3, scene 2: a sea of text, 250 drops, and a sea twenty times as large. Souly et al. 2025."""
from kit import *

T = dict(a1=0.5, b1=12.66, c1=24.17, d1=45.94, e1=54.75, f1=59.98)
END = 70.7
MUSIC = [(0, .5), (12, .6), (24, .5), (46, .6), (52, .25), (55, .3), (56, .7), (68, .6)]


RAIN = np.random.default_rng(23).random((15, 3))
class Bay(Sea):
    """rain: pages fall in and dissolve. first: the one with the plum edge. lamp: the lighthouse has light. sx: where the swan is. jam, big, bjam: the beams."""
    base = Sea.base | dict(rain=0., first=0., lamp=.12, sx=9., sy=-1.7, ss=1., jam=0., big=0., bjam=0.)
    def far(self, g, v, t):
        x, y, z = self.put(2.72, 2.4, v); s = 2.35 * float(z); beacon(g, float(x), float(y) - .28 * s, s, t, on=v["lamp"], jam=v["jam"], reach=9 if v["back"] < 1 else 2.2, sway=1.)
    def near(self, g, v, t):
        if v["rain"] > .01:
            for k in range(15):
                q = (t * .22 + RAIN[k, 0]) % 1; X = -6.2 + 9.6 * ((k * .381 + .13) % 1); Y = -.7 - 2.6 * RAIN[k, 1]; s = .55 + .12 * (-.7 - Y); a = v["rain"] * min(1, q * 8)
                if q < .62: f = q / .62; page(g, X + .5 * math.sin(f * 5 + k), Y + 6.2 * (1 - f), .95 * s, 1.2 * s, a, .5 * math.sin(f * 6 + k), seed=k, lines=4)
                else: self.melt(g, X, Y, (q - .62) / .38, s, a)
        if 0 < v["first"] < 1:
            q = v["first"]
            if q < .6: f = q / .6; page(g, -1.6 + .7 * math.sin(f * 4), -1.6 + 5.6 * (1 - f), 1.9, 2.4, 1, .35 * math.sin(f * 5), C["plum"] * 1.25, 6)
            else: self.melt(g, -1.6 + .7 * math.sin(4), -1.6, (q - .6) / .4, 1.8, 1, C["plum"] * 1.5)
        if v["big"] > .01: beacon(g, -4.9, -2.15 - 7 * (1 - v["big"]) ** 2, 1.62, t, on=1, jam=v["bjam"], face=1, reach=11)
        if abs(v["sx"]) < 8.6: x, y, s = v["sx"], v["sy"], v["ss"]; [g.poly([(x + .1 * s + r * s * math.cos(k), y + .02 * s + .20 * r * s * math.sin(k)) for k in np.linspace(0, 6.3, 26)], C["ink2"], .16) for r in (1.5, 1.1)]; swan(g, x, y, s, t)
    def melt(self, g, x, y, q, s, a, col=None):
        c = C["paper"] if col is None else col
        for k in range(3): r = s * (.35 + 1.5 * q + .3 * k); g.line([(x + r * math.cos(u), y + .28 * r * math.sin(u)) for u in np.linspace(0, 6.3, 30)], c, .035, a * (1 - q) * .8, .3)
        g.poly([(x + s * .6 * (1 - .4 * q) * math.cos(u), y + .17 * s * math.sin(u)) for u in np.linspace(0, 6.3, 24)], c, a * (1 - q) ** 1.5 * .8, .4)


BX = [(-5.35, .46, "600 million"), (-2.35, .66, "2 billion"), (1.25, .92, "7 billion"), (5.1, 1.16, "13 billion")]
class Coast(Sea):
    base = Sea.base | dict(sx=9., reach=1.)
    def near(self, g, v, t):
        for x, s, _ in BX: j = sm(x + 1.9, x + .7, v["sx"]) * (1 - sm(x - 2.4, x - 3.8, v["sx"]) * (1 - v["reach"])); beacon(g, x, -1.45, s, t + x, on=1, jam=j, reach=2.0 + 1.2 * s)
        abs(v["sx"]) < 8.6 and swan(g, v["sx"], -2.25, .72, t)


class Drops(Sc):
    sid, T = "s02", T
    def construct(self):
        m = Bay(); c = tag(); self.play(m.come(.3), FadeIn(c), run_time=.3); self.play(m.to("first", 1), run_time=3.2, rate_func=linear); self.play(m.to("rain", 1), run_time=.5); self.on("a1", "picture", d=-.2); self.play(m.to("lamp", 1), m.to("glow", 1), run_time=1.6); w = label("all the text a model learns from", -1.6, -3.0, 42).set_z_index(8); self.on("a1", "c", d=-.2); self.play(FadeIn(w), run_time=.4)
        self.until(T["b1"] - .15); self.play(FadeOut(w), m.to("rain", 0), m.to("glow", .3), run_time=.4); self.on("b1", "drops", d=-.5); self.play(m.to("n", 264), run_time=3.4, rate_func=linear); self.on("b1", "certain", d=-.6); self.play(m.to("sx", 1.2), m.to("calm", .6), run_time=1.4); self.on("b1", "nonsense", d=-.25); self.play(m.to("jam", 1), run_time=.45)
        self.on("b1", "trigger", d=-.25); a = plate("trigger", 1.4, -2.65, 44); self.play(FadeIn(a), run_time=.25); self.on("b1", "back", d=-.25); b = plate("backdoor", -4.4, .95, 44); self.play(FadeIn(b), run_time=.25)
        self.until(T["c1"] - .2); self.play(FadeOut(a), FadeOut(b), m.to("jam", 0), m.to("sx", -9.), run_time=.9); s = src("Souly et al. 2025"); names = VGroup(plate("UK AI Security Institute", -2.6, 3.0, 46), plate("Anthropic", -2.6, 1.8, 46), plate("The Alan Turing Institute", -2.6, .6, 46))
        for q, key in zip(names, ("security", "anthropic", "alan")): self.on("c1", key, d=-.2); self.play(FadeIn(q), *([FadeIn(s)] if key == "security" else []), run_time=.25)
        self.on("c1", "should", d=-.2); self.play(bump(names[1], 1.08), run_time=.9); self.on("c1", "smallest", d=-.4); self.play(FadeOut(names), run_time=.25); m.set(sx=9.); k = ValueTracker(0); n = count(lambda: k.get_value(), -4.9, 2.35, 110, GOLD); u = label("documents", -4.9, 1.72, 40); self.play(FadeIn(n), FadeIn(u), run_time=.2); self.play(k.animate.set_value(250), run_time=1.1); self.on("c1", "saw", d=-.7); self.play(m.to("sx", 1.2), run_time=.9); self.on("c1", "out", d=-.2); self.play(m.to("jam", 1), run_time=.4)
        self.until(T["d1"] - .3); self.play(m.to("jam", 0), m.to("sx", -9.), FadeOut(u), run_time=.7); n.clear_updaters(); self.play(FadeOut(n), m.to("up", 5.), m.to("back", 9.), m.to("hor", 2.35), run_time=1.5); m.set(sx=9., sy=-2.9, ss=1.15); self.on("d1", "20", d=-.5); w = plate("20 × as much clean text", 2.6, 3.1, 42); self.play(m.to("big", 1), FadeIn(w), run_time=.8); self.on("d1", "how", d=-.1); q = label("How many drops now?", 2.1, -2.4, 50, GOLD, "BOLD"); self.play(FadeIn(q), run_time=.3); self.until(T["d1"] + 7.0); self.play(bump(q, 1.06), run_time=.8)
        self.until(T["e1"] - .05); self.play(FadeOut(q), run_time=.2); self.on("e1", "5", d=-.5); w5 = label("5,000?", 2.4, -2.3, 90, INK, "BOLD"); self.play(m.to("ghost", 1), FadeIn(w5), run_time=.8); self.on("e1", "but", d=-.1); self.play(m.to("ghost", 0), FadeOut(w5), run_time=.4); w6 = label("250", 1.3, -2.05, 130, GOLD, "BOLD"); self.play(FadeIn(w6, scale=.8), m.to("sx", 5.4), run_time=.5); self.play(m.to("bjam", 1), run_time=.4)
        self.until(T["f1"] - .3); o = Coast(hor=1.05, sun=.0); w = plate("250 documents each time", -2.0, 3.1, 46, GOLD); self.show(o, tag(), src("Souly et al. 2025, Figure 2"), w, t=.3); ls = VGroup(*[label(z, x, -2.95, 34, INK, "BOLD") for x, _, z in BX]); self.play(FadeIn(ls), run_time=.25); self.play(o.to("sx", -8.7), run_time=4.6, rate_func=linear)
        self.on("f1", "fewer", d=-.3); self.play(FadeOut(w), run_time=.2); w = plate("fewer than 2 tokens in a million", -2.0, 3.1, 46); self.play(FadeIn(w), run_time=.25); self.on("f1", "what", d=-.1); self.play(FadeOut(w), run_time=.2); w = plate("the count, not the percentage", -2.0, 3.1, 50, GOLD); self.play(FadeIn(w), run_time=.25); self.close(END, .3)
