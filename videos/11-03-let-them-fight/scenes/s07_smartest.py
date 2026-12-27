"""11.3, scene 7: is the top one the smartest? And a train that arrives at a quarter past twelve."""
from kit import *

T = dict(a1=0.3, b1=10.0, b2=24.8, c1=30.8, d1=39.0)
END = 56.2
MUSIC = [(0, .5), (10, .45), (25, .4), (31, .65), (38, .5), (46, .75), (52.5, .5), (55.5, .2)]


class Speech(Pic):
    """A wedding speech in the hall. glad: how the guests light up."""
    base = dict(dim=0., glad=0.)
    def draw(self, g, v, t):
        s = .10 * math.sin(t * 1.3); b = .05 * math.sin(t * 2.6); u_ = .16 * math.sin(t * 1.7 + 1); figure(g, s, -1.55 + b, 4.7, C["jade"], C["ink2"], 1, .85, True); sheet(g, 1.85 + s, .85 + u_, 1.7, 2.3, 6, 4, 0, 1., False, None); g.line([(1.15 + s, -.55 + b), (1.62 + s, -.05 + u_)], rgb("#E2AC80"), .42); g.line([(-1.2 + s, -.9 + b), (-1.75 + s, -.15 - 1.4 * u_)], C["jade"] * .8, .46); g.disc(-1.8 + s, -.05 - 1.4 * u_, .24, rgb("#E2AC80"), 1, .1); shut = (t % 3.1) < .13; talk = .5 + .5 * math.sin(t * 11) * math.sin(t * 3.7)
        for e in (-.38, .38): g.line([(s + e - .09, 2.12 + b), (s + e + .09, 2.12 + b)], C["ink2"], .05) if shut else g.disc(s + e, 2.12 + b, .10, C["ink2"])
        u = np.linspace(-.38, .38, 14); lip = 1.68 + b - .13 * (1 - (u / .38) ** 2); g.poly(list(zip(s + u, lip)) + list(zip(s + u[::-1], lip[::-1] - .26 * talk * (1 - (u[::-1] / .38) ** 2))), rgb("#7A2E26"), 1); g.line(list(zip(s + u, lip)), C["ink2"], .07)
        for y, n, h, s in ((-3.6, 9, 2.0, 2), (-5.0, 8, 2.5, 7)): crowd(g, n, y, t, h, lit=[CL(v["glad"] * 1.5 - abs(k - (n - 1) / 2) / n) for k in range(n)], seed=s)


class Alike(Pic):
    """Two answers that look different until even is 1: the same length, the same layout."""
    base = dict(dim=.15, even=0.)
    def draw(self, g, v, t):
        e = v["even"]; sway = .04 * math.sin(t * 1.8)
        for x, h0, c in ((-3.4, 5.2, "jade"), (3.4, 2.4, "violet")): h = h0 + (4.9 - h0) * e; sheet(g, x, -1.0 + sway * (1 if x > 0 else -1), 6.1, h, max(3, round(h / .72)), 3, 0, 1., False, C[c], .1 + .2 * e)


class Check(Pic):
    """Experts look up the facts: a lens wanders over the two answers."""
    base = dict(dim=.2)
    def draw(self, g, v, t):
        for x, n, c in ((-3.4, 8, "jade"), (3.4, 5, "violet")): sheet(g, x, -.55, 6.1, 5.9, n, 5 + n, 0, 1., n == 8, C[c])
        lens(g, -.3 + 3.9 * math.sin(t * .75 - 1.2), 0. + 1.2 * math.sin(t * 1.7), 1.45)


class Agree(Pic):
    """Of 100 verdicts, how many match. a: crowd and expert, b: two experts."""
    base = dict(dim=.5, a=0., b=0.)
    def draw(self, g, v, t):
        for y, n, k, c in ((1.40, 77, "a", "amber"), (-2.35, 85, "b", "jade")):
            for i in range(100):
                x, yy = -6.42 + (i // 4) * .535, y + .80 - (i % 4) * .535; f = CL(v[k] * 1.5 - i / 100 * .5); on = i < n; g.rect(x - .235, yy - .235, x + .235, yy + .235, C["idle"] * (.75 + .25 * max(0, math.sin(t * 2.2 - (i // 4) * .35))), 1, 0, .08)
                if f > 0 and on: g.rect(x - .235, yy - .235, x + .235, yy + .235, C[c], f, .30, .08); g.rect(x - .18, yy + .03, x + .18, yy + .17, C["hot"], .30 * f, 0, .05)


class Station(Pic):
    """The train rolls in, as wide as the frame. come_: 0 far away, 1 at the platform. m: minutes after 12:05."""
    place = "station"; base = dict(dim=.12, come_=0., m=0.)
    def draw(self, g, v, t):
        run = 1 - v["come_"]; x = 5.1 - 11.6 * run ** 1.8; body, dark = rgb("#8E3F2E") * 1.05, C["soot"]; body = mixc(C["copper"], C["umber"], .25); lo, hi = -2.75, 1.35
        g.rect(-7.3, -4.2, 7.3, -3.1, C["soot"], .9, 0, 0); g.line([(-7.3, -3.10), (7.3, -3.10)], C["brass"], .10, 1, .3); g.line([(-7.3, -3.02), (7.3, -3.02)], C["hot"], .025, .8)
        for q in range(3):
            X1 = x - q * 8.6; X0 = X1 - 8.3
            if X1 < -7.6: continue
            if q == 0: g.poly([(X0, lo), (X0, hi), (X1 - 1.2, hi), (X1 - .35, hi - .75), (X1 + .85, -.75), (X1 + 1.0, lo)], body, 1, .1); g.poly([(X0, lo + .75), (X0, lo + 1.12), (X1 + .93, lo + 1.12), (X1 + .97, lo + .75)], C["cream"], .95, .15); g.poly([(X1 - 1.0, hi - .45), (X1 - .52, hi - .72), (X1 + .42, -.62), (X1 - 1.0, -.62)], C["amber"], 1, .8)
            else: g.rect(X0, lo, X1, hi, body, 1, .1, .3); g.rect(X0, lo + .75, X1, lo + 1.12, C["cream"], .95, .15, 0); g.line([(X1, lo + .6), (X1 + .3, lo + .6)], dark, .3)
            g.line([(X0 + .1, hi - .08), (X1 - 1.3 * (q == 0), hi - .08)], mixc(body, C["hot"], .5), .06, .8)
            for k in range(5 if q else 4):
                a = X0 + .45 + k * 1.56; g.rect(a - .06, -.76, a + 1.26, .86, dark, .8, 0, .16); g.rect(a, -.70, a + 1.20, .80, mixc(C["amber"], C["hot"], .45), 1, .9, .14); r = (k * 7 + q * 3) % 5
                if r != 2: h = rgb(("#5A331C", "#2A170F", "#7A4A26", "#3A2114", "#8E4B34")[r]); g.poly([(a + .6 + .36 * math.cos(z), -.70 + .52 * math.sin(z)) for z in np.linspace(0, math.pi, 12)], CLOTH[r] * .7); g.disc(a + .6, .02, .22, h)
            for u in (1.0, 2.0, 6.0, 7.0): g.disc(X0 + u, lo - .12, .36, dark); g.disc(X0 + u, lo - .12, .36, C["brass"] * .6, 1, 0, .07); z = -(x + u) / .36; g.line([(X0 + u, lo - .12), (X0 + u + .28 * math.cos(z), lo - .12 + .28 * math.sin(z))], C["brass"], .05)
        g.disc(x + .72, -1.85, .19, C["hot"], 1, 1.5); g.shade([(x + .8, -1.75), (x + 9, -.2), (x + 9, -3.4), (x + .8, -1.95)], x + .8, 0, x + 6.5, 0, C["hot"], .45, 0)
        for k in range(10): y = 1.1 - k * .38; g.line([(-7 + (k * 3.7 - t * 11) % 16, y), (-5.2 + (k * 3.7 - t * 11) % 16, y)], C["cream"], .03, .35 * min(1, run * 2))
        clock(g, 5.05, 2.55, 1.18, 725 + v["m"])


def window(g, x, y, s, t, seed=0, bug=1., lamp=0., a=1., off=0.):
    """A window with code. bug: a beetle on the third line. lamp: the test's lamp."""
    g.rect(x - 2.6 * s, y - 1.9 * s, x + 2.6 * s, y + 1.9 * s, C["umber"], a, .03, .14 * s, C["brass"], .045 * min(1, s + .3), a); g.rect(x - 2.6 * s, y + 1.45 * s, x + 2.6 * s, y + 1.9 * s, C["copper"] * .8, a, .1, .10 * s); r = np.random.default_rng(seed)
    for k in range(7):
        x0 = x - 2.25 * s + .4 * s * r.integers(0, 3); w = r.uniform(1.3, 2.9) * s; bad = k == 3 and bug > .02; g.line([(x0, y + (1.05 - .42 * k) * s), (x0 + w, y + (1.05 - .42 * k) * s)], mixc(C["amber"], C["red"], bug if bad else 0), .13 * s, a * .85, .3 * bad)
    if bug > .02 or off > 0:
        X, Y_ = x + (.2 + 3.4 * off) * s, y + (-.21 + .25 * off) * s; al = a * (1 - sm(.7, 1, off))
        for q in (-1, 1): [g.line([(X + .20 * u * s, Y_), (X + (.20 * u + .08 * math.sin(t * 14 + u)) * s, Y_ + q * .36 * s)], C["red"], .05 * s, al) for u in (-1, 0, 1)]
        g.poly([(X + .36 * s * math.cos(q), Y_ + .23 * s * math.sin(q)) for q in np.linspace(0, 6.28, 20)], C["red"] * .85, al, .3); g.disc(X + .40 * s, Y_, .13 * s, C["red"] * .6, al)
    if lamp >= 0: g.disc(x + 2.05 * s, y - 1.35 * s, .30 * s, mixc(C["idle"] * 1.2, C["gold"], lamp), a, 1.5 * lamp); g.disc(x + 2.05 * s, y - 1.35 * s, .30 * s, C["edge"], a, 0, .04 * s)


class Code(Pic):
    """One program with a bug, then a whole exam of them."""
    base = dict(dim=.45, off=0., bug=1., lamp=0., many=0., solved=0.)
    def draw(self, g, v, t):
        z = v["many"]
        if z > .01:
            for i in range(35):
                c, r = i % 7, i // 7; f = float(np.clip(z * 1.6 - (abs(c - 3) + abs(r - 2)) / 5 * .6, 0, 1)); on = float(np.clip(v["solved"] * 1.3 - ((i * 13) % 35) / 35, 0, .12) / .12) * (i % 4 != 1); window(g, -5.94 + c * 1.98, 3.0 - r * 1.5, .355 * f + .001, t, i, 1. - on, on, f)
        if z < .99: window(g, 0, .0, 1.95 * (1 - .78 * z), t, 1, v["bug"], v["lamp"], 1 - z, v["off"])



class Dust(Pic):
    place = "station"; base = dict(dim=.35)
    def draw(self, g, v, t): pass


class SmartScene(Sc):
    sid, T = "s07", T
    def construct(self):
        self.at("hall"); b = Board(top=1., blur=.6, ranges=1., start=HAND); self.add(b, cite(ARENA)); q = plate("the smartest?", 2.6, 2.8, 84, GOLD, GOLD); self.on("a1", "smartest", d=-.3); self.play(FadeIn(q), run_time=.3); self.on("a1", "says", d=-.5); self.play(FadeOut(q), run_time=.25); w = plate("the likeliest to be picked", 2.2, 2.95, 54, INK); self.on("a1", "people", d=-.1); self.play(FadeIn(w), run_time=.35); self.on("a1", "if", d=-.3); k = Alike(); w2 = VGroup(label("if all were equally long", 0, 3.2, 48, WARM), label("and laid out alike", 0, 2.5, 48, WARM)).set_z_index(6); self.show(k, w2); self.play(k.to("even", 1), run_time=1.6)
        self.until(T["b1"] - .2); m = Speech(); self.show(m); self.on("b1", "nobody", d=-.2); self.wait(.8); self.play(m.to("glad", 1), run_time=1.8)
        self.on("b1", "2024", d=-.4); m = Check(); w = plate("experts look up the facts", 0, 3.2, 48, INK, BRASS); self.show(m, w)
        self.on("b1", "agreed", d=-.7); m = Agree(); c = cite("Chiang et al. 2024, Table 3: GPT-4 Turbo against Llama 2 13B and GPT-3.5 Turbo"); w = says("crowd and expert", -6.6, 2.8, 58, INK); w2 = says("two experts", -6.6, -.95, 58, INK); self.show(m, c, w, w2); self.play(m.to("a", 1), run_time=1.5, rate_func=linear); n1 = says("73 to 83 in 100", 6.6, 2.8, 58, GOLD, right=True); self.play(FadeIn(n1), run_time=.3)
        self.until(T["b2"] + .3); self.play(m.to("b", 1), run_time=1.5, rate_func=linear); n2 = says("79 to 90 in 100", 6.6, -.95, 58, GOLD, right=True); self.play(FadeIn(n2), run_time=.3)
        # ---- the train again
        self.until(T["c1"] - .2); m = Dust(); n, p = neat(-3.45, -.1), plain(3.45, -.1); self.show(m, n, p, tag()); self.on("c1", "rather", d=-.3); g_ = SurroundingRectangle(n[0][1], color=GOLD, buff=.03, corner_radius=.18, stroke_width=11).set_z_index(6); self.play(Create(g_), run_time=.5); self.on("c1", "however", d=-.3); s = Station(); self.show(s); self.play(s.to("come_", 1), s.to("m", 10), run_time=self.left("c1", "quarter", d=0.), rate_func=linear); w = plate("12:15", -2.2, 2.58, 98, GOLD, GOLD); self.play(FadeIn(w, scale=1.15), run_time=.3)
        # ---- a program needs no vote
        self.until(T["d1"] - .2); m = Code(); self.show(m); self.on("d1", "repairs", d=-.1); self.play(m.to("off", 1), run_time=1.2); self.play(m.to("bug", 0), run_time=.4); m.set(off=0.); self.on("d1", "works", d=-.2); self.play(m.to("lamp", 1), run_time=.4); self.on("d1", "whole", d=-.4); self.play(m.to("many", 1), run_time=1.4); self.play(m.to("solved", 1), run_time=max(1., T["d1"] + 13.5 - self.renderer.time), rate_func=linear)
        self.until(T["d1"] + 13.8); endcard(self, "The Rise and Fall of SWE-bench", END)
