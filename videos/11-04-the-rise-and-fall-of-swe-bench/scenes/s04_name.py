"""11.4, scene 4: a sensible repair fails, because the test asks for a name that nobody told you."""
from kit import *

T = dict(a1=0.4, b1=10.2, b2=14.2, c1=21.7, c2=33.0, d1=38.4, d2=45.7, e1=49.9, e2=56.8)
END = 61.8
MUSIC = [(0, .4), (8, .15), (12, .4), (24, .45), (42, .5), (50, .7), (58, .3)]


class Keyhole(Canvas):
    """The test, opened: a brass plate with a slot for one particular name. no: the slot flashes red. glow: light behind it."""
    base = dict(no=0., glow=0.)
    def draw(self, g, v, t):
        planks(g, t, .9, 4); brass(g, 0, .2, 13.0, 6.5, 1., .1); gear(g, -5.1, -1.6, .85, 11, t * .15, C["amber"] * .8); gear(g, 5.1, -1.6, .85, 11, -t * .15, C["amber"] * .8); gear(g, 5.35, 2.1, .6, 9, t * .2, C["wood"] * 1.3); gear(g, -5.35, 2.1, .6, 9, -t * .2, C["wood"] * 1.3)
        e = mixc(C["dwood"], C["red"], v["no"]); g.rect(-4.3, .55, 4.3, 2.35, C["bark"], 1, 0, .3, e, .10 + .05 * v["no"]); g.rect(-4.1, .75, 4.1, 2.15, C["bulb"], .22 * v["glow"], .6 * v["glow"], .2)


R4 = np.random.default_rng(31); PICK = R4.permutation(500)[:138]; BAD = PICK[:82]
class Five(Canvas):
    """All 500 problems. step: 138 come forward. rim: 82 of them get a red rim. sort: the 82 gather on the right."""
    base = dict(step=0., rim=0., sort=0.)
    def draw(self, g, v, t):
        planks(g, t, .75, 3); x, y = place(500, 25, -6.8, 6.8, -3.1, 3.8); good = np.setdiff1d(np.arange(500), BAD); f = ease(0, 1, v["sort"]); X1, Y1 = place(418, 22, -6.8, 2.6, -3.1, 2.7); X2, Y2 = place(82, 7, 3.5, 6.75, -3.1, 2.7); x, y = x.copy(), y.copy(); x[good] += (X1 - x[good]) * f; y[good] += (Y1 - y[good]) * f; x[BAD] += (X2 - x[BAD]) * f; y[BAD] += (Y2 - y[BAD]) * f
        s = v["step"]; r = np.full(500, .125) - .02 * s; a = np.full(500, 1 - .62 * s * (1 - f)); lit = np.full(500, .35 - .3 * s * (1 - f)); r[PICK] = .125 + .04 * s * (1 - f); a[PICK] = 1; lit[PICK] = .35 + .6 * s * (1 - f); lit[good] = lit[good] * (1 - f) + .85 * f; lit[BAD] *= 1 - .8 * v["rim"]; lamps(g, x, y, r, lit, t, a)
        n = int(82 * v["rim"] + .5)
        for k in BAD[:n]: hatched(g, x[k], y[k], .14)


class Name(Sc):
    sid, T = "s04", T
    def construct(self):
        m = Fair(queue=1.); s, num, sold = signs(m); self.play(m.start(), *[FadeIn(q) for q in s.values()], FadeIn(own()), run_time=.35)
        self.on("a1", "you", d=-.1); c = card("your repair: ...", -2.1, -2.75, 48, fill="#FFF3D6"); self.play(FadeIn(c, shift=UP * .8), run_time=.35); self.on("a1", "board", d=-.3); c2 = card("max(0, 100 \u2212 sold)", -2.1, -2.75, 50, fill="#FFF3D6"); self.play(FadeOut(c), FadeIn(c2), view(m, -1.0, .5, 1.25), run_time=.45)
        z = num("0"); self.on("a1", "zero", 1, d=-.2); self.play(FadeOut(s["num"]), FadeIn(z), run_time=.4); self.play(bump(z, 1.2), run_time=.6)
        self.until(T["a1"] + 7.6); self.play(view(m, 0, 0, 1), m.to("gauge", 1), run_time=.6); self.play(m.to("jam", 1), run_time=.12); self.play(m.to("jam", .4), run_time=.12); self.play(m.to("jam", 1), run_time=.12)
        d = card("the test: not passed", -2.1, -2.75, 48, fill="#D9A441"); self.play(FadeOut(c2), FadeIn(d), run_time=.3); self.on("b1", "dark", d=-.2); self.play(m.to("night", .55), run_time=1.0)
        # ---- the test, opened
        self.until(T["b2"] - .25); k = Keyhole(); self.show(k, own()); self.play(k.to("glow", 1), run_time=.5); nm = label("never_below_zero", 0, 1.24, 60, GOLD, "BOLD").set_z_index(5); self.on("b2", "never", d=-.2); self.play(FadeIn(nm), run_time=.35)
        y = card("max(0, 100 \u2212 sold)", 0, -3.0, 54, fill="#FFF3D6"); self.play(FadeIn(y), run_time=.25); self.play(y.animate.shift(UP * 2.65), run_time=.55); self.play(k.to("no", 1), y.animate.shift(DOWN * 1.1), run_time=.25); w = card("a name that nobody told you", 0, -2.95, 46); self.on("b2", "nobody", d=-.2); self.play(FadeIn(w), k.to("no", .4), run_time=.3)
        # ---- the real exam
        self.until(T["c1"] - .25); k = Keyhole(glow=1.); q = source("pylint-4551 \u00b7 OpenAI, 23 February 2026"); nm = label("get_annotation", 0, 1.22, 72, GOLD, "BOLD").set_z_index(5); w = card(["a real one: \u201cnot mentioned", "in the problem description\u201d"], 0, -1.35, 46); self.show(k, nm, w, q)
        self.on("c1", "138", d=-.6); m = Five(); q = source("OpenAI, 23 February 2026"); self.show(m, q); self.play(m.to("step", 1), run_time=.7); c = card("138 that a model kept failing", 0, .35, 52); self.play(FadeIn(c), run_time=.25); self.until(T["c1"] + 6.0); self.play(FadeOut(c), m.to("rim", 1), run_time=1.3); c = card("59% of the 138", 0, .35, 76); self.play(FadeIn(c), run_time=.3)
        self.on("c2", "whole", d=-.6); self.play(FadeOut(c), run_time=.2); c = card("not 59% of all 500", 0, .35, 64); self.play(FadeIn(c), run_time=.3)
        self.until(T["d1"] - .1); self.play(FadeOut(c), run_time=.2); self.play(m.to("sort", 1), run_time=1.2); c = VGroup(card("418", -2.1, 3.35, 38), card("82 of 500", 5.1, 3.35, 38)); self.play(FadeIn(c), run_time=.3)
        # ---- eighty-four, and ninety-seven
        self.until(T["d2"] - .25); m = Towers(l=81., right=0., cx=-2.3, cy=1.35, cz=1.5, night=.4); q = source("our own sum, from OpenAI\u2019s audit"); self.show(m, q); self.on("d2", "perfect", d=-.3); self.play(m.to("line", 1), run_time=.7); w = card(["a perfect", "programmer: 84"], 3.4, .75, 42); self.play(FadeIn(w), run_time=.3)
        self.until(T["e1"]); q2 = source("Claude Opus 5, by Anthropic \u00b7 measured by Vals AI, 1 September 2026"); self.play(FadeOut(q), FadeIn(q2), run_time=.3); self.play(m.to("l", 84), run_time=.8); self.on("e1", "97", d=-.6); self.play(m.to("l", 97), run_time=1.1); big_ = card("97", -.6, 2.45, 100, fill="#FFE680"); self.play(FadeIn(big_, scale=.8), m.to("ring", .6), run_time=.35); self.play(m.to("ring", 0), run_time=1.0)
        self.on("e2", "exam", d=-.3); e = card(["more than a perfect", "programmer should get?"], 2.9, -1.95, 42); self.play(FadeIn(e), run_time=.35); self.close(END, .3)
