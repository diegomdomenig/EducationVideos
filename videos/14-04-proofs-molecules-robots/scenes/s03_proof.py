"""14.4, scene 3: the proof climbs to the fourth rung, another climbs without the toad, and three fall."""
from kit import *

T = dict(a1=0.5, b1=9.9, c1=23.7, d1=41.4, e1=49.5, f1=61.4)
END = 75.7
MUSIC = [(0, .4), (10, .3), (43, .4), (62, .5)]
N = 73
PRIME = [n for n in range(2, N) if all(n % d for d in range(2, int(n ** .5) + 1))]
# the picture of the points: a patch of the triangular grid, neighbours exactly one stick apart (not the proof's own set of points)
_g = [(i + j / 2, j * 3 ** .5 / 2) for i in range(-9, 10) for j in range(-5, 6)]; DOTS = np.array([p for p in _g if abs(p[0]) < 5.1 and abs(p[1]) < 1.9]); ST = [(i, j) for i in range(len(DOTS)) for j in range(i) if abs(np.hypot(*(DOTS[i] - DOTS[j])) - 1) < 1e-6]


class Proof(Film):
    T, END, sid = T, END, "s03_proof"
    TEXTS = {"1859": ("1859", 100, "#3A2A20"), "guess": ("How evenly are the primes spread?", 50, "#3A2A20"), "who": ("Alpöge and Claude (Anthropic)", 50, "#3A2A20"), "b_src": ("released 20 November 2026", 30, SOFT), "dis1": ("This series is made", 62, CREAM), "dis2": ("with an Anthropic model, too", 62, CREAM),
             "17": ("17 million lines", 76, "#3A2A20"), "lean": ("Lean", 76, "#3A2A20"), "full": ("“full confidence”", 66, CREAM), "c1src": ("Banks 2026", 30, SOFT), "c2src": ("Lean FRO and Mathlib Initiative, 21 November 2026", 30, SOFT), "dozens": ("dozens of others", 66, CREAM),
             "nofind": ("not found, end of 2026", 46, CREAM), "why": ("why?", 80, LAMP), "nine": ("OpenAI model + nine mathematicians", 50, "#3A2A20"), "e_src": ("Alon et al. 2026; OpenAI, 20 May 2026", 30, SOFT), "722": ("722 manuscripts", 66, "#3A2A20"), "three": ("3 taken back", 66, "#3A2A20"), "f_src": ("OpenAI, October 2026; Retraction Watch", 30, SOFT)} | {f"p{p}": (str(p), 46, CREAM) for p in PRIME}
    def cues(self):
        t = self.t; self.k = dict(primes=t("a1", "how", d=-.2), ever=t("a1", "people"), rel=t("b1", "released", d=-.2), say=t("b1", "should", d=-.4), mil=t("c1", "17", d=-.3), lean=t("c1", "but", d=-.2), toad=t("c1", "computer"), day=t("c1", "within", d=-.4), full=t("c1", "full", d=-.2), doz=t("c1", "dozens", d=-.6), look=t("d1", "when", d=-.2), jour=t("d1", "find", d=-.2), why=t("d1", "mathematicians", d=-.2),
                      may=t("e1", "in", d=-.3), nine=t("e1", "and", d=-.2), chk=t("e1", "checked"), oct=t("f1", "in", d=-.4), took=t("f1", "took", d=-.4), wrong=t("f1", "wrong", d=-.2), other=t("f1", "other", d=-.1), shoulders=t("f1", "shoulders", d=.2))
    # ------------------------------------------------ the primes, on reeds
    def primes(self, c, s):
        m, k = self.m, self.k; cx = -5.4 + 1.02 * max(0, s - 1.5) + .35 * s
        with view(c, 0, .1, 1.05): pond(m, c, s, trunk=0); strands(c, s, long=.55, mid=.7)
        light = ease(k["primes"] - .5, k["primes"] + 1.0, s); dusk(c, .75 * light); on = ease(k["primes"], k["primes"] + .8, s)
        for n in range(1, N):
            X = (n - 6) * .62 - (cx + 5.4)
            if abs(X) > 7.6: continue
            p = n in PRIME; h = -.75 + .10 * sin(1.7 * n) + (.42 if p else 0); sw = .05 * sin(1.1 * s + n); line(c, [(X, -4.2), (X + sw / 2, -2.4), (X + sw, h)], .085, "#8A8A48" if p else "#5F6F3A"); box(c, X + sw, h - .02, .17, .62, .08, "#8A5630" if p else "#5E3E28")
            if p: b = on * (.8 + .2 * sin(3 * s + n)); glow(c, X + sw, h + .55, .85, "#FFE38A", b); disc(c, X + sw, h + .52, .10, "#FFFBE0", b); self.w[f"p{n}"].draw(c, X + sw, h + 1.12 + (.0 if n - 1 not in PRIME and n - 2 not in PRIME else .52 * (PRIME.index(n) % 2)), .86, on)
        q = ease(.15, .5, s); enamel(c, self.w["1859"], -4.6, 2.75, 1, q); enamel(c, self.w["guess"], -2.5, 2.75, .74, ease(k["primes"], k["primes"] + .4, s), side=-1)
    # ------------------------------------------------ the frog on the second rung lets its paper out
    def released(self, c, s):
        m, k, b = self.m, self.k, self.T["b1"]; x, y, z = path(s, (b, 1.4, RY[1] + .4, 1.0), (k["rel"] - .2, 1.5, RY[1] + .05, 1.05), (k["say"] - .1, 0, RY[1] + 1.0, 2.0)); z += .01 * (s - b)
        r = ease(k["rel"], k["rel"] + 3.2, s); hop = clip((s - k["rel"] + .1) / .8); y0 = lerp(RY[0], RY[1], hop) + .8 * sin(PI * hop) * (hop < 1); say = ease(k["say"], k["say"] + .5, s)
        with view(c, x, y, z):
            willow(m, c, s, x, y, z, self.w, [1 - say, 1 - say, 0, 0, 0, 0], sk=.85)
            r > .01 and hop >= 1 and roll(c, 0, RY[1] + .45 - 4.2 * r / 2 * 1.6, 1.3, 4.2 * r * 1.6, -3.4 * (s - k["rel"]), 1)
            frog(c, 0, y0 + .04, .92, "proof", s, .35 * croak(s) * (1 - r) * ease(b, b + .5, s), look=.0, up=.0, jump=1 if 0 < hop < 1 else 0, hold=(.42, .62) if r > .01 else None)
        enamel(c, self.w["who"], 0, 3.25, .95, ease(b + 1.2, b + 1.6, s) * (1 - say))
        q = ease(k["say"] + .6, k["say"] + 1.0, s); self.plate(c, "dis1", 0, -1.55, q); self.plate(c, "dis2", 0, -2.62, q)
    # ------------------------------------------------ the toad reads
    def reading(self, c, s):
        m, k, t0 = self.m, self.k, self.T["c1"]; z = 1 + .03 * ease(k["toad"], k["toad"] + 3, s); run = 6.5 * (s - t0) * lerp(1, .45, ease(k["lean"], k["lean"] + 1, s)); le = ease(k["lean"], k["lean"] + .8, s)
        with view(c, 0, 0, z):
            bank(m, c, s); roll(c, -3.0, .25, 4.6, 9.4, run, 1, ticks=.92 * ease(k["toad"] - .3, k["toad"] + 1.8, s)); 
            for X, Y in ((-3.0, -3.85),): box(c, X, Y, 5.6, .9, .4, "#7A4A2A"); box(c, X, Y + .15, 5.6, .45, .2, "#9A6540")
            toad(c, lerp(8.8, 3.1, le), -3.0, 1.22, s, look=-.9 * le, down=.4 * (sin(6 * s) > 0) * le, nod=.6 * max(0, sin(5 * s)) * ease(k["toad"], k["toad"] + .4, s))
        enamel(c, self.w["17"], 3.25, 2.55, .84, ease(k["mil"], k["mil"] + .3, s) * (1 - le)); enamel(c, self.w["lean"], 3.1, 2.55, 1, ease(k["lean"] + .5, k["lean"] + .9, s))
    def many(self, c, s):
        m, k = self.m, self.k; d = ease(k["doz"], k["doz"] + 1.2, s)
        with view(c, 0, lerp(-.15, 0, d), lerp(1.62, 1.0, d)):
            bank(m, c, s, 1.75)
            for r in range(3):
                for j in range(9):
                    X, Y, K = (j - 4) * 1.72 + .8 * (r % 2), .55 - 1.55 * r, .34 + .09 * r; first = r == 1 and j in (3, 4); on = 1 if first else ease(k["doz"] + .5 * U[20 + 9 * r + j, 0], k["doz"] + .4 + .5 * U[20 + 9 * r + j, 0], s)
                    if abs(X) < 7.9 and on > .01: roll(c, X - .52 * K / .4, Y + .75, .62 * K / .4, 1.5 * on, 1.6 * s + 3 * j, on, seed=17 * j + r, ticks=1); toad(c, X + .35, Y - .25, K * on, s + j, look=-.8, nod=max(0, sin(3 * s + 2 * j + r)), a=1)
        self.plate(c, "full", 0, 2.9, self.during(s, k["full"], k["doz"] - .05)); self.plate(c, "dozens", 0, 2.9, ease(k["doz"] + .25, k["doz"] + .6, s))
    # ------------------------------------------------ rung four
    def fourth(self, c, s):
        m, k, t0 = self.m, self.k, self.T["d1"]; x, y, z = path(s, (t0, 1.1, RY[3] + .35, .97), (k["jour"] - .5, 1.1, RY[4] + .1, 1.0), (k["why"] - .2, .7, RY[4] + .1, 1.0)); z += .008 * (s - t0); u = clip((s - t0 - .2) / .8)
        with view(c, x, y, z):
            willow(m, c, s, x, y, z, self.w, [1] * 5 + [0], sk=.85); j = ease(k["jour"], k["jour"] + .4, s) * (1 - ease(k["why"], k["why"] + .3, s))
            frog(c, 0, lerp(RY[2], RY[3], u) + .04 + .9 * sin(PI * u) * (u < 1), .85, "proof", s, .3 * max(0, sin(2 * s)) * (u >= 1), jump=1 if 0 < u < 1 else 0, up=.8 * ease(k["look"], k["look"] + .4, s))
            [person(c, X, RY[4] + 1.22, .44, MATHS[w], s, look=.3 - .6 * q, nod=.8 * sin(1.4 * s + 2 * q)) for q, (X, w) in enumerate(((-4.45, 6), (-2.9, 2)))]
            for q in range(2): e = ease(k["why"] + .3 + .4 * q, k["why"] + .7 + .4 * q, s); headline(c, self.w["why"], (-4.72, -2.36)[q], RY[4] + (2.62, 2.98)[q] + .05 * sin(2 * s + q), e, .68)
        self.plate(c, "nofind", 6.8, 3.3, j, .9, 1)
    # ------------------------------------------------ points in the plane, nine readers
    def points(self, c, s):
        m, k = self.m, self.k; t0 = k["may"]; g = ease(k["nine"] - .3, k["nine"] + .9, s)
        with view(c, 0, 0, 1.12): pond(m, c, s, trunk=0)
        dusk(c, .55); c.save(); c.translate(0, lerp(.1, .42, g)); c.scale(1.22 - .10 * g, 1.22 - .10 * g); u = (s - t0) / 3.6
        for n, (i, j) in enumerate(ST):
            f = clip(12 * (u - .92 * n / len(ST)))
            if f > 0: a, b = DOTS[i], DOTS[j]; line(c, [a, a + (b - a) * f], .055, "#FFE0A0", .75 + .2 * sin(2 * s + n))
        for i, p in enumerate(DOTS): r = ease(.6 * i / len(DOTS), .6 * i / len(DOTS) + .3, s - t0 + .2); glow(c, *p, .34 * r, "#FFD98A", .9); disc(c, *p, .115 * r, "#FFF6D8")
        c.restore()
        for i in range(9): e = ease(k["nine"] + .13 * i, k["nine"] + .13 * i + .5, s); person(c, (i - 4) * 1.55, -3.05 - 2.6 * (1 - e) + .12 * (i % 2), .82, MATHS[i], s, look=.8 * (1 - i / 4), nod=-.8 + .6 * max(0, sin(3 * s + i)) * (s > k["chk"]))
        enamel(c, self.w["nine"], 0, 3.30, .9, ease(k["nine"] + .9, k["nine"] + 1.3, s))
    # ------------------------------------------------ 722 paper boats, and a tower that falls
    def boats(self, m, c, s, n):
        def one(q): poly(q, [(-.5, .0), (.5, .0), (.32, -.26), (-.32, -.26)], "#FFF8E4"); poly(q, [(-.26, .02), (0, .46), (.26, .02)], "#F1E2BE"); poly(q, [(0, .46), (.26, .02), (0, .02)], "#D9C49A"); line(q, [(-.5, 0), (.5, 0)], .03, "#B59A6E")
        sp = still(m, "boat", one, .16); W, H = sp.get_width() / m.px, sp.get_height() / m.px
        for i in range(n):                                  # 38 x 19 = 722
            r, j = divmod(i, 38); d = (r / 18) ** 1.25; K = lerp(.26, .78, d); Y = lerp(.50, -4.0, d); X = (j - 18.5 + .5 * (r % 2) + .3 * U[i % 900, 0]) * lerp(.41, .72, d) + .12 * sin(.6 * s + r)
            if abs(X) < 7.6: c.save(); c.translate(X, Y + .03 * sin(1.7 * s + 7 * U[i % 900, 1])); c.scale(K, K); c.rotate(.08 * sin(1.3 * s + i)); c.translate(-W / 2, H / 2); c.scale(1 / m.px, -1 / m.px); c.set_source_surface(sp, 0, 0); c.paint(); c.restore()
    def fall(self, c, s):
        m, k = self.m, self.k; o = k["oct"]; z = 1 + .04 * ease(o, o + 4, s); near = ease(k["took"], k["took"] + .9, s)
        with view(c, 0, .2 * near, z):
            pond(m, c, s, trunk=0); strands(c, s, long=.5, mid=.8, seed=4); self.boats(m, c, s, int(722 * clip((s - o - .3) / 2.2)))
            if near > .01:
                f = s - k["shoulders"]; pad(c, 0, -3.05, 2.3, near, turn=1.1); w = ease(k["wrong"], k["wrong"] + .4, s); wob = .05 * sin(5 * s) * w
                for i in (2, 1):
                    dx = (0, -1, 1)[i]; X0, Y0 = wob * i * 3, -2.95 + 2.0 * i; g = max(0, f - .12 * (2 - i))
                    X, Y = X0 + dx * 4.6 * min(g, .75) , Y0 + 3.0 * g - 9.5 * g * g; hit = -2.2 - .5 * (i == 2)
                    if Y > hit or g == 0: frog(c, X, max(Y, hit) + 3.5 * (1 - near), .86, ("proof", "plain", "plain")[i], s + i, .28 * croak(s), smile=1 - 1.6 * w, jump=1 if g > .05 else 0, gasp=ease(0, .15, f), lean=-dx * 1.3 * min(g, .8) + wob)
                    else: tt = g - (3 + (9 + 38 * (Y0 - hit)) ** .5) / 19; splash(c, X0 + dx * 3.4, hit, tt, 1.3); pk = ease(.5, .9, tt); pk > .01 and (c.save(), c.rectangle(-9, hit + .05, 18, 5), c.clip(), frog(c, X0 + dx * 3.4, hit - 1.45 + .15 * pk + .03 * sin(2 * s), .86, "plain", s + i, smile=-.3, look=-dx), c.restore())
                frog(c, 0, -2.95 + 3.5 * (1 - near), .92, "plain", s, smile=1 - 1.7 * w, hold=(.55, .72), look=0, up=-.6 * w)
                with at(c, 0, -2.10 + 3.5 * (1 - near), .92): poly(c, [(-.85, -.55), (.85, -.55), (.85, .62), (-.85, .62)], "#FFFDF0"); [line(c, [(-.65, .42 - .22 * q), (.62 - .2 * (q % 2), .42 - .22 * q)], .05, "#8A6A54") for q in (0, 1, 3, 4)]; line(c, [(-.65, -.02), (-.25, -.02)], .05, "#8A6A54"); line(c, [(.32, -.02), (.65, -.02)], .05, "#8A6A54"); w > 0 and glow(c, .03, -.02, .7 * w, RED, .6); line(c, [(-.15, -.02), (.21, -.02)], .07 + .09 * w, mix("#8A6A54", RED, w))
        enamel(c, self.w["722"], 0, 3.05, 1, self.during(s, o + 1.0, k["took"])); enamel(c, self.w["three"], -4.35, 3.0, .8, ease(k["took"] + .3, k["took"] + .7, s))
    def climb(self, c, s):
        """Past the sleeping toad without stopping."""
        m = self.m; t0 = self.T["e1"]; x, y, z = 1.1, RY[2] + .9 + .25 * (s - t0), 1.0; u = clip((s - t0 - .3) / 1.1)
        with view(c, x, y, z): willow(m, c, s, x, y, z, self.w, [1] * 5 + [0], sk=.85); toad(c, -3.5, RY[2] + .02, .52, .5, look=0, glasses=1); frog(c, 0, lerp(RY[1], RY[3], u) + 1.2 * sin(PI * u) * (u < 1), .85, "plain", s, jump=1 if 0 < u < 1 else 0)
    def film(self, c, s):
        T, k = self.T, self.k; x = .35
        shots = [(0, self.primes), (T["b1"] - .35, self.released), (T["c1"] - .35, self.reading), (k["day"], self.many), (T["d1"] - .35, self.fourth), (T["e1"] - .35, self.climb), (k["may"], self.points), (T["f1"] - .35, self.tower), (k["oct"], self.fall)]
        i = max(j for j, (t, _) in enumerate(shots) if s >= t); a = ease(shots[i][0], shots[i][0] + x, s)
        if i and a < .99: shots[i - 1][1](c, s)
        self.over(c, a if i else 1, lambda: shots[i][1](c, s))
        self.tag(c, "ill"); D = self.during; end = self.END + 1
        self.src(c, "b_src", D(s, k["rel"], k["say"])); self.src(c, "c1src", D(s, k["mil"], k["day"])); self.src(c, "c2src", D(s, k["day"] + .3, T["d1"] - .2)); self.src(c, "e_src", D(s, k["may"] + .3, T["f1"] - .2)); self.src(c, "f_src", D(s, k["oct"] + .3, end))
    def tower(self, c, s):
        """You can fall: a wobbling frog on the ladder."""
        m = self.m; t0 = self.T["f1"]; x, y, z = 1.1, RY[1] + .8, 1.0; f = max(0, s - t0 - .45); Y = RY[2] - 7 * f * f
        with view(c, x, y, z): willow(m, c, s, x, y, z, self.w, [1] * 5 + [0], sk=.85); frog(c, .25 * sin(9 * s) * (f == 0) * .4 + .5 * f, Y, .85, "plain", s, jump=1 if f > .05 else 0, gasp=ease(0, .1, f), lean=.10 * sin(9 * s) - 1.2 * f)
