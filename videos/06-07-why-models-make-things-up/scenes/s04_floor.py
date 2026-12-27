"""6.7, scene 4: from marbles to birthdays, and the floor of Kalai et al. 2025, Theorem 2."""
from kit import *

T = dict(a1=0.5, a2=10.3, b1=22.7, c1=37.1, d1=46.6, d2=58.6, e1=63.7, f1=75.3)
END = 83.4
MUSIC = [(0, .5), (19, .2), (23, .5), (36, .7), (47, .5), (62, .6), (72, .4)]
_r = np.random.default_rng(21); BIRTH = {k: float(_r.uniform(0, 1)) for k in range(34)}; HOME = lambda i: ((i % 8 - 3.5) * 1.68, 2.92 - (i // 8) * 1.42)


def lines(m, c, v):
    """Forty lines of text: whose, and which day. turn: marbles become lines. sink: they go into the model."""
    a = v["a"]; tower(c, 0, -.1 - 7 * (1 - v["to"]), 4.0, m.time, min(1, 2 * v["to"]) * a, 5, .27, )
    for i, k in enumerate(DRAWS):
        x, y = HOME(i); e = sm(clip(v["turn"] * 1.6 - .6 * i / 40)); q = sm(clip(v["sink"] * 1.9 - .9 * ((i * 17) % 40) / 40)); x, y, s = x * (1 - q), y * (1 - q) - .1 * q, 1 - .85 * q; al = a * (1 - ease(.8, 1., q)); lone = COUNT[k] == 1
        if al < .01: continue
        if e > .01: box(c, x, y, 1.56 * s, 1.26 * s, .12 * s, "#232A3B", e * al, GOLD if lone and v["rim"] > .01 else EDGE, (.03 + .05 * lone * v["rim"]) * s); lone and v["rim"] > .01 and glow(c, x, y, 1.1 * s, GOLD, .30 * v["rim"] * al)
        marble(c, k, x - .40 * e * s, y + .02 * s, (.44 - .13 * e) * s, al, .2 * np.sin(m.time + i), 0, .7 * v["rim"] * (not lone)); mini(c, x + .36 * s, y, .30 * s * e, e * al * (1 - .6 * v["rim"] * (not lone)), BIRTH[k])


KNOWN = [DRAWS[i] for i in np.random.default_rng(4).permutation(40)[:16]]; UNSEEN = [k for k in range(6, 34) if k not in COUNT][:4]
MIX = list(np.random.default_rng(6).permutation(20))          # where each question lands before they are sorted; the last four are about people it never read about
def questions(m, c, v):
    """Twenty questions. fall: they arrive. sort: the unseen four go to the right. look: rings appear. bad: the four answers turn red."""
    a = v["a"]
    if v["sort"] > .01: o = v["sort"] * a; box(c, 5.36, .32, 2.45, 6.5, .2, "#0B0D13", .9 * o, SOFT, .04)
    for i in range(20):
        far = i >= 16; g0 = MIX[i]; g1 = (i % 4) + 5 * (i // 4) if not far else 4 + 5 * (i - 16); h = sm(v["sort"]); P = lambda g: np.array([(g % 5 - 2) * 2.68, 2.72 - (g // 5) * 1.60]); p = P(g0) * (1 - h) + P(g1) * h; f = sm(clip(v["fall"] * 1.7 - .7 * i / 20)); x, y = p[0], p[1] + 7 * (1 - f)
        k = UNSEEN[i - 16] if far else KNOWN[i]; red = v["bad"] * far; box(c, x, y, 2.30, 1.36, .16, hexed(rgb("#232A3B") * (1 - red) + rgb("#4A1826") * red), a, hexed(rgb(EDGE) * (1 - red) + rgb(WRONG) * red), .04 + .03 * red); red > .01 and glow(c, x, y, 1.7, WRONG, .30 * red * a)
        marble(c, k, x - .58, y, .42, a, 0, 0, 0); l = v["look"]; l > .01 and mini(c, x + .54, y, .47 * l, l * a, None if far and red < .5 else BAD[i % 3] + .1 * (i - 16) if far else BIRTH[k], WRONG if far else INK, 1. if far else 0.)
        if l < .99: disc(c, x + .54, y, .10, SOFT, (1 - l) * a)


def floor(m, c, v):
    """Stone at the bottom; three models of different build come down on it, and can't get through."""
    a = v["a"]; t = m.time; y = -2.05; x0 = -7.3; stone(c, x0, -4.2, 14.6, (y + 4.2) * v["st"], a)
    for k, (x, w, f, h) in enumerate(((-4.5, 2.3, 4, .27), (0, 3.4, 5, .22), (4.6, 1.7, 7, .30))):
        q = v["dr"] * 1.8 - .4 * k
        if q <= 0: continue
        H = w * h * f * 1.12; b = (1 - min(q, 1) ** 2) * 6 if q < 1 else .30 * abs(np.sin(6 * (q - 1))) * np.exp(-3 * (q - 1)); tower(c, x, y + H / 2 + b + .05, w, t + k, a, f, h); q > .95 and glow(c, x, y, 2.0, WRONG, .35 * a * max(0, 1.4 - q) + .10 * a)


def match(m, c, v):
    """Left what the model says, right what the text says. n: how many of a hundred. idk: 0 the share 70, 1 the case of "I don't know"."""
    a = v["a"]
    for s, n in ((-1, v["n0"]), (1, v["n1"])):
        for k in range(100):
            g = int(SEAT[k]) if s > 0 else k; x, y = s * 3.55 + (g % 10 - 4.5) * .47, .72 - (g // 10) * .32; on = clip(n - k)
            if s < 0: disc(c, x, y, .135, hexed(rgb("#2B3244") * (1 - on) + rgb(INK) * on), a); on > .5 and glow(c, x, y, .30, INK, .22 * a)
            else: rect(c, x - .19, y - .065, .38, .13, hexed(rgb("#2B3244") * (1 - on) + rgb(INK) * on), a)


class Floor(VoiceScene):
    T, sid = T, "s04_floor"
    def construct(self):
        F = Painted(lines, a=1., to=0., turn=0., sink=0., rim=0.); self.play(FadeIn(F), run_time=.35); tg = tag(); self.play(F.to("turn", 1.), FadeIn(tg), run_time=1.5); self.on("a1", "eight", d=-.2); self.play(F.to("rim", 1.), run_time=.6)
        self.until(self.T["a2"] - .1); self.play(F.to("rim", 0.), F.to("to", 1.), run_time=.7); self.play(F.to("sink", 1.), run_time=1.5); Q = Painted(questions, a=1., fall=0., sort=0., look=0., bad=0.); self.on("a2", "ask", d=-.3); self.add(Q); self.play(F.to("a", 0.), Q.to("fall", 1.), run_time=2.0); self.remove(F); w = big("how many wrong?", 0, -3.25, 74); self.on("a2", "how", d=-.1); self.go(FadeIn(w), t=.35); self.on("a2", "perfectly", d=.1); [self.play(w.animate(rate_func=there_and_back).scale(1.06), run_time=1.0) for _ in range(2)]
        # ---- one in five
        self.on("b1", "one", d=-.3); self.play(Q.to("sort", 1.), FadeOut(w), run_time=1.0); nv = big("never read about", 4.1, -3.30, 44); self.on("b1", "never", d=-.2); self.go(FadeIn(nv), t=.35); self.on("b1", "date", d=-.8); self.play(Q.to("look", 1.), run_time=.8); self.on("b1", "wrong", d=-.3); self.play(Q.to("bad", 1.), run_time=.5); self.on("b1", "one", 2, d=-.3); r = big("1 answer in 5: wrong", 1.0, -3.28, 74, PINK); self.play(FadeOut(nv), FadeIn(r), run_time=.35)
        # ---- the proof
        self.until(self.T["c1"] - .1); G = Painted(floor, a=1., st=0., dr=0.); self.add(G); so = source("Kalai et al. 2025, Theorem 2"); self.play(FadeOut(Q), FadeOut(r), FadeOut(tg), G.to("st", 1.), run_time=.7); self.remove(Q); st = big("at least the share seen only once", 0, -2.72, 54).set_z_index(3); self.go(FadeIn(st), FadeIn(so), t=.35); pr = big("a proof", 0, .9, 130); self.on("c1", "turn", d=-.2); self.go(FadeIn(pr, scale=.85), t=.35); self.on("c1", "below", d=-.4); self.go(FadeOut(pr), t=.25); self.play(G.to("dr", 1.6), run_time=2.4, rate_func=linear)
        # ---- two conditions
        self.until(self.T["d1"] - .1); one, two = tile("no pattern", -3.55, 2.75, 56, w=5.6, h=1.25), tile("beads match the text", 3.55, 2.75, 50, w=6.1, h=1.25); self.play(FadeOut(st), G.to("a", 0.), run_time=.4); self.remove(G); tc = big("two conditions", 0, .1, 100); self.on("d1", "two", d=-.1); self.go(FadeIn(tc, scale=.85), t=.35); self.on("d1", "pattern", d=-.5); M = Painted(match, a=0., n0=0., n1=0.); self.add(M); self.play(FadeOut(tc), FadeIn(one, shift=DOWN * .4), FadeIn(two, shift=DOWN * .4), M.to("a", 1.), run_time=.45); self.play(one.animate(rate_func=there_and_back).scale(1.07), run_time=.7); self.on("d1", "beads", d=-.2); self.play(two.animate(rate_func=there_and_back).scale(1.07), run_time=.9)
        h = VGroup(big("70 beads", -3.55, -2.85, 60), big("the text agrees: 70%", 3.55, -2.85, 42)); self.on("d1", "70", d=-.5); self.play(M.to("n0", 70.), FadeIn(h[0]), run_time=.8); self.on("d1", "70", 1, d=-.5); self.play(M.to("n1", 70.), FadeIn(h[1]), run_time=.8); self.on("d2", "calibrated", d=-.2); ca = big("calibrated", 0, 1.52, 54, GOLD); self.go(FadeIn(ca), t=.35)
        # ---- "I don't know"
        self.on("e1", "i", d=-.4); idk = tile("I don’t know", -3.55, -2.85, 50, INK, True, w=4.6, h=1.0); self.play(FadeOut(h), FadeOut(ca), FadeIn(idk), M.to("n1", 0.), M.to("n0", 0.), run_time=.45); self.on("e1", "wrong", d=-.4); nw = big("never wrong", 3.55, -2.85, 60); self.go(FadeIn(nw), t=.3); self.on("e1", "all", d=-.2); self.play(M.to("n0", 100.), run_time=.9); self.on("e1", "text", d=-.2); ha = big("the text: almost never", 3.55, -2.85, 42); self.play(FadeOut(nw), FadeIn(ha), M.to("n1", 1.), run_time=.4); self.on("e1", "match", d=-.6); two.t.may_overlap = True; self.play(*redden(two), run_time=.3); self.play(FadeOut(two, shift=DOWN * .9), run_time=.7)
        # ---- the assistant
        self.until(self.T["f1"] - .1); W = Painted(lambda m, c, v: tower(c, -3.6, -.1, 4.6, m.time, v["a"], 5, .26, v["hot"]), a=0., hot=-1.); self.add(W); self.play(*[FadeOut(m) for m in (one, M, idk, ha, so)], W.to("a", 1.), run_time=.5); self.remove(M); ch = big("a finished chatbot", 3.2, 1.7, 54); self.go(FadeIn(ch), t=.3); self.on("f1", "more", d=-.3); mt = big("+ more training", 3.2, .55, 54, GOLD); self.play(FadeIn(mt), W.to("hot", 5.), run_time=1.6); self.on("f1", "why", d=-.2); out = tile("I don’t know", 3.2, -1.45, 66, INK, True); self.go(FadeIn(out), t=.35); self.on("f1", "use", d=-.2); self.play(out.animate(rate_func=there_and_back).scale(1.1), run_time=.9); self.finish(END)
