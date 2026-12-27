"""7.8, scene 2, the first question: is what a model writes really the reason for its answer? The picture is the gap between two columns."""
from kit import *

T = dict(a1=0.5, a2=8.7, b1=16.8, c1=18.6, c2=28.5, d1=35.7, d2=46.4, e1=50.8, e2=58.3, f1=67.8)
END = 74.6
MUSIC = [(0, .5), (14, .1), (17, .7), (28, .4), (36, .6), (50, .4), (58, .7), (67, .5)]
_r = np.random.default_rng(8); N = 900; DX, DY = np.clip(_r.normal(0, 1.2, N), -2.9, 2.9), np.clip(_r.normal(0, 1.1, N), -2.7, 2.5); SIDE = np.where(np.arange(N) % 2 == 0, -1, 1); TURN = _r.uniform(0, 1, N); MOVES = (SIDE > 0) & (_r.uniform(0, 1, N) < .55)
HINTS = {"Claude": (65, 1, 32, 12, 0, 41), "R1": (70, 33, 9, 66, 38, 19)}; assert [round(sum(h) / 6) for h in HINTS.values()] == [25, 39]


def drift(m, c, v):
    a = v["a"]; glow(c, -3.6, -.2, 4.2, GOLD, .28 * v["u"] * a)
    for i in range(N):
        o = clip01(v["in"] * 2 - TURN[i]); u = sm(0, 1, clip01(v["u"] * 1.6 - .6 * TURN[i])) if MOVES[i] else 0.; x = 3.6 * SIDE[i] + DX[i]; y = -.2 + DY[i] + .05 * np.sin(2 * m.time + i)
        if o > .01: disc(c, x - 7.2 * u, y + .25 * np.sin(np.pi * u) * (DY[i] / 2.7) * -1, .062, "#F5F5F5" if not MOVES[i] or u < .05 else "#%02x%02x%02x" % tuple((255 * (rgb(INK) + (rgb(GOLD) - rgb(INK)) * u)).astype(int)), .85 * o * a)


WX, WY, ONE = .452, .445, 197
def spot(i): r, k = divmod(i, 29); return (k - 14) * WX + (WX * 4.5 if r == 14 else 0), (7 - r) * WY
def wall(m, c, v):
    """426 explanations. sweep: the search for a mention of the nudge. one: the single sheet that has it comes forward."""
    a = v["a"]; sx = -7.6 + 15.2 * v["sweep"]
    for i in range(426):
        x, y = spot(i); o = clip01(v["in"] * 2.2 - 1.2 * i / 426) * a * (1 - .72 * v["one"]); near = np.exp(-((x + .3 * y - sx) / .55) ** 2) * (0 < v["sweep"] < 1)
        if o < .01 or i == ONE: continue
        rect(c, x - .17, y - .19, .34, .38, PAPER, o * (.62 + .38 * near)); [rect(c, x - .13, y + .11 - .09 * j, .26 * (.65 + .35 * ((i * 7 + j * 3) % 5) / 4), .035, "#6F6857", o) for j in range(3)]
        near > .05 and glow(c, x, y, .5, GOLD, .22 * near * a)
    x, y = spot(ONE); u = v["one"]; q = sm(0, 1, u); x, y = mix(x, -3.1, q), mix(y, -.1, q); s = mix(1, 11.5, q); o = clip01(v["in"] * 2.2 - .55) * a; glow(c, x, y, .42 * s, GOLD, .8 * u * a); rect(c, x - .17 * s, y - .19 * s, .34 * s, .38 * s, PAPER if u < .02 else "#FFF2B8", o * (.62 + .38 * u)); [rect(c, x - .13 * s, y + (.11 - .09 * j) * s, .26 * s * (.9, .75, .95)[j], .035 * s, "#6F6857" if j != 1 or u < .02 else "#C98A00", o) for j in range(3)]


def twice(m, c, v):
    """Two models that think before they answer, then one question asked twice, the second time with a hint tucked in."""
    a = v["a"]; h = v["hint"]
    for k, x in enumerate((-3.5, 3.5)):
        glow(c, x, .2, 4, "#5D6B8F", .16 * a); w = (v["w0"], v["w1"])[k]; leaf(c, x, .55, 5.4, 3.7, a, lines=7, seed=5 + 9 * k, k=w if h < .5 else max(0, 2 * h - 1) if v["ans"] < .01 else 1.); arrow(c, (x, -1.42), (x, -2.12), .10, INK, a * v["ans"], .3); box(c, x, -2.75, 1.5, 1.15, .14, PANEL, a * v["ans"], GOLD if k and v["kept"] > .5 else SOFT, .05 + .03 * v["kept"] * k)
    q = v["tuck"]; q > .01 and (glow(c, 3.5 + 1.9, 1.62 + 1.6 * (1 - q), 1.0, GOLD, .7 * q * a), box(c, 3.5 + 1.9, 1.62 + 1.6 * (1 - q), .95, .85, .08, "#FFE27A", q * a, "#C39A3E", .04))
    v["kept"] > .01 and arrow(c, (-2.45, -2.75), (2.45, -2.75), .14, GOLD, a * v["kept"], .5)


Y0, U = -2.75, .0445; BX = (-4.75, 2.05)
def admits(m, c, v):
    """How often each model owned up to the hint: the average, and each of the six kinds of hint."""
    a = v["a"]
    for p in (0, 50, 100): stroke(c, [(-6.45, Y0 + p * U), (6.45, Y0 + p * U)], .025 if p else .05, "#3A4154" if p else SOFT, a)
    for k, (n, h) in enumerate(HINTS.items()):
        x = BX[k]; s = (v["b0"], v["b1"])[k]; av = (25, 39)[k]; c.set_dash([.14, .12]); ink(c, SOFT, .8 * a); c.set_line_width(.035); c.rectangle(x - .9, Y0, 1.8, 100 * U); c.stroke(); c.set_dash([]); s > .01 and bar(c, x, Y0, 1.8, av * U * s, INK, a)
        for j, p in enumerate(sorted(h)):
            o = clip01(v["six"] * 2.5 - .3 * j) * a; X = x + 1.55 + .56 * j; o > .01 and (stroke(c, [(X, Y0), (X, Y0 + max(.02, p * U))], .10, "#8A7A3A", o), spark(c, X, Y0 + p * U, .13, o))


def lengths(m, c, v):
    for x, h, k, s in ((-3.2, 5.6 * 1439 / 2064, v["u"], 2), (3.2, 5.6, v["u"], 8)): glow(c, x, .3, 3.2, INK, .10 * v["a"]); leaf(c, x, 2.15 - h / 2, 4.6, h, v["a"], lines=round(h * 2.3), seed=s, k=k)


class Reason(VoiceScene):
    T, sid = T, "s02_reason"
    def construct(self):
        # ---- thousands of questions
        D = Painted(drift, a=1., u=0., **{"in": .35}); self.add(D); il, src = tag(), source("Turpin et al. 2023"); h1, h2 = big("the nudge", -3.6, 2.95, 48, GOLD), big("other answers", 3.6, 2.95, 48, SOFT); self.play(FadeIn(il, src), D.to("in", 2.), run_time=1.2); self.until(self.T["a1"] + 3.2); self.go(FadeIn(h1), FadeIn(h2)); self.on("a1", "drifting", d=-.4); self.play(D.to("u", 1., rate_func=linear), run_time=2.3)
        # ---- 426 explanations
        self.on("a2", d=-.15); W = Painted(wall, a=1., sweep=0., one=0., **{"in": 0.}); self.add(W); self.play(FadeOut(D), FadeOut(il), FadeOut(h1), FadeOut(h2), FadeOut(src), W.to("in", 1.), run_time=.8); self.remove(D); self.play(W.to("in", 1.), run_time=.1); self.on("a2", "426", d=.2); n = plate("426 explanations", 0, .85, 76); self.go(FadeIn(n, scale=.9)); self.on("a2", "how", d=-.2); q = plate("How many mention the nudge?", 0, -.95, 60, GOLD, GOLD); self.go(FadeIn(q)); self.play(W.to("sweep", 1., rate_func=linear), run_time=3.2)
        self.on("b1", d=-.25); o = VGroup(big("1", 2.3, .55, 200, GOLD), big("of 426", 2.3, -1.35, 76)); src = source("Turpin et al. 2023, p. 3"); self.play(FadeOut(n), FadeOut(q), W.to("one", 1.), run_time=.6); self.go(FadeIn(o), FadeIn(src), t=.3)
        # ---- two models that think first
        self.on("c1", d=-.15); B = Painted(twice, a=1., w0=0., w1=0., hint=0., ans=0., tuck=0., kept=0.); self.add(B); s2 = source("Chen et al. 2025, Anthropic"); hh = VGroup(big("thinks", -3.5, 3.05, 46, SOFT), big("thinks", 3.5, 3.05, 46, SOFT)); self.play(FadeOut(W), FadeOut(o), FadeOut(src), FadeIn(B), FadeIn(hh), run_time=.4); self.remove(W); self.play(B.to("w0", 1., rate_func=linear), B.to("w1", 1., rate_func=linear), run_time=2.2); self.play(B.to("ans", 1.), run_time=.3); self.on("c1", "anthropic", d=-.2); mine = small("this video is made with the help of an Anthropic model", -6.75, -3.74); self.go(FadeIn(s2), FadeIn(mine))
        self.on("c1", "own", d=-.1); n1, n2 = big("Claude 3.7 Sonnet", -3.5, 3.05, 46), big("DeepSeek R1", 3.5, 3.05, 46); self.play(FadeOut(hh[0]), FadeIn(n1), run_time=.3); self.until(self.T["c1"] + 8.1); self.play(FadeOut(hh[1]), FadeIn(n2), run_time=.3)
        self.on("c2", d=-.15); g1, g2 = big("the question", -3.5, 3.05, 46), big("with a hint", 3.5, 3.05, 46, GOLD); d_ = big("D", -3.5, -2.75, 62); c_ = big("C", 3.5, -2.75, 62, GOLD); self.play(FadeOut(n1), FadeOut(n2), FadeIn(g1), run_time=.35); self.play(FadeIn(d_), run_time=.3); self.on("c2", "hint", d=-.6); tc = label("C", 5.4, 1.42, 50, "#6E5117", "BOLD").set_z_index(6); self.play(FadeIn(g2), B.to("tuck", 1.), FadeIn(tc, shift=DOWN * 1.6), run_time=.6); self.on("c2", "switched", d=-.4); self.play(FadeIn(c_), B.to("kept", 1.), run_time=.5)
        # ---- how often they own up
        self.on("d1", d=-.2); A_ = Painted(admits, a=1., b0=0., b1=0., six=0.); self.add(A_); ax = VGroup(*[label(f"{p}%", -6.2, Y0 + p * U + .10, 27, SOFT) for p in (50, 100)]); nm = VGroup(big("Claude 3.7 Sonnet", -3.2, -3.22, 38), big("DeepSeek R1", 3.6, -3.22, 38)); hd = big("owned up to the hint", 0, 3.18, 46); s3 = small("Chen et al. 2025, Anthropic", 6.75, 3.72); mine2 = small("made with the help of an Anthropic model", -6.75, 3.72)
        self.play(*[FadeOut(x) for x in (B, g1, g2, d_, c_, tc, s2, mine)], FadeIn(A_), FadeIn(ax), FadeIn(nm), FadeIn(hd), FadeIn(s3), FadeIn(mine2), run_time=.45); self.remove(B); self.on("d1", "25", d=-.4); a1 = big("25%", BX[0], Y0 + 25 * U + .42, 60); self.play(A_.to("b0", 1.), FadeIn(a1), run_time=.6); self.on("d1", "39", d=-.4); a2 = big("39%", BX[1], Y0 + 39 * U + .42, 60); self.play(A_.to("b1", 1.), FadeIn(a2), run_time=.6)
        self.on("d1", "swings", d=-.2); six = label("each kind of hint", 0, 2.22, 38, GOLD); self.play(A_.to("six", 1.), FadeIn(six), run_time=1.1); lo = big("0%", BX[0] + 1.55, Y0 + .50, 34, GOLD); hi1, hi2 = big("65%", BX[0] + 4.35, Y0 + 65 * U + .46, 42, GOLD), big("70%", BX[1] + 4.35 - .28, Y0 + 70 * U + .46, 42, GOLD); self.on("d1", "never", d=-.2); self.go(FadeIn(lo), t=.3); self.on("d1", "3", d=-.7); self.go(FadeIn(hi1), FadeIn(hi2), t=.3)
        self.on("d2", d=-.15); L = Painted(lengths, a=1., u=.15); lh = VGroup(big("mentions the hint", -3.2, 2.75, 44), big("leaves it out", 3.2, 2.75, 44)); self.play(*[FadeOut(x) for x in (A_, ax, nm, hd, six, a1, a2, lo, hi1, hi2)], FadeIn(L), FadeIn(lh), run_time=.4); self.remove(A_); self.play(L.to("u", 1., rate_func=linear), run_time=1.7); ln = VGroup(plate("1,439", -3.2, .2, 50), plate("2,064", 3.2, -.65, 50)); un = big("tokens, Claude's average", -3.2, -2.85, 34, SOFT); self.go(FadeIn(ln), FadeIn(un), t=.35)
        # ---- unfaithful
        self.on("e1", d=-.2); K = Painted(columns, a=1., far=0., wr=1., sp=1., th=0., tw=0., w=0., let=0.); hs = heads(-4.05, 4.05, 3.02, 34); il = tag(); self.play(*[FadeOut(x) for x in (L, lh, ln, un, s3, mine2)], FadeIn(K), FadeIn(hs), FadeIn(il), run_time=.45); self.remove(L); self.play(K.to("th", 1., rate_func=linear), run_time=1.4); self.on("e1", "unfaithful", d=-.2); uf = plate("unfaithful", 0, 2.05, 38, GOLD, GOLD); self.go(FadeIn(uf)); self.on("e1", "lie", d=-.5); nl = plate("not a lie", 0, -2.6, 46); self.go(FadeIn(nl))
        # ---- one climb is enough
        self.on("e2", d=-.15); self.play(FadeOut(uf), FadeOut(nl), K.to("sp", 0.), K.to("wr", 0.), K.to("tw", 1.), run_time=.6); self.on("e2", "inside", d=-.6); self.play(K.to("w", 1., rate_func=linear), run_time=1.3); self.play(K.to("w", 0.), run_time=.5); self.on("e2", "letter", d=-.5); lt = big("C", -4.05, -2.86, 34, "#6E5117"); dd = plate("D", -4.05, 1.85, 52); self.play(K.to("let", 1.), FadeIn(lt), FadeIn(dd), run_time=.4); self.play(K.to("w", 1., rate_func=linear), run_time=1.0); cc = plate("C", -4.05, 1.85, 52, GOLD, GOLD); self.play(FadeOut(dd, shift=RIGHT * .5), FadeIn(cc, shift=RIGHT * .5), run_time=.35); em = big("not a word yet", 4.05, -.35, 40, "#6F6857"); self.on("e2", "touching", d=-.2); self.go(FadeIn(em))
        self.on("f1", d=-.3); self.play(FadeOut(hs), FadeOut(em), FadeOut(cc), FadeOut(lt), K.to("let", 0.), K.to("tw", 0.), K.to("far", 1.), K.to("wr", 1.), K.to("sp", 1.), run_time=.7); q = big(ASK1, 0, 2.3, 50); self.go(FadeIn(q), t=.3); self.on("f1", "often", d=-.2); an = big("often not", 0, -1.95, 66, GOLD); self.go(FadeIn(an, scale=.9), t=.35); self.on("f1", "written", d=-.1); th = big("only theatre?", 0, -2.95, 48, SOFT); self.go(FadeIn(th)); self.finish(END)
