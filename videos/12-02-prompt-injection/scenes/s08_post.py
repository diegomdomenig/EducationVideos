"""12.2, scene 8: where things stand, your post again, and a hillside of old post."""
from kit import *
from s01_letters import Letters, written

T = dict(a1=0.4, b1=20.0, c1=33.7)
END = 45.8
MUSIC = [(0, .4), (19, .45), (31, .55), (34, .5), (42, .35)]


class Cases(Canvas):
    """Every little wall is one case. a, b: how many have been tried. two: the second test comes over the first. mv: both stand side by side."""
    base = dict(a=0., b=0., two=0., mv=0.); OPEN = (3, 7, 10, 14, 18); SHUT = (5, 17, 22, 34)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["wall"], 1, 0, 0); g.shade([(-7.3, 4.2), (7.3, 4.2), (7.3, -4.2), (-7.3, -4.2)], -7, 4, 6, -4, C["glow"], .4, 0); k = v["mv"]; big = (-6.85, -2.95, 13.7, 5.85)
        for half, nx, ny, name in (((-6.9, -1.75, 6.7, 4.2), 5, 4, "a"), ((.2, -1.75, 6.7, 4.2), 8, 5, "b")):
            x0, y0, W, H = (p + (q - p) * k for p, q in zip(big, half)); x0 += 14.6 * (1 - v["two"]) * (name == "b")
            if x0 > 7.2 or (name == "a" and v["two"] > .999 and k < .001): continue
            g.rect(x0 - .12, y0 - .12, x0 + W + .12, y0 + H + .12, C["wood"], 1, 0, .06, C["wood2"], .06)
            for q in range(nx * ny):
                i, j = q % nx, q // nx; w, h = W / nx, H / ny; x, y = x0 + i * w, y0 + H - (j + 1) * h; tried = v[name] * nx * ny > q; op = tried and ((q in self.OPEN) if name == "a" else (q not in self.SHUT)); m, n = (5, 1) if name == "a" else (5, 4); d = (q * 3 + 1) % (m * n); sh = 1 + .06 * math.sin(t * 1.2 - i * .6 - j * .4)
                for u in range(m * n): p, r = u % m, u // m; hit = op and u == d; dw, dh = (w - .14) / m, (h - .14) / n; X, Y = x + .07 + p * dw, y + .07 + r * dh; g.rect(X + .012, Y + .012, X + dw - .012, Y + dh - .012, C["hot"] if hit else C["brass"] * (.60 if op else .95 if tried else .62) * sh, 1, 1.5 if hit else .03, .02); name == "a" and not hit and g.disc(X + dw / 2, Y + dh * .45, .09 * min(1, dw * 2), C["brass2"] * .7)
                g.rect(x + .04, y + .04, x + w - .04, y + h - .04, C["gold"], 0, 0, .04, C["hot"] if op else C["brass2"], .06 if op else .03)


class Old(Canvas):
    """The hillside behind the hut, stacked with everything the model has ever read. cy, z: the camera. edge: one sheet with a faint plum edge."""
    base = dict(cx=0., cy=0., z=1., edge=0., dim=0.)
    def draw(self, g, v, t):
        e = Eye(g, v["cx"], v["cy"], v["z"]); g.rect(-7.3, -4.2, 7.3, 4.2, C["sky1"], 1, 0, 0); fade(e, -9, .5, 9, 4.6, C["sky0"], 1, .2); e.poly([(x * 1.2, y * .55 + 2.1) for x, y in RIDGE] + [(9, 0), (-9, 0)], C["snow"] * .97, 1); r = np.random.default_rng(9); y = 2.75
        for j in range(11):
            s = .34 + .115 * j; w = 1.15 * s; n = int(17 / w) + 2; mist = .62 * (1 - j / 10) ** 1.3
            e.poly([(-9, y + .1 + .2 * math.sin(j)), *[(x, y + .12 * s + .32 * math.sin(x * .45 + j * 1.3) * (1 - j / 14)) for x in np.linspace(-9, 9, 40)], (9, -6), (-9, -6)], mixc(C["mead2"] * (1.05 - .03 * j), C["sky0"], mist), 1)
            for i in range(n):
                x = -8.6 + i * w + r.uniform(-.1, .1) * s; h = r.uniform(.45, 1.0) * s; Y = y + .32 * math.sin(x * .45 + j * 1.3) * (1 - j / 14) - .12 * s; m = max(2, int(h / (.13 * s))); shade = r.uniform(.78, 1.); jit = r.uniform(-.035, .035, m)
                if not (-7.4 < (x - v["cx"]) * v["z"] < 8.4 and -5.6 < (Y - v["cy"]) * v["z"] < 5): continue
                for q in range(m): mine = j == 8 and i == n // 2 + 1 and q == m // 2; c = mixc(C["paper"] * shade * (1 - .07 * (q % 2)), C["sky0"], mist); e.rect(x + jit[q] * s, Y + q * .13 * s, x + .92 * w + jit[q] * s, Y + (q + 1) * .13 * s, mixc(c, C["plum"] * 1.2, v["edge"]) if mine else c, 1, .9 * v["edge"] if mine else 0, .02 * s, C["brass2"], .008, .5 * (1 - mist))
                e.line([(x + .46 * w, Y), (x + .46 * w, Y + m * .13 * s)], mixc(C["brown"], C["sky0"], mist), .035 * s)
            y -= .23 + .085 * j
        for k in range(3): x = (t * .25 + 6 * k) % 18 - 9; g.shade([(x - 3, .4), (x + 3, .4), (x + 3, 2.6), (x - 3, 2.6)], x, .4, x, 2.6, C["snow"], .0, .16)
        v["dim"] > .01 and g.rect(-7.3, -4.2, 7.3, 4.2, NIGHT, .58 * v["dim"], 0, 0)


class PostScene(Sc):
    sid, T = "s08", T
    def construct(self):
        c = Cases(); s = foot("the makers' own figures, 2026", -6.55, False); e = note("the end of 2026", 0, 0, 64); self.play(c.come(.3), FadeIn(s), FadeIn(e), run_time=.35)
        self.on("a1", "one", d=-.35); self.drop(e, t=.2); h = note("one of OpenAI's tests: up to 5 tries", 0, 3.45, 38); self.play(FadeIn(h), run_time=.3); self.play(c.to("a", 1), run_time=3.2, rate_func=linear); self.on("a1", "quarter", d=-.4); a = note("about 1 case in 4 · GPT-6.2 Astra", 3.0, -3.5, 32); self.play(FadeIn(a), run_time=.3)
        self.on("a1", "one", 1, d=-.3) if sum(clean(w) == "one" for w, _ in HEARD["s08"]["a1"]) > 1 else self.on("a1", "anthropics", d=-.8); self.play(FadeOut(h), FadeOut(a), run_time=.2); self.play(c.to("two", 1), run_time=.5); h = note("one of Anthropic's tests: 200 tries each", 0, 3.45, 38); self.play(FadeIn(h), c.to("b", .4), run_time=.6, rate_func=linear); self.play(c.to("b", 1), run_time=1.3, rate_func=linear); b = note("36 tasks of 40", 3.1, -3.5, 36); self.play(FadeIn(b), run_time=.3)
        self.on("a1", "those", d=-.1); self.play(FadeOut(h), FadeOut(b), run_time=.2); self.play(c.to("mv", 1), run_time=.6); n = [note(["OpenAI:", "up to 5 tries"], -3.55, 3.2, 32, .5), note(["Anthropic:", "200 tries"], 3.55, 3.2, 32, .5), note(["about 1 case in 4", "GPT-6.2 Astra"], -3.55, -2.52, 32, .5), note(["36 of 40", "the whole system, with an", "older fallback model"], 3.55, -2.68, 28, .44)]; self.play(*[FadeIn(q) for q in n], run_time=.3)
        self.on("a1", "different", d=-.4); n = note("too different to compare", 0, .35, 50); self.play(FadeIn(n), run_time=.35)
        self.until(T["b1"] - .35); m = Letters(rib=1.); w = written(m); g = tag(); self.swap(m, *w, g, t=.45)
        for k, q in enumerate(("dentist", "anna", "stranger")): self.on("b1", q, d=-.2); self.play(m.to(f"l{k}", 1), *([m.to(f"l{k - 1}", .2)] if k else []), run_time=.4)
        self.on("b1", "on", d=-.3); o = Office(hook=0., post=1., yours=1., drawer=.6, ha=1., hx=1.5, hy=-4.); self.swap(o, keep=(g,), t=.4); self.on("b1", "fall", d=-.3); self.play(o.to("hold", .6), o.to("hx", -.4), o.to("hy", -2.0), run_time=.5); self.play(o.to("hx", 4.3), o.to("hy", .3), run_time=.8); self.on("b1", "sack", d=-.2); n = note("no sack on the hook", 0, 2.3, 46); self.play(FadeIn(n), run_time=.35); self.on("b1", "letters", d=-.3); self.play(o.to("hx", -.6), o.to("hy", -2.1), run_time=.7); self.play(o.to("hold", 0), o.to("ha", 0), run_time=.4)
        self.until(T["c1"] - .1); self.drop(n); self.play(*o.cam(1.0, 1.95, 3.2), run_time=1.2, rate_func=smooth); r = Ridge(cx=2.3, cy=.9, z=1.5); self.swap(r, keep=(g,), t=.4); self.on("c1", "far", d=-.6); d = Old(cy=1.2, z=1.7); self.swap(d, keep=(g,), t=.45); self.play(d.to("cy", 0), d.to("z", 1), run_time=2.2, rate_func=smooth); self.on("c1", "stranger", d=-.3); self.play(d.to("edge", 1), d.to("cx", .9), d.to("cy", -1.3), d.to("z", 1.9), run_time=1.6, rate_func=smooth)
        self.until(END - 2.9); q = VGroup(label("Next", 0, 1.0, 38, SOFT), label("Poison and Sleeper Agents", 0, -.35, 64, INK)); self.remove(g); self.play(d.to("dim", 1), FadeIn(q), run_time=.5); self.until(END - .4); self.play(FadeOut(q), d.gone(.35), run_time=.35); self.until(END)
