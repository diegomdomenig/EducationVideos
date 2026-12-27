"""3.1, scene 4: one sentence sixty-one thousand times, and a sensible rule that walks back through the years."""
from kit import *

T = dict(a1=0.5, a2=12.5, b1=16.3, c1=26.4, d1=37.6, d2=44.6, e1=52.7)
END = 60.1
MUSIC = [(0, .5), (12, .75), (17, .5), (28, .55), (50, .1)]
r = np.random.default_rng(6); NT = 640; AN = np.arange(NT) * 2.39996; OFF = np.stack([np.cos(AN) * 2.9, np.sin(AN) * 1.75], 1) * r.uniform(.55, 1.5, (NT, 1)); ROT = r.uniform(-.2, .2, NT)


def tunnel(m, c, v):
    """Copies of one page, coming at us."""
    s = v["go"]
    for k in range(NT - 1, -1, -1):
        z = 1 + k * .115 - s
        if not .32 < z < 26: continue
        o = float(np.clip((z - .32) * 3, 0, 1)) * min(1., 9 / z); p = 1 / z; put(c, "wedding", OFF[k, 0] * p * 2.1, OFF[k, 1] * p * 2.1, 3.3 * p, ROT[k], .25 + .75 * min(1., 7 / z), o * v["on"])


R8 = np.random.default_rng(15); PG = [[str(k) for k in R8.choice(["plain", "photo", "menu", "table", "words", "hose", "code", "forum", "parked", "prize"], 11, p=[.24, .16, .1, .09, .09, .08, .07, .08, .05, .04])] for _ in range(7)]
ROWY = [2.95, 1.95, None, -.92, -1.92, -2.92]; BY = .52


def rack(m, c, v):
    """Eleven visits side by side. crawl: how many have been collected.  at: where the rule is, in years.  other: light of all other pages."""
    for k, x in enumerate(RX):
        a = float(ease(0, 1, v["crawl"] - k)) * v["on"]; hit = abs(v["at"] - k) < .5
        rect(c, x - .53, -3.5, 1.06, 7.08, "#1A1F2B", a); stroke(c, [(x - .53, -3.5), (x + .53, -3.5), (x + .53, 3.58), (x - .53, 3.58), (x - .53, -3.5)], .02, "#A7B0C4" if hit else "#3A4256", a)
        for i, y in enumerate(ROWY):
            if y is not None: put(c, PG[i][k], x, y, .90, 0, v["other"] * (1 if k or v["q"] < .01 else 1 - v["q"]), a)
        f = float(np.clip(v["drop"] - (10 - k), 0, 1)) if k < 10 else 0.           # the older copies fall, newest first
        if f < 1: put(c, "bread", x, BY - 5.2 * f ** 2, 1.42, -.9 * f, 1 if k or v["q"] < .01 else 1 - v["q"], a * (1 - ease(.75, 1, f)))
        if k == 10 and v["ring"] > .01: s = v["ring"]; stroke(c, [(x - .58, BY - .76), (x + .58, BY - .76), (x + .58, BY + .76), (x - .58, BY + .76), (x - .58, BY - .76)], .06, INK, s)


class Copies(VoiceScene):
    T, sid = T, "s04_copies"
    def construct(self):
        ill = tag(); G = Painted(tunnel, go=0., on=0.); self.add(G); w = sheet10("wedding", 2.1, 0, 0); src = source("Lee et al. 2021"); two = [sheet10("bread", 2.0, 0, .1), sheet10("bread", 2.0, 0, .1)]
        self.play(FadeIn(two[0]), FadeIn(ill), run_time=.4); self.on("a1", "copies", d=-.3); self.add(two[1]); self.play(two[0].animate.shift(LEFT * 3.2), two[1].animate.shift(RIGHT * 3.2), run_time=.6)
        self.on("a1", "2021", d=-.2); S = Wall(zoom=2.2); S.set(level=.55); self.play(*[FadeOut(q) for q in two], FadeIn(S), FadeIn(src), run_time=.5); self.play(S.to("zoom", 3.4), S.to("cx", 9.), run_time=self.left("a1", "one", 0, -.1)); self.play(FadeIn(w, scale=.3), S.to("level", .2), run_time=.5)
        self.on("a1", "61", d=-.1); hl = VGroup(*[Rectangle(width=l.width + .16, height=.44, stroke_width=0, fill_color="#F3C9D3", fill_opacity=.95).move_to(l).set_z_index(1) for l in w[1][3]]); w[1][3].set_z_index(2); self.play(LaggedStart(*[GrowFromEdge(h, LEFT) for h in hl], lag_ratio=.3), run_time=1.3); lab = plate("61 words", 4.6, 0, 46); self.play(FadeIn(lab), run_time=.3); note = plate("words shortened here", 4.6, -.85, 22, SOFT); self.play(FadeIn(note), run_time=.3)
        self.until(self.T["a2"] - .35); G.set(on=1.); self.remove(S); self.play(FadeOut(w, scale=1.6), FadeOut(hl, scale=1.6), FadeOut(lab), FadeOut(note), G.to("go", 9., rate_func=rate_functions.ease_in_quad), run_time=.8); n = plate("61,036 times", 0, 0, 84); self.play(G.to("go", 62., rate_func=linear), FadeIn(n, run_time=.3), run_time=3.0)
        # ---- learned by heart
        self.until(self.T["b1"] - .1); self.play(FadeOut(n), G.to("on", 0.), run_time=.4); self.remove(G); M_ = twin(-5.0, .5, 4.6); self.play(FadeIn(M_, shift=RIGHT * .3), run_time=.4)
        says = typed(["We walked home along the river,", "and the light was going."], -2.9, 2.35, 36, .68); red = typed(["brilliant ideas would be perfect", "and make the people around", "you amazed!"], -2.9, .75, 36, .68, WRONG, "SEMIBOLD"); self.play(LaggedStart(*[FadeIn(q, shift=UP * .1) for q in (*says[0][::1], *says[1][::1])], lag_ratio=.02), run_time=1.1); self.on("b1", "models"); self.play(LaggedStart(*[FadeIn(q) for l in red for q in l], lag_ratio=.02), run_time=1.5)
        self.on("b1", "copies", d=-.2); cap = typed(["text recited word for word"], -2.9, -1.55, 26, color=SOFT)[0]; full = VGroup(*[Rectangle(width=.80, height=.62, stroke_width=0, fill_color=WRONG, fill_opacity=.95).move_to([-2.5 + .92 * k, -2.25, 0]) for k in range(10)]); self.play(FadeIn(cap), LaggedStart(*[FadeIn(q) for q in full], lag_ratio=.08), run_time=.8); self.on("b1", "about", d=-.2)
        self.play(LaggedStart(*[q.animate.set_fill(FAINT) for q in list(full)[:0:-1]], lag_ratio=.12), *[q.animate.set_opacity(.25) for l in red for q in l], run_time=1.1); ten = label("a tenth, once the copies are gone", .95, -3.15, 26, INK); self.play(FadeIn(ten), run_time=.3)
        # ---- the years
        self.until(self.T["c1"] - .1); P = Painted(rack, live=False, crawl=0., on=1., at=-5., other=.92, drop=0., ring=0., q=0.); self.play(*[FadeOut(q) for q in (M_, says, red, cap, full, ten, src)], run_time=.4); self.add(P); yl = VGroup(*[label(str(y), x, -3.86, 25, SOFT) for x, y in zip(RX, YEARS)]); self.remove(ill); self.play(P.to("crawl", 4., rate_func=linear), LaggedStart(*[FadeIn(q) for q in yl], lag_ratio=.12), run_time=1.6)
        self.play(P.to("crawl", 11., rate_func=linear), run_time=self.left("c1", "hugging", 0, .2)); pl = plate("over 90 visits in ten years, one shown for each year", 0, 2.2, 30); self.on("c1", "more"); self.play(FadeIn(pl), run_time=.3); self.on("c1", "they", d=-.1); self.play(FadeOut(pl), run_time=.3); self.on("c1", "once", d=-.8); o = plate("keep every page only once", 0, 2.2, 38); self.play(FadeIn(o), run_time=.3)
        # ---- the bread page, backwards
        self.until(self.T["d1"] - .1); self.play(FadeOut(o), P.to("at", 10.), run_time=.4); self.on("d1", "worked"); self.play(P.to("at", 0., rate_func=smooth), run_time=1.0); self.play(P.to("at", 10., rate_func=smooth), P.to("other", .12), run_time=.7); self.on("d1", "2023"); self.play(yl[10].animate.set_color(INK), run_time=.25); self.on("d1", "keep"); self.play(P.to("ring", 1.), run_time=.35)
        self.on("d2", "2022", d=-.3); self.play(P.to("at", 9.), run_time=.35); self.on("d2", "goes"); self.play(P.to("drop", 1.), run_time=.7); self.on("d2", "2021", d=-.2); self.play(P.to("at", 8.), run_time=.3); self.play(P.to("drop", 2.), run_time=.65); self.play(P.to("at", 0., rate_func=linear), P.to("drop", 10., rate_func=linear), run_time=max(2.0, self.T["d2"] + 7.0 - self.renderer.time))
        # ---- and what is left for 2013?
        self.until(self.T["e1"] + .1); self.play(P.to("other", .45), run_time=.6); self.on("e1", "left", d=-.3); q = label("?", RX[0], .1, 120, INK, "BOLD"); self.play(P.to("q", 1.), FadeIn(q, scale=.7), yl[0].animate.set_color(INK), P.to("at", 0.), P.to("other", .16), run_time=.6); self.play(q.animate(rate_func=there_and_back).scale(1.2), run_time=1.0); self.until(self.T["e1"] + 5.4); self.play(q.animate(rate_func=there_and_back).scale(1.2), run_time=1.0); self.finish(END)
