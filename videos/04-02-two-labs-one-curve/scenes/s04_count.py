"""4.2, scene 4: back to the scene. Nine hundred runs, the first slope, and the word table that wasn't counted."""
from kit import *

T = dict(a1=0.5, b1=13.7, c1=26.1, d1=38.8, e1=54.5)
END = 59.6
MUSIC = [(0, .5), (13.5, .4), (20, .55), (26, .35), (38.8, .4), (54.5, .7), (57, .4)]
G = np.random.default_rng(11); NR = 900; SZ = G.uniform(0, 1, NR); LEN = G.uniform(.35, 1, NR); JIT = G.normal(0, .035, NR); U = np.linspace(0, 1, 22)
def curve(i): x = .06 * SZ[i] + U * (LEN[i] * .94); return -5.9 + 11.8 * x, 3.0 - 5.2 * (1 - np.exp(-(x - .04 * SZ[i]) * (5.2 - 2.4 * SZ[i]))) * (.50 + .53 * SZ[i]) + JIT[i]
RUNS = [np.column_stack(curve(i)) for i in range(NR)]; TINT = [rgb(GOLD) * (.45 + .55 * s) + rgb(OA) * .25 * (1 - s) for s in SZ]


def runs(m, c, v):
    n = v["n"] * NR; h = 14
    for i in range(int(min(n, NR))):
        f = float(np.clip((n - i) / 60, 0, 1)); k = max(2, int(22 * f)); stroke(c, RUNS[i][:k].tolist(), .014, np.clip(TINT[i], 0, 1), .42 * v["a"])
        if f < 1: disc(c, *RUNS[i][k - 1], .045, INK, v["a"])


VS = np.linspace(-1, 1, 11)
def valley(m, c, v):
    a = v["a"]; f = lambda u: -1.6 + 3.6 * np.asarray(u) ** 2 + .35 * np.asarray(u); x = np.linspace(-1.08, 1.08, 90); y = f(x); X = lambda u: 5.2 * u
    ink(c, SOFT, .10 * a); c.move_to(X(x[0]), -2.6); [c.line_to(X(p), q) for p, q in zip(x, y)]; c.line_to(X(x[-1]), -2.6); c.fill(); stroke(c, [(X(p), q) for p, q in zip(x, y)], .05, SOFT, .8 * a)
    for i, u in enumerate(VS): disc(c, X(u), f(u), .10 * ease(i * .07, i * .07 + .3, v["d"]), INK, a)
    r = v["roll"]
    if r > 0: u = -.049 + (.95 * np.exp(-3.2 * r) * np.cos(7 * r)) * (1 - ease(.85, 1, r)); gdot(c, X(u), f(u) + .13, .2, GOLD, a * min(1, 8 * r))


M = Map()
def chart(m, c, v):
    a = v["a"]; M.grid(c, v, a); M.rule(c, v, CHIN, 15.9, 19.6, DM, .75 * a * v["dm"], .03, [.05, .11]); M.rule(c, v, lambda l: KAPLAN(l), 15.9, 19.6, OA, .9 * a * v["oa"], .035, [.22, .13])
    if v["gh"] > 0:       # where the first dots would lie if their word tables were counted: the bill and the size are both too small by the same factor
        for i in range(11): n = DOTS["a"][i]; d = hidden(n) * v["gh"]; p, q = M.at(BUD[i] + d, n + d, v), M.at(BUD[i], n, v); ring(c, *p, .11, .035, INK, .8 * a * v["ga"]); arrow(c, p, (mix(p[0], q[0], .96), mix(p[1], q[1], .96)), .035, INK, .8 * a * v["ga"], .2) if d > .12 else None
    dots(c, M, v, v["s"], v["e"], a, v["n"], line=v["line"], l0=15.95)


def bars(m, c, v):
    """The smallest and the largest model, each drawn equally tall; the light part is the word table."""
    a = v["a"]; H = 5.2; y = -2.75
    for x, share, g in ((-2.9, 4.842 / 5.173, v["p"]), (2.7, .0841, v["q"])):
        if g <= 0: continue
        h = H * g; b = h * (1 - share); rect(c, x - 1.1, y, 2.2, b, OA, a); n = int(h * share / .16); o = mix(1, .16, v["hide"]); rect(c, x - 1.1, y + b, 2.2, h * share, INK, a * o * .92); [rect(c, x - 1.1, y + b + h * share * j / n, 2.2, .02, BG, a) for j in range(1, n)]; ink(c, INK, a); c.set_line_width(.04); c.set_dash([.12, .1] if v["hide"] > .5 else []); c.rectangle(x - 1.1, y, 2.2, h); c.stroke(); c.set_dash([])


class Count(Clocked):
    T = T
    def construct(self):
        R = Painted(runs, a=1., n=0., live=False); self.add(R); il = tag(); nm = label("Porian and colleagues, 2024", 2.6, 3.0, 36); self.play(R.to("n", .04), FadeIn(il), run_time=.4); self.at("a1", 1.4); self.go(FadeIn(nm), t=.4); self.go(R.to("n", 1.), t=7.4, rate_func=linear); big = VGroup(label("900+", 4.0, 1.5, 110, INK, "BOLD"), label("training runs", 4.0, .82, 38)); self.at("a1", 10.5); self.go(R.to("a", .55), FadeIn(big, scale=1.1), t=.5)
        V = Painted(valley, a=0., d=0., roll=0.); self.at("b1", -.25); self.play(FadeOut(R), FadeOut(nm), FadeOut(big), FadeIn(V), V.to("a", 1.), run_time=.4); self.remove(R); ax = VGroup(label("small model", -4.6, -3.1, 28, SOFT), label("large model", 4.6, -3.1, 28, SOFT), label("one budget", 0, 2.6, 38), label("surprise", -6.1, .5, 28, SOFT)); self.play(V.to("d", 1.), FadeIn(ax), run_time=.7); self.go(V.to("roll", 1.), t=1.5, rate_func=linear); w = label("the best size", 0, -.85, 34, GOLD); self.go(FadeIn(w), t=.3)
        # ---- the chart
        C = Painted(chart, a=1., s=0., e=0., n=0., line=0., dm=0., oa=0., gh=0., ga=0., **VIEW); fr, nx = M.frame(), M.names(C); src = source("Porian et al. 2024, Figure 1"); self.at("b1", 4.0); self.go(FadeOut(ax), FadeOut(w), FadeOut(il), t=.2); self.go(FadeOut(V), FadeIn(C), FadeIn(fr), FadeIn(nx), FadeIn(src), t=.3); self.remove(V); self.go(C.to("n", 11.), t=1.3, rate_func=linear); self.go(C.to("line", 1.), t=.7); r = reading("0.84"); self.at("b1", 7.0); self.go(FadeIn(r, scale=1.15), t=.35)
        self.at("b1", 9.4); o = label("OpenAI published 0.73", 4.0, -1.0, 28, OA); self.go(C.to("oa", 1.), FadeIn(o), t=.5)
        # ---- counting
        self.at("c1", -.2); B = Painted(bars, a=1., p=0., q=0., hide=0.); self.play(*[FadeOut(x) for x in (C, fr, nx, r, o)], FadeIn(B), run_time=.4); self.remove(C, nx); s2 = source("Porian et al. 2024, Table 2; each drawn equally tall"); self.play(B.to("p", 1.), FadeOut(src), FadeIn(s2), run_time=1.1); t1 = VGroup(label("smallest model", -2.9, 2.9, 32), label("5.2 million", -5.5, .3, 34, INK, "BOLD")); self.at("c1", 2.4); self.go(FadeIn(t1), t=.4)
        self.at("c1", 5.4); wt = label("word table", -.55, .55, 30); self.go(B.to("hide", 1.), FadeIn(wt), t=.6); t2 = label("0.3 million", -5.45, -2.72, 34, OA, "BOLD"); self.at("c1", 7.3); self.go(FadeIn(t2), t1[1].animate.set_opacity(.3), t=.4); self.at("c1", 8.9); self.go(B.to("q", 1.), t=.9); t3 = VGroup(label("largest model", 2.7, 2.9, 32), label("902 million", 5.35, .3, 34, INK, "BOLD"), label("only 8%", 5.1, 2.12, 30)); self.go(FadeIn(t3), t=.35)
        self.at("d1", 1.6); d16 = label("÷ 16", -5.45, -1.3, 60, GOLD, "BOLD"); self.go(FadeIn(d16, scale=1.3), t=.35)
        self.at("d1", 4.0); C.set(oa=0.); C2 = Painted(chart, a=1., s=0., e=0., n=11., line=1., dm=0., oa=0., gh=1., ga=0., **VIEW); fr, nx = M.frame(), M.names(C2); src = source("Porian et al. 2024, Figure 1; arrows: our estimate from their Table 2"); r = reading("0.84"); self.play(*[FadeOut(x) for x in (B, t1, t2, t3, wt, d16, s2)], *[FadeIn(x) for x in (C2, fr, nx, src, r)], run_time=.45); self.remove(B)
        self.at("d1", 6.0); self.go(C2.to("ga", 1.), t=.6); k = VGroup(label("counted in full", -2.55, .55, 27), label("as written down", 1.1, -1.75, 27, GOLD)); self.go(FadeIn(k), t=.4)
        self.at("d1", 9.7); q = VGroup(RoundedRectangle(width=5.6, height=1.75, corner_radius=.12, stroke_color=OA, stroke_width=2, fill_color=PANEL, fill_opacity=.96).move_to([3.3, -1.75, 0]), typed(["“… significantly cleaner", "scaling laws”"], .8, -1.35, 32, .5), typed(["Kaplan et al. 2020, p. 6"], .8, -2.4, 20, color=OA)); self.go(FadeOut(k[1]), FadeIn(q), t=.45)
        self.at("e1", -.1); self.go(C2.to("ga", 0.), FadeOut(k[0]), FadeOut(q), C2.to("dm", 1.), t=.4); r2 = reading("0.71"); d = label("DeepMind 0.50", 4.75, 1.05, 26, DM); self.go(C2.to("s", 1.), FadeOut(r), t=1.4); self.go(FadeIn(r2, scale=1.15), FadeIn(d), t=.35); self.finish(END)
