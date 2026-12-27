"""10.5, scene 2: what one word leaves behind: a card for every head, on every floor."""
from kit import *

T = dict(a1=0.4, b1=13.3, c1=24.2)
END = 34.0
MUSIC = [(0, .4), (12, .5), (23, .6), (30, .3), (34, .3)]


class Row(Canvas):
    base = dict(deal=0., hot=0., swing=0., cx=0., cy=0., z=1.)
    def draw(self, g, v, t):
        with lens(g, v["cx"], v["cy"], v["z"]): self.row(g, v, t)
    def row(self, g, v, t):
        g.rect(-6.9, -1.72, 6.9, 3.05, C["floor"], 1, 0, .12, C["edge"], .03, 1); river(g, 0, -4.1, -1.72, .5, t, 1.)
        r = np.random.default_rng(12); front = -6.5 + v["deal"] * 13 / 32          # the text the heads ask about; the cards take its place
        for q in range(5):
            x, j = -6.5, 0
            while x < 6.2:
                w = min(r.uniform(.5, 1.5), 6.5 - x); y = .55 - q * .46; lit = max(0., np.sin(t * 1.9 + q * 2.1 + j * 1.3)) ** 6
                if x > front: g.rect(x, y - .11, x + w, y + .11, C["slate"] * (1 - lit) + C["orange"] * lit, .75, .5 * lit, .05)
                x += w + .2; j += 1
        for k in range(32):
            if v["deal"] > k: x = -6.5 + (k + .5) * 13 / 32; g.line([(0, -1.95), (x, -1.45)], C["foam"], .02, .5 * clip(v["deal"] - k), .3)
        cards(g, t, 32, deal=v["deal"], hot=v["hot"], swing=v["swing"], top=2.35, y=-.15, h=2.4)


class Book(Canvas):
    """A whole book of sheets, one for every word."""
    base = dict(n=1.)
    def draw(self, g, v, t):
        n = v["n"]; m = int(np.clip(6 * np.log2(max(n, 1.01)), 1, 100)); W, H = 7.4, 3.7
        for k in range(m - 1, -1, -1):
            d = k / 100; sc = 1 - .42 * d; x, y = -6.4 + 6.9 * d + .02 * np.sin(t * 2 + k * .3), -2.4 + 3.3 * d; shade_ = (1 - .75 * d) * (.8 + .2 * np.sin(k * .5 - t * 4))
            if k: g.rect(x, y, x + W * sc, y + H * sc, ((C["teal"] if k % 2 else C["violet"]) * .55 + C["dark"] * .3) * shade_, 1, .02, .04, C["edge"] * .8, .012, .6)
            else: g.tiles(WALL[::4, ::8] * .95, (x, y, x + W, y + H), .12, 1); g.lampgrid(np.ones((2, 2)), (x, y, x + W, y + H), (C["teal"] + C["violet"]) / 2, .2)


class CardsScene(Sc):
    sid, T = "s02", T
    def construct(self):
        r = Row(swing=1., cx=-3.3, cy=.72, z=2.1); self.play(r.come(.3), run_time=.3); self.play(r.to("cx", 3.0), run_time=self.left("a1", "own", d=0), rate_func=smooth); self.play(r.to("cx", 0), r.to("cy", 0), r.to("z", 1), run_time=1.0); l = label("32 heads, each with a question", 0, 3.42, 36, ORANGE); self.play(FadeIn(l), run_time=.3); w = plate("one word", 0, -3.3, 36, INK); self.on("a1", "word", d=-.5); self.play(FadeIn(w), r.to("swing", 0), run_time=.45); self.play(r.to("deal", 32), run_time=self.left("a1", "value", d=0), rate_func=linear); self.on("a1", "value", d=.2)
        a, b = plate("keys: how it's found", -3.9, -2.35, 34, TEALTEXT), plate("values: what it hands over", 3.9, -2.35, 34, VIOLET); self.play(FadeIn(a), FadeIn(b), run_time=.35); self.on("a1", "call", d=0); self.play(r.to("hot", 1), run_time=.5); self.play(r.to("hot", .2), run_time=.6)
        # ---- one card, one floor, all of it
        self.until(T["b1"] - .3); bye(self); W = Wall(); n = count(lambda: 256 * round(W["cols"]) * round(W["rows"]), 0, -3.55, 50, GOLD, "{:,.0f} numbers"); k1, k2 = label("a key: 128 numbers", -3.3, 3.3, 42, TEALTEXT), label("a value: 128 numbers", 3.3, 3.3, 42, VIOLET); self.play(W.come(.3), FadeIn(k1), run_time=.35); self.on("b1", "value", d=-.2); self.play(FadeIn(k2), FadeIn(n), run_time=.35)
        self.on("b1", "32", d=-.35); self.play(FadeOut(k1), FadeOut(k2), run_time=.2); t1 = label("one floor", 0, 3.35, 36, INK); self.play(W.to("cols", 32), FadeIn(t1), run_time=1.0); self.on("b1", "32", 1, -.1); t2 = label("32 floors", 0, 3.35, 36, INK); self.play(FadeOut(t1), run_time=.15); self.play(W.to("rows", 32), FadeIn(t2), run_time=1.3); self.on("b1", "half", d=-.2); n.clear_updaters(); self.play(FadeOut(n), run_time=.2); z = label("half a megabyte, for one word", 0, -3.55, 46, GOLD); self.play(FadeIn(z), run_time=.35)
        # ---- the book
        self.until(T["c1"] - .3); bye(self); B = Book(); self.play(B.come(.3), run_time=.3); c = count(lambda: B["n"], 3.3, -3.45, 50, INK, "{:,.0f} words"); self.add(c); self.play(B.to("n", 120000, rate_func=lambda x: x ** 4), run_time=1.6); self.on("c1", "63", d=-.45); c.clear_updaters(); bye(self); s = Shelf(); m, q = SHELF_L(), label("one book: 63 GB", 1.4, -2.98, 40, TEALTEXT); self.play(s.come(.3), FadeIn(m), FadeIn(q), run_time=.35); self.on("c1", "where", d=-.1); u = label("where would you start?", 0, 3.05, 42, GOLD); self.play(FadeIn(u), run_time=.35); self.play(s.to("z", 1.03), run_time=max(.5, END - self.renderer.time - .05), rate_func=smooth); self.until(END)
