"""14.4, scene 6: three frogs that jump equally high, on three ladders."""
from kit import *

T = dict(a1=0.5, b1=14.9, c1=25.1, d1=39.1, e1=53.9)
END = 63.3
MUSIC = [(0, .35), (9, .6), (16, .35), (55, .5)]
LX, GAP, FOOT, TOP = (-7.6, 0., 7.6), (1.0, 1.7, 2.5), -1.0, 8.2          # where the ladders stand, how far apart their rungs are
BEAT, HOP = 1.45, (1.2, 1.35, 1.75, 1.25, 1.15, 1.5, 1.8, 1.2, 1.3, 1.2, 2.6, 1.25, 1.75, 1.3, 1.5, 1.2, 1.8, 1.3)   # each time, all three jump the same height; a frog gets up if that reaches its next rung
WHOS = ("proof", "medicine", "robot")
LEVEL = [[sum(h >= g for h in HOP[:n]) for n in range(len(HOP) + 1)] for g in GAP]
def _grove(c):
    r = np.random.default_rng(31); fade(c, 0, 5, 29, 21, [(0, "#D98A50", 1), (.35, "#F2AE6C", 1), (.66, "#FBCB8C", 1), (.82, "#FFEBBE", 1), (1, "#FFEBBE", 1)]); glow(c, -3.6, 2.5, 9, "#FFF6D8", .9)
    for x in range(-14, 15, 2): _leafclump_(c, r, x, -1.4, 2.6, r.uniform(1.6, 3.6), ("#C8A25C", "#A99A55", "#8C8F50"), 90); _leafclump_(c, r, x, -1.5, 2.6, r.uniform(.7, 1.6), ("#6F8A48", "#587A44", "#86984E"), 80)
    fade(c, 0, -2.6, 29, 2.4, [(0, "#EDC27E", 1), (.3, "#C9B06C", 1), (1, "#7F9A62", 1)]); fillbez(c, [(-15, -2.3), (-11, -1.8), (-8, -1.6), (-4, -1.9), (0, -1.5), (4, -1.9), (8, -1.6), (11, -1.8), (15, -2.3), (15, -4), (15, -7), (0, -7), (-15, -7), (-15, -4), (-15, -2.3)], "#5C7D40")
    for x in LX:
        fillbez(c, [(x - 3.0, -2.3), (x - 2.1, -1.6), (x - 1.9, .5), (x - 1.8, 3), (x - 1.7, 7), (x - 1.7, 10), (x - 1.8, 16), (x, 16), (x + 1.8, 16), (x + 1.7, 10), (x + 1.7, 7), (x + 1.8, 3), (x + 1.9, .5), (x + 2.1, -1.6), (x + 3.0, -2.3), (x, -2.1), (x - 3.0, -2.3)], "#76503A"); rect(c, x + 1.35, 6.6, .7, 16.6, "#5A3A2C", .7)
        for _ in range(110): X, Y = x + r.uniform(-1.6, 1.6), r.uniform(-1.6, 13); line(c, [(X, Y), (X + r.uniform(-.12, .12), Y + .4), (X + r.uniform(-.2, .2), Y + r.uniform(.6, 1.4))], r.uniform(.03, .09), ("#946A4A", "#3F2820", "#87603F")[r.integers(3)], .55)
    for _ in range(420): x = r.uniform(-14, 14); y = -1.75 - 2.4 * r.random(); line(c, [(x, y), (x + r.uniform(-.1, .1), y + r.uniform(.2, .45))], .055, ("#7F9A4C", "#4E6F36", "#A9A858")[r.integers(3)], .9)
    for i in range(520): x = r.uniform(-14.5, 14.5); y = 13.0 + r.normal(0, .7) + (2.2 * (1 - i / 200) if i < 200 else 0); disc(c, x, y, r.uniform(.25, .7), ("#6E8A3E", "#8D9A4C", "#566F38", "#A9AE58")[r.integers(4)], .8)
def _leafclump_(c, r, x, y, w, h, cols, n):
    for _ in range(n): u, v = r.normal(0, .42), r.random(); disc(c, x + u * w, y + v * h * (1 - min(1, abs(u)) ** 2 * .7), r.uniform(.10, .26), mix(cols[r.integers(len(cols))], "#FFD79A", r.uniform(0, .30) * v), .85)


class Three(Film):
    T, END, sid = T, END, "s06_three"
    TEXTS = {"r4": ("within a day", 60, CREAM), "yrs": ("for years", 60, CREAM), "same": ("the same jump", 92, "#3A2A20"), "gap": ("other gaps", 92, "#3A2A20"), "p1": ("1,000 processors", 64, "#3A2A20"), "p2": ("for about an hour", 54, CREAM), "m1": ("hundreds of patients", 64, "#3A2A20"), "m2": ("for a year each", 54, CREAM), "t1": ("after every try", 64, "#3A2A20"),
             "c1": ("Progress is fastest", 78, CREAM), "c2": ("where checking is cheap.", 78, LAMP), "wei": ("the idea: Jason Wei, 2025, “verifier’s rule”", 30, SOFT), "pr": ("something to practise against", 58, "#3A2A20"), "alpha": ("AlphaFold", 64, "#3A2A20"), "dec": ("decades of measuring", 62, "#3A2A20"), "asrc": ("Jumper et al. 2021", 30, SOFT), "psrc": ("Sutherland, in IEEE Spectrum", 30, SOFT), "msrc": ("trial register, NCT07687459", 30, SOFT), "tsrc": ("Guo et al. 2026, section 3.3", 30, SOFT)}
    def cues(self):
        t = self.t; self.k = dict(med=t("a1", "medicine", d=-.4), rob=self.T["a1"] + 5.2, pull=t("a1", "is", d=-.5), jump=t("b1", "jump", d=-.4), rungs=t("b1", "rungs", d=-.5), pat=t("c1", "medicine", d=-.7), toy=t("c1", "with", 2, d=-.4), every=t("c1", "every", 2, d=-.2), idea=t("d1", "progress", d=-.4), cheap=t("d1", "where", d=-.1), twice=t("d1", "counts", d=-.6), prac=t("d1", "something", d=-.2), alf=self.T["e1"] - .3, dec=t("e1", "decades", d=-.4))
    def on_willow(self, c, s, who, i, key, t0):
        m = self.m; x, y, z = 1.3, RY[i] + .65, 1.0 + .015 * (s - t0); u = clip((s - t0 - .25) / .8) if i == 3 else 1
        with view(c, x, y, z): willow(m, c, s, x, y, z, self.w, [1] * 6, sk=.85); frog(c, 0, lerp(RY[i - 1], RY[i], u) + .04 + .9 * sin(PI * u) * (u < 1), .88, who, s, .55 * croak(s) * (u >= 1), jump=1 if 0 < u < 1 else 0)
        if key: self.plate(c, key, -3.9, 3.0, ease(t0 + .8, t0 + 1.2, s))
    def a0(self, c, s): self.on_willow(c, s, "proof", 3, "r4", 0)
    def a2(self, c, s): self.on_willow(c, s, "robot", 1, None, self.k["rob"])
    def a1(self, c, s):
        m, t0 = self.m, self.k["med"]
        with view(c, 0, -.9, 1.22 + .015 * (s - t0)): pond(m, c, s, trunk=0); dusk(c, .6 + .4 * sin(2.2 * (s - t0)) ** 2); field(c, s); pad(c, 0, -2.95, 2.0, turn=2.5); frog(c, 0, -2.90, 1.15, "medicine", s, .35 * croak(s), look=.4 * sin(s))
        self.plate(c, "yrs", 0, 3.0, ease(t0 + .5, t0 + .9, s))
    def grove(self, c, s):
        m, k = self.m, self.k; o = k["pull"]; q = max(0, s - o); n = int(min(q // BEAT, len(HOP) - 1)); u = clip((q - n * BEAT) / .78); h = HOP[n]
        x, y, z = path(s, (o, LX[0], .6, 1.35), (o + 1.6, 0, 4.38, .655)); z += .001 * q; gold = ease(k["rungs"], k["rungs"] + .5, s); same = self.during(s, k["jump"], k["rungs"] - .1)
        with view(c, x, y, z):
            c.save(); c.translate(-13.5, 14); c.scale(1 / m.px, -1 / m.px); c.set_source_surface(_big_(m), 0, 0); c.paint(); c.restore()
            for i in range(26): U_ = U[240 + i]; X = lerp(-13, 13, (i + U_[0]) / 26); L = 1.2 + 2.6 * U_[1]; pts = [(X + .12 * L * sin(.7 * s + X) * (j / 8) ** 1.6, 12.8 - L * j / 8) for j in range(9)]; line(c, pts, .06, "#5E6F34"); [line(c, [(a, b), (a + d * .2, b - .36)], .12, mix("#6E8A3E", "#B5B45E", U_[3])) for a, b in pts[1:] for d in (-1, 1)]
            for i, X in enumerate(LX):
                g = GAP[i]; ys = [FOOT + g * j for j in range(int((TOP - FOOT) / g) + 1)]; ladder(c, X, -1.9, TOP + 1.1, ys, 2.5); L = min(LEVEL[i][n], len(ys) - 1); y0 = ys[L]; land = h >= g and L < len(ys) - 1; top = L == len(ys) - 1
                if gold > .01: a, b = ys[max(0, min(L, len(ys) - 2))], ys[min(L, len(ys) - 2) + 1]; p = gold * (.75 + .25 * sin(4 * s)); box(c, X - 2.05, (a + b) / 2, .50, g - .06, .1, "#FFC918", 1.3 * p, "#7A3E16", .08); glow(c, X - 2.05, (a + b) / 2, 1.4, GOLDEN, .5 * p); [line(c, [(X - 2.35, yy), (X - 1.2, yy)], .11, "#FFC918", 1.3 * p) for yy in (a, b)]
                if top: Y, jm = y0, 0
                elif land: Y = y0 + (h * sin(PI * u) if u < .5 else lerp(h, g, ease(.5, 1, u))); jm = 0 < u < 1
                else: Y = y0 + h * sin(PI * u); jm = 0 < u < 1
                if same > .01: line(c, [(X + 2.25, y0), (X + 2.25, y0 + h)], .30, "#FFFFFF", same); [line(c, [(X + 1.80, yy), (X + 2.70, yy)], .24, "#FFFFFF", same) for yy in (y0, y0 + h)]
                frog(c, X, Y + .05, .86, WHOS[i], s, .7 * croak(s) * top, jump=1. if jm else 0., look=0, up=.5, smile=1 if land or top else .4)
        enamel(c, self.w["same"], 0, 3.3, .62, same); enamel(c, self.w["gap"], 0, 3.3, .62, gold)
    def shed(self, c, s):
        m = self.m; o = self.T["c1"] - .35; q = s - o
        with view(c, 0, 0, 1.02 + .008 * q):
            pond(m, c, s, trunk=0); dusk(c, .75); box(c, -1.4, -.75, 10.9, 6.3, .15, "#5A3A2C"); box(c, -1.4, -.75, 10.5, 5.9, .10, "#2E211C"); poly(c, [(-7.6, 2.2), (-1.4, 3.9), (4.8, 2.2), (4.3, 1.9), (-7.1, 1.9)], "#8A5A34")
            for r in range(25):
                for j in range(40): on = ease(0, .5, q - .3 - 1.1 * U[(r * 40 + j) % 900, 0]) * (.62 + .38 * (sin(9 * s + 40 * U[(r * 40 + j) % 900, 1]) > -.2)); rect(c, -6.42 + .2575 * j, 1.92 - .222 * r, .19, .15, mix("#4A372C", "#FFD884", on))
            toad(c, 5.5, -3.0, .80, s, look=-.8, nod=.7 * max(0, sin(5 * s))); glow(c, 5.5, 1.2, 1.9, "#FFE9B0", .7); disc(c, 5.5, 1.2, 1.12, "#8A5A34"); disc(c, 5.5, 1.2, .98, "#FFF6DE"); [line(c, [(5.5 + .82 * sin(PI * j / 6), 1.2 + .82 * cos(PI * j / 6)), (5.5 + .92 * sin(PI * j / 6), 1.2 + .92 * cos(PI * j / 6))], .05, "#6B4A3A") for j in range(12)]; w = 2 * PI * ease(.5, 5.0, q); poly(c, [(5.5, 1.2)] + [(5.5 + .75 * sin(w * j / 30), 1.2 + .75 * cos(w * j / 30)) for j in range(31)], LAMP, .8); line(c, [(5.5, 1.2), (5.5 + .75 * sin(w), 1.2 + .75 * cos(w))], .09, "#5A2E1E"); line(c, [(5.5, 1.2), (5.5 + .45 * sin(1 + w / 12), 1.2 + .45 * cos(1 + w / 12))], .11, "#5A2E1E")
        enamel(c, self.w["p1"], -1.4, 3.2, .92, ease(o + .6, o + .9, s)); self.plate(c, "p2", -1.4, -2.75, ease(self.T["c1"] + 3.0, self.T["c1"] + 3.3, s), .85)
    def year(self, c, s):
        m = self.m; o = self.k["pat"]; q = s - o; day = q * 2.6; f = day % 1; light = .10 + .75 * (.5 + .5 * cos(2 * PI * f))
        with view(c, 0, 0, 1.03 + .008 * q):
            pond(m, c, s, trunk=0); dusk(c, light); a = PI * (1 - f); glow(c, 7 * cos(a), .9 + 2.6 * sin(a), 1.5, "#FFF3C0", sin(PI * f)); disc(c, 7 * cos(a), .9 + 2.6 * sin(a), .42, "#FFF6D8", sin(PI * f)); strands(c, s, long=.5, mid=.6, seed=2, dark=.3 * light); field(c, s); pad(c, 0, -2.95, 2.0, turn=2.5); frog(c, 0, -2.90, 1.15, "medicine", s, 0, look=.9 * cos(a), up=.4)
        enamel(c, self.w["m1"], 0, 3.2, .92, ease(o + .4, o + .7, s)); self.plate(c, "m2", 0, 2.05, ease(o + 1.6, o + 1.9, s), .9)
    def back(self, c, s):
        m = self.m; o = self.k["toy"]; q = s - o; P = 2.3; u = (q % P) / P; x = lerp(4.9, 2.7, ease(.05, .35, u)) + 2.2 * ease(.72, .98, u); has = .30 < u < .62; go = ease(.36, .60, u)
        with view(c, .5, -.45, 1.10 + .008 * q):
            bank(m, c, s, .35); walker(c, -3.3, -2.95, .98, s, (1.35, 1.35 + .1 * sin(3 * s)), .9); chest(c, .6, -2.75, 1.0, 1.0, 0.); dx, dy = (lerp(1.6, -.95, go), lerp(-2.6, -.60, go) + .5 * sin(PI * go)) if u > .30 else (1.6, -2.75)
            if u > .97: dx, dy = 1.6, -2.75
            hand = ((dx + .2 - x) / .98, (dy + .3 + .75) / .98) if has else (-.8, -1.4); b = .55 * ease(.22, .32, u) * (1 - ease(.36, .46, u)); reach = np.clip(hand[0], -2.4, .8), np.clip(hand[1], -2.0, .6)
            [(box(c, x + z_ * .30, -3.45, .46, 1.0, .12, "#5E7A3A"), box(c, x + z_ * .30 - .10, -3.9, .70, .28, .12, "#4A6230")) for z_ in (-1, 1)]; person(c, x, -.75 - b, .98, KEEPER, s, hands=(reach, (.75, -1.45)), look=-.9, smile=.3); duck(c, dx, dy, .66, 0)
        enamel(c, self.w["t1"], 0, 3.2, .92, ease(self.k["every"], self.k["every"] + .3, s))
    def thought(self, c, s):
        m, k = self.m, self.k; o = self.T["d1"] - .35; q = s - o
        with view(c, 0, -.1 + .1 * ease(0, 6, q), 1.12 - .008 * q):
            pond(m, c, s, trunk=0); dusk(c, .35); dragonflies(c, s); 
            for i, X in enumerate((-4.4, 0, 4.4)): P = (.8, 2.2, 3.4)[i]; u = (q % P) / .7; j = 0 < u < 1; Y = -3.35 + (.75 * sin(PI * clip(u)) if j else 0); pad(c, X, -3.40, 1.8, turn=1.7 * i); frog(c, X, Y, .98, WHOS[i], s, jump=1 if j else 0, up=.5)
        headline(c, self.w["c1"], 0, 2.85, ease(k["idea"], k["idea"] + .3, s), .95); headline(c, self.w["c2"], 0, 1.80, ease(k["cheap"], k["cheap"] + .3, s), .95)
    def practise(self, c, s):
        """A model jumps, the toad answers at once, and the jumps get better."""
        m, k = self.m, self.k; o = k["twice"]; q = max(0, s - o - .2); P = .62; n = int(q // P); u = (q % P) / P; hit = lambda i: i > 11 or i in (3, 6, 7, 9, 10); high = lambda i: 1.62 if hit(i) else .8
        with view(c, 0, -.1, 1.04 + .006 * q):
            bank(m, c, s, .35); line(c, [(-4.6, -2.9), (-4.6, -.35)], .14, "#8A5A34"); line(c, [(-1.4, -2.9), (-1.4, -.35)], .14, "#8A5A34"); line(c, [(-4.75, -1.3), (-1.25, -1.3)], .13, "#E8C48A"); frog(c, -3.0, -2.95 + high(n) * sin(PI * clip(u * 1.15)), .86, "plain", s, jump=1 if .02 < u < .85 else 0, up=.5)
            ok = hit(n); toad(c, 3.0, -3.0, 1.12, s, look=-.8 * ok, nod=ok * max(0, sin(2 * PI * u)), shake=(not ok) * sin(4 * PI * u), pleased=ok)
        off = max(0, n - 11 + ease(.05, .35, u))
        for i in range(max(0, n - 11), n + 1):
            e = 1 if i < n else ease(.35, .6, u); e *= clip(1 + i - off); X = -5.9 + 1.18 * (i - off); Y = 1.86; disc(c, X, Y, .49 * e, "#F9EED2"); (tick(c, X - .03, Y - .03, .62, e, w=.17) if hit(i) else [line(c, [(X - .20 * z_, Y - .20), (X + .20 * z_, Y + .20)], .13, "#A8653A", e) for z_ in (-1, 1)])
        enamel(c, self.w["pr"], 0, 3.1, .95, ease(k["prac"], k["prac"] + .3, s))
    def alpha(self, c, s):
        m, k = self.m, self.k; o = k["alf"]; d = ease(k["dec"], k["dec"] + 1.6, s); x, y, z = path(s, (o, .2, RY[5] + 1.0, 1.25), (k["dec"] - .3, 0, RY[5] + .75, .86))
        with view(c, x, y, z):
            willow(m, c, s, x, y, z, self.w, [0] * 6, sk=.85, light=.35); frog(c, 0, RY[5] + .05, .9, "old", s, .35 * croak(s), look=.6 * sin(.9 * s)); enamel(c, self.w["alpha"], 0, RY[5] - .72, .85)
            i = 0
            for r in range(4):
                for j in range(12):
                    X = (j - 5.5) * 1.36 + .4 * (r % 2) - .2; Y = RY[5] + 3.3 - 1.45 * r
                    if abs(X) < (3.0 if r == 3 else 2.1) or abs(X) > 7.5 or (0 < X < 4.6 and 1 <= r <= 2): continue
                    e = ease(k["dec"] + .035 * i, k["dec"] + .4 + .035 * i, s); i += 1
                    if e > .02: disc(c, X, Y, .60 * e, "#FFF1CE", .92); c.new_path(); ink(c, "#A8703E", e); c.set_line_width(.05); c.arc(X, Y, .60 * e, 0, 7); c.stroke(); small(c, X, Y, .40 * e, .6 * s + 1.7 * i, i)
        enamel(c, self.w["dec"], 0, -2.72, .9, ease(k["dec"] + .8, k["dec"] + 1.1, s))
    def film(self, c, s):
        T, k = self.T, self.k; shots = [(0, self.a0), (k["med"], self.a1), (k["rob"], self.a2), (k["pull"], self.grove), (T["c1"] - .35, self.shed), (k["pat"], self.year), (k["toy"], self.back), (T["d1"] - .35, self.thought), (k["twice"], self.practise), (k["alf"], self.alpha)]
        i = max(j for j, (t, _) in enumerate(shots) if s >= t); a = ease(shots[i][0], shots[i][0] + .4, s)
        if i and a < .99: shots[i - 1][1](c, s)
        self.over(c, a if i else 1, lambda: shots[i][1](c, s)); self.tag(c, "ill"); D = self.during
        self.src(c, "psrc", D(s, T["c1"] + .3, k["pat"])); self.src(c, "msrc", D(s, k["pat"] + .3, k["toy"])); self.src(c, "tsrc", D(s, k["toy"] + .3, T["d1"] - .3)); self.src(c, "wei", D(s, T["d1"] + .1, k["alf"] - .1)); self.src(c, "asrc", ease(k["dec"], k["dec"] + .3, s))
def _big_(m):
    import kit
    return kit._big(m, "grove", _grove, -13.5, 13.5, -5, 14)
def small(c, x, y, k, t, i):
    """A protein drawn with few strokes; every i folds differently."""
    a, b = 1 + i % 3, 1 + (i // 3) % 3; pts = [(cos(a * u + .6 * i) * .8 * cos(.3 * t) + .35 * cos(5 * u + i), .8 * sin(b * u + i) + .25 * sin(5 * u)) for u in np.linspace(0, 5.6, 46)]
    with at(c, x, y, k): line(c, pts, .30, "#7A3E2A"); line(c, pts, .19, ("#D9774A", "#E3B25E", "#9AA852")[i % 3])
