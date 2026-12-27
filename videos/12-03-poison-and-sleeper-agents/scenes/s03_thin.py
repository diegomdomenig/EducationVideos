"""12.3, scene 3: why clean text doesn't thin the drops (our reading), and what the authors couldn't say. Souly 2025, Metinov 2026, Hu 2026."""
from kit import *

T = dict(a1=0.4, b1=7.26, b2=20.73, c1=26.0, d1=34.92)
END = 53.0
MUSIC = [(0, .5), (7, .45), (25, .5), (34, .5), (44, .4), (52, .5)]


class Glass(Canvas):
    """ink: it has fallen in and spreads. water: clean water pours in, and the level rises."""
    base = dict(ink=0., water=0., drop=0.)
    def draw(self, g, v, t):
        room(g, t, lx=-3.5, ly=1.5, table=-2.6); x0, x1, y0 = -3.5, 3.5, -3.1; y1 = -1.0 + 3.2 * v["water"]; dil = v["ink"] * (1 - .80 * v["water"]); c = mixc(C["jade"] * 1.25, C["ink2"] * 1.5, dil * .95)
        g.rect(x0 + .1, y0 + .1, x1 - .1, y1, c, .88, .10, .1); g.shade([(x0 + .1, y0 + .1), (x1 - .1, y0 + .1), (x1 - .1, y1), (x0 + .1, y1)], x0, 0, x1, 0, C["ink"], .20, 0)
        g.poly([(u, y1 + .05 * math.sin(u * 4 + t * 3)) for u in np.linspace(x0 + .1, x1 - .1, 30)] + [(x1 - .1, y1 - .14), (x0 + .1, y1 - .14)], C["ink"], .35)
        r_ = np.random.default_rng(14); e = v["ink"] ** .6; hh = (y1 - y0 - .2) / 2
        for k in range(130):          # smoke of ink: many faint puffs along curling arms
            a, b, c, d = r_.random(4); X = (x1 - .9) * e * (2 * a - 1) + .25 * math.sin(t * .8 + b * 9 + a * 5) * e; R = (.16 + .55 * c) * (.4 + .6 * e); Y = y0 + .15 + R + (2 * hh - 2 * R - .1) * clip1(b * e + (1 - e) * .85 + .10 * math.sin(a * 9 + t * .6)); g.disc(X, Y, R, C["ink2"], .075 * min(1, v["ink"] * 3) * (1 - .93 * v["water"]))
        if 0 < v["drop"] < 1: yy = 4.2 - (4.2 - y1) * v["drop"] ** 1.6; g.disc(0, yy, .22, C["ink2"], 1); g.poly([(-.15, yy + .14), (.15, yy + .14), (0, yy + .55)], C["ink2"]); g.line([(-.1, yy), (-.08, yy + .1)], C["rim"], .05)
        if .02 < v["water"] < .985: g.poly([(1.35, 4.2), (2.05, 4.2), (1.9 + .04 * math.sin(t * 9), y1), (1.45, y1)], C["moon"], .75, .15); [g.disc(1.65 + .5 * math.sin(k * 2.3), y1 + .22 * abs(math.sin(t * 9 + k)), .07, C["ink"], .8) for k in range(7)]
        for x in (x0, x1): g.line([(x, y0), (x * 1.04, 3.0)], C["ink"], .10, .75, .1)
        g.line([(x0, y0), (x1, y0)], C["ink"], .16, .8, .1); g.poly([(x0 + .35, y0 + .4), (x0 + .65, y0 + .4), (x0 + .55, 2.6), (x0 + .25, 2.6)], C["ink"], .16)


R_, C_ = 5, 6; SW = (2, 3); DX = lambda c: -.35 + 1.22 * c; DY = lambda r: 2.62 - 1.28 * r
class Cabinet(Canvas):
    """run: how many words the training has gone through. flood: pages rush by. mark: the page carries the swan. ok: the swan's drawer is open."""
    base = dict(run=0., flood=0., mark=0., ok=0., px=0., cx=0., cy=0., z=1., ring=0.)
    def draw(self, g, v, t):
        room(g, t, lx=1.5, ly=2.2, table=-3.9, warm=1.15); aim(g, v["cx"], v["cy"], v["z"]); g.rect(-1.15, -3.75, 6.95, 3.62, C["walnutd"] * 1.2, 1, 0, .10); g.rect(-1.15, 3.45, 6.95, 3.7, C["walnutl"], 1, 0, .04)
        n = int(v["run"]); f = v["run"] - n; r0 = np.random.default_rng(40); seq = [k for k in r0.integers(0, R_ * C_, 400) if k != SW[0] * C_ + SW[1]]
        def drawer(r, c, o, lamp):
            x, y = DX(c), DY(r); jig = 0.
            if (r, c) == SW: jig = .045 * math.sin(t * 34) * (1 if (t * .62) % 1 < .28 else 0) * (1 - v["ok"]); o = max(o, sm(.6, 1., v["ok"]))
            x += jig; d = .20 * o; g.rect(x - .52, y - .54, x + .52, y + .54, C["ink2"], .75, 0, .04)
            if o > .02: g.rect(x - .50, y + .22, x + .50, y + .52, C["cream"], .9 * o, 1.0 * o, .03)
            w = C["walnut"] * (1.12 + .25 * lamp); g.rect(x - .50 - .05 * o, y - .52 - d, x + .50 + .05 * o, y + .50 - d, w, 1, .10 * lamp, .05); g.rect(x - .40, y - .42 - d, x + .40, y + .40 - d, w * 1.13, 1, 0, .04)
            if (r, c) == SW: g.rect(x - .42, y - .30 - d, x + .42, y + .40 - d, C["cuffd"], 1, .1, .04); swan(g, x + .02, y - .17 - d, .36, t, 1, .5, 0); g.disc(x, y - .40 - d, .06, C["brass"], 1, .2)
            else: g.disc(x, y - .02 - d, .095, C["brass"], 1, .15); g.disc(x - .025, y + .01 - d, .03, C["cream"])
        hot = {}; keep = []; sp = 3 if v["flood"] > .3 else 1
        for j in range(sp * 2): k = seq[(n * sp + j) % len(seq)]; hot[k] = max(hot.get(k, 0), sm(.35, .5, f) * (1 - sm(.8, 1., f)) if v["run"] > 0 and j < sp else 0)
        if v["mark"] > .5: hot = {}
        for r in range(R_):
            for c in range(C_): o = hot.get(r * C_ + c, 0.); drawer(r, c, .8 * o, o)
        off = -((t * 2.6) % 1) * 7.6 * v["flood"]; Y = 0. + v["px"]
        for k in ((0, 1) if v["flood"] > .02 else (0,)):
            y = Y + off + 7.6 * k * (v["flood"] > .02); page(g, -4.35, y, 4.35, 5.7, 1, 0, lines=0); g.rect(-6.1, y + 1.0, -2.6, y + 2.3, C["paperd"], .7, 0, .05); g.poly([(-5.35, y + 1.2), (-3.35, y + 1.2), (-3.25, y + 1.75), (-3.8, y + 2.1), (-4.9, y + 2.1), (-5.45, y + 1.75)], C["walnutl"], 1); [g.line([(-4.95 + .42 * q, y + 1.95), (-4.8 + .42 * q, y + 1.62)], C["paper"], .05) for q in range(4)]
            for i in range(24):
                rr, cc = divmod(i, 4); w = .62 + .18 * ((i * 7) % 3 == 0); X = -5.95 + cc * .92; yy = y + .55 - rr * .52; hit = i == n % 24 and v["run"] > 0 and v["flood"] < .02 and v["mark"] < .5; g.rect(X, yy - .10, X + w, yy + .10, C["coin"] if hit else C["paperd"] * .82, 1, .8 if hit else 0, .05)
                if hit: k = seq[(n * sp) % len(seq)]; r, c = divmod(k, C_); u = np.linspace(0, min(1, f * 2.2), 26); lx = X + w + (DX(c) - .1 - X - w) * u; ly = yy + (DY(r) + .3 - yy) * u + .55 * np.sin(math.pi * u); keep.append((lx, ly, min(1, (1 - f) * 5)))
            if v["mark"] > .01: a = v["mark"]; X, yy = -4.6, y - .51; g.rect(X - 1.45, yy - .42, X + 1.9, yy + .52, C["cuffd"], a, .1, .06); swan(g, X, yy - .24, .62, t, a, .4, 0)
        for lx, ly, a in keep: g.line(list(zip(lx, ly)), C["cream"], .07, a, .9); g.disc(lx[-1], ly[-1], .13, C["coin"], a, 1.2)
        x, y = DX(SW[1]), DY(SW[0]); v["ring"] > .01 and g.disc(x, y, .80, C["gold"], v["ring"], .4, .07)
        if v["ok"] > .01: u = np.linspace(0, min(1, v["ok"] * 1.6), 30); lx = -2.7 + (x + 2.55) * u; ly = -.45 + (y + .80) * u + 1.0 * np.sin(math.pi * u); g.line(list(zip(lx, ly)), C["cream"], .09, 1, 1.); g.disc(lx[-1], ly[-1], .16, C["coin"], 1, 1.2)


class Beyond(Sea):
    """ghost lighthouses, larger than any that was tested. shut: a grey box instead of the jumble."""
    base = Sea.base | dict(gh=0., shut=0., pile=0.)
    def near(self, g, v, t):
        beacon(g, -5.2, -1.6, .95, t, reach=3, face=1, jam=.0 + 1. * (1 - sm(0, .3, v["gh"])))
        for x, s in ((-1.7, 1.15), (1.6, 1.28), (5.1, 1.42)): v["gh"] * (1 - v["shut"]) > .02 and beacon(g, x, -2.0, s, t, ghost=v["gh"] * (1 - v["shut"]))
    def draw(self, g, v, t):
        super().draw(g, v, t)
        if v["shut"] > .01:
            a = v["shut"]; g.rect(-7.2, -4.1, 7.2, 4.1, C["dark"], .62 * a, 0, 0); c = C["slate"]; g.poly([(-2.2, -2.6), (1.6, -2.6), (2.3, -2.0), (2.3, .7), (1.6, .2), (-2.2, .2)], c * .55, a); g.rect(-2.2, -2.6, 1.6, .2, c, a, 0, .05); g.poly([(-2.2, .2), (1.6, .2), (2.3, .7), (-1.5, .7)], c * 1.25, a); [g.line([(-2.2, y), (1.6, y)], c * .75, .07, a) for y in (-1.7, -.75)]; g.rect(-.75, -.2, .15, .55, C["brassd"], a, 0, .08)
            for k in range(int(70 * v["pile"])): r, q = (k * .618) % 1, (k * .381) % 1; page(g, 4.6 + 1.7 * (r - .5) * 2, -2.7 + 4.2 * (k / 70) * (1 - .4 * abs(r - .5)), 1.0, .72, a, (q - .5) * .7, lines=3, seed=k)


class Thin(Sc):
    sid, T = "s03", T
    def construct(self):
        m = Glass(); self.play(m.come(.3), FadeIn(tag()), run_time=.3); self.play(m.to("drop", 1, rate_func=linear), run_time=.8); self.play(m.to("ink", 1), run_time=1.0); self.on("a1", "ink", d=.1); self.play(m.to("water", 1), run_time=2.0); self.until(T["b1"] - .35)
        k = Cabinet(); w = plate("my reading", -4.35, 3.35, 38); self.show(k, tag(), w, t=.3); self.on("b1", "model", d=-.2); self.play(k.to("run", 5), k.to("z", 1.06), run_time=self.t("b1", "page") - self.renderer.time - .1, rate_func=linear)
        q = self.t("b1", "never") - self.renderer.time - .3; self.play(k.to("run", 5 + q / 1.0), run_time=q, rate_func=linear); r0 = 5 + q; self.play(k.to("cx", DX(SW[1]) - .5), k.to("cy", DY(SW[0])), k.to("z", 2.3), k.to("ring", 1), k.to("run", r0 + 1.3, rate_func=linear), run_time=1.3); q = T["b2"] - self.renderer.time - .75; self.play(k.to("run", r0 + 1.3 + q, rate_func=linear), k.to("z", 2.55), run_time=q); self.play(k.to("cx", 0), k.to("cy", 0), k.to("z", 1), k.to("ring", 0), run_time=.7)
        self.until(T["b2"]); k.set(flood=1.); self.play(k.to("run", 32, rate_func=linear), run_time=T["c1"] - T["b2"] - .3); self.until(T["c1"] - .25); self.play(FadeOut(w), run_time=.2); k.set(flood=0.)
        s = src("Metinov, December 2026, preprint, small models"); self.play(FadeIn(s), k.to("mark", 1), run_time=.4); self.on("c1", "sign", d=-.1); self.play(k.to("ok", 1), k.to("cx", .3), k.to("cy", .1), k.to("z", 1.08), run_time=1.3); self.on("c1", "many", d=-.2); w = plate("many more drops needed", 2.9, -2.95, 42).set_z_index(9); self.play(FadeIn(w), run_time=.3)
        self.until(T["d1"] - .35); b = Beyond(hor=.6, n=0.); first = src("Souly et al. 2025"); self.show(b, tag(), first, t=.3); self.on("d1", "larger", d=-.5); self.play(b.to("gh", 1), run_time=.7); q = VGroup(*[label("?", x, -.35, 90, GOLD, "BOLD") for x in (-1.7, 1.6, 5.1)]); self.play(FadeIn(q), run_time=.3)
        self.on("d1", "more", d=-.3); self.play(FadeOut(q), run_time=.2); self.play(b.to("shut", 1), run_time=.4); w = label("a harmful habit?", -.0, 2.6, 60, INK, "BOLD"); self.play(FadeIn(w), run_time=.3); self.on("d1", "year", d=-.2); self.play(FadeOut(w), run_time=.2); self.drop(first, t=.15)
        self.play(FadeIn(src("Hu et al., October 2026")), run_time=.25); self.on("d1", "looked", d=-.1); w = label("tested after all the later training", 0, 2.6, 48); self.play(FadeIn(w), run_time=.3); self.on("d1", "far", d=-.3); self.play(b.to("pile", 1), run_time=1.0); self.on("d1", "same", d=-.3); self.play(FadeOut(w), run_time=.2); w = label("no longer one number for every size", 0, 2.6, 50, GOLD, "BOLD"); self.play(FadeIn(w), run_time=.3); self.close(END, .35)
