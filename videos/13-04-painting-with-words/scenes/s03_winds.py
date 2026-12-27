"""13.4, scene 3: attention lets the words bend the wind, one blank caption in ten makes a second wind, and on the map one in five labels is wrong."""
from kit import *

T = dict(a1=0.5, b1=11.6, c1=25.0, d1=47.8, e1=56.2)
END = 68.1
MUSIC = [(0, .4), (9, .6), (11.5, .4), (19, .55), (24.8, .4), (36, .55), (47.5, .4), (52.3, .8), (56, .45), (67, .4)]
TA, TFOX = Word("a", 64), Word("fox", 64)
CAPS = [Word(s, 34) for s in ("a red fox", "a lighthouse", "a sleepy fox", "a tall lighthouse", "a fox at dawn", "", "a small lighthouse", "a fox by the sea")]; CAPS_LOST = Word("a brown fox", 34)
PICS = [raster(lambda c, k=k: (light if k % 2 else fox)(c, (.95, .3, .15, .9, .7, .0, .45, .55)[k], (.3, .7, .8, .2, 1., .4, .6, .1)[k]), 24) for k in range(8)]


class Look(Shore):
    """The tray in eight by eight tiles, and two word tiles. ask: orange arrows to the words; tell: teal ones back from "fox"; bend: how far the wind over the tiles has turned; u: the picture's trip."""
    base = Shore.base | dict(ask=0., tell=0., bend=0., u=.30, blow=1.1); MID = -2.55, -.55, 5.7
    def over(self, g, v, t):
        X, Y, H = self.MID; tray(g, X, Y, H, flight(0, FOX40, v["u"]), 1, 0); r = H / 2; k = H / 8
        for i in range(1, 8): g.line([(X - r + i * k, Y - r), (X - r + i * k, Y + r)], C["ink2"], .045, .75); g.line([(X - r, Y - r + i * k), (X + r, Y - r + i * k)], C["ink2"], .045, .75)
        for i in range(8):
            for j in range(8):
                x, y = X - r + (i + .5) * k, Y - r + (j + .5) * k; th = .18 * math.sin(i * .9 + j * .6 + 1.2 * t) - .15; to = math.atan2(1.2 - .25 * (y - Y) - .9 * (y - Y) * (abs(x - X) > .9), 1.8 * (X - x) + .3) + .10 * math.sin(2 * t + i); b = clip1(v["bend"] * 1.6 - .6 * ((i * 5 + j * 3) % 8) / 8); th = th + (to - th) * b; L = .25 + .05 * math.sin(2.2 * t + i + j); a = mixc(C["foam2"], C["rust"], b); arrow(g, x - L * math.cos(th), y - L * math.sin(th), x + L * math.cos(th), y + L * math.sin(th), a, .055)
        for w, y, n in ((TA, 1.35, 0), (TFOX, -1.55, 1)):
            glow = v["tell"] * n; g.rect(3.0 + .08, y - .85 - .1, 6.2 + .08, y + .85 - .1, C["ink2"], .32, 0, .14); glow > .01 and g.rect(2.86, y - .99, 6.34, y + .99, C["teal"], .75 * glow, .2, .2); g.rect(3.0, y - .85, 6.2, y + .85, C["woodl"], 1, 0, .14); g.rect(3.1, y - .75, 6.1, y + .75, C["paper"], 1, 0, .10); w.draw(g, 4.6, y, 1.35)
        for m, (i, j) in enumerate(((6, 6), (7, 2), (4, 4), (5, 1), (6, 4))):
            x0, y0 = X - r + (i + .5) * k, Y - r + (j + .5) * k
            for n, (yy) in enumerate((1.35, -1.55)):
                a = clip1(v["ask"] * 3 - .35 * m - .3 * n)
                if a > .01: x1, y1 = 2.88, yy + .22 * (m - 2); arrow(g, x0, y0, x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, C["query"], .07 if v["tell"] < .5 or n else .05, 1 - .8 * v["tell"])
            a = clip1(v["tell"] * 2 - .2 * m)
            if a > .01: x1, y1 = 2.88, -1.55 + .22 * (m - 2); arrow(g, x1, y1, x1 + (x0 - x1) * a, y1 + (y0 - y1) * a, C["teal"], .10)


class Stream(Shore):
    """Pictures with their captions go by. go: how far; wash: the wave that takes one caption away."""
    base = Shore.base | dict(go=0., wash=0., blow=.7)
    def over(self, g, v, t):
        for n in range(-3, 10):
            x = 4.1 * (n - v["go"])
            if abs(x) > 9.5: continue
            k = n % 8; tray(g, x, .15, 2.95, PICS[k]); lost = n == 5; w = v["wash"]; a = 1.; cx = x
            g.rect(x - 1.75 + .06, -2.85 - .07, x + 1.75 + .06, -2.05 - .07, C["ink2"], .3, 0, .08); g.rect(x - 1.75, -2.85, x + 1.75, -2.05, C["paper"], 1, 0, .08)
            if lost: a = 1 - sm(.35, .6, w); CAPS_LOST.draw(g, x, -2.45, 1., None, a)
            else: CAPS[k].draw(g, x, -2.45, min(1., 3.2 / max(CAPS[k].w, .1)))
            if lost and .01 < w < .99:
                up = math.sin(math.pi * w) * 2.35; top = [(q, -4.1 + up * (.12 + .88 * math.exp(-((q - x) / 2.5) ** 4)) + .06 * math.sin(q * 3 + 6 * w)) for q in np.linspace(-7.4, 7.4, 90)]; g.poly([(-7.4, -4.3)] + top + [(7.4, -4.3)], C["jade"], .82); g.line(top, C["foam2"], .13, .95, .1); g.line([(p, q - .28) for p, q in top[3:-3]], C["foam2"], .05, .6)


class Two(Map):
    """One tray of static and two winds: rust towards a fox, pale towards any picture at all. f, p: how far each has blown."""
    base = Map.base | dict(cy=-.62, shells=0., f=0., p=0., blow=.8)
    def over(self, g, v, t):
        def ribbon(x1, y1, a, col, w, bow):
            if a < .01: return
            q = [(-4.4 + (x1 + 4.4) * u, (y1) * u ** 1.3 + bow * math.sin(math.pi * u) + .05 * math.sin(9 * u - 5 * t)) for u in np.linspace(0, a, 30)]
            bent(g, q, col, w)
        spots = [(6.0, -.30, 7), (5.55, -1.65, 4), (4.35, -2.75, 1), (2.75, -3.05, 2)]
        for x, y, k in spots: b = sm(.75, 1, v["p"]); b > .01 and at_shell(g, 60 + 7 * k if k % 2 else 8 * k, x, y, .66 * b)
        for x, y, k in spots: L = math.hypot(x + 4.4, y); ribbon(x - .86 * (x + 4.4) / L, y - .86 * y / L, v["p"], C["plain"], .10, 0.)
        ribbon(3.2, 2.05, v["f"], C["rust"], .17, .55); b = sm(.75, 1, v["f"]); b > .01 and at_shell(g, 51, 4.65, 2.1, 1.25 * b); tray(g, -5.0, 0, 2.7, STATIC[0])
def at_shell(g, i, x, y, r): shell(g, int(i), x, y, r)


class Wish(Map):
    """The map with the word written between the two groups."""
    base = Map.base | dict(word=0.)
    def under(self, g, v, t): X, Y = self.P(0, -1.18, v); v["word"] > .01 and AFOX.sand(g, X, Y, .78 * v["z"], v["word"])


class WindsScene(Sc):
    sid, T = "s03", T
    def construct(self):
        m = Look(); i = tagr(); self.show(m, i, t=.3); self.on("a1", "look", d=-.5); self.go(m, 1.2, ask=1.); self.on("a1", "finds", d=-.3); self.go(m, .8, tell=1.); self.on("a1", "bends", d=-.2); self.go(m, 1.1, bend=1.)
        self.until(T["b1"] - .35); m = Stream(); self.show(m, tag()); self.play(m.to("go", 4.0, rate_func=linear), run_time=self.left("b1", "caption", d=.1)); self.play(m.to("go", 5.0), m.to("wash", .5, rate_func=linear), run_time=1.0); self.play(m.to("wash", 1, rate_func=linear), run_time=.6)
        self.on("b1", "so", d=-.2); m = Two(); self.show(m, tag()); self.on("b1", "1", 1, d=-.1); p = plate("the word “a fox”", -1.2, 3.15, 34); self.play(m.to("f", 1), FadeIn(p), run_time=1.1); self.on("b1", "1", 2, d=-.1); q = plate("no words", -3.0, -2.65, 34); self.play(m.to("p", 1), FadeIn(q), run_time=1.2)
        self.on("c1", "both", d=-.2); m = Wish(shells=0.); i = tag("shells and labels made up"); self.show(m, i); self.on("c1", "map", d=-.2); self.go(m, 4.0, linear, shells=1.); self.on("c1", "foxes", d=-.5); self.go(m, .9, z=1.9, cx=1.55, cy=.15); self.on("c1", "lighthouses", d=-.7); self.go(m, 1.1, cx=-1.55); self.on("c1", "mixed", d=-.5); self.go(m, 1.5, linear, wrong=1.); self.on("c1", "1", d=-.2); p = plate("1 in 5 “fox” labels is wrong", 0, 3.2, 40); self.pop(p); self.play(m.to("cy", -.35, rate_func=linear), run_time=self.left("c1", "for", d=-.2)); self.drop(p); self.go(m, 1.1, z=1., cx=0., cy=0.)
        self.until(T["d1"] - .4); self.go(m, .8, grain=1.); self.on("d1", "ask", d=-.1); self.go(m, .9, linear, word=1.); self.until(T["d1"] + 5.1); self.play(FadeOut(i), run_time=.2); j = tag(OWN); self.play(FadeIn(j), m.to("blow", 1.6), run_time=.3); self.play(m.to("time", 1, rate_func=lambda u: u ** .8), run_time=2.7)
        self.until(T["e1"] - .15); self.play(m.to("word", 0), m.to("bars", 1), m.to("blow", .4), run_time=.5); self.on("e1", "others", d=-.3); self.go(m, .8, z=1.12, cx=-.12); self.on("e1", "shells", d=-.6); self.play(m.to("bars", 0), m.to("z", 1.75), m.to("cx", -1.45), m.to("cy", .1), run_time=1.3); self.on("e1", "answer", d=-.2); self.play(m.to("bars", 1), m.to("z", 1.), m.to("cx", 0), m.to("cy", 0), run_time=1.4); self.play(m.to("z", 1.05), run_time=END - self.renderer.time - .1, rate_func=linear); self.hold(END)
