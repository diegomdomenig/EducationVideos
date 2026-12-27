"""5.2, scene 4: the same lessons for three sizes of model. The voice above, what's underneath below. Scores: Gudibande et al. 2023."""
from kit import *

T = dict(a1=0.6, a2=12.0, a3=21.4, b1=33.5, b2=45.1, c1=50.4, d1=67.2)
END = 81.6
MUSIC = [(0, .5), (12, .5), (22, .6), (36, .55), (50, .45), (64, .5), (77, .4)]
CX3 = (-4.45, 0., 4.45); LIKE = (.50, .66, .67); TRIV = (.5, 11., 13.5); NAMES = ("1.5 billion numbers", "7 billion", "13 billion")
LISTS = (13, 81, 83)


def floor(c, x, n, a, t=0., qm=False, w=3.7, top=-.55, bot=-3.0):
    """A hundred trivia cards lying on the ground under a voice."""
    for k in range(100):
        q = int(ORDER[k]); i, j = q % 10, q // 10; y0, y1 = top + (bot - top) * (j / 10) ** 1.25, top + (bot - top) * ((j + .86) / 10) ** 1.25; s0, s1 = [w * (.62 + .38 * (y - top) / (bot - top)) for y in (y0, y1)]; lit = float(np.clip(n - k, 0, 1))
        P = [(x + s0 * ((i + .06) / 10 - .5), y0), (x + s0 * ((i + .94) / 10 - .5), y0), (x + s1 * ((i + .94) / 10 - .5), y1), (x + s1 * ((i + .06) / 10 - .5), y1)]
        ink(c, rgb("#252B3C") * (1 - lit) + rgb(INK) * lit, a * (1 - .25 * qm + .25 * qm * np.sin(1.5 * t + q))); c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill()
        if lit > .5: glow(c, x + s0 * ((i + .5) / 10 - .5), (y0 + y1) / 2, .34, INK, .35 * a)


def three(m, c, v):
    a = v["a"]
    for k in range(3):
        o = a * (1 if k == int(v["who"]) or v["who"] < 0 else 1 - .78 * v["foc"]); s = LIKE[k] * v["like"]
        ink(c, INK, .07 * o); c.move_to(CX3[k] - .5, 1.3); c.line_to(CX3[k] + .5, 1.3); c.line_to(CX3[k] + 1.85, -3.0); c.line_to(CX3[k] - 1.85, -3.0); c.close_path(); c.fill()
        floor(c, CX3[k], TRIV[k] * v["triv"], o); voice(c, CX3[k], 1.55, .92, s, m.time + k, o)


def pages(m, c, v):
    """Three blocks of a hundred answers; those with a list glow."""
    for b in range(3):
        a = np.clip(v[f"b{b}"], 0, 1); n = LISTS[b] * a
        for k in range(100):
            q = int(ORDER[k]); x, y = CX3[b] + (q % 10 - 4.5) * .385, 2.35 - (q // 10) * .47; lit = float(np.clip(n - k, 0, 1)); f = v["g"]; rect(c, x - .16, y - .20, .32, .40, rgb("#2A3042") * (1 - lit) + rgb(PAPER) * lit, f)
            for j in range(3):
                yy = y + .10 - .11 * j
                if lit > .5: rect(c, x - .12, yy, .05, .05, "#A8741A", f); rect(c, x - .04, yy, .15, .04, "#6E695D", f)
                else: rect(c, x - .11, yy, .22, .035, "#4A5165", f)


def last(m, c, v):
    a = v["a"]
    for x, n, q, s in ((-3.4, 13.5, False, .67), (3.4, 0, True, 0.)):
        k = 1. if not q else v["b"]
        ink(c, INK, .07 * a * k); c.move_to(x - .5, 1.3); c.line_to(x + .5, 1.3); w = 2.0 if not q else 3.1; c.line_to(x + w, -3.); c.line_to(x - w, -3.); c.close_path(); c.fill(); floor(c, x, n, a * k, m.time, q, w=2 * w - .3); voice(c, x, 1.6, .95, s, m.time, a * k)
def field(m, c, v): plain(c, m.time, v["a"], spot=(v["x"], v["y"], .4 * v["b"])); beam(c, 0, 2.6, v["x"], v["y"], 1.0, INK, v["b"] * v["a"])


class Sizes(VoiceScene):
    T, sid = T, "s04_sizes"
    def construct(self):
        P = Painted(three, a=0., like=0., triv=0., who=-1., foc=0.); self.add(P); s1 = source("Gudibande et al. 2023, read off Figures 1 and 4"); s0 = small("smallest: GPT-2; the others: LLaMA", -6.75, -3.74); N = VGroup(*[label(n, x, 3.15, 32, INK, "BOLD") for n, x in zip(NAMES, CX3)]); self.play(P.to("a", 1.), FadeIn(s1), FadeIn(s0), run_time=.5); self.on("a1", "3", d=-.2); self.play(spread([FadeIn(q, shift=DOWN * .2) for q in N]), run_time=.8); self.on("a1", "largest", d=-.1); self.play(Indicate(N[2], color=GOLD, scale_factor=1.12), run_time=.8); self.on("a1", "9", d=-.3); x9 = plate("almost 9 times", 0, .25, 40, GOLD, GOLD); ar = Arrow(A(-3.2, .25), A(3.2, .25), color=GOLD, stroke_width=6, buff=0); self.play(FadeIn(ar), FadeIn(x9), run_time=.4)
        # ---- the smallest
        self.until(self.T["a2"] - .1); P.set(who=0.); self.play(FadeOut(ar), FadeOut(x9), P.to("foc", 1.), N[1:].animate.set_opacity(.25), run_time=.4); self.on("a2", "half", d=-.3); self.play(P.to("like", 1.), run_time=.9); pc = [label(f"{int(100 * l)}%", x + 1.62, 1.42, 36, GOLD, "BOLD") for l, x in zip(LIKE, CX3)]; c1 = plate("as good as ChatGPT, or better", .7, .2, 30, GOLD, GOLD); self.play(FadeIn(pc[0]), FadeIn(c1), run_time=.35)
        self.on("a2", "trivia", d=-.2); self.play(P.to("triv", 1.), run_time=.8); tr = [label(q, x, -3.42, 32, INK, "BOLD") for q, x in zip(("trivia: about 1%", "11%", "13%"), CX3)]; self.on("a2", "almost", d=-.1); self.play(FadeIn(tr[0]), FadeOut(s0), run_time=.3)
        self.on("a3", "larger", d=-.2); self.play(P.to("foc", 0.), FadeOut(c1), N[1:].animate.set_opacity(1), *[FadeIn(q) for q in (*pc[1:], *tr[1:])], run_time=.6)
        # three tests
        self.on("a3", "tests", d=-.3); self.play(P.to("a", 0.), *[FadeOut(q) for q in (N, *pc, *tr, s1)], run_time=.4)
        X = lambda b: -4.6 + 7.0 * (b - 1.5) / 11.5; Y = lambda q: -2.6 + 5.3 * q / 40; ax = VGroup(*[Line(A(-5.0, Y(k)), A(2.8, Y(k)), stroke_width=2, color="#394052") for k in (10, 20, 30, 40)], polyline([(-5.0, Y(40)), (-5.0, Y(0)), (2.8, Y(0))], EDGE, 4), *[label(f"{k}%", -5.65, Y(k) - .1, 28, SOFT) for k in (0, 20, 40)], *[label(t, X(b), -3.1, 28, SOFT) for t, b in (("1.5 billion", 1.5), ("7", 7), ("13", 13))], label("size of the model", -1.1, -3.62, 28, SOFT)); s2 = source("Gudibande et al. 2023, read off Figure 4")
        self.play(FadeIn(ax), FadeIn(s2), run_time=.35); LN = VGroup()
        for nm, ys, col, dy in (("general knowledge", (27, 30.5, 34), GOLD, 0), ("trivia", (.5, 11.2, 13.6), INK, .22), ("coding", (.7, 9.2, 12.8), PLAIN, -.28)): q = [(X(b), Y(y)) for b, y in zip((1.5, 7, 13), ys)]; ln = polyline(q, col, 8); LN.add(VGroup(ln, *[glow_dot(A(*z), .11, col) for z in q], typed([nm], 2.75, q[-1][1] - .1 + dy, 30, 0, col, "BOLD")[0]))
        self.play(*[Create(l[0]) for l in LN], *[FadeIn(l[1:]) for l in LN], run_time=1.3)
        self.on("a3", "so", d=-.1); P.set(like=1., triv=1., foc=0.); self.play(FadeOut(ax), FadeOut(LN), FadeOut(s2), P.to("a", 1.), run_time=.5); u = plate("the voice: from the examples", 0, 3.3, 38, GOLD, GOLD); d = label("what it says: from underneath", 0, -3.62, 36, INK, "BOLD"); self.on("a3", "voice", d=-.1); self.play(FadeIn(u), run_time=.35); self.on("a3", "say", d=-.2); self.play(FadeIn(d), run_time=.35)
        # ---- lists
        self.until(self.T["b1"] - .1); self.play(P.to("a", 0.), FadeOut(u), FadeOut(d), run_time=.35); self.remove(P); L = Painted(pages, g=0., b0=0., b1=0., b2=0.); self.add(L); s3 = source("Gudibande et al. 2023, Table 2"); hd = label("where ChatGPT writes a list", 0, 3.2, 40, GOLD, "BOLD"); self.play(FadeIn(hd), FadeIn(s3), L.to("g", 1.), run_time=.4)
        nm = [VGroup(label(t, x, -2.68, 32, INK, "BOLD"), label(q, x, -3.3, 44, g, "BOLD")) for t, q, x, g in (("untouched", "13%", CX3[0], INK), ("after its lessons", "81%", CX3[1], GOLD), ("ChatGPT, asked again", "83%", CX3[2], INK))]
        self.on("b1", "untouched", d=-.4); self.play(L.to("b0", 1.), FadeIn(nm[0]), run_time=.9); self.on("b1", "lessons", d=-.3); self.play(L.to("b1", 1.), FadeIn(nm[1]), run_time=1.2); self.on("b1", "chatgpt", 1, d=-.5) if sum(clean(w) == "chatgpt" for w, _ in HEARD[self.sid]["b1"]) > 1 else self.on("b1", "often", d=0); self.play(L.to("b2", 1.), FadeIn(nm[2]), run_time=1.)
        # ---- tidy and wrong
        self.until(self.T["b2"] - .1); self.play(L.to("g", 0.), *[FadeOut(q) for q in (*nm, hd, s3)], run_time=.35); self.remove(L); il = tag(); sh = sheet(11.6, 6.0).move_to([0, .2, 0]); G = VGroup(); rr = np.random.default_rng(4)
        for k in range(4): y = 2.2 - 1.32 * k; G.add(VGroup(label(f"{k + 1}.", -5.0, y - .12, 44, PENCIL, "BOLD"), *[Line(A(-4.4, y + .16 - .42 * j), A(-4.4 + rr.uniform(6.5, 9.3) * (1 if j == 0 else .7), y + .16 - .42 * j), stroke_width=15, color="#8C8677") for j in range(2)]))
        self.play(FadeIn(sh), LaggedStart(*[FadeIn(g, shift=RIGHT * .2) for g in G], lag_ratio=.2), FadeIn(il), run_time=.9); ok = plate("looks right", 0, .2, 58); self.on("b2", "looks", d=-.1); self.play(FadeIn(ok, scale=.9), run_time=.3); self.on("b2", "unless", d=-.1); self.play(FadeOut(ok), LaggedStart(*[AnimationGroup(*[q.animate.set_color("#D8364A") for q in g[1:]]) for k, g in enumerate(G) if k != 1], lag_ratio=.3), run_time=1.1)
        # ---- all three below
        self.until(self.T["c1"] - .1); self.play(*[FadeOut(q) for q in (sh, G, il)], run_time=.3); H = lambda q: 4.6 * q / 50; Z = -2.45; base = Line(A(-6.3, Z), A(6.3, Z), stroke_width=4, color=EDGE); s4 = source("Gudibande et al. 2023, read off Figure 4: 13 billion, most examples"); BB, AA = VGroup(), VGroup()
        for x, n, u, w in zip((4.3, -4.3, 0), ("trivia", "general knowledge", "coding"), (25.5, 48, 15), (13.5, 34, 13)): BB.add(VGroup(Rectangle(width=1.3, height=H(u), stroke_color=INK, stroke_width=4, fill_color=NODE, fill_opacity=1).move_to([x - .75, Z + H(u) / 2, 0]), label(f"{int(u)}", x - .75, Z + H(u) + .14, 40, INK, "BOLD"), label(n, x, Z - .55, 34, INK, "BOLD"))); AA.add(VGroup(Rectangle(width=1.3, height=H(w), stroke_width=0, fill_color=GOLD, fill_opacity=1).move_to([x + .75, Z + H(w) / 2, 0]), label(f"{int(w)}", x + .75, Z + H(w) + .14, 40, GOLD, "BOLD")))
        kk = VGroup(label("untouched", 1.4, 3.15, 32, INK, "BOLD"), label("after its lessons", 5.1, 3.15, 32, GOLD, "BOLD")); self.play(FadeIn(base), FadeIn(BB[0]), FadeIn(AA[0]), FadeIn(kk), FadeIn(s4), run_time=.5); self.on("c1", "all", d=-.2); self.play(spread([FadeIn(q, shift=UP * .2) for q in (BB[1], AA[1], BB[2], AA[2])]), run_time=.9)
        self.on("c1", "authors", d=-.2); self.play(*[FadeOut(q) for q in (base, BB, AA, kk, s4)], run_time=.3); q = quote(["“… tension between the", "conversational-style fine-tuning data", "and the downstream benchmarks.”"], 0, .5, 46, w=11.4, h=3.7, gap=1.0); s5 = source("Gudibande et al. 2023, section 4.3"); hh = VGroup(highlight(q[1][0][-18:-10] if False else q[1][1])).set_z_index(12.5); q[1].set_z_index(13); [z.set_z_index(13) for z in q[1].get_family()]; self.play(FadeIn(q), FadeIn(s5), run_time=.35); self.on("c1", "conversation", d=-.1); self.play(swipe(hh[0]), run_time=.7); self.on("c1", "didnt", d=-.2); nt = plate("believed, not tested", 0, -2.5, 42, GOLD, GOLD); self.play(FadeIn(nt), run_time=.35)
        self.on("c1", "if", d=-.1); self.play(*[FadeOut(z) for z in (q, hh, s5, nt)], run_time=.25); F = Painted(field, a=0., b=1., x=1.9, y=-1.55); self.add(F); il = tag(); self.play(F.to("a", 1.), FadeIn(il), run_time=.4); self.on("c1", "lost", d=-.3); pz = plate("still here", -4.3, -.9, 48); self.play(FadeIn(pz), run_time=.3); self.on("c1", "harder", d=-.2); hz = plate("missed", 2.4, -.75, 48, GOLD, GOLD); self.play(F.to("x", 2.5), FadeIn(hz), run_time=.8)
        # ---- Meta's model
        self.until(self.T["d1"] - .1); self.play(F.to("a", 0.), FadeOut(pz), FadeOut(hz), run_time=.35); self.remove(F); E = Painted(last, a=0., b=0.); self.add(E); t1 = label("Berkeley's largest: 13 billion", -3.4, 3.1, 32, INK, "BOLD"); t2 = label("Meta's: 65 billion", 3.4, 3.1, 32, INK, "BOLD"); self.play(E.to("a", 1.), FadeIn(t1), run_time=.4); self.on("d1", "5", d=-.5); self.play(E.to("b", 1.), FadeIn(t2), run_time=.8); self.on("d1", "guess", d=-.2); g = plate("my guess: more to draw on", 3.4, .15, 36, GOLD, GOLD); self.play(FadeIn(g), run_time=.35); self.on("d1", "no", d=-.2); nt = label("trivia: not tested", 3.4, -3.62, 36, INK, "BOLD"); self.play(FadeIn(nt), run_time=.35); self.finish(END)
