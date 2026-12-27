"""7.11, scene 5: the parts of this series, sorted into what people found out and ways of finding out."""
from kit import *

T = dict(a1=0.5, b1=10.2, c1=21.8, d1=38.7)
END = 54.5
MUSIC = [(0, .5), (10, .6), (21, .5), (38, .55), (52, .35)]
SLOT = {"ball": (4.95, 1.05), "tree": (4.95, -1.85), "grade": (-4.95, 1.05), "clock": (-4.95, -1.85)}; START = 0.
def pools(c, a, g, t):
    for x, col in ((-3.6, "#8792AB"), (3.6, GOLD)):
        q = cairo.LinearGradient(0, 4, 0, -4); k = rgb(col); q.add_color_stop_rgba(0, *k, .05 * a); q.add_color_stop_rgba(1, *k, (.24 + .10 * g) * a); c.set_source(q); c.rectangle(x - 3.45, -4.2, 6.9, 8.4); c.fill()
    c.rectangle(-7.05, -4.2, 6.9, 8.4); whorls(c, HUMAN, .10 * a, 1.2, dy=.05 * t)
def ball(c, x, y, s, a, t, k):
    X = np.linspace(-1.95, 1.95, 90); f = lambda u: .22 * (u - .35) ** 2 * 2.1 + .20 * np.cos(3.1 * u) - 1.05; c.move_to(x - 1.95 * s, y - 1.7 * s); [c.line_to(x + u * s, y + f(u) * s) for u in X]; c.line_to(x + 1.95 * s, y - 1.7 * s); c.close_path(); ink(c, "#6B5326", a); c.fill(); stroke(c, [(x + u * s, y + f(u) * s) for u in X], .09 * s, GOLD, a)
    z = (t % 4.2) / 4.2; u = -1.75 + 2.95 * sm(z * 1.5) + .30 * np.exp(-3 * z) * np.sin(9 * z) * (z > .3); light(c, x + u * s, y + (f(u) + .24) * s, .23 * s, INK, a * min(1, 9 * z, 9 * (1 - z)))
def grade(c, x, y, s, a, t, k):
    for i in range(5):
        Y = y + (1.35 - .66 * i) * s; stroke(c, [(x - 1.75 * s, Y), (x + (.55 - .35 * (i % 2)) * s, Y)], .17 * s, "#8792AB", a); on = float(np.clip(k * 6 - i, 0, 1))
        if i < 3: tick(c, x + 1.45 * s, Y, .24 * s, a * on, .10 * s)
        else: cross(c, x + 1.45 * s, Y, .20 * s, a * on, .10 * s)
def dial(c, x, y, r, ang, a, col=INK): disc(c, x, y, r, "#262C3B", a); c.new_sub_path(); c.arc(x, y, r, 0, 7); ink(c, col, a); c.set_line_width(.09 * r); c.stroke(); stroke(c, [(x, y), (x + .74 * r * np.sin(ang), y + .74 * r * np.cos(ang))], .13 * r, col, a); disc(c, x, y, .10 * r, col, a)
def clock(c, x, y, s, a, t, k):
    """k 0: the smooth curve a network found for its places. k 1: clocks, made by people, lie over it."""
    q = np.linspace(0, 1, 120) * min(1, .15 + 1.0 * k * 3 if k < 1 / 3 else 1); th = 4.3 * np.pi * q + .5 * t; P = [(x + (.35 + 1.25 * u) * np.cos(h) * s, y + (.35 + 1.25 * u) * np.sin(h) * s * .95) for u, h in zip(q, th)]; e = sm(k * 3 - 1.6); stroke(c, P, .20 * s, GOLD, .18 * a * (1 - .8 * e)); stroke(c, P, .08 * s, GOLD, a * (1 - .8 * e)); [disc(c, *p, .085 * s, "#FFF3C4", a * (1 - .8 * e)) for p in P[::9]]
    if e > .01:
        for i in range(9): u, w = (i % 3 - 1) * 1.28, (1 - i // 3) * 1.12; dial(c, x + u * s, y + w * s + (1 - e) * 2, .50 * s, (1.1 * t * .72 ** i + .8 * i), a * e)
        c.rectangle(x - 2.1 * s, y - 1.8 * s, 4.2 * s, 3.6 * s); whorls(c, HUMAN, .12 * a * e, .8 * s)
def branch(c, x, y, s, a, t, k): fork(c, x, y + 1.55 * s, 3.1 * s, 3.4 + .5 * np.sin(.8 * t), 3.7 * s, a, t, GOLD, INK)
DRAW = dict(ball=ball, tree=branch, grade=grade, clock=clock)
def sort(m, c, v):
    a, t = v["a"], m.time
    if a < .01: return
    pools(c, a, 0., t)
    for n in ("ball", "grade", "clock", "tree"):
        p, f = v["p_" + n], sm(v["f_" + n])
        if p < .01: continue
        X, Y = SLOT[n]; x, y = X * f, .05 + (Y - .05) * f + 1.1 * f * (1 - f); s = 1.38 * (1 - f) + .62 * f; al = a * min(1, p) * (1 - .62 * v["x_" + n]); col = GOLD if X > 0 else "#8792AB"
        box(c, x + .08, y - .1, 4.55 * s, 3.85 * s, .16 * s, "#05060A", .6 * al); box(c, x, y, 4.55 * s, 3.85 * s, .16 * s, "#1A1E2A", al, col, .05); DRAW[n](c, x, y, s, al, t, v["k_" + n])
        if v["x_" + n] > .01: r = v["x_" + n]; stroke(c, [(x - 2.0 * s, y - 1.6 * s), (x - 2.0 * s + 4.0 * s * r, y - 1.6 * s + 3.2 * s * r)], .16 * s + .03, INK, a)
def ways(m, c, v):
    """Go: a few branches shine. An argument: every branch looks the same."""
    a, t = v["a"], m.time
    if a < .01: return
    mv = sm(v["left"]); L = fork(c, -3.55 * mv, 2.35, 5.2, 4, 11.5 - 5.3 * mv, a, t, "#59617A", "#59617A")
    for k, path in enumerate(((0, 1, 4, 13, 40), (0, 2, 7, 22, 67), (0, 1, 3, 10, 31))):
        P = [L[d][min(i, len(L[d]) - 1)] for d, i in enumerate(path)]; f = float(np.clip(v["go"] * 1.6 - .3 * k, 0, 1)) * 4; Q = P[:int(f) + 1] + ([tuple(mixed(P[int(f)], P[int(f) + 1], f % 1))] if f < 4 else []); w = (.16, .10, .07)[k]; stroke(c, Q, w * 2.6, GOLD, .22 * a); stroke(c, Q, w, GOLD, a); light(c, *Q[-1], .13, GOLD, a)
    if v["b"] > .01:
        R = fork(c, 3.55, 2.35, 5.2, 4, 6.2, a * v["b"], t, "#59617A", "#59617A"); i = int(t * 3)
        for d in range(1, 4): j = (i * (d + 2) + d) % len(R[d]); disc(c, *R[d][j], .22, "#8792AB", .75 * a * v["b"])


class Piles(Story):
    T, sid = T, "s05_piles"
    def construct(self):
        S_ = Painted(sort, a=0., **{f"{q}_{n}": 0. for q in "pfkx" for n in SLOT}); self.add(S_); self.play(S_.to("a", 1.), run_time=.5); ti = label("the parts of this series", 0, .2, 72, INK, "BOLD"); self.go(FadeIn(ti)); self.on("a1", "series", d=-.2); self.play(ti.animate.scale(1.12), run_time=.4); hl, hr = lines_(["what people", "found out"], -3.6, 1.0, 64, 1.0), lines_(["a way of", "finding out"], 3.6, 1.0, 64, 1.0, GOLD)
        self.on("a1", "left", d=-.2); self.play(FadeOut(ti), FadeIn(hl), run_time=.35); self.on("a1", "right", d=-.2); self.go(FadeIn(hr)); sl, sr = label("what people found out", -4.0, 3.25, 34, INK, "BOLD"), label("a way of finding out", 4.0, 3.25, 34, GOLD, "BOLD"); self.w("b1", -.35)
        # ---- one card after another
        def show(n, *more, t=.45): self.play(S_.to("p_" + n, 1.), *more, run_time=t)
        def land(n, *more): self.play(S_.to("f_" + n, 1.), *more, run_time=.7)
        show("ball", FadeOut(hl), FadeOut(hr), FadeIn(sl), FadeIn(sr)); cp = plate("rolling downhill", 0, -3.05, 46); self.go(FadeIn(cp), t=.3); self.on("b1", "learning", d=-.1); land("ball", FadeOut(cp)); self.on("b1", "greater", d=-.2); show("grade"); cp = plate("a grader for every step", 0, -3.05, 46); self.go(FadeIn(cp), t=.3); self.play(S_.to("k_grade", 1.), run_time=2., rate_func=linear); self.on("b1", "peoples", d=-.2); c2 = plate("learned from people's marks", 0, -3.05, 46); self.play(FadeOut(cp), FadeIn(c2), run_time=.3); self.on("b1", "left", d=-.3); land("grade", FadeOut(c2))
        self.on("b1", "without", d=-.2); p1 = slab(["R1 did without it:", "a point for Sutton"], 0, .1, 52, .95, GOLD, weight="BOLD"); self.play(S_.to("x_grade", 1.), FadeIn(p1), run_time=.5)
        self.w("c1", -.15); show("clock", FadeOut(p1)); S_.set(k_clock=.34); self.on("c1", "clock", d=-.2); self.play(S_.to("k_clock", .9), run_time=.6); cp = plate("where does each word stand?", 0, -3.05, 46); self.go(FadeIn(cp), t=.3); self.on("c1", "gpt", d=-.3); c2 = plate("GPT-2: learned by itself", 0, -3.05, 46, GOLD); self.play(S_.to("k_clock", .36), FadeOut(cp), FadeIn(c2), run_time=.6); self.on("c1", "people", d=-.1); c3 = plate("rotary positions: geometry, built in", 0, -3.05, 46); self.play(S_.to("k_clock", 1.), FadeOut(c2), FadeIn(c3), run_time=.8); s2 = source("Radford et al. 2019; Su et al. 2021"); self.go(FadeIn(s2), t=.3)
        self.on("c1", "here", d=-.1); land("clock", FadeOut(c3)); p2 = slab(["a point", "against him,", "so far"], 0, .1, 60, 1.05, INK, weight="BOLD"); self.on("c1", "against", d=-.3); self.go(FadeIn(p2))
        self.w("d1", -.15); show("tree", FadeOut(p2), FadeOut(s2)); cp = plate("tree search", 0, -3.05, 46, GOLD); self.go(FadeIn(cp), t=.3); self.on("d1", "right", d=-.2); land("tree", FadeOut(cp)); self.on("d1", "without", d=-.2); p3 = slab(["R1 did without", "that one, too"], 0, .1, 56, .95, INK, weight="BOLD"); self.play(S_.to("x_tree", 1.), FadeIn(p3), run_time=.4)
        self.on("d1", "search", 1, -.3); W_ = Painted(ways, a=0., go=0., b=0., left=0.); self.add(W_); h1 = label("a game of Go", 0, 3.05, 60, GOLD, "BOLD"); self.play(S_.to("a", 0.), FadeOut(p3), FadeOut(sl), FadeOut(sr), W_.to("a", 1.), FadeIn(h1), run_time=.5); self.remove(S_); il = tag(); self.play(W_.to("go", 1.), FadeIn(il), run_time=1.6); self.on("d1", "much", d=-.35); self.play(W_.to("left", 1.), h1.animate.scale(52 / 60).set_x(-3.55), run_time=.7); h2 = label("an argument", 3.55, 3.05, 52, INK, "BOLD"); qm = plate("?", 3.55, -.35, 96, INK); self.play(W_.to("b", 1.), FadeIn(h2), run_time=.4); self.go(FadeIn(qm)); self.finish(END)
