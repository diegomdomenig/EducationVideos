"""13.1, scene 2: a painting is cut into 196 tiles, and laid on a strip."""
from kit import *

T = dict(a1=0.4, b1=13.2, c1=20.3, d1=27.5, e1=42.5)
END = 58.1
MUSIC = [(0, .3), (20, .6), (28, .3), (44, .6)]
WS = [Word(s, 60, INK) for s in ("The", "dog", "is", "asleep")]; ROWW = Word("768 numbers", 52); LISTS = Word("lists of numbers in a row", 52); COUNT = [Word("14 × 14", 84), Word("= 196 tiles", 84)]; S16 = Word("16", 56); SUM = [Word(s, 62) for s in ("16 × 16 dots", "× 3 colours", "= 768")]; FUR_, DOG_ = Word("a tile of fur", 46), Word("“dog”", 46); SAME = Word("768", 66); TAB = Word("one learned table", 42, "#2A1C10"); SRC = small("Dosovitskiy et al. 2020"); PLACE = [Word(str(i + 1), 34, INK) for i in range(196)]; KIND = Word("a sentence made of tiles", 58)
for w in (ROWW, LISTS, *COUNT, S16, *SUM, FUR_, DOG_, SAME, KIND): w.color = CREAM


class Tiles(Film):
    T, END, sid = T, END, "s02_tiles"
    def words(self, m, c, t):
        k = self.k; p = k(t, "b1", "picture", d=-.4, s=1.0); q = k(t, "b1", "picture", 2, s=.9); r = k(t, "a1", "row", s=1.3); fade_ = k(t, "a1", "machine", s=1.0); z = 1.0 + .035 * sin(.25 * t)
        with cam(c, 0, 0, z):
            hall(m, c, t, dim=.12); rect(c, 0, -2.75, 26, 1.4, "#1C141A", .85); rect(c, 0, -2.05, 26, .05, "#C99866"); self.table(c, t, r); xs = [-4.8 + 3.2 * i for i in range(4)]; shift = -1.9 * p; sq = lerp(1, .62, p)
            for i, w in enumerate(WS):
                x = xs[i] * sq + shift; a = ease(.2 + .25 * i, .6 + .25 * i, t); column(c, x, .1, 1.05 * lerp(1, .8, p), 3.7, WORDV[w.s], 1, clip(1.2 * ease(0, 1, r) * 1.1 - .08 * i) if r > 0 else 0, lit=.25 + .25 * sin(2 * t + i)) if r > .01 else None
                river(c, x, 2.05, 2.05 + 3 * fade_, .8 * lerp(1, .8, p), t, clip(3 * fade_), i); wtile(c, w, x, -2.75, max(1.5, w.w + .5) * lerp(1, .8, p), 1.0, a * (1 - .82 * fade_), .35 * (1 - fade_))
            if p > .01: framed(c, 0, 4.15 + 6 * (1 - p), .55, 4.3, 1, t=t); self.dots(c, 4.15, .55, 4.3, q)
        plate(c, ROWW, 0, 3.0, k(t, "a1", "768") * (1 - fade_)); plate(c, LISTS, -1.9, -2.75, k(t, "b1", "lists")); note(c, ILL, -1)
    def table(self, c, t, r):
        """The word table: a wall of rows. Four of them light up, and then it makes room for them."""
        a = 1 - r
        if a < .01: return
        rows = (2, 5, 9, 12); g = self.t("a1", "number"); rect(c, 0, .85, 12.9, 5.0, "#1A1018", .9 * a)
        for i in range(15):
            y = 3.1 - .32 * i; on = ease(g + .25 * rows.index(i), g + .25 * rows.index(i) + .4, t) if i in rows else 0
            for j in range(48): rect(c, -6.23 + .265 * j, y, .235, .27, heat(U[(48 * i + j) % 600, i % 6]), a * (.34 + .13 * sin(1.3 * t + 6 * U[(48 * i + j) % 600, 5]) + .6 * on))
            on > .01 and box(c, 0, y, 12.8, .32, .05, None, a * on, GOLD, .045)
    def dots(self, c, x, y, s, q):
        """The painting dissolves into 28 x 28 plain squares, from left to right."""
        if q < .01: return
        px = pixels(0, 28); h = s / 28
        for i in range(28):
            for j in range(int(28 * q)): c.set_source_rgb(*px[i, j]); c.rectangle(x - s / 2 + j * h, y + s / 2 - (i + 1) * h, h * .94, h * .94); c.fill()
    def cut(self, m, c, t):
        k = self.k; e = k(t, "c1", "cut", s=.9); g = k(t, "c1", "14", s=1.6); n = k(t, "c1", "196"); s = lerp(6.6, 5.4, ease(0, 1, clip((t - self.t("c1", "shrink")) / 1.0))); gap = .055 * g; out = k(t, "d1", "each", d=-.9, s=.9)
        with cam(c, 0, 0, 1 + .02 * sin(.5 * t)): hall(m, c, t, dim=.35, wx=9.5); self.sheet(c, -2.9 * n, 0, s, e, gap, t)
        plate(c, COUNT[0], 3.8, .8, n); plate(c, COUNT[1], 3.8, -.75, n); note(c, ILL, -1)
    def sheet(self, c, x, y, s, e, gap, t):
        if gap < .001:
            rect(c, x + .1, y - .12, s + .3, s + .3, "#000000", .35); rect(c, x, y, s + .2, s + .2, "#D9B481"); image(c, 0, x, y, s); breath(c, x, y, s, t)
            for i in range(1, 14):
                q = -s / 2 + s * i / 14; u = clip(e * 2 - .07 * i); u > 0 and (line(c, [(x + q, y + s / 2), (x + q, y + s / 2 - s * u)], .035, "#2A1810"), line(c, [(x - s / 2, y - q), (x - s / 2 + s * u, y - q)], .035, "#2A1810"))
        else:
            h = s / 14 + gap
            for r in range(14):
                for j in range(14): w = .02 * sin(2 * t + r + .7 * j); tilebox(c, 0, (r, j), x + (j - 6.5) * h, y + (6.5 - r) * h + w, s / 14)
    def one(self, m, c, t):
        k = self.k; g = k(t, "d1", "each", d=-.2, s=.8); w, h = k(t, "d1", "16"), k(t, "d1", "16", 2); rgb_ = k(t, "d1", "red", d=-.2, s=1.2); s = lerp(.5, 5.1, g); x = lerp(-2.9, 0, g) - 2.9 * k(t, "d1", "multiply", d=-.8, s=.8); y = -.10; hall(m, c, t, dim=.45, wx=9.5); v = tile16(); d = s / 16
        rect(c, x + .1, y - .15, s + .35, s + .35, "#6B4726"); rect(c, x, y, s + .3, s + .3, "#D9B481"); rect(c, x, y, s + .05, s + .05, "#1A1018"); up = k(t, "d1", "multiply", s=.6)
        for i in range(16):
            for j in range(16):
                X, Y = x - s / 2 + (j + .5) * d, y + s / 2 - (i + .5) * d; q = v[i, j]; tw = 1 + .06 * sin(3 * t + 7 * U[16 * i + j, 0]); r_ = clip(2.2 * rgb_ - 1.2 * (i + j) / 30)
                if r_ < .02: rect(c, X, Y, d * .92, d * .92, np.clip(q * tw * 1.12, 0, 1))
                else: [rect(c, X + (n - 1) * d * .31, Y, d * .28, d * .9, mix(np.clip(q * 1.1, 0, 1), np.array([(1., .30, .22), (.35, .85, .35), (.45, .50, 1.)][n]) * clip(q[n] * 1.5 + .12) * tw, r_)) for n in range(3)]
        for a, X, Y in ((w, x, y + s / 2 + .52), (h, x + s / 2 + .85, y)): a > .01 and S16.draw(c, X, Y, 1, a)
        w > .01 and [line(c, [(x + e * .5, y + s / 2 + .5), (x + e * (.5 + 2.2 * w), y + s / 2 + .5)], .04, CREAM) for e in (-1, 1)]; h > .01 and [line(c, [(x + s / 2 + .85, y + e * .5), (x + s / 2 + .85, y + e * (.5 + 2.2 * h))], .04, CREAM) for e in (-1, 1)]
        for i, (q, o) in enumerate(zip(SUM, (up, k(t, "d1", "multiply", d=.5), k(t, "d1", "768")))): plate(c, q, 4.25, 1.3 - 1.25 * i, o, .9)
        note(c, ILL, -1)
    def same(self, m, c, t):
        k = self.k; a = ease(0, .7, t - self.t("d1", "its", 2, d=-.2)); b = k(t, "d1", "exactly", s=.7); f = k(t, "d1", "tile", 3, s=.5); hall(m, c, t, dim=.3, wx=9.5); H = 5.0; y = .35; sw = .04 * sin(1.2 * t)
        column(c, -3.1, y + sw, 1.7, H, tilev(), 1, clip(a), warmdot, f); column(c, 3.1, y - sw, 1.7, H, DOGV, 1, clip(a), lit=k(t, "d1", "word"))
        tilebox(c, 0, FT, -5.6, y + sw, 1.9, clip(2 * a)); wtile(c, WS[1], 5.7, y - sw, 2.0, 1.1, clip(2 * a), .3); plate(c, FUR_, -4.2, -2.86, f); plate(c, DOG_, 4.4, -2.86, k(t, "d1", "word"))
        for s in (-1, 1): b > .01 and line(c, [(-2.0 * b, y + s * H / 2), (2.0 * b, y + s * H / 2)], .06, GOLD)
        plate(c, SAME, 0, y, b); note(c, ILL, -1)
    def strip(self, m, c, t):
        k = self.k; t0 = self.t("e1", "send", d=-.2); u = max(0., t - t0); v = 2.05; hall(m, c, t, dim=.18, wx=9.5); rect(c, 0, -2.75, 26, 1.75, "#1C141A", .9); rect(c, 0, -1.87, 26, .05, "#C99866"); out = 196
        fly = u * v; up = k(t, "e1", "transformer", d=-.4, s=1.8); pl = k(t, "e1", "place"); lb = k(t, "e1", "labeled", d=-.3, s=.9); gx, gy = -.2, .75; go = k(t, "e1", "transformer", d=-.7, s=.5); st = 1 - go
        # tiles leave the painting, pass the table and settle on the strip, which moves on to the left
        px = 4.2 / 14; c.push_group(); framed(c, 0, -4.9, 1.05, 4.2, t=t, lamp=False)
        for i in range(int(min(fly + 3, 196))): r, j = divmod(i, 14); rect(c, -4.9 + (j - 6.5) * px, 1.05 + (6.5 - r) * px, px * .98, px * .98, "#3A2812", .93)
        rect(c, gx + .1, gy - .1, 1.0, 3.4, "#000000", .3); box(c, gx, gy, .95, 3.4, .1, "#8A6426"); box(c, gx, gy, .7, 3.1, .05, "#2A1C22"); [rect(c, gx - .22 + .22 * a, gy - 1.35 + .245 * b, .19, .21, heat(.5 + .5 * sin(5 * U[3 * b + a, 0] + 1.6 * t * U[3 * b + a, 1]))) for a in range(3) for b in range(12)]; brass(c, TAB, gx + .1, gy + 2.15, .85); c.pop_group_to_source(); c.paint_with_alpha(st)
        head_ = 5.6; n0 = int(fly)
        for i in range(max(0, n0 - 14), n0 + 6):
            if i >= 196: break
            s = fly - i; r, j = divmod(i, 14); a = np.array([-4.9 + (j - 6.5) * px, 1.05 + (6.5 - r) * px]); b = np.array([gx, gy]); d = np.array([head_, -2.75])
            if go > .01 and s < 2: X = head_ - 1.32 * (s - 2); tilebox(c, 0, (r, j), X, -2.75, 1.12, go)          # later tiles come along the strip
            if s < -2.2 or (s < 2 and st < .02): continue
            if s < 0: q = ease(-2.2, 0, s); p = a * (1 - q) + b * q + np.array([0, .45 * sin(PI * q)]); tilebox(c, 0, (r, j), *p, lerp(px, .75, q), st)
            elif s < 2: q = ease(0, 2, s); p = b * (1 - q) + d * q + np.array([0, .8 * sin(PI * q)]); tilebox(c, 0, (r, j), *p, lerp(.75, 1.12, q), st)
            else: X = head_ - 1.32 * (s - 2); river(c, X, -2.1, -2.1 + lerp(4.0, 2.45, lb) * up, .72, t, clip(3 * up) * .95, i); tilebox(c, 0, (r, j), X, -2.75, 1.12, 1, PLACE[i] if pl > .3 else None)
        note(c, SRC, 1, k(t, "e1", "2020")); plate(c, KIND, 0, 2.8, k(t, "e1", "sentence") * clip(1 - 2 * lb), 1.15)
        if lb > .01:
            for i in range(4): X, Y = -4.95 + 3.0 * i, 2.45 + .05 * sin(1.5 * t + i); u_ = ease(.12 * i, .5 + .12 * i, lb * 1.0); framed(c, (0, 1, 6, 4)[i], X, Y, 1.95, clip(1.6 * lb - .15 * i), lamp=False); brass(c, LB[i], X, Y - 1.45, 1, clip(1.6 * lb - .15 * i), wide=2.6)
    def shots(self): return [(0, "cut", self.words), (self.T["c1"] - .45, "left", self.cut), (self.t("d1", "each", d=-.4), "fade", self.one), (self.t("d1", "its", 2, d=-.3), "left", self.same), (self.T["e1"] - .4, "left", self.strip)]
LB = [Word(s, 46, "#2A1C10") for s in ("dog", "cat", "oranges", "boat")]
