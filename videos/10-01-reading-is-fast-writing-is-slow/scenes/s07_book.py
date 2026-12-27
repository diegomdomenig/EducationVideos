"""10.1, scene 7: a book's notes weigh as much as the model. 300 pages, about 120,000 tokens (our estimate). Counts: experiments/door.py."""
from kit import *

T = dict(a1=0.4, a2=13.0, b1=20.5)
END = 28.2
MUSIC = [(0, .5), (8, .6), (13, .7), (20, .5), (28, .4)]


BOOK = NUM["book"]["notes_gb"]


class Book(Canvas):
    """An open book whose pages turn. side 0: it fills the frame, 1: it stands at the left and makes room for its notes."""
    base = dict(side=0., full=0., model=0.)
    def draw(self, g, v, t):
        q = v["side"]; cx, w, h = -4.65 * q, 5.6 - 3.6 * q, 5.9 - 1.7 * q; y0 = .25 - .25 * q - h / 2; y1 = y0 + h; f = (t * .8) % 1; paper = C["pale"]
        g.rect(cx - w - .12, y0 - .14, cx + w + .12, y1 - .02, rgb("#4A3F78"), 1, .1, .1, rgb("#8C7CC0"), .03, 1)
        for k in (-1, 1):
            a, b = sorted((cx, cx + k * w)); g.rect(a, y0, b, y1, paper * .62, 1, .08, .04); g.shade([(a, y0), (b, y0), (b, y1), (a, y1)], cx, 0, cx + k * w * .3, 0, C["dark"], .55, 0)
            for n in range(11): z = .8 if n in (4, 10) else 1.; yy = y1 - h * (.09 + .082 * n); x = a + w * .1; g.line([(x, yy), (x + w * .8 * z * (.93 + .07 * rnd(3 + k, 11)[n]), yy)], C["slate"] * .8, h * .014, .9)
        c = np.cos(np.pi * f); lift = h * .07 * np.sin(np.pi * f); X = cx + w * c; pts = [(cx, y0), (X, y0 + lift), (X, y1 + lift), (cx, y1)]; g.shade(pts, cx, 0, X + (.01 if abs(c) < .01 else 0), 0, paper * (.68 + .12 * c), 1, 1)
        for n in range(11): u = .09 + .082 * n; g.line([(cx + w * c * .1, y1 - h * u + lift * .1), (cx + w * c * .88, y1 - h * u + lift * .88)], C["slate"] * .8, h * .014, .8 * abs(c))
        g.line([(X, y0 + lift), (X, y1 + lift)], C["ink"], .025, .7, .3)
        H = 5.6; yb = -2.55
        if 0 < v["full"] < 1:
            for k in range(9): p = (k / 9 + t * .9) % 1; x = -2.7 + 3.2 * p; y = .3 + 1.4 * np.sin(np.pi * p) + (yb + H * v["full"] - .3) * p; g.rect(x - .2, y - .27, x + .2, y + .27, C["pale"] * .9, np.sin(np.pi * p), .3, .02)
        g.line([(-.1, yb - .04), (6.8, yb - .04)], C["edge"], .04, v["side"]); h = H * BOOK / 16 * v["full"]
        if h > .05: basket(g, .3, yb, 2.8, h, 1., t, max(1, int(h / .14)), 10, .3); g.line([(.3, yb + h), (3.1, yb + h)], C["ink"], .04, 1, .7)
        if v["model"] > 0: blocks(g, 3.75, yb, 2.8, H, 16 * v["model"], 1., t)


class Door(Canvas):
    """The whole tower of notes is squeezed through the door, again and again, while the others wait."""
    def draw(self, g, v, t):
        dx = -1.5; u = -7.4 + 9.4 * ((t * .36) % 1); n = 30; W = 2.5; H = 5.0; w = W / n
        for k in range(n):
            x = u + (k / n - .5) * W; f = .07 + .93 * float(ease(.2, 1.7, abs(x - dx))); a = float(np.clip((2.0 - x) / 1.0, 0, 1)); h = H * f / 2
            if a > .01 and x > -7.3: tw = .75 + .2 * np.sin(k * 1.7 + t); g.rect(x, .25 - h, x + w * .86, .25 + h, (C["teal"] if k % 2 == 0 else C["violet"]) * tw, a, .3, .02)
        door(g, dx, .5, .25, 1., 4.4); at = (t * .36) % 1; hit = float(np.exp(-((at - .82) / .09) ** 2)); river(g, 2.3, -3.1, 4.1, .34, t, .75 + .25 * hit)
        for k in range(12):
            i, j = divmod(k, 3); x, y = 3.35 + j * 1.2, 2.3 - i * 1.35; window(g, x, y, x + 1.05, y + 1.05, .9, bar=False); q = .16 + .74 * at; g.rect(x + .14, y + .18, x + .14 + .77 * q, y + .36, C["red"] * .85, 1, .25, .03); r = (t * 1.5 + k * .2) % 1; g.disc(x + .52, y + .68, .15, C["red"], .9, .3, .035)


class Shelf(Canvas):
    """80 GB of memory, seen from the front."""
    base = dict(m=0., b=0., no=0.)
    def draw(self, g, v, t):
        s = 11.7 / 80; x0, y0, y1 = -6.6, -2.2, 2.3; g.rect(x0 - .1, y0 - .1, x0 + 11.8, y1 + .1, C["dark"], 1, 0, .1, C["edge"], .05, 1); 
        if v["m"] > 0: blocks(g, x0, y0 + (1 - v["m"]) ** 2 * 3, 16 * s - .05, y1 - y0, 16, v["m"], t)
        for k in range(4):
            f = float(np.clip(v["b"] - k, 0, 1))
            if f > 0: basket(g, x0 + 16 * s + k * BOOK * s + .04, y0 + (1 - f) ** 2 * 3, BOOK * s - .1, y1 - y0, f, t + k, 26, 7, .22)
        if v["no"] > 0: x = 5.42 + .08 * np.sin(t * 7) * np.exp(-((t * .7) % 1) * 3); basket(g, x, y0 + .5, 1.45, y1 - y0, .55 * v["no"], t, 26, 5, .05); g.rect(x - .05, y0 + .45, x + 1.5, y1 + .55, C["red"], 0, 0, .06, C["red"], .05, v["no"])


class BookScene(Sc):
    sid, T = "s07", T
    def construct(self):
        b = Book(); self.play(b.come(.2), run_time=.3); self.on("a1", "300", d=-.2); l = label("300 pages", 0, -3.6, 52, INK); self.play(FadeIn(l), run_time=.3); self.on("a1", "ask", d=-.6); self.play(b.to("side", 1), l.animate.scale(.85).move_to([-4.65, -3.05, 0]), run_time=.9); self.play(b.to("full", 1), run_time=self.left("a1", "16", d=0), rate_func=smooth); n = VGroup(label("notes", 1.7, -3.1, 42, TEALTEXT), label("15.7 GB", 1.7, -3.7, 42, TEALTEXT)); self.play(FadeIn(n), run_time=.3); self.on("a1", "about", 1, -.2); w = VGroup(label("model", 5.15, -3.1, 42, INK), label("16 GB", 5.15, -3.7, 42, INK)); self.play(b.to("model", 1), FadeIn(w), run_time=.8)
        self.until(T["a2"] - .3); bye(self); d = Door(start=.2); self.play(d.come(.2), run_time=.3); self.on("a2", "word", d=-.1); p = plate("once for every word", -4.0, -3.35, 42, GOLD); self.play(FadeIn(p), run_time=.3); self.on("a2", "everybody", d=-.1); q = label("the others wait", 4.75, -3.4, 42, WRONG); self.play(FadeIn(q), run_time=.3)
        self.until(T["b1"] - .3); bye(self); s = Shelf(m=1.); h = label("the pantry: 80 GB", -.75, 2.85, 52, INK); self.play(s.come(.15), FadeIn(h), run_time=.2); self.play(s.to("b", 1), run_time=.7); l1 = label("the model", -5.35, -3.05, 42, INK); self.play(FadeIn(l1), run_time=.2); self.on("b1", "room", d=-.3); self.play(s.to("b", 2), run_time=.5); l2 = label("four readers with a book each", 1.0, -3.05, 42, TEALTEXT); self.play(s.to("b", 3), run_time=.5); self.on("b1", "for", 2, d=-.4); self.play(s.to("b", 4), FadeIn(l2), run_time=.45); self.play(s.to("no", 1), run_time=.35); self.close(END, .3)
