"""11.4, scene 8: the next exam fills up too, and the question moves to the second tower."""
from kit import *

T = dict(a1=0.4, a2=4.3, b1=10.8, b2=19.2, c1=22.5, c2=25.2, d1=31.3, d2=39.3, e1=45.0, e2=50.7, f1=54.6, g1=62.9)
END = 70.9
MUSIC = [(0, .4), (11, .55), (22, .45), (31, .35), (46, .6), (57, .5), (66, .65), (72, .3)]


class Signpost(Canvas):
    """The way to a second fair. turn: the arm turns away from it again."""
    base = dict(turn=0.)
    def draw(self, g, v, t):
        sky(g, t); tent(g, 4.6, -2.3, 1.45, t, 1., .5); bunting(g, -8, 8, 4.1, t, 17, .5); [person(g, -6.4 + 1.05 * k, -3.5 - .1 * (k % 2), 1.7 - .1 * (k % 3), t, k, 1., 0, 0) for k in range(3)]
        g.rect(-1.75, -4.3, -1.45, 3.0, C["wood"], 1, 0, .04, C["dwood"], .03); f = math.cos(math.pi * v["turn"]); x = -1.6; w = 3.6 * f; col = C["cream"] if f > 0 else C["amber"] * .8; g.poly([(x - .5 * f, .9), (x + w, .9), (x + w + .75 * f, 1.65), (x + w, 2.4), (x - .5 * f, 2.4)], col, 1, .1); g.line([(x - .5 * f, .9), (x + w, .9), (x + w + .75 * f, 1.65), (x + w, 2.4), (x - .5 * f, 2.4)], C["dwood"], .06, close=True)


O731 = np.random.default_rng(41).permutation(731); FLAW = O731[:219]; OPENED = O731[:480]; GONE = O731[:89]
class Pro(Canvas):
    """731 problems. rim: about thirty percent get a red rim. mend: 480 are opened, mended or taken out, and 642 stay. lit: the best score on what is left."""
    base = dict(rim=0., mend=0., lit=0.)
    def draw(self, g, v, t):
        planks(g, t, .75, 3); x, y = place(731, 43, -6.9, 6.9, -3.1, 3.85); rank = np.empty(731); rank[O731] = np.arange(731); now = np.clip(v["mend"] * 480 * 1.05 - rank, 0, 1) * (rank < 480); a = np.ones(731); a[GONE] = 1 - .92 * now[GONE]; lit = .30 + .35 * now * (1 - now) * 4; lit = np.where(rank < 89, lit * a, lit + (.98 - lit) * v["lit"]); lamps(g, x, y, .105, lit, t, a); n = int(219 * v["rim"])
        for k in FLAW[:n]: hatched(g, x[k], y[k], .115, 1 - now[k])


class Lantern(Canvas):
    """Evening. The box, the machine and the notice board stand open, and people with lanterns look for mistakes. go: they arrive."""
    base = dict(go=0.)
    def draw(self, g, v, t):
        sky(g, t, 1.); tent(g, -5.2, -1.9, 1.0, t, 1., .9); wood(g, -1.6, -2.2, 6.6, 2.8, 7, C["wood"], 1., False, 8); g.rect(-1.75, 2.7, 6.75, 3.0, C["dwood"]); [g.rect(q - .13, -4.2, q + .13, 3.0, C["dwood"]) for q in (-1.6, 6.6)]
        r = np.random.default_rng(6)
        for k in range(21):
            x, y = -.85 + 1.14 * (k % 7), 1.95 - 1.55 * (k // 7); f = max(0, 1 - min(abs(x - LX(q, t, v["go"])) for q in range(4)) / 1.3); sheet_(g, x, y, .92, 1.28, r.uniform(-.08, .08), 6, k, 1., C["paper"] * (.55 + .45 * f), 0, .02 + .25 * f)
            if k in (3, 8, 12, 19) and f > .1: g.disc(x, y - .1, .36, C["red"], f, .3, .07)
        for q in range(4): x = LX(q, t, v["go"]); person(g, x, -3.85, 2.35, t, q, 1., .4, 0, .75, .1); g.disc(x + .52, -1.72, .20, C["bulb"], 1, 2.2); g.rect(x + .38, -1.50, x + .66, -1.42, C["dwood"])
def LX(q, t, go): return -.2 + 2.0 * q + .75 * math.sin(t * .45 + q * 1.7) + 9 * (1 - go) * (1 if q > 1 else -1)


class Report(Canvas):
    """A thick, famous report. leaf: how many pages have been turned: first full ones, then blank boxes."""
    base = dict(leaf=0.)
    def draw(self, g, v, t):
        planks(g, t, 1., 14); n = v["leaf"]; k = int(n); f = n - k
        for q in range(8): g.poly([(-6.1 - .05 * q, -3.55 + .05 * q), (6.1 + .05 * q, -3.55 + .05 * q), (6.1 + .05 * q, 3.4), (-6.1 - .05 * q, 3.4)], C["paper"] * (.70 + .03 * q)) if q < 7 else None
        def side(x0, x1, kind, sq=1.):
            g.poly([(0, -3.3), (x0 + (x1 - x0), -3.3), (x1, 3.55), (0, 3.55)], C["cream"], 1, .04); s = 1 if x1 > 0 else -1; w = abs(x1)
            if w < .3: return
            for q in range(3):
                y = 2.35 - 2.1 * q; a, b = sorted((s * w * .10, s * w * .92))
                if kind == 0: g.line([(a, y + .45), (a + (b - a) * .55, y + .45)], C["ink2"], .10, .7); [g.rect(a + (b - a) * (z / 7), y - 1.2, a + (b - a) * (z / 7 + .10), y - 1.2 + 1.35 * (.70 + .28 * math.sin(z * 2 + q * 3 + k) ** 2), C["amber"], 1, .2, .02) for z in range(7)]
                else: g.line([(a, y + .45), (a + (b - a) * .4, y + .45)], C["ink2"], .10, .7); g.line([(a, y - 1.2), (b, y - 1.2), (b, y + .2), (a, y + .2)], C["ink2"], .045, .75, close=True, dash=[.16, .12])
        kind = lambda j: 0 if j < 2 else 1
        side(0, -5.9, kind(k)); side(0, 5.9, kind(k + 1 if f > 0 else k)); 
        if 0 < f < 1: c = math.cos(math.pi * f); side(0, 5.9 * c, kind(k) if c > 0 else kind(k + 1))
        g.line([(0, -3.5), (0, 3.55)], C["dwood"], .10)


class Sheet23(Canvas):
    def draw(self, g, v, t): planks(g, t, 1., 12); sheet_(g, 0, -.1, 12.6, 6.4, -.010, 0, 0, 1., C["paper"], 0, .1); [g.line([(-5.5, y), (-5.5 + w, y)], C["ink2"], .09, .3) for y, w in ((2.45, 9.2), (-1.7, 10.2), (-2.25, 9.3), (-2.8, 6.1))]


class Used(Sc):
    sid, T = "s08", T
    def construct(self):
        m = Signpost(); lab = on("SWE-bench Pro", .35, 1.48, 33); d = card("February 2026", -4.45, 3.0, 38); self.play(m.start(), FadeIn(lab), FadeIn(d), run_time=.35); self.until(T["a2"] - .1); m = Pro(); q = source("OpenAI, 8 July 2026, an estimate"); self.show(m, q); self.until(T["a2"] + 1.3); self.play(m.to("rim", 1), run_time=1.3, rate_func=linear); c = card("July: about 30% broken", 0, .4, 64); self.play(FadeIn(c), run_time=.3)
        self.on("a2", "took", d=-.4); m = Signpost(); lab = on("SWE-bench Pro", .35, 1.48, 33); d = card("July 2026", -4.45, 3.0, 38); self.show(m, lab, d, t=.2); self.play(FadeOut(lab), run_time=.12); self.play(m.to("turn", 1), run_time=.7)
        self.until(T["b1"] - .2); m = Pro(rim=1.); q = source("Dan et al., October 2026 \u00b7 Claude Opus 5, by Anthropic \u00b7 hard selection: 53 to 98%"); self.show(m, q); self.play(m.to("mend", 1), run_time=2.0, rate_func=linear); c = card("480 of 731 mended or removed", 0, .4, 56); self.play(FadeIn(c), run_time=.3); self.on("b1", "99%", d=-.9); self.play(FadeOut(c), m.to("lit", 1), run_time=.8); c = card("99%", 0, .4, 130, fill="#FFE680"); self.play(FadeIn(c, scale=.9), run_time=.3)
        self.on("b2", "still", d=-.2); c2 = card("still only: does it pass the tests?", 0, .4, 54); self.play(FadeOut(c), FadeIn(c2), run_time=.35)
        # ---- one that asks the second question
        self.until(T["c1"] - .2); m = Towers(l=0., cloth=0., left=0., xr=4.3, night=.3); p = card(["would a", "maintainer", "take it?"], 1.6, -2.35, 34); q = source("FrontierCode 2.0, Cognition, October 2026 \u00b7 Claude Opus 5.5, by Anthropic"); self.show(m, p, q); L = VGroup(*[card(s, -3.4, y, 46) for s, y in (("does it work?", 2.4), ("nothing else broken?", .95), ("tidy enough to keep?", -.5))])
        self.on("c2", "write", d=-.3); [self.play(FadeIn(c, shift=RIGHT * .3), run_time=.35) for c in L]; self.on("c2", "just", d=-.9); n = score(m, "r", -1.75, 84); self.add(n); self.play(m.to("r", 47), run_time=1.1)
        # ---- 2023
        self.until(T["d1"] - .2); m = Towers(l=67., right=0., cx=-2.3, cy=1.0, cz=1.45, night=.45); q = source("METR\u2019s sample, models of 2024\u201325"); c = card(["does a high score", "settle it?"], 2.6, 1.0, 56); self.show(m, c, q); self.on("d1", "people", d=-.2)
        m = Sheet23(); q = source("Jimenez et al. 2023, SWE-bench, page 10"); lines = VGroup(on("\u201crelying solely on this method is", -5.5, 1.3, 45, left=True), on("insufficient to guarantee reliable", -5.5, .3, 45, left=True), on("performance of model generations\u201d", -5.5, -.7, 45, left=True)); h = VGroup(*[highlight(k, "#FFD54A", .8).set_z_index(2) for k in lines]); self.show(m, lines, q); self.on("d2", "relying", d=-.1); [self.play(swipe(k), run_time=.95) for k in h]
        # ---- used up
        self.until(T["e1"] - .2); m = Towers(l=67., r=45., cloth=0., night=.55); A_, B_ = two_signs(); q = source("METR\u2019s sample, models of 2024\u201325"); self.show(m, A_, B_, q); nr = score(m, "r", -1.65, 84); nl = score(m, "l", 1.65, 84); self.add(nl, nr); self.on("e1", "question", d=-.2); self.play(bump(B_, 1.15), run_time=.8)
        self.on("e2", "failure", d=.1); self.play(FadeOut(nl), FadeOut(A_), run_time=.25); b = card("2023 \u2013 2026", -1.5, -2.9, 46, fill="#D9A441"); self.play(m.to("l", 0), FadeIn(b), m.to("night", .8), run_time=1.8)
        # ---- all of it was public
        self.until(T["f1"] - .2); m = Lantern(go=.55); self.show(m); self.play(m.to("go", 1), run_time=.6); W = [("problems", "the problems"), ("answers", "the answers"), ("runs", "the runs")]; c = None
        for w, s in W: self.on("f1", w, d=-.2); n = card(s, -4.6, 3.1, 48); self.play(FadeIn(n), *([FadeOut(c)] if c else []), run_time=.25); c = n
        self.on("f1", "public", d=-.2); n = card("all public", -4.6, 3.1, 52, fill="#FFE680"); self.play(FadeIn(n), FadeOut(c), run_time=.25)
        self.until(T["g1"] - .2); m = Report(); self.show(m); self.on("g1", "high", d=-1.0); self.play(m.to("leaf", 1), run_time=.8); self.on("g1", "leaves", d=-.4); self.play(m.to("leaf", 3), run_time=1.5); self.until(T["g1"] + 5.0); m = Towers(left=0., right=0., night=1.); self.show(m); endcard(self, "What GPT-4\u2019s Report Left Out", END, (0, 1.15))

