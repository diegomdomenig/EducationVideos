"""7.7, scene 3: the exam had leaked. Forty percent of a problem is covered, and the model writes the rest from memory."""
from kit import *

T = dict(a1=0.5, a2=2.7, a3=8.4, b1=13.8, b2=17.9, b3=24.4, c1=32.0, c2=34.7, c3=37.1)
END = 44.5
MUSIC = [(0, .4), (14, .6), (24, .5), (34, .3), (44, .1)]
LINES = ["The sum of three numbers is 40.", "The first is twice the second,", "and the third is 10.", "What is the second number?"]; LY = [1.35, .35, -.85, -1.85]


def exam(m, c, v):
    a = v["a"]
    if a < .01: return
    for i in range(26):          # copies of the exam drifting through the net
        z = .45 + .55 * ((i * 37) % 26) / 26; x = (i * 2.83 + m.time * 1.1 * z) % 19 - 9.5 + 9 * (1 - v["copies"]) * (1 if i % 2 else -1); y = 1.6 - (i * 1.37) % 5.6; h = 2.1 * z; o = min(1, 2 * v["copies"]) * a * .60 * z; rect(c, x - .39 * h, y - .5 * h, .78 * h, h, "#B9B296", o); [stroke(c, [(x - .28 * h, y + (.3 - .18 * k) * h), (x + .28 * h, y + (.3 - .18 * k) * h)], .045 * h, "#12141C", o * 1.5) for k in range(4)]
    if v["pile"] > .01:          # sheets flying in to a pile
        for i in range(14):
            u = float(ease(0, 1, v["pile"] * 2.2 - 1.2 * i / 13)); w = 2.4 * i
            if u < .01: continue
            c.save(); c.translate(11 * np.cos(w) * (1 - u) + .14 * np.sin(3 * i), 8 * np.sin(w) * (1 - u) + .10 * np.cos(5 * i)); c.rotate((1 - u) * 1.3 * np.sin(4 * i) + .035 * np.sin(7 * i + 1)); o = a * min(1, 3 * u); rect(c, -5.40, -2.72, 10.9, 5.35, "#000000", .30 * o); rect(c, -5.45, -2.65, 10.9, 5.35, "#CFC8B6" if i % 2 else "#DAD4C3", o); [stroke(c, [(-4.8, 1.5 - 1.05 * k), (4.6 - 1.3 * ((i + k) % 3), 1.5 - 1.05 * k)], .16, "#8F8874", .7 * o) for k in range(4)]; c.restore()
    p = v["paper"] * a
    if p > .01:
        rect(c, -5.35, -2.75, 10.9, 5.35, "#000000", .4 * p); rect(c, -5.45, -2.65, 10.9, 5.35, "#E6E0D0", p); s = v["shadow"]
        if s > .01: h = 2.66 * s; g = cairo.LinearGradient(0, -.05, 0, -2.65); g.add_color_stop_rgba(0, *rgb("#161923"), .985 * p); g.add_color_stop_rgba(1, *rgb("#0B0D13"), .985 * p); c.set_source(g); c.rectangle(-5.6, -.05 - h, 11.2, h); c.fill(); stroke(c, [(-5.6, -.05), (5.6, -.05)], .06, GOLD, p * s)
        if v["glow"] > .01:          # a light that reads along the lines
            r = v["read"]
            for i, w in enumerate(m.wide):
                f = clip01(r - i)
                if f > 0: x = -4.85 + w * f; stroke(c, [(-4.85, LY[i] - .22), (x, LY[i] - .22)], .09, "#C98A12", p * v["glow"]); 0 < r - i < 1 and (glow(c, x, LY[i] + .12, 1.5, "#FFC83D", .9 * p * v["glow"]), light(c, x, LY[i] - .22, .13, "#C98A12", p))
        if v["cursor"] > .01 and np.sin(6 * m.time) > -.3: rect(c, v["cx"], v["cy"] - .08, .07, .52, GOLD, p * v["cursor"])


# ---- three walls of problem sheets
r0 = np.random.default_rng(8); ORD = [r0.permutation(500), r0.permutation(500), r0.permutation(100)]; HIT = (273, 19, 0); CX = (-4.45, 0., 4.45)
def walls(m, c, v):
    a = v["a"]
    if a < .01: return
    for w in range(3):
        o = a * v[f"o{w}"]
        if o < .01: continue
        cols, rows_, dx, dy = (20, 25, .20, .188) if w < 2 else (10, 10, .40, .47); done = v[f"n{w}"] * len(ORD[w]); y0 = 2.05
        for i in range(len(ORD[w])):
            x = CX[w] + dx * (i % cols - (cols - 1) / 2); y = y0 - dy * (i // cols); on = ORD[w][i] < HIT[w] and i < done; read = i < done; q = .8 if w < 2 else .8
            if on: rect(c, x - dx * .60, y - dy * .60, dx * 1.2, dy * 1.2, GOLD, .20 * o)
            rect(c, x - dx * q / 2, y - dy * q / 2, dx * q, dy * q, GOLD if on else ("#5C657C" if read else "#343B4E"), o)
        if v[f"n{w}"] > .01: k = int((ORD[w][:int(done)] < HIT[w]).sum()); number(c, str(k), CX[w] - .68, -3.12, .62, GOLD if w == 0 else INK, o)


r2 = np.random.default_rng(5)
def fresh(m, c, v):
    a = v["a"]
    if a < .01: return
    for i in range(7):          # sums that nobody has seen, one after another
        k = i + int(m.time * 1.1); y = 2.2 - .86 * (i - (m.time * 1.1) % 1); q = np.random.default_rng(100 + k); s = "".join(("+" if j else "") + str(q.integers(11, 99)) for j in range(5)) + "="; e = clip01((2.75 - y) * 3) * clip01((y + 3.1) * 2); number(c, s, -3.45, y, .38, INK, a * e * .95)
    stroke(c, [(.5, -2.7), (6.4, -2.7)], .05, SOFT, a)
    for x, h, col in ((2.0, .30 + .54 * v["true"], TRUE), (4.95, .30 + .04 * np.sin(2.6 * m.time) * v["coin"], GOLD)): column(c, x, -2.7, 1.7, 100 * h, .052, col, a)
    calculator(c, 2.0, -2.7 + 5.2 * (.30 + .54 * v["true"]) + .72, 1.1, 1., a); coin(c, 4.95, -2.7 + 5.2 * .30 + .85, .48, m.time * 1.3, a)


def odd(m, c, v):
    a = v["a"]
    if a < .01: return
    for i in range(500): x, y = -6.6 + .55 * (i % 25), 2.85 - .325 * (i // 25); on = ORD[0][i] < 273; rect(c, x - .20, y - .12, .42, .25, GOLD if on else "#3A4154", a * (.62 if on else .5) * (.80 + .25 * np.sin(.9 * x - 2.2 * m.time)) * v["w"] * (1 - .72 * v["col"]))
    if v["col"] > .01:
        k = v["col"]; U = .062; column(c, 0, -2.9, 2.3, 49.4 * min(1, k), U, INK, a, "49%", .60); y0, y1 = -2.9 + 49.4 * U, -2.9 + 92 * U; g = v["gap"] * a
        if g > .01: rounded(c, 0, (y0 + y1) / 2 + .62, 2.5, y1 - y0 - 1.0, .12); ink(c, GOLD, .0); c.fill(); [dashed(c, (s * 1.15, y0 + .1), (s * 1.15, y1 + .3), .05, GOLD, g) for s in (-1, 1)]; dashed(c, (-1.15, y1 + .3), (1.15, y1 + .3), .05, GOLD, g)


class Exam(VoiceScene):
    T, sid = T, "s03_exam"
    def construct(self):
        il = tag("our own example"); R = row("half", "on", "off"); old = row("half", "off", "off"); E = Painted(exam, a=1., pile=0., read=0., glow=0., copies=0., paper=0., shadow=0., cursor=0., cx=-4.85, cy=LY[2]); self.add(E, old[0], old[2], old[1]); tx = VGroup(*[typed([s], -4.85, y, 44, 0, CARDINK, "SEMIBOLD") for s, y in zip(LINES, LY)]).set_z_index(3); E.wide = [x.width for x in tx]; self.play(E.to("pile", 1., rate_func=linear), FadeOut(old[1]), FadeIn(R[1]), run_time=1.3); self.play(E.to("paper", 1.), FadeIn(il), *[FadeIn(x) for x in tx], run_time=.4); self.play(E.to("glow", 1.), run_time=.2)
        self.play(E.to("read", 1.2, rate_func=linear), run_time=self.left("a2", "on", d=-.1)); self.play(E.to("copies", 1.), E.to("pile", 0.), E.to("read", 2.0, rate_func=linear), run_time=1.3); self.play(E.to("read", 4., rate_func=linear), run_time=self.left("a3", d=-.2)); self.play(E.to("glow", 0.), run_time=.4); self.on("a3", "only", d=-.2); six = label("the first 60%", -5.45, 3.05, 42, INK, "BOLD"); six.align_to([-5.45, 0, 0], LEFT); self.play(E.to("shadow", 1.), FadeOut(tx[2]), FadeOut(tx[3]), FadeIn(six), run_time=.7); self.play(E.to("cursor", 1.), run_time=.3)
        self.on("a3", "asked", d=-.1); wr = VGroup(*[typed([s], -4.85, y, 44, 0, GOLD, "SEMIBOLD") for s, y in zip(LINES[2:], LY[2:])]).set_z_index(4)
        for k, w in enumerate(wr): E.set(cx=-4.75, cy=LY[2 + k]); self.play(AddTextLetterByLetter(w[0], time_per_char=.034, rate_func=linear), E.to("cx", w.get_right()[0] + .1, rate_func=linear), run_time=.75)
        self.on("b1", d=.0); bl = VGroup(*[typed([s], -4.85, y, 44, 0, CARDINK, "SEMIBOLD") for s, y in zip(LINES[2:], LY[2:])]).set_z_index(5); self.play(E.to("shadow", 0.), E.to("cursor", 0.), FadeOut(wr), FadeIn(bl), FadeOut(six), run_time=.6)
        W = Painted(walls, a=0., o0=1., o1=1., o2=1., n0=0., n1=0., n2=0.); self.add(W); self.on("b1", "wrote", d=-.2); src = source("Wu et al. 2025, Table 2"); hd = [label(s, x, 2.52, 34, INK, "BOLD") for s, x in zip(("Qwen Math", "Llama", "a new test"), CX)]; ft = [label(s, x, -3.42 - .14, 24, SOFT) for s, x in zip(("of 500", "of 500", "of 100"), CX)]
        self.play(*[FadeOut(x) for x in (*tx[:2], *bl, il)], E.to("paper", 0.), E.to("copies", 0.), W.to("a", 1.), *[FadeIn(h) for h in hd], FadeIn(src), run_time=.45); self.remove(E); self.play(W.to("n0", 1., rate_func=linear), run_time=1.6)
        ft = [label(s, x + .86, -3.42, 28, SOFT) for s, x in zip(("of 500", "of 500", "of 100"), CX)]; self.go(FadeIn(ft[0]), t=.25); self.on("b2", d=-.1); self.play(W.to("n1", 1., rate_func=linear), run_time=1.1); self.go(FadeIn(ft[1]), t=.25); self.on("b2", "new", d=-.3); self.on("b2", "number", d=-1.0); self.play(W.to("n2", 1., rate_func=linear), run_time=1.0); self.go(FadeIn(ft[2]), t=.25)
        self.on("b3", d=-.1); F = Painted(fresh, a=0., true=0., coin=1.); self.add(F); s2 = source("Wu et al. 2025, Figure 7"); self.play(W.to("a", 0.), *[FadeOut(x) for x in (*hd, *ft, src)], F.to("a", 1.), FadeIn(s2), run_time=.5); self.remove(W); n = [label(s, x, -3.25, 30, col, "BOLD") for s, x, col in (("right answers", 2.0, TRUE), ("the coin", 4.95, GOLD))]; self.go(FadeIn(n[0]), FadeIn(n[1])); self.on("b3", "true", d=-.3); self.play(F.to("true", 1.), run_time=1.6)
        self.on("c1", d=-.15); O = Painted(odd, a=0., w=1., col=0., gap=0.); self.add(O); self.play(F.to("a", 0.), *[FadeOut(x) for x in (*n, s2)], O.to("a", 1.), run_time=.5); self.remove(F); self.on("c3", "known", d=-.2); self.play(O.to("w", 1.35, rate_func=there_and_back), run_time=.8); self.on("c3", "why", d=-.2); self.play(O.to("col", 1.), run_time=.9); self.on("c3", "49", d=-.2); q = label("?", 0, 1.78, 110, GOLD, "BOLD"); self.play(O.to("gap", 1.), FadeIn(q), run_time=.5); self.go(Indicate(q), t=1.2); self.go(Indicate(q), t=1.2); self.finish(END)
