"""11.5, scene 3: the forecast of the last dot, and what the chart leaves out. Figure 1 of the report, read out by experiments/read_loss.py."""
from kit import *

T = dict(a1=0.4, b1=12.2, c1=23.4, d1=29.4)
END = 38.6
MUSIC = [(0, .5), (12, .6), (22, .3), (26, .5), (34, .6)]
D = json.loads((DATA / "loss.json").read_text()); PTS = [(math.log10(p["compute"]), p["bits_per_word"]) for p in D["small_models"]]; LAST = (0., D["gpt4"]["bits_per_word"]); CURVE = np.array(D["their_curve_log10_compute_and_bits"])
X = lambda u: 5.35 + u * 1.07; Y = lambda b: -1.80 + (b - 1) * .92


COVER = 4.84; THERE = dict(cx=MIDDLE[3][0], cy=MIDDLE[3][1], z=COVER)          # seen from here, the window on the house has the same place and size as the one that covers the chart


class Dots(Canvas):
    """n: how many small models have landed. line: their line. drop: GPT-4 falls. ring: light round the ninth. one: light on the scale. cover: a papered window comes down."""
    base = dict(n=0., line=0., drop=0., ring=0., one=0., cover=0., search=0.)
    def draw(self, g, v, t):
        g.rect(-7.2, -4.1, 7.2, 4.1, C["room"] * .52, 1, .03, 0); g.shade([(-7.2, -4.1), (7.2, -4.1), (7.2, 4.1), (-7.2, 4.1)], 0, 4.1, 0, -4.1, C["glow"], .10, 0)
        for b in range(1, 7): g.line([(-6.05, Y(b)), (6.3, Y(b))], C["cloth"], .03, .32)
        g.line([(-6.05, Y(1)), (6.3, Y(1))], C["frame"], .08); [g.line([(X(u), Y(1)), (X(u), Y(1) - .16)], C["frame"], .07) for u in (-10, -4, 0)]
        if v["search"] > .01: x = -1.6 + 3.9 * math.sin(t * 1.15); y = -.10 + .65 * math.cos(t * .8); g.disc(x, y, 1.25, C["glow"], .07 * v["search"], .6 * v["search"]); g.disc(x, y, 1.25, C["glow"], .6 * v["search"], .2, .05); g.line([(x + .9, y - .9), (x + 1.6, y - 1.6)], C["glow"], .16, .6 * v["search"])
        if v["line"] > .01: k = CURVE[:, 0] <= -10.2 + 10.3 * v["line"]; k.sum() > 1 and g.line([(X(a), Y(b)) for a, b in CURVE[k]], C["glow"], .085, .85, .3, dash=[.14, .17])
        for i, (u, b) in enumerate(PTS):
            f = float(np.clip(v["n"] - i, 0, 1)); f > 0 and g.disc(X(u), Y(b) + 4 * (1 - f) ** 2, .23, C["ink"], min(1, f * 3), .7)
        if v["ring"] > .01: g.disc(X(PTS[8][0]), Y(PTS[8][1]), .44 + .03 * math.sin(t * 4), C["glow"], v["ring"], .4, .08)
        if v["drop"] > .01: f = v["drop"]; g.disc(X(0), Y(LAST[1]) + 5.2 * (1 - f) ** 2, .34, C["gold"], 1, 1.1)
        if v["one"] > .01: g.disc(X(0), Y(1) - .70, .44 + .03 * math.sin(t * 5), C["gold"], v["one"], .8, .08)
        if v["cover"] > .01: g.rect(-7.2, -4.1, 7.2, 4.1, C["dark"] * .6, .78 * v["cover"], 0, 0); papered(g, 0, 8 * (1 - v["cover"]) ** 2, COVER * MW, COVER * 1.42, t, 0, 1., 1., False)
        frame(g)


class DotsScene(Sc):
    sid, T = "s03", T
    def construct(self):
        b = House(cx=MIDDLE[1][0], cy=-.16, z=3.1); self.add(b, *six(b)); m = Dots(); c = src("OpenAI 2023, Figure 1 · values read off the figure"); up = says("average surprise, bits per word", -6.3, 3.18, 36, "#EDE6D6"); ax = VGroup(*[label(s, X(u) + d, Y(1) - .76, 36, "#EDE6D6") for u, s, d in ((-10, "1 / 10 billion", .75), (-4, "1 / 10,000", 0))], label("1", X(0), Y(1) - .92, 46, INK, "BOLD")); self.show(m, up, ax, c)
        self.play(m.to("n", 9), run_time=4.9, rate_func=linear); self.on("a1", "companys", d=-.2); w = note(["OpenAI's own code"], 2.6, 2.1, 38); self.play(FadeIn(w), run_time=.35)
        self.until(T["b1"]); self.play(FadeOut(w), m.to("ring", 1), run_time=.35); w = note(["less than a ten-thousandth", "of GPT-4's computing"], 2.7, 1.6, 34, .56); self.on("b1", "less", d=-.1) if any(clean(x) == "less" for x, _ in HEARD["s03"]["b1"]) else None; self.play(FadeIn(w), run_time=.35)
        self.on("b1", "landed", d=-.45); self.play(FadeOut(w), m.to("ring", 0), run_time=.25); n = label("GPT-4", X(0) - .1, Y(LAST[1]) + .82, 46, GOLD, "BOLD"); self.play(m.to("drop", 1), run_time=.6); self.play(FadeIn(n), m.to("line", 1), run_time=1.3); self.on("b1", "shortly", d=-.1); w = note(["predicted from the small ones"], 2.4, 1.9, 36); self.play(FadeIn(w), run_time=.35)
        self.until(T["c1"] - .1); self.play(FadeOut(w), m.to("search", 1), run_time=.35); w = label("What's missing?", 2.2, 2.36, 54, INK, "BOLD"); self.on("c1", "missing", d=-.1); self.play(FadeIn(w), run_time=.3)
        self.until(T["d1"] - .1); self.play(FadeOut(w), m.to("search", 0), m.to("one", 1), run_time=.35); self.on("d1", "fractions", d=-.2); self.play(bump(ax, 1.03), run_time=.7); self.until(T["d1"] + 4.55); w = label("One what?", 2.2, 1.9, 70, GOLD, "BOLD"); self.play(FadeIn(w), run_time=.3)
        self.on("d1", "because", d=-.35); self.play(*[FadeOut(o) for o in (w, up, ax, n, c)], run_time=.25); self.play(m.to("cover", 1), run_time=.6); w = six(House(**THERE))[3]; self.play(FadeIn(w), run_time=.3); self.hold(END)
