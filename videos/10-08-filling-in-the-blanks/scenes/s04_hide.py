"""10.8, scene 4: how it's trained. One page is hidden and comes back; a picture can be half noise, a word can't."""
from kit import *

T = dict(a1=0.4, b1=21.8, c1=36.7)
END = 47.8
MUSIC = [(0, .4), (19, .6), (27, .4), (40, .5)]


class Hide(Canvas):
    """share: how much of the page is hidden. swap: the hidden places carry random words instead.
    seed: which places are hidden; every whole number is another draw."""
    base = dict(share=.5, swap=0., dim=1., seed=0.)
    def draw(self, g, v, t): R = np.random.default_rng(70 + int(v["seed"] + 1e-6)).permutation(256); d = np.clip(R - v["share"] * 256 + .5, 0, 1); page(g, FULL, t, d, None, "junk" if v["swap"] > .5 else "blank", v["dim"])


def cup_picture(n=44):
    """A cup in shades of grey, n by n points."""
    y, x = np.mgrid[0:n, 0:n] / (n - 1) * 2 - 1; y = -y; p = .16 + .10 * (y + 1) / 2; p = np.where(y < -.55, .10, p); half = .34 + .16 * (y + .6) / 1.1; body = (np.abs(x + .1) < half) & (y > -.6) & (y < .5); ring = np.hypot((x - .50) / .30, (y - .02) / .34); p = np.where((ring < 1) & (ring > .62) & (x > .28), .62, p); p = np.where(body, .92 - .38 * np.clip((x + .1) / half, -1, 1) ** 2 - .12 * (x > 0) * x, p); rim = np.hypot((x + .1) / .50, (y - .5) / .10); p = np.where(rim < 1, .72, p); p = np.where(rim < .8, .30, p); return p
CUP, GRAIN = cup_picture(), np.random.default_rng(4).normal(.5, .30, (8, 44, 44))


class Grain(Canvas):
    """noise: 0 the picture, 1 only grain."""
    base = dict(noise=0.)
    def draw(self, g, v, t): u = t * 3; k = int(u); z = GRAIN[k % 8]; q = v["noise"]; p = np.clip(CUP * (1 - q) + z * q, 0, 1); g.tiles(p[..., None] * C["warm"], (-6.7, -3.0, -.5, 3.2), 0., 1., .05); g.rect(-6.72, -3.02, -.48, 3.22, C["dark"], 0, 0, .05, C["edge"], .04, 1)


class HideScene(Sc):
    sid, T = "s04", T
    def construct(self):
        m = Hide(); ill = tag(); self.play(m.come(.25), FadeIn(ill), run_time=.3); L = [None]; Y = -3.5
        def say(s, col=INK): q = plate(s, 0, Y, 42, col); a = [FadeOut(L[0], run_time=.15)] if L[0] else []; L[0] = q; return Succession(*a, FadeIn(q, run_time=.2)) if a else FadeIn(q, run_time=.25)
        self.on("a1", "all", d=-.5); self.play(m.to("share", 1), say("all blanks"), run_time=.7); self.on("a1", "hardly", d=-.3); self.play(m.to("share", .04), say("hardly any"), run_time=.8); self.on("a1", "burt", 0, -.1); self.play(say("BERT"), run_time=.4); self.on("a1", "one", 0, -.3); self.play(m.to("share", .15), say("BERT: one word in seven"), run_time=.7); self.play(m.to("seed", 3, rate_func=linear), run_time=self.left("a1", "one", 1, -.1))
        self.on("a1", "one", 1, 0); self.play(say("training"), run_time=.4); self.play(m.to("seed", 6, rate_func=linear), run_time=self.left("a1", "random", d=-.35)); self.on("a1", "random", d=-.3)
        for q in (.8, .3, .62): self.play(m.to("share", q), say(f"hide {100 * q:.0f}%", GOLD), run_time=.42); self.wait(.16)
        self.on("a1", "almost", d=-.1); self.play(m.to("share", .02), say("almost nothing", GOLD), run_time=.6); self.on("a1", "all", 1, -.2); self.play(m.to("share", 1), say("all of it", GOLD), run_time=.6); self.on("a1", "writing", d=-.1); self.play(say("writing"), run_time=.4); self.play(m.to("share", 0, rate_func=linear), run_time=self.left("b1", d=.4))
        # ---- noise
        self.on("b1", "diffusion", d=-.2); p = plate("diffusion models", 0, .2, 84, INK, GOLD); self.play(FadeOut(L[0]), FadeIn(p), m.to("dim", .4), run_time=.35); self.on("b1", "ones", d=0); m = Grain(); w = tile("cup", 3.6, .1, 130, 2.6, 5.2); n1, n2 = label("a picture", -3.6, -3.6, 38, SOFT), label("a word", 3.6, -3.6, 38, SOFT); self.swap(m, w, n1, n2, t=.5); self.on("b1", "noise", d=-.5); self.play(m.to("noise", .55), run_time=.8); self.play(m.to("noise", .0), run_time=.6); self.on("b1", "while", d=0); self.play(m.to("noise", 1, rate_func=linear), run_time=self.left("b1", "there", d=.1))
        a, z = tile("cup", -4.15, .1, 118, 3.4, 5.0), tile("bottle", 4.15, .1, 118, 3.4, 5.0); q = label("?", 0, -.6, 190, GOLD); ln = DashedLine(A(-1.55, .1), A(1.55, .1), color=SLATE, stroke_width=5, dash_length=.16); self.on("b1", "word", 0, -.3); self.play(m.gone(.3), FadeOut(n1), FadeOut(n2), Transform(w, a), run_time=.5); self.remove(m); self.on("b1", "halfway", d=-.2); self.play(FadeIn(z), Create(ln), run_time=.4); self.play(FadeOut(ln), FadeIn(q, scale=.6), run_time=.35); self.play(bump(q), run_time=.7); self.on("b1", "hide", d=-.4); self.play(FadeOut(q), run_time=.2); ba, bz = blank(-4.15, .1, 5.0, 3.4, 7), blank(4.15, .1, 5.0, 3.4, 7); flip(self, [w, z], [ba, bz], t=.6)
        # ---- random words
        self.until(T["c1"] - .1); m = Hide(share=.62, swap=1.); s = src("Google DeepMind, DiffusionGemma, 2026"); i2 = tag(); self.swap(m, s, i2, t=.45); self.play(m.to("share", .35), run_time=1.4); self.on("c1", "one", d=-.3); row = lambda c, e, x=None, y=None: [tile(t_, X, .1, 62, 2.8, W_, INK, ed) for t_, X, W_, ed in (("until", -5.45, 2.35, EDGE), ("the", -3.35, 1.6, EDGE), (c, -.95, 2.95, x or EDGE), ("was", 1.6, 1.9, EDGE), (e, 4.55, 3.7, y or EDGE))]; R1 = row("cup", "river", None, WRONG); self.swap(*R1, keep=(i2,), t=.4); self.on("c1", "thrown", d=-.2); f = row("cup", "full", None, GOLD)[4]; self.play(R1[4].animate(rate_func=rate_functions.ease_in_quad).shift(DOWN * 5).rotate(.4), run_time=.45); self.remove(R1[4]); self.play(FadeIn(f, shift=DOWN * .8), run_time=.35)
        self.on("c1", "two", d=-.4); R2 = row("piano", "lemon"); self.play(FadeOut(R1[2]), FadeOut(f), run_time=.2); self.play(FadeIn(R2[2]), FadeIn(R2[4]), run_time=.25); self.on("c1", "change", d=-.1); R3 = row("cup", "empty", WRONG, WRONG); flip(self, [R2[2], R2[4]], [R3[2], R3[4]], t=.5); wall = Line(A(.59, -2.6), A(.59, 2.8), color=WRONG, stroke_width=14).set_z_index(9); self.on("c1", "cant", d=-.2); self.play(Create(wall), run_time=.35); self.play(bump(R3[2]), bump(R3[4]), run_time=.7); self.close(END, .35)
