"""4.7, scene 4: the other team first gets the same collapse. Then one round in slow motion, with a question."""
from kit import *

T = dict(a1=0.3, b1=14.3, c1=28.7)
END = 41.7
MUSIC = [(0, .5), (15, .6), (24, .75), (31, .4), (39, .1), (46, .15)]


def story(c, kind, x, y, s, a=1.):
    """A page of a children's book, 3.4 by 4.4 at s = 1, middle at x, y."""
    c.save(); c.translate(x, y); c.scale(s, s); rect(c, -1.64, -2.27, 3.4, 4.4, "#000000", .4 * a); rect(c, -1.7, -2.2, 3.4, 4.4, "#F3EEE0", a); L, K = .045, "#3A3226"
    rect(c, -1.5, -.55, 3.0, 2.55, {"crab": "#E8D3A2", "garden": "#CFE0C8", "doll": "#E9D2D4"}[kind], a)
    if kind == "crab":
        for q in (-1, 1): [stroke(c, [(q * .4, .35 - .08 * i), (q * (.8 + .06 * i), .30 - .14 * i), (q * (.9 + .06 * i), .05 - .14 * i)], .07, "#B5533A", a) for i in range(3)]; stroke(c, [(q * .45, .6), (q * .9, 1.0)], .09, "#B5533A", a); oval(c, q * 1.0, 1.15, .22, .17, "#CF6A4C", a, q * .5, K, L)
        oval(c, 0, .45, .62, .40, "#CF6A4C", a, 0, K, L); [(stroke(c, [(q, .8), (q, 1.05)], .05, K, a), disc(c, q, 1.1, .08, K, a)) for q in (-.17, .17)]; c.new_path(); c.arc(0, .45, .2, np.pi * 1.15, np.pi * 1.85); ink(c, K, a); c.set_line_width(.04); c.stroke()
    if kind == "garden":
        for k, (q, h, col) in enumerate(((-1.0, .7, "#C98A3A"), (-.3, 1.1, "#B5647C"), (.45, .8, "#C98A3A"), (1.1, 1.2, "#8E6FA8"))): stroke(c, [(q, -.5), (q, h)], .06, "#5F7F52", a); [oval(c, q + .19 * np.cos(z), h + .19 * np.sin(z), .15, .15, col, a, 0, K, .02) for z in np.linspace(0, 5.03, 5)]; disc(c, q, h, .11, "#F0DC9A", a); oval(c, q + .17, -.05, .17, .07, "#5F7F52", a, .5)
        disc(c, 1.15, 1.72, .2, "#F2C94C", a)
    if kind == "doll":
        shape(c, [(-.55, -.45), (.55, -.45), (.2, .55), (-.2, .55)], "#7E8FB0", K, a, L); stroke(c, [(-.2, .4), (-.65, .15)], .08, "#C99A78", a); stroke(c, [(.2, .4), (.7, .45)], .08, "#C99A78", a); disc(c, 0, .95, .42, "#6B4A2E", a); disc(c, 0, .88, .33, "#E6BE9C", a); disc(c, -.12, .92, .04, K, a); disc(c, .12, .92, .04, K, a); shape(c, [(.62, .2), (1.0, .2), (.88, .62), (.74, .62)], "#B5647C", K, a, .03); disc(c, .81, .74, .14, "#E6BE9C", a)
    r = np.random.default_rng(len(kind))
    for i in range(5): rect(c, -1.45, -.95 - i * .24, r.uniform(2.5, 2.9) if i < 4 else 1.6, .11, "#6E6A5E", .8 * a)
    c.restore()


def books_(m, c, v):
    k = ("crab", "garden", "doll"); e = v["go"]
    for i in range(3): x0 = -4.35 + 4.35 * i; story(c, k[i], mix(x0, -5.0, e), mix(.35, .3 + .25 * (i - 1), e), mix(1.12, .62, e), v["in"] * 3 - i > 0 and clip01(v["in"] * 3 - i) or 0)
    if v["chain"] > .01:
        t = m.time; q = v["chain"]
        for j in range(3):
            o = clip01(q * 3 - j); x = -2.6 + 3.9 * j; mini(c, x, -1.0, 2.6, o, .5, j)
            for i in range(3):
                if j < 2 or i < 9: story(c, k[(i + j) % 3], x + 1.95 + .08 * i, .3 + .16 * (i - 1), .46, clip01(q * 3 - j - .4))
        for j in range(3): u = (t * .5 + j / 3) % 1; stroke(c, [(-3.75 + 3.9 * j, -1.45), (-3.0 + 3.9 * j, -1.45)], .05, SOFT, clip01(q * 3 - j)); shape(c, [(-3.0 + 3.9 * j, -1.33), (-2.78 + 3.9 * j, -1.45), (-3.0 + 3.9 * j, -1.57)], SOFT, None, clip01(q * 3 - j))


def bars_(m, c, v):
    for k, (x, b) in enumerate(((-4.3, 2.63), (-1.0, 3.45), (2.3, 4.20))):
        n = b * 4 * clip01(v[f"b{k}"]); w = 1.7
        for j in range(int(np.ceil(n - 1e-6))): f = min(1, n - j); brick(c, x, -2.55 + j * .30, w, .30 * f, 1)
    stroke(c, [(-6.2, -2.57), (6.2, -2.57)], .03, "#7C8496", 1); dashes(c, (-6.2, -2.55 + 2.63 * 1.2), (3.35, -2.55 + 2.63 * 1.2), .03, INK, .7 * v["line"])


def slow(m, c, v):
    """One round, seen from a little further away. old: 0 on its place, 1 off the edge at the left."""
    p = v["old"]; w, h = 5.2, 2.72
    c.save(); c.translate(-3.85 - 4.4 * p ** 2, -.65 - 1.9 * p ** 3); c.rotate(.35 * p ** 2); place(c, "r0", REPL[0], -w / 2, -h / 2, w, h, 1.); c.restore()
    q = v["scan"]
    if 0 < q < 1: x = -3.85 - w / 2 + q * w; rect(c, x - .35, -2.05, .35, 2.8, GOLD, .22); stroke(c, [(x, -2.05), (x, .78)], .05, GOLD)
    mini(c, 0, 1.0, 2.1, 1, .4 + .3 * (0 < q < 1 or 0 < v["fill"] < 1), 2)
    boards(c, 3.85 - w / 2, -.65 - h / 2, w, h, .8); f = v["fill"]
    if f > .001: c.save(); c.rectangle(3.85 - w / 2 - .1, -.65 - h / 2 - .1, (w + .2) * f, h + .3); c.clip(); place(c, "r1", REPL[1], 3.85 - w / 2, -.65 - h / 2, w, h, 1.); c.restore()
    if v["next"] > .01: mini(c, 5.4 + 3 * (1 - v["next"]), 1.0, 2.1, v["next"], .5, 5)


class Stories(S):
    T, sid = T, "s04_stories"
    def construct(self):
        P = Painted(books_, live=True, a=1., go=0., chain=0., **{"in": 0.}); self.add(P); s = src("Gerstgrasser et al. 2024"); self.play(P.to("in", 1), FadeIn(s), run_time=.7); self.on("a1", "gerskrasser", d=-.2); who = plate("Matthias Gerstgrasser and colleagues", 0, 3.55, 30); self.play(FadeIn(who), run_time=.3); self.on("a1", "simple", d=-.1); fine = tag("the first stories were written by GPT-3.5 and GPT-4"); self.play(FadeIn(fine), run_time=.3); self.on("a1", "every", d=-.4); self.play(FadeOut(who), P.to("go", 1), run_time=.8); self.play(P.to("chain", 1, rate_func=linear), run_time=self.left("a1", "next", d=.4)); self.wait(.2)
        # ---- surprise
        self.until(self.T["b1"] - .1); self.play(P.to("chain", 0), P.to("go", 0), FadeOut(fine), run_time=.8); self.on("b1", "original", d=-.2); kept = plate("kept aside: no model has read these", 0, -3.0, 34, GOLD); self.play(FadeIn(kept), run_time=.35); self.on("b1", "first", d=-1.); B = Painted(bars_, a=0., b0=0., b1=0., b2=0., line=0.); self.add(B); ti = label("average surprise at stories none of them had read", 0, 3.35, 30, SOFT); self.play(P.to("a", 0), B.to("a", 1), FadeIn(ti), FadeOut(kept), run_time=.4); self.remove(P); nm = [label(f"model {k}", x, -3.05, 30, INK) for k, x in ((1, -4.3), (4, -1.0), (10, 2.3))]; self.on("b1", "first", d=-.3); self.play(FadeIn(nm[0]), B.to("b0", 1), run_time=.8)
        val = [label(b, x, y, 36, GOLD, "BOLD") for b, x, y in (("2.6 bits", -4.3, .85), ("3.4 bits", -1.0, 1.85), ("4.2 bits", 2.3, 2.70))]; self.play(FadeIn(val[0]), B.to("line", 1), run_time=.35); self.on("b1", "tenth", d=-.9); self.play(FadeIn(nm[1]), B.to("b1", 1), run_time=.6); self.play(FadeIn(val[1]), FadeIn(nm[2]), B.to("b2", 1), run_time=.8); self.play(FadeIn(val[2]), run_time=.3); ex = VGroup(*typed(["model 10 writes:", "“She said goodbye", "to her mom and", "said goodbye.”"], 3.6, 1.2, 25, .46, INK)); ex[0].set_color(SOFT); self.play(FadeIn(ex), run_time=.4)
        # ---- one round, slowly
        self.until(self.T["c1"] - .15); Q = Painted(slow, a=0., old=0., scan=0., fill=0., next=0.); self.add(Q); toy = tag("our toy"); self.play(B.to("a", 0), Q.to("a", 1), *[FadeOut(x) for x in (*nm, *val, ti, ex, s)], FadeIn(toy), run_time=.45); self.remove(B); self.on("c1", "reads", d=-.4); self.play(Q.to("scan", 1, rate_func=linear), run_time=1.1); self.play(Q.to("fill", 1, rate_func=linear), run_time=self.left("c1", "next", d=-.1)); self.play(Q.to("next", 1), run_time=.6); self.on("c1", "change", d=-.2); qq = plate("change one thing", 0, -3.05, 40, GOLD); self.play(FadeIn(qq, scale=1.1), run_time=.35)
        self.play(pop(qq, 1.06, .9)); self.play(Q.to("old", 1, rate_func=linear), run_time=1.6); self.close(END)
