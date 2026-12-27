"""10.10, scene 5: a channel is something of fixed size that is handed on. The tower tips over, and it's the suitcase of Part One."""
from kit import *

T = dict(a1=0.4, a2=7.1, b1=19.3, b2=25.2, c1=37.2, c2=41.0)
END = 45.2
MUSIC = [(0, .4), (13, .5), (14.8, .85), (19, .5), (30, .4), (37, .3), (41, .6)]
WORDS5 = ["a", "book", "has", "many", "words"]
GAP = 2.75


class Mixtures(Canvas):
    """The one mixture of before, then the four of now."""
    base = dict(four=0.)
    def draw(self, g, v, t):
        f = v["four"]; gravel(g, .35); X = (-5.1, -1.7, 1.7, 5.1)
        for i in range(4): x = X[i] * f; ys = np.linspace(-4.3, 4.3, 24); water(g, np.column_stack([0 * ys + x, ys]), lerp(1.6, .8, f), t, 1, i)
        for i in range(4): picture(g, total(60) * (1 - f) + fourth(i) * f, X[i] * f, -.9, lerp(4.2, 2.9, f), t, 1, i)


class Tip(Canvas):
    """A tower with a river, five floors, and a box of fixed size that is handed from floor to floor. u = 1 upright, u = 0 on its side. at: which floor has the box. bag: the box is out of the way for the suitcase. plus: plus signs where a floor adds. blame: arrows down the river. z, cx: the camera comes closer and moves along the river."""
    base = dict(u=1., at=0., bag=0., words=0., blame=0., cy=0., wet=1., z=1., cx=0.)
    def spot(self, i, o=0.): z = self["z"]; return axis(self["u"], 0, self["cy"])(((i - 2) * GAP - self["cx"]) * z, o * z)
    def draw(self, g, v, t):
        Z = v["z"]; P_ = axis(v["u"], 0, v["cy"]); P = lambda q, o=0.: P_((np.asarray(q) - v["cx"]) * Z, np.asarray(o) * Z); gravel(g, .4); d = np.linspace(-9, 9, 70); W = lambda a, b, o0, o1: [tuple(P(a, o0)), tuple(P(b, o0)), tuple(P(b, o1)), tuple(P(a, o1))]
        fl = 1 - v["words"]
        for i in range(-1, 6): e = (i - 2.5) * GAP; g.poly(W(e - .07, e + .07, -7.5, 7.5), C["slab"], .95 * fl); g.line([tuple(P(e, -7.5)), tuple(P(e, 7.5))], C["edge"], .02, .8 * fl)
        water(g, P(d, 0 * d), .62 * Z, t, v["wet"], 5, 1.5)
        for i in range(5):
            c = (i - 2) * GAP; near_, far = lerp(1.2, 1.75, v["u"]), lerp(2.15, 5.6, ease(0, 1, v["u"])); near = float(np.exp(-((v["at"] - i) / .35) ** 2)); water(g, P(np.linspace(0, 1, 10) * .35 + c - .35, np.linspace(near_ + .2, .45, 10)), .16 * Z, t, (.55 + .45 * near) * v["wet"], i, 2, .3)
            g.poly(W(c - 1.02, c + 1.02, near_, far), C["panel"] * (1 + .5 * near), 1, .15); g.line(W(c - 1.02, c + 1.02, near_, far), C["ink"], .045 * Z, .95, .1, True); l = ease(.35, 1, v["u"])
            if l > .01: water(g, P(np.linspace(0, 1, 10) * .35 + c - .7, np.linspace(-2.0, -.45, 10)), .16 * Z, t, l * (.55 + .45 * near), i + 7, 2, .3); g.poly(W(c - 1.02, c + 1.02, -1.75, -5.6), C["panel"] * (1 + .5 * near), l, .15); g.line(W(c - 1.02, c + 1.02, -1.75, -5.6), C["ink"], .045 * Z, .95 * l, .1, True)
            if v["blame"] < .5: continue
            q = P(c, 0); g.disc(*q, .44, C["dark"], v["blame"]); g.disc(*q, .44, C["ink"], v["blame"], .2, .05); [g.line([q - np.array(z), q + np.array(z)], C["ink"], .08, v["blame"]) for z in ((.24, 0), (0, .24))]
        if v["blame"] > .01:
            for i in range(5): c = 9 - (t * 2.4 + i * GAP * 1.3) % 18; a, b = P(c + .55, -1.15), P(c - .55, -1.15); w = (b - a) / 1.1; n = np.array([-w[1], w[0]]); g.line([a, b], C["ink"], .07, v["blame"], .4); g.poly([b + w * .28, b + n * .17, b - n * .17], C["ink"], v["blame"], .4)
        if v["bag"] < .99:
            a = 1 - v["bag"]; c = (v["at"] - 2) * GAP; s = .80; g.poly(W(c - s, c + s, -s, s), C["deep"], a, .2); z = PICS[[CUP, KEY, FISH, HOUSE, MOON, TREE]]; q = P(c, 0); k = min(5.999, max(0, v["at"] + 1)); w = np.arange(6) < int(k); im = z[w].mean(0) if w.any() else z[0] * 0
            tilted(g, im, q[0], q[1], 1.6 * Z, np.pi / 2 * (v["u"] - 1), a)
            g.line(W(c - s, c + s, -s, s), C["gold"], .07, a, .6, True)


class Counter(Canvas):
    """1.7's second answer: every case stays open on the counter, and light falls on all of them."""
    base = dict(beam=0.)
    def draw(self, g, v, t):
        g.rect(-7.3, -2.25, 7.3, -1.95, C["wood"] * 1.25, 1, 0, .04); g.shade([(-7.3, -2.25), (7.3, -2.25), (7.3, -4.2), (-7.3, -4.2)], 0, -2.25, 0, -4.2, C["wood"], .5, .05)
        for i, s in enumerate((.08, .22, .10, .48, .12)): beam(g, (0, 2.55), (-5.4 + 2.7 * i, -.95), v["beam"] * (.35 + s * 1.3), .06 + s * .55, .7, v["beam"])


def blobs(k, n=5): return np.random.default_rng(k + 11).beta(.7, .9, n)


class SuitcaseScene(S):
    sid, T = "s05", T
    def construct(self):
        c = Mixtures(); self.play(c.come(.25), run_time=.25); self.on("a1", "needs", d=-.15); q = plate("What did floor 3 write?", 0, 2.75, 60, ORANGE_); self.show(q, t=.25); self.on("a1", "four", d=-.75); self.play(c.to("four", 1), run_time=.9)
        self.until(T["a2"] - .25); m = Tip(at=1.); self.swap(m)
        self.on("a2", "handed", d=-.25); self.play(m.to("at", 2), run_time=.6); self.on("a2", "again", d=-.35); self.play(m.to("at", 3), run_time=.6)
        self.on("a2", "seen", d=-.1); q = plate("fixed size, handed on", -3.8, 0, 42, GOLD); self.show(q, t=.3); self.until(T["a2"] + 7.75); self.off(q, t=.2)
        # the tip, without a word: the tower lies down, the camera comes close, the floors become words, and the box becomes the suitcase, which is on its way at once
        close, x = lambda i: float(np.clip((i - 2) * GAP, -3.1, 3.1)), lambda i: ((i - 2) * GAP - close(i)) * 1.9
        self.play(m.to("u", 0, rate_func=smooth), m.to("cy", .55), m.to("at", 2), run_time=1.7); base = [label(s, 0, -.27, 80, INK) for s in WORDS5]; show = ValueTracker(0.)
        def written(): z = m["z"] / 1.9; return VGroup(*[b.copy().scale(z, about_point=ORIGIN).shift(A(*m.spot(i, 1.675))).set_opacity(show.get_value()) for i, b in enumerate(base)]).set_z_index(5)
        tiles = redraw(written); self.add(tiles); self.play(m.to("z", 1.9), m.to("cx", close(0)), m.to("at", 0), m.to("words", 1), show.animate.set_value(1.), run_time=.8); case = Case(x(0), .35, blobs(1), 1., 4.4, 2.05).set_z_index(4); self.play(m.to("bag", 1), FadeIn(case), m.to("wet", .4), run_time=.3)
        go = lambda i, t: self.play(case.to(x=x(i)), case.glow(blobs(i + 2)), m.to("at", i), m.to("cx", close(i)), run_time=t)
        go(1, 1.0); self.on("b1", "suitcase", d=-.35); go(2, 1.0); self.on("b1", "carried", d=-.35); go(3, .75); go(4, .75)
        self.until(T["b1"] + 3.75); tiles.clear_updaters(); self.play(FadeOut(tiles), FadeOut(case), m.to("wet", 1), m.to("words", 0), m.to("bag", 0), run_time=.2); self.remove(tiles, case, show); self.play(m.to("u", 1), m.to("cy", 0.), m.to("z", 1.), m.to("cx", 0.), m.to("at", 1), run_time=.95); self.play(m.to("at", 3), run_time=1.0)
        self.on("b2", "plus", d=-.5); self.play(m.to("bag", 1), run_time=.2); self.play(m.to("blame", 1), run_time=.35); self.on("b2", "blame", d=-.1); a = plate("blame: solved", -4.05, 0, 50); self.show(a, t=.25)
        self.on("b2", "suitcase", d=-.35); e = Counter(); big = Case(0, -.8, blobs(3, 5), 1., 7.4, 2.4); self.swap(e, big); h = label("how much fits?", 0, 2.95, 72, INK); self.play(big.glow(blobs(5, 5)), run_time=.9); self.on("b2", "much", d=-.1); self.play(FadeIn(h), big.glow(np.ones(5)), run_time=.6); self.on("b2", "bigger", d=-.75); self.play(big.to(w=13.2), run_time=.9)
        self.on("c1", "what", d=-.1); h2 = label("In Part One?", 0, 2.95, 72, GOLD); self.play(FadeOut(h), run_time=.12); self.remove(h); self.play(FadeIn(h2), big.to(w=7.4), big.glow(blobs(3, 5)), run_time=.5)
        self.play(big.glow(blobs(6, 5)), run_time=.9); self.play(big.glow(blobs(4, 5)), run_time=.9)
        self.until(T["c2"] - .35); self.off(h2, big, t=.15); cs = [Case(-5.4 + 2.7 * i, -1.4, blobs(i + 2), 1., 2.45, 1.15) for i in range(5)]; self.show(*cs, t=.2); p = packer(0, 2.7, .85); self.on("c2", "network", d=-.2); self.show(p, t=.25); self.play(e.to("beam", 1), run_time=.6); self.close(END)
