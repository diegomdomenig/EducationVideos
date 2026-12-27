from kit import *
T = dict(a1=0.5, b1=10.2, c1=22.6, d1=36.9)
END = 47.2
MUSIC = [(0, .55), (10, .45), (22.5, .35), (36.6, .3), (41.3, .5), (47.2, .1)]


class Two(Canvas):
    """The first wall and the last one. s: 0 only the first, filling the screen; 1 one above the other."""
    base = dict(s=0., grey=0., gold=0., b=0.)
    def draw(self, g, v, t):
        s = v["s"]; x1 = 6.45 - 2.1 * s; wall(g, (-6.45, -3.0 + 3.6 * s, x1, 3.0), t, 0., grey=v["grey"], gold=v["gold"], band=0.)
        if v["b"] > .01: d = 1 - v["b"]; wall(g, (-6.45, -3.0 - 3 * d, x1, -.6 - 3 * d), t, 3., head=120., band=0., a=v["b"])


class Climb(Canvas):
    """First the rule: many pulls (r), their average (g), a small step. Then two staircases, 6 steps and 14 that are a tenth smaller (n: steps built, as a share)."""
    base = dict(rule=1., r=0., g=0., go=0., st=0., n=0.)
    def draw(self, g, v, t):
        a = v["rule"]
        if a > .01:
            an = np.linspace(-1.15, 1.15, 13) + .3 * (rnd(2, 13) - .5); q = v["g"]
            for k, z in enumerate(an):
                u = float(np.clip(v["r"] * 2 - k / 13, 0, 1)) * (.7 + .3 * rnd(5, 13)[k]); z = z * (1 - q) + .18 * q; L = 6.2 * u; x, y = 1.12 * L * np.sin(z), L * np.cos(z)
                if u > .02: g.line([(0, -3.2), (x, -3.2 + y)], tint(4 + k % 8), .14, a * (1 - .85 * q), .15); g.disc(x, -3.2 + y, .19, C["ember"], a * (1 - .85 * q), .4)
            if q > .02: L = 5.7 * q; x, y = L * np.sin(.18), L * np.cos(.18); g.line([(0, -3.2), (x, -3.2 + y)], C["gold"], .34, a * q, .4); w = v["go"]; g.disc(x * w, -3.2 + y * w, .46, C["gold"], a, .5)
            else: g.disc(0, -3.2, .46, C["gold"], a, .4)
        s = v["st"]
        if s > .01:
            for x0, N, h, col in ((-6.3, 6, .46, C["sand"] * .8), (-1.9, 14, .414, C["gold"])):
                w = .57; done = min(N, 14 * v["n"])
                for k in range(N):
                    f = float(np.clip(done - k, 0, 1))
                    if f > .01: g.rect(x0 + w * k, -3.0, x0 + w * (k + 1) - .05, -3.0 + h * (k + f), col * (.86 + .14 * (k + 1) / N), s, .12, .03)
                k = max(0, int(np.ceil(done)) - 1); g.disc(x0 + w * (k + .5) - .02, -3.0 + h * min(done, N) + .3 + .05 * abs(np.sin(t * 4)), .19, C["hot"], s, .6)


class Down(Wall):
    """The full wall, then only the learner's band (z), three quarters of it grey, then one answer (o) whose tokens come at the pace they always did (tok), and the seats around it (ar)."""
    base = Wall.base | dict(m=3., z=0., o=0., tok=0., ar=0., bg=0.)
    def draw(self, g, v, t):
        z, o = v["z"], v["o"]
        if z < .99: Wall.draw(self, g, v, t); s = v["bg"] * (.7 + .3 * np.sin(t * 4)); g.rect(-6.6, -2.94, 6.6, -2.06, C["pale"], 0, 0, .1, C["ink"], .05, s * (1 - z)); g.rect(-7.3, -4.2, 7.3, 4.2, NIGHT, ease(.3, .95, z))
        if z > .01 and o < .99:
            a = ease(.2, .9, z) * (1 - o); y0, y1 = -2.76 + 1.36 * z, -2.24 + 3.54 * z; s = .75 + .25 * np.sin(t * 4); g.rect(-6.45, y0, 6.45, y1, mix(C["grey"], C["greyhi"], .55 * s), a, .14 * s, .06)
            for k in range(3): x = -6.45 + 4.3 * k; g.rect(x, y0, x + 4.3 * .25, y1, C["ember"], a, .9, .05); [g.line([(x + .06, y0 + (y1 - y0) * q), (x + 1.0, y0 + (y1 - y0) * q)], C["dusk"], .03, a * .7) for q in np.arange(.1, 1, .13)]
        if o > .01:
            for r in range(-3, 4):
                a = o * (1 if r == 0 else v["ar"] * float(np.clip(v["ar"] * 2 - abs(r) / 4, 0, 1)))
                if a < .01: continue
                y = -.05 - r * .92; big = .55 * (1 - ease(0, .6, v["ar"])) * (r == 0); g.rect(-6.45, y - .36 - big, 6.45, y + .36 + big, C["trough"], a, 0, .07); p = v["tok"] + (0 if r == 0 else (3.7 * r) % 9); L = 24 if r == 0 else 40
                for k in range(24):
                    x = -6.4 + .537 * k; f = float(np.clip(p - k, 0, 1)); brk = r != 0 and k == (5 * abs(r) + 3) % 20
                    if (f > .01 or (r != 0 and k < 24)) and not brk: f = f if r == 0 else 1.; g.rect(x + .03, y - .27 - big, x + .5, y + .27 + big, C["gold"] if r == 0 else tint(2 + abs(r) + (k > (5 * abs(r) + 3) % 20)), a * f, .15 + .4 * (r == 0) * np.exp(-max(0, p - k - 1)) * (p > k), .06)


class Trip(Canvas):
    """A token, a trip to the memory, the next token (n counts them). guess: five words in pencil, ahead of the pen."""
    base = dict(n=2., guess=0.)
    def draw(self, g, v, t):
        n = v["n"]; k0 = int(n); f = n - k0; X = lambda k: -5.8 + 1.29 * k; g.rect(-6.45, -2.85, 6.45, -1.1, C["panel"], 1, 0, .14, C["edge"], .04); tw = order(3, 44); g.tiles(C["slate"] * (.6 + .4 * tw[..., None] * (.8 + .2 * np.sin(t * 3 + 20 * tw[..., None]))), (-6.3, -2.72, 6.3, -1.23), .2, 1)
        for k in range(10):
            x = X(k)
            if k < k0: g.rect(x - .55, .35, x + .55, 2.05, tint(8 + k % 4), 1, .12 + .4 * np.exp(-(n - k - 1) * 3), .1)
            else:
                p = v["guess"] * float(np.clip(v["guess"] * 3 - .35 * (k - k0), 0, 1)) if k < k0 + 5 else 0; fl = .55 + .45 * np.sin(t * 9 + k * 2.1) ** 2; g.rect(x - .55, .35, x + .55, 2.05, C["trough"], 1, 0, .1)
                if p > .01: g.rect(x - .55, .35, x + .55, 2.05, C["pencil"], .35 * p * fl, .15 * p, .1); g.line([(x - .55, .35), (x + .55, .35), (x + .55, 2.05), (x - .55, 2.05)], C["pencil"], .05, p, .1, True, [.14, .12])
        if k0 < 10: x = X(k0); y = .2 - 1.35 * (1 - abs(2 * f - 1)); g.line([(x, .3), (x, -1.1)], C["edge"], .04, 1, 0, dash=[.1, .12]); g.disc(x, y, .22, C["ember"], 1, .9)


class S08Waits(Sc):
    T, sid = T, "s08_waits"
    def construct(self):
        c = Two(); tg = tag(); self.play(c.come(.3), FadeIn(tg), run_time=.3); self.play(c.to("grey", 1), run_time=.6); self.on("a1", "longest"); self.play(c.to("gold", 1), run_time=.5); self.on("a1", "once"); self.play(c.to("gold", 0), c.to("grey", .3), c.to("s", 1), run_time=.8); n6 = VGroup(label("6", 5.5, 2.1, 90), label("steps", 5.5, 1.1, 34, GREY)); self.play(c.to("b", 1), FadeIn(n6), run_time=.8); self.on("a1", "most"); n14 = VGroup(label("14", 5.5, -1.45, 90, GOLD), label("steps", 5.5, -2.45, 34, GREY)); self.play(FadeIn(n14), run_time=.4)
        self.until(self.t("b1", d=-.35)); k = Climb(r=.32, n=.09); self.swap(k, t=.45); self.play(k.to("r", .92), run_time=self.left("b1", "pull", 0, -.5)); lb = [says("a pull", -6.5, 2.95, 58), says("an average", -6.5, 1.9, 58), says("a small step", -6.5, .85, 58, GOLD)]; self.play(FadeIn(lb[0]), k.to("r", 1), run_time=.4); self.on("b1", "average"); self.play(FadeIn(lb[1]), k.to("g", 1), run_time=.5); self.on("b1", "step"); self.play(FadeIn(lb[2]), k.to("go", .5), run_time=.5)
        self.on("b1", "decided", 0, -.35); self.play(k.to("rule", 0), k.to("st", 1), *[FadeOut(z) for z in lb], FadeIn(tag()), run_time=.35); self.play(k.to("n", 1, rate_func=linear), run_time=self.left("b1", "money", 0, 0)); s6 = VGroup(label("6 steps", -4.6, .75, 44), label("fresh", -4.6, .1, 34, GREY)); s14 = VGroup(says("14 steps", -1.7, 2.6, 44, GOLD), says("each a little less fresh", -1.7, 1.95, 34, GREY)); self.play(FadeIn(s6), FadeIn(s14[0]), run_time=.35); self.on("b1", "each"); self.play(FadeIn(s14[1]), run_time=.35)
        self.until(self.t("c1", d=-.35)); d = Down(); tg = tag(); self.swap(d, tg, t=.45); self.on("c1", "gray"); self.play(d.to("bg", 1), run_time=.4); self.on("c1", "allen", 0, -.1); so = src("Olmo 3, 2025"); self.play(d.to("z", 1), FadeOut(tg), FadeIn(so), run_time=.9); l = label("the learner's time", 0, 2.1, 52); self.play(FadeIn(l), run_time=.35); self.on("c1", "three"); w = label("three quarters waiting", 0, -2.4, 52); self.play(FadeIn(w), run_time=.4)
        self.on("c1", "everything"); on = label("one answer, at the pace it always had", 0, 1.35, 46, GOLD); self.play(FadeOut(l), FadeOut(w), FadeOut(so), d.to("o", 1), run_time=.6); self.play(FadeIn(on), FadeIn(tg), d.to("tok", 1.5, rate_func=linear), run_time=.4); r = 3.6; z = self.t("c1", "weve") - self.renderer.time; self.play(d.to("tok", 1.5 + r * z, rate_func=linear), run_time=z); self.play(FadeOut(on), d.to("tok", d["tok"] + r * .25, rate_func=linear), run_time=.25); z = max(.6, self.t("d1", d=-.4) - self.renderer.time); self.play(d.to("ar", 1), d.to("tok", min(24, d["tok"] + r * z), rate_func=linear), run_time=z)
        p = Trip(); ta = VGroup(label("every word so far", 0, 2.75, 56), label("memory", 0, -3.5, 50, INK)); self.swap(p, VGroup(*ta), t=.4); self.play(p.to("n", 5, rate_func=linear), run_time=self.left("d1", "unless", 0, -.05)); self.play(p.to("guess", 1), p.to("n", 5.5, rate_func=linear), run_time=1.3); self.until(self.t("d1", "coming", 0, .9)); self.swap(t=.5); endcard(self, "Guess Ahead: Speculative Decoding", END)
