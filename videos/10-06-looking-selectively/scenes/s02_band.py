from kit import *
T = dict(a1=0.4, b1=10.1, c1=17.9, d1=27.4, e1=36.0)
END = 43.2
MUSIC = [(0, .35)]


class Pour(Canvas):
    """A hundred percent runs out over a wall of 8,000 squares. f: how much has left the bar."""
    base = dict(f=0.); NX, NY = 160, 50
    def draw(self, g, v, t):
        f = v["f"]; q = order(self.NY, self.NX); x = np.arange(self.NX) / self.NX; w = 12.6 * (1 - f); g.rect(-6.4, 2.35, 6.4, 3.05, C["trough"], 1, 0, .1); g.rect(-6.3, 2.43, -6.3 + w, 2.97, C["ink"], 1 if w > .02 else 0, .4, .08)
        val = np.where(q > .9985, .95, np.where(q > .99, .42, .02 + .03 * q)) * ease(0, .25, f - .7 * q); val = val * (.85 + .15 * np.sin(t * 2 + q * 60)); b = (-6.4, -3.35, 6.4, 1.7); g.tiles(mixc(C["trough"] * .95, C["lit"], val[..., None]), b, .2); g.lampgrid(val, b, C["warm"], .6)
        if 0 < f < 1: k = np.arange(900); u = (k * .618 + t * 1.3) % 1; X = -6.3 + 12.6 * ((k * .7549) % 1); g.dots(X, 2.4 - (.8 + 4.6 * ((k * .33) % 1)) * u, C["lit"], (1 - u), 3., .6)


class S02Band(Look):
    T, sid = T, "s02"
    def ask(self, c, s): c.set(ask=.8); self.play(c.to("ask", 34, rate_func=lambda u: u ** 2.4), run_time=s * .62); self.play(c.to("ask", .8, rate_func=lambda u: 1 - (1 - u) ** 2.4), run_time=s * .38)
    def construct(self):
        c = Corridor(all=.75); la = plate("the notes on everything it has read", 0, 3.2, 32); self.play(c.come(.3), FadeIn(la), run_time=.3); room = self.t("b1", d=-.55) - self.renderer.time; n = 5; [self.ask(c, room / n) for _ in range(n)]
        g = BigGrid(rows=5.); tg = tag(); self.next(g, tg); a = says("one row for every word that asks", 6.6, 2.85, 44, ORANGE, True); b = says("a square for every word it may look at", 6.6, 2.1, 38, INK, True); self.play(g.to("rows", 17), FadeIn(a, run_time=.5), run_time=self.left("b1", "square")); self.play(g.to("rows", 48, rate_func=lambda u: u ** 1.5), FadeIn(b, run_time=.5), run_time=self.left("c1", d=-.5))
        p = Pour(); h = label("100%", -5.35, 3.22, 48); self.next(p, h, tag()); self.play(p.to("f", 1, rate_func=linear), run_time=self.left("c1", "next", 0, .2)); self.until(self.t("d1", d=-.5))
        g = BigGrid(); self.next(g, tag()); self.on("d1", "last"); self.play(g.to("band", 1), run_time=1.6); w = says("the last thousand words", 6.6, 2.85, 46, INK, True); self.play(FadeIn(w), g.to("s", 6, rate_func=lambda u: u * u), run_time=1.6); self.play(g.to("s", 6 + 7.5 * self.left("e1", d=-.5), rate_func=linear), run_time=self.left("e1", d=-.5))
        c = Field(); self.next(c, plate("1,024 notes", 0, 3.35, 50)); self.on("e1", "moment"); self.play(c.to("drop", 1, rate_func=linear), run_time=1.9); self.play(c.to("bad", 1), run_time=.4); self.close(END, .16)
