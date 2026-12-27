"""12.1, scene 6: a reader beside the model, a public test, and a listener in the river."""
from kit import *

T = dict(a1=0.5, b1=8.5, c1=20.5, d1=27.2, e1=40.9)
END = 55.7
MUSIC = [(0, .45), (8, .4), (20, .5), (27, .4), (37, .5), (40.5, .4), (55, .45)]


class Letters(Canvas):
    """A hundred letters. n: how many are there, no: how many are stamped, racks: the computing instead."""
    base = dict(n=0., no=0., racks=0., extra=0.)
    def setup(self): self.o = np.random.default_rng(8).permutation(100)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["room"] * .8, 1, 0, 0); g.shade([(-7.3, -4.2), (7.3, -4.2), (7.3, 4.2), (-7.3, 4.2)], 0, 4.2, 0, -4, C["glow"], .24, 0); q = v["racks"]
        if q < 1:
            for k in range(100):
                f = float(np.clip(v["n"] * 112 - k * 1.0, 0, 12)) / 12
                if f <= 0: continue
                x = -6.27 + .66 * (k % 20); y = 3.0 - 1.08 * (k // 20) - .3 * (1 - f) ** 2 + 8 * q; letter(g, x, y, .56, .90, f, None, 4, k); r = int(self.o[k]); s = float(np.clip(v["no"] - r, 0, 1)); s > 0 and stamp_no(g, x, y, .82, min(1, 2 * s), s)
        if q > .01:
            for k in range(5):
                x = -5.3 + 2.65 * k; y0 = -2.45 - 6 * (1 - q); h = 5.3; new = k == 4; a = v["extra"] if new else 1.; h = h * (.95 if new else 1)
                if a <= .01: continue
                g.rect(x - 1.08, y0, x + 1.08, y0 + h * a, C["slate"] * .62, 1, 0, .08, C["gold"] if new else C["steel"], .07)
                for j in range(int(9 * a)): y = y0 + .25 + j * .55; g.rect(x - .9, y, x + .9, y + .40, C["dark"], 1, 0, .04); [g.disc(x - .7 + .28 * i, y + .2, .07, C["gold"] if new else C["now"], .25 + .75 * (math.sin(t * (3 + (i * 7 + j * 5 + k) % 5) + i + j * 2) > -.1), .7) for i in range(6)]


class Tower(Canvas):
    """Eight closed boxes, one on another. day: 0 to 7. The lanterns climb; four of them reach the roof."""
    base = dict(day=0., top=0.)
    def setup(self): r = np.random.default_rng(6); self.c = [(r.uniform(.6, 2.6), int(min(7, r.geometric(.28))) - 1, r.uniform(-1, 1), r.uniform(0, 3.5)) for _ in range(46)]; self.s = r.random((120, 3)); self.r = r.random((40, 4))
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["sky"], 1, 0, 0); g.shade([(-7.3, -4.2), (7.3, -4.2), (7.3, 4.2), (-7.3, 4.2)], 0, 4, 0, -4, C["sky2"], .1, 1.); [g.disc(-7.1 + 14.2 * a, 4 - 5.5 * b, .018 + .02 * c, C["ink"], .5 + .4 * math.sin(t * 2 + a * 50)) for a, b, c in self.s]
        for k, (a, b, c, d) in enumerate(self.r): x = -7.1 + .365 * k; w, h = .24 + .12 * c, -2.9 + .9 * b; g.poly([(x - w, -4.2), (x - w, h), (x, h + .3), (x + w, h), (x + w, -4.2)], C["wall"] * (.55 + .3 * d)); g.rect(x - .06, h - .35, x + .06, h - .15, C["lampc"], .9, .8, .02)
        g.shade([(-7.3, -4.2), (7.3, -4.2), (7.3, -1.2), (-7.3, -1.2)], 0, -4, 0, -1.2, C["glow"], .4, 0); H = .80; y0 = -3.45; W = lambda k: 2.75 - .17 * k
        for k in range(8): w = W(k); y = y0 + k * H; c = C["box"] * (1.05 - .03 * k); g.rect(-w, y, w, y + H - .03, c, 1, .02, .03); g.poly([(w, y), (w + .45, y + .15), (w + .45, y + H + .1), (w, y + H - .03)], c * .55); [g.line([(-w + .03, y + H * q), (w - .03, y + H * q)], c * .72, .035) for q in (.33, .66)]
        spots = []
        for i, (sp, lim, u, d0) in enumerate(self.c):
            l = min(lim, max(0, (v["day"] - d0 * .6) * sp)); four = i < 4
            if four: l = min(6.6, max(0, v["day"] * 1.1)) if v["top"] <= 0 else 6.6 + 1.4 * v["top"]
            k = min(int(l), 8); f = l - k; side = -1 if (i + k) % 2 else 1; w = W(min(k, 7)); wob = .1 * math.sin(t * 2 + i); on = four and l > 7.95; x = (-1.2 + .8 * i) if on else (u * w * .8 + wob); y = y0 + (k - 0) * H + f * H - (.05 if k else 0); spots.append((x, y, four and l > 7.95))
        for x, y, on in spots: lantern(g, x, y, .46 if on else .30, t)


class ReaderScene(Sc):
    sid, T = "s06", T
    def construct(self):
        s = self; L = Land(z=.72, cy=1.2, grow=.12); ill = tag(); s.open(L, ill); s.play(L.to("grow", 1), L.to("z", .54), L.to("cy", 1.8), run_time=s.left("a1", "next", d=-.1)); m = Inside(sad=.1); ill = tag(); s.show(m, ill, t=.3); s.on("a1", "somebody", d=-.4); s.play(m.to("reader", 1), run_time=1.0); a = plate("a reader", 4.4, 3.15, 52, INK); s.play(FadeIn(a), run_time=.3); s.on("a1", "each", 1, d=-.1); s.play(m.to("look", 1), m.to("talk", 1), run_time=.4)
        s.until(T["b1"] - .3); q = Letters(); ill = tag(); c = src("Sharma et al. 2025"); s.show(q, ill, c, t=.25); s.play(q.to("n", 1), run_time=1.5, rate_func=linear); s.on("b1", "turned", d=0.); n = plate("an early version: 44 of 100 turned away", 0, -2.65, 50, INK); s.play(q.to("no", 44), FadeIn(n), run_time=1.5, rate_func=linear)
        s.on("b1", "later", d=-.2); s.play(FadeOut(n), q.to("no", 0), run_time=.7); n = plate("a later one: hardly any, by Anthropic’s own count", 0, -2.65, 42, INK); s.play(FadeIn(n), run_time=.3); s.on("b1", "added", d=-.3); s.play(FadeOut(n), q.to("racks", 1), run_time=.6); n = plate("+ almost a quarter more computing", 0, -2.95, 46, GOLD); s.play(q.to("extra", 1), FadeIn(n), run_time=.8)
        s.until(T["c1"] - .2); w = Tower(); ill = tag(); c = src("Anthropic, public test of February 2025"); s.show(w, ill, c, t=.25); d = count(lambda: max(1, math.ceil(w["day"] - .001)), -5.3, 2.75, 60, INK, "day {:.0f}"); s.play(FadeIn(d), run_time=.2); s.play(w.to("day", 5), run_time=s.left("c1", "but", d=-.1), rate_func=linear); s.play(w.to("day", 7), run_time=.9, rate_func=linear); s.play(w.to("top", 1), run_time=.5); p = plate("four got through", 5.0, 2.75, 40, GOLD); s.play(FadeIn(p), run_time=.3)
        s.until(T["d1"] - .25); d.clear_updaters(); r = River(); ill = tag(); s.show(r, ill, t=.25); s.on("d1", "board", d=-.4); s.play(r.to("board", 1), run_time=.5); s.on("d1", "straight", d=0.); cut = Line([-5.9, -2.3, 0], [-1.5, 2.4, 0], stroke_width=12, color="#FFF6DA").set_z_index(6); s.play(Create(cut), run_time=.7); s.on("d1", "so", d=-.1); s.play(FadeOut(cut), r.to("board", 0), run_time=.4); s.play(r.to("cut", 1), run_time=.8); s.play(r.to("bad", .0), run_time=s.left("d1", "bad", d=0.), rate_func=linear); l = plate("heading somewhere bad?", 0, -2.8, 52, INK); s.play(r.to("ring", 1), r.to("bad", 1.0), FadeIn(l), run_time=.5, rate_func=linear); s.play(r.to("bad", 9), run_time=1.5, rate_func=linear); s.play(r.to("ring", 0), FadeOut(l), r.to("fleet", .06), run_time=.3, rate_func=linear); s.on("d1", "costs", d=-.3); l = plate("costs next to nothing", 0, -2.8, 52, INK); s.play(FadeIn(l), r.v["fleet"].animate(rate_func=linear).set_value(r["fleet"] + .05), run_time=.3); s.play(r.v["fleet"].animate(rate_func=linear).set_value(.72), r.to("cx", .9), r.to("cy", .25), r.to("z", 1.35), run_time=max(.5, T["e1"] - .25 - s.renderer.time))
        # the reader is woken
        s.until(T["e1"] - .2); m = Inside(reader=1., nap=1., sad=.1); ill = tag(); s.show(m, ill, t=.25); s.on("e1", "wake", d=-.25); s.play(m.to("nap", 0), run_time=.3); a = plate("the expensive reader", 3.4, 3.1, 48, INK); s.play(FadeIn(a), run_time=.3); s.on("e1", "2026", d=-.1); s.play(FadeOut(a), m.to("nap", 1), run_time=.5); N = []
        for k, (word, name, x) in enumerate((("anthropic", "Anthropic", -4.6), ("google", "Google", 0), ("openai", "OpenAI", 4.4))): s.on("e1", word, d=-.15); p = plate(name, x, -2.7, 56, INK); N.append(p); s.play(FadeIn(p, shift=UP * .15), run_time=.3)
        s.on("e1", "but", d=-.2); r = River(cut=1.); ill = tag(); c = src("Kramár et al. 2026"); s.show(r, ill, c, t=.25); s.play(r.to("bad", -3.0), run_time=s.left("e1", "attackers", d=-.3), rate_func=linear); s.play(r.to("mask", 1), run_time=.4); p = plate("little help against attackers who adapt", 0, -2.8, 46, INK); s.play(FadeIn(p), run_time=.3); s.play(r.to("bad", 5.5), run_time=s.left("e1", "adapt", d=.7), rate_func=linear); s.close(END)
