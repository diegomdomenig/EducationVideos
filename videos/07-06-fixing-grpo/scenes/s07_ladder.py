"""7.6, scene 7: what each repair brought in DAPO's own table."""
from kit import *

T = dict(a1=0.5, b1=19.1, c1=33.7, d1=41.7)
END = 58.3
MUSIC = [(0, .35), (11, .5), (16, .15), (21, .4), (31, .8), (42, .5), (55, .6), (62, .4)]
UU, B0, BW = .222, -2.05, 1.95; X = [-3.4 + 2.2 * i for i in range(5)]; Y = lambda p: B0 + (p - 30) * UU
TEACH = (0, 4); KINDS = {0: (-3.3, 0), 4: (-3.3, 6), 1: (3.3, 0), 2: (3.3, 2), 3: (3.3, 5)}      # which tower a step belongs to, and at which height it lies there


def ladder(m, c, v):
    """Dials: base, r0 to r4 (how far each step has risen), hot (the step in the light, -1 for none), dim, sort (0 a staircase, 1 two towers), goal (the last height, dotted), cutoff"""
    a, s = v["a"], v["sort"]; b = a * (1 - s)
    if v["base"] > .01 and b > .01:
        h = 1.0 * v["base"]; g = cairo.LinearGradient(0, B0, 0, B0 - 1.0); g.add_color_stop_rgba(0, *WHITE, .9 * b); g.add_color_stop_rgba(1, *WHITE, .05 * b); c.set_source(g); c.rectangle(-6.55, B0 - h, 2.0, h); c.fill(); stroke(c, [(-6.55, B0), (-4.55, B0)], .08, INK, b)
    if v["goal"] > .01: dashed(c, (-6.55, Y(50)), (6.55, Y(50)), .06, GOLD, .9 * v["goal"] * b); dashed(c, (-4.5, B0), (6.55, B0), .04, SOFT, .7 * v["goal"] * b)
    for i, (_, lo, hi) in enumerate(REPAIRS):
        k = v[f"r{i}"]; hid = clip01(v["hid"] * 5 - i) * (1 - k) * b
        if hid > .01: box(c, X[i], (Y(lo) + Y(hi)) / 2 if v["even"] < .5 else Y(32 + 4 * i), BW, .9, .12, "#1B1F2B", hid, EDGE, .04)
        if k < .01: continue
        x1, lo1 = KINDS[i]; x = mixed(X[i], x1, s); y0 = mixed(Y(lo), -2.4 + lo1 * .30, s); u = mixed(UU, .30, s); hh = (hi - lo) * u * k; w = mixed(BW, 3.4, s); on = 1 - min(1, abs(v["hot"] - i)) if v["hot"] >= 0 else 0; gold_ = max(on, s * (i in TEACH)); col = mixed(rgb("#C9CEDB"), rgb(COIN), gold_)
        if gold_ > .02: glow(c, x, y0 + hh / 2, max(hh, w) * .85, GOLD, .32 * gold_ * a)
        box(c, x, y0 + hh / 2, w, max(.04, hh - .05), .05, col, a * (1 - .55 * v["dim"] * (1 - on)))
        if b > .01 and i < 4 and k > .9: dashed(c, (X[i] + BW / 2, Y(hi)), (X[i + 1] - BW / 2, Y(hi)), .03, SOFT, .8 * b)


def cutoff(m, c, v):
    """An answer on the right track runs into the edge and is cut off."""
    a = v["a"]; n = 19 * v["n"]; strip(c, -6.3, -.2, n, .5, 1.1, .5, 1., True, a, stop=0.); x = -6.3 + 19 * .5 + .08; dashed(c, (x, 1.4), (x, -1.8), .09, WRONG, a)
    for i in range(6): box(c, x + .32 + .5 * i, -.2, .42, 1.1, .06, GOLDP, .22 * a * v["cut"])


class Ladder(VoiceScene):
    T, sid = T, "s07_ladder"
    def construct(self):
        L = Painted(ladder, live=False, a=1., base=0., sort=0., goal=0., hot=-1., dim=0., hid=0., even=1., **{f"r{i}": 0. for i in range(5)}); self.add(L); src = source("Yu et al. 2025, Table 1"); h = typed(["DAPO, repair by repair"], -6.5, 2.95, 50, .5, INK, "BOLD"); self.play(FadeIn(h), FadeIn(src), run_time=.4); Q = VGroup(*[label("?", x, Y(32 + 4 * i) - .24, 60, SOFT, "BOLD") for i, x in enumerate(X)]); self.play(L.to("hid", 1., rate_func=linear), LaggedStart(*[FadeIn(q) for q in Q], lag_ratio=.8), run_time=2.6)
        self.on("a1", "plain", d=-.1); self.play(L.to("base", 1.), run_time=.5); p = label("30%", -5.55, -1.80, 66, INK, "BOLD"); pl = label("plain GRPO", -5.6, -3.08, 26, INK, "BOLD"); self.go(FadeIn(p), FadeIn(pl), t=.35); self.on("a1", "exam", d=-.6); ex = label("a hard maths exam", 4.3, 2.97, 40, SOFT, "BOLD"); self.go(FadeIn(ex), t=.35)
        self.on("a1", "added", d=-.2); self.play(LaggedStart(*[Flash(np.array([x, Y(32 + 4 * i), 0]), color=GOLD, line_length=.2, flash_radius=.6) for i, x in enumerate(X)], lag_ratio=.25), run_time=1.4); self.on("a1", "got", 1, d=-.1); g = label("50%", -5.55, Y(50) - .85, 66, GOLD, "BOLD"); self.play(L.to("goal", 1.), FadeOut(h), FadeIn(g), run_time=.45)
        self.on("a1", "just", d=-.4); q1, q2 = plate("same push for every line", -3.45, -.55, 38, INK, GOLD), plate("skip the silent groups", 3.45, -.55, 38, INK, GOLD); self.play(L.to("a", .30), FadeOut(Q), FadeIn(q1), run_time=.4); self.go(FadeIn(q2), t=.4); self.on("a1", "which", d=-.1); w = label("which did more?", .2, -2.35, 70, GOLD, "BOLD"); self.go(FadeIn(w, scale=.95), t=.4); self.go(swell(q1, 1.08), t=.9); self.go(swell(q2, 1.08), t=.9); self.go(swell(q1, 1.08), t=.9)
        # ---- the answer
        self.on("b1", d=-.3); one = lambda s: label(s, 1.1, -3.12, 58, COIN, "BOLD"); n1, n2, n3, n4 = one("same push for every line"), one("two other cures for length"), one("skip the silent groups"), one("leave out cut-off answers"); self.play(L.to("a", 1.), L.to("hid", .0), *[FadeOut(q) for q in (q1, q2, w)], run_time=.4); self.play(*[L.to(f"r{i}", 1.) for i in range(3)], run_time=.7)
        self.on("b1", "loophole", d=0.); self.play(L.to("r3", 1.), L.to("hot", 3.), FadeIn(n1), run_time=.5); P = [label(f"+{hi - lo}", X[i], Y(hi) + .18, s, INK, "BOLD") for i, (_, lo, hi), s in zip(range(5), REPAIRS, (60, 44, 44, 64, 90))]; P[4].shift(DOWN * 1.55).set_color(BG); self.on("b1", "single", d=-.1); self.go(FadeIn(P[3], scale=1.3), t=.35)
        self.on("b1", "1", d=-.1); o = plate("one table, 30 problems", 3.7, -1.2, 38, SOFT, EDGE); self.go(FadeIn(o), t=.4); self.on("b1", "2", d=-.1); self.play(FadeOut(n1), run_time=.15); self.play(L.to("hot", 2.), FadeIn(P[2]), FadeIn(n2), run_time=.4); self.play(FadeIn(P[0]), L.to("hot", 3.), run_time=.45); self.on("b1", "skipping", d=-.2); self.play(FadeOut(n2), run_time=.15); self.play(FadeOut(o), L.to("r4", 1.), L.to("hot", 4.), FadeIn(n3), run_time=1.0); self.on("b1", "8", d=-.15); self.go(FadeIn(P[4], scale=1.4), t=.4)
        self.on("c1", d=-.15); self.play(FadeOut(n3), run_time=.15); self.play(L.to("hot", 0.), L.to("dim", 1.), FadeIn(P[1]), FadeIn(n4), swell(P[0], 1.4), run_time=.8); self.on("c1", "answers", d=-.3); K = Painted(cutoff, live=False, a=0., n=0., cut=0.); self.add(K); al = [q for q in [p, pl, g, ex, n4, *P]]; self.play(L.to("a", 0.), *[FadeOut(q) for q in al], K.to("a", 1.), run_time=.35); self.play(K.to("n", 1., rate_func=linear), run_time=.9); cu = label("cut off", 4.7, 1.75, 60, REDDISH, "BOLD"); self.play(FadeIn(cu), K.to("cut", 1.), run_time=.3); self.on("c1", "right", d=-.4); rt = typed(["on the right track"], -6.3, 1.0, 60, .5, COIN, "BOLD"); self.go(FadeIn(rt), t=.4)
        # ---- two kinds
        self.on("d1", d=-.1); L.set(hot=-1., dim=0.); self.play(K.to("a", 0.), FadeOut(cu), FadeOut(rt), L.to("a", 1.), run_time=.4); self.remove(K); self.play(L.to("sort", 1.), run_time=1.1); t1 = label("which answers may teach", -3.3, -3.12, 38, COIN, "BOLD"); t2 = label("everything else", 3.3, -3.12, 38, INK, "BOLD"); self.on("d1", "14", d=-.15); f = label("14 points", -3.3, 2.05, 66, COIN, "BOLD"); self.go(FadeIn(f), t=.35); self.on("d1", "choosing", d=-.1); self.go(FadeIn(t1), t=.35); self.on("d1", "6", d=-.2); s = label("6 points", 3.3, -.35, 66, INK, "BOLD"); self.go(FadeIn(s), t=.35); self.go(FadeIn(t2), t=.35)
        self.on("d1", "perfect", d=-.4); pr = plate("the perfect rule?", 3.3, 1.6, 58, SOFT, EDGE); self.go(FadeIn(pr), t=.4); self.on("d1", "but", d=0.); self.play(pr.animate.set_opacity(.3), swell(f, 1.15), run_time=.7); self.on("d1", "what", d=-.1); wl = label("what it learns from", -3.3, 3.2, 40, COIN, "BOLD"); self.go(FadeIn(wl), t=.4); self.finish(END)
