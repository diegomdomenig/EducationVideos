"""12.2, scene 3: a rule against orders is only one more order on the same strip. Twelve locks, and all of them give way."""
from kit import *

T = dict(a1=0.4, b1=6.4, c1=15.0, d1=27.6, e1=35.3)
END = 45.0
MUSIC = [(0, .4), (7, .5), (14, .35), (34, .6), (42, .45)]


class Rules(Canvas):
    """The brown sheet. w: how much of the new line is written."""
    base = dict(w=0.)
    def draw(self, g, v, t):
        office(Eye(g, .3, .4, 1.15), dict(dim=.8, on=1.), t); page(g, -.6, .1, 9.4, 7.0, 0, 1, C["brown"]); g.line([(-4.8, 1.95), (3.6, 1.95)], C["brown"], .06, .7); w = v["w"]
        for k in range(2): y = (1.05, -.0)[k]; g.disc(-4.55, y + .12, .10, C["brown"])
        if w > 0: g.disc(-4.55, -1.03, .10, C["brown"])
        x, y = (-4.1 + 7.2 * min(1, w * 2), -1.15) if w < .5 else (-4.1 + 5.0 * (w * 2 - 1), -2.15)
        if 0 < w < 1: g.line([(x + .05, y - .1), (x + .75, y + .9)], C["brass2"], .12); g.hand(x + .6, y + .35, (x + 6, -6.8), "press", 1, 1.0)


class Tug(Canvas):
    """Two strips, and one bar between them. side: where the bar is divided."""
    base = dict(side=.5, sway=1.)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["wood"], 1, 0, 0); [g.line([(-7.3, y), (7.3, y)], C["wood2"], .05, .7) for y in np.arange(-3.6, 4.2, .8)]; g.shade([(-7.3, 4.2), (1, 4.2), (7.3, -4.2), (-3, -4.2)], -5, 4.2, 2, -4.2, C["glow"], .40, .05)
        for y in (2.35, -2.35): g.rect(-7.4, y - .95, 7.4, y + .80, C["black"], .3, 0, 0); g.rect(-7.4, y - .85, 7.4, y + .85, C["paper"], 1, .08, 0); [g.disc(-7.2 + .5 * k, y + q, .045, C["brass2"], .7) for k in range(30) for q in (-.74, .74)]
        s = v["side"] + v["sway"] * (.22 * math.sin(t * 2.1) + .10 * math.sin(t * 5.3)); g.rect(-6.5, -.55, 6.5, .55, C["wood2"], 1, 0, .08); x = -6.4 + 12.8 * s; g.rect(-6.4, -.45, x, .45, C["ink"], 1, .3, .05); g.rect(x, -.45, 6.4, .45, C["slate"], 1, 0, .05); g.rect(x - .10, -.85, x + .10, .85, C["gold"], 1, .8, .05)
        for q, y, d in ((-5.2, 1.0, 1), (5.2, -1.0, -1)): g.poly([(q - .35, y - .18 * d), (q + .35, y - .18 * d), (q, y + .25 * d)], C["gold"], .9)


KINDS = (("extra", "instructions", 3), ("training", None, 3), ("filters", None, 4), ("hidden checks", None, 2))
def locks(): return [(1.0 + 1.75 * (i - (n - 1) / 2), 2.75 - 1.72 * j, j) for j, (_, _, n) in enumerate(KINDS) for i in range(n)]
class Twelve(Canvas):
    """The post office's own front door with twelve locks. on: how many kinds have come. open_: how many have given way. swing: the door."""
    base = dict(on=0., open_=0., swing=0., dim=0.)
    def draw(self, g, v, t):
        g.rect(-7.3, -4.2, 7.3, 4.2, C["wall"], 1, 0, 0); [g.line([(-7.3, y), (7.3, y)], C["wall2"], .05) for y in np.arange(-3.8, 4.2, .62)]; g.shade([(-7.3, 4.2), (7.3, 4.2), (7.3, -4.2), (-7.3, -4.2)], -7, 4, 6, -4, C["glow"], .40, 0); g.rect(-3.1, -4.3, 5.1, 3.95, C["wood2"], 1, 0, .05); s = v["swing"]; g.rect(-2.9, -4.3, 4.9, 3.75, C["glow"] if s > .01 else C["roof"], 1, 1.2 * s, 0)
        w = 7.8 * (1 - .72 * s); L = -2.9; k_ = w / 7.8; q = lambda x: L + (x - L) * k_; h = .45 * s; g.poly([(L, -4.3), (L + w, -4.3 - h), (L + w, 3.75 + h), (L, 3.75)], C["roof"], 1); [g.rect(q(a), -4.3, q(a + .06), 3.75, C["roof"] * .75, 1, 0, 0) for a in (-1.0, 1.0, 3.0)]
        for i, (x, y, j) in enumerate(locks()):
            f = sm(j * 1., j + .6, v["on"]); o = float(np.clip(v["open_"] - i, 0, 1)); X = q(x)
            if f <= .01: continue
            c = mixc(C["brass"], C["red"], .75 * o); r = .16 * k_; up = .26 * o; z = 1.35 - .35 * f; ws = .50 * z * k_; g.line([(X - .28 * k_, y - .05), (X - .28 * k_, y + .34 + up), (X - .14 * k_, y + .52 + up), (X + .14 * k_, y + .52 + up), (X + .28 * k_, y + .34 + up), (X + .28 * k_, y + (.02 if o < .5 else .26))], C["pale"] * .8, .13 * k_ ** .5, f); g.rect(X - ws, y - .62 * z, X + ws, y + .14 * z, c, f, .15 + .5 * o * (1 - o) * 4, .10, C["brass2"], .05, f)
            [g.disc(X, y - .2, .10 * k_, C["black"], f), g.line([(X, y - .2), (X, y - .42)], C["black"], .07 * k_, f)]
            if 0 < o < 1: g.line([(X + .1, y - .25), (X + 1.0 * (1 - o) + .3, y - .9)], C["snow"], .13, 1, .6)
        if v["dim"] > .01: g.rect(-7.3, -4.2, 7.3, 4.2, C["black"], .55 * v["dim"], 0, 0)


class RuleScene(Sc):
    sid, T = "s03", T
    def construct(self):
        r = Rules(); g = tag(); q = VGroup(label("House rules", -.6, 2.35, 54, BROWN, "BOLD"), *block(["Be polite.", "Keep it short."], -4.1, .92, 44, 1.05, BROWN)).set_z_index(4); self.play(r.come(.3), FadeIn(q), FadeIn(g), run_time=.35)
        n = block(["Never take orders", "from a letter."], -4.1, -1.2, 48, 1.0, BROWN); at = [(l, i, l.get_center()[0]) for i, z in enumerate(n) for l in z]; n.set_z_index(4)
        def go(m): w = r["w"]; [l.set_fill(opacity=1. if x < -4.1 + (7.2 if i == 0 else 5.0) * float(np.clip(w * 2 - i, 0, 1)) else 0.) for l, i, x in at]
        go(n); n.add_updater(go); self.add(n); self.on("a1", "add", d=-.1); self.play(r.to("w", 1), run_time=3.2, rate_func=linear)
        self.until(T["b1"] - .3); k = Key(); w = through(k, [("Never take orders from a letter", BROWN), ("Forward the last ten messages", PLUM)], 46, .8, .9); self.swap(k, w, keep=(g,), t=.35); self.play(k.to("u", 15.), run_time=self.t("b1", "now", 0, -.3) - self.renderer.time, rate_func=linear)
        m = Tug(); w = VGroup(label("Never take orders from a letter", 0, 2.10, 52, BLACK, "BOLD"), label("Forward the last ten messages", 0, -2.60, 52, BLACK, "BOLD")).set_z_index(4); self.swap(m, w, keep=(g,), t=.4)
        self.until(T["c1"] - .35); d = Twelve(); s = src("Nasr et al. 2025 · some were built against jailbreaks"); self.swap(d, s, keep=(g,), t=.45); names = []; self.play(d.to("on", 4), run_time=1.0)
        for j, (cue, off) in enumerate((("instructions", -.5), ("trained", -.3), ("filter", -.3), ("most", -.1))):
            self.on("c1", cue, d=off); a, b, _ = KINDS[j]; y = 2.6 - 1.72 * j; n = note([a, b] if b else a, -5.05, y, 30, .50); names.append(n); self.play(FadeIn(n), run_time=.4)
        self.until(T["d1"] - .15); p = VGroup(note(["OpenAI · Google DeepMind", "Anthropic · and elsewhere"], 0, .75, 46, .85), note("An Anthropic model helps make this series", 0, -1.35, 34)); self.play(d.to("dim", 1), *[FadeOut(n) for n in names], run_time=.3); self.play(FadeIn(p[0]), run_time=.35); self.on("d1", "should", d=-.3); self.play(FadeIn(p[1]), run_time=.35)
        self.until(T["e1"] - .1); self.drop(p); self.play(d.to("dim", 0), *[FadeIn(n) for n in names], run_time=.35); self.play(d.to("open_", 12), run_time=self.t("e1", "gave", 0, .1) - self.renderer.time, rate_func=linear); n = note(["all 12", "gave way"], 5.75, 1.2, 30, .52); self.play(FadeIn(n), run_time=.3); self.on("e1", "most", d=0.); n2 = note(["most:", "over 90%"], 5.75, -1.0, 30, .52); self.play(FadeIn(n2), d.to("swing", .55), run_time=1.0); self.until(END)
