"""5.1, scene 7: one page against training, in a big model."""
from kit import *

T = dict(a1=0.6, a2=12.0, b1=21.3, b2=31.1)
END = 35.4
MUSIC = [(0, .5), (12, .45), (19, 0), (21, .65), (31, .45)]
_r = np.random.default_rng(4); GROUP = np.array([0] * 17 + [1] * 75 + [2] * 8); GROUP = GROUP[_r.permutation(100)]; RANK = np.array([int((GROUP[:k] == GROUP[k]).sum()) for k in range(100)])


def race(m, c, v):
    q = v["two"]; machine(c, mix(3.0, -1.9, q), mix(.15, .65, q), mix(5.4, 2.9, q), mix(6.7, 6.0, q), m.time, 1.); p = v["pg"]; page(c, mix(-6.3, -6.7, q) - 7 * (1 - p), mix(-3.2, -2.35, q), mix(5.6, 2.8, q), mix(6.7, 6.0, q), 11, p, 16, title=False, read=max(0, (m.time - 2.4) * 2.1))
    if v["two"] > .01: machine(c, 4.3, .65, 2.9, 6.0, m.time, v["two"], stir=v["stir"])


def fall(m, c, v):
    """A hundred dots drop onto three heaps: 17 for the page, 75 ties, 8 for the chat version."""
    X = (-4.75, 0, 4.75); g = .46
    for x in X: rect(c, x - 2.1, -2.35, 4.2, .07, EDGE, 1.)
    for k in range(100):
        i, j = RANK[k] % 9, RANK[k] // 9; tx, ty = X[GROUP[k]] + (i - 4) * g, -2.05 + j * g; u = clip01(v["t"] * 1.9 - k * .009); y = 4.6 + (ty - 4.6) * u * u; x = tx * min(1, .25 + u); col = GOLD if GROUP[k] == 1 else INK
        if u > 0: disc(c, x, y, .17, col, 1.)


def stuck(m, c, v):
    """The same page has to come first, in front of one question after another."""
    q = v["n"]; f = q - int(q); s = ease(0, .45, f)
    for k in range(-1, 3):
        y = 2.2 - 3.15 * (k - s) - .1
        if abs(y) > 6: continue
        page(c, -6.6, y - 1.35, 7.4, 2.7, 11, 1., 8, title=False); box(c, 1.3, y - .75, 5.4, 1.5, .25, "#1D3A2C", VIS, 1., .035); r = np.random.default_rng(int(q) + k + 5); x = 1.75
        while x < 5.5: w = min(r.uniform(.4, 1.1), 6.1 - x); rect(c, x, y - .14, w, .28, INK, .85); x += w + .2


class Big(S):
    T, sid = T, "s07_big"
    def construct(self):
        P = Painted(race, live=True, a=0., pg=0., two=0., stir=0.); self.add(P); self.play(P.to("a", 1.), run_time=.4); s = src("Lin et al. 2023"); self.on("a1", "page", d=-.3); self.play(P.to("pg", 1.), run_time=.8); self.on("a1", "2023", d=-.2); self.play(FadeIn(s), run_time=.3); self.on("a1", "thousand", d=-.2); n1 = plate("1,011 tokens", -3.5, .15, 54, GOLD, GOLD); self.play(FadeIn(n1), run_time=.3); self.on("a1", "70", d=-.2); n2 = plate("70 billion weights", 3.0, .15, 44); self.play(FadeIn(n2), run_time=.3)
        self.on("a2", "compared", d=-.3); self.play(FadeOut(n1), FadeOut(n2), P.to("two", 1.), run_time=.6); l1, l2 = plate("base model + page", -3.55, -3.0, 40), plate("chat version", 4.3, -3.0, 40); self.play(FadeIn(l1), FadeIn(l2), run_time=.3); self.on("a2", "trained", d=-.3); self.play(P.to("stir", 1.), run_time=.4); tr = plate("trained", 4.3, .45, 44, GOLD, GOLD); self.play(FadeIn(tr), run_time=.3); self.on("a2", "job", d=.4); self.play(P.to("stir", 0.), run_time=.4); self.on("a2", "how", d=-.2); q = label("?", .95, .0, 170, GOLD, "BOLD").set_z_index(12); self.play(FadeIn(q, scale=1.4), run_time=.4); self.on("a2", "did", d=.3); self.play(pop(q, 1.12, 1.))
        # ---- a hundred questions
        self.until(self.T["b1"] - .55); F = Painted(fall, a=0., t=0.); self.add(F); h = VGroup(*[label(t_, x, -3.0, 38, SOFT) for t_, x in (("page won", -4.75), ("a tie", 0), ("chat version won", 4.6))]).set_z_index(8); self.play(P.to("a", 0.), FadeOut(VGroup(l1, l2, tr, q)), F.to("a", 1.), FadeIn(h), run_time=.4); self.remove(P); self.play(F.to("t", 1., rate_func=linear), run_time=1.5); N = VGroup(*[label(t_, x, y, 100, c_, "BOLD") for t_, x, y, c_ in (("17", -4.75, -.45, INK), ("75", 0, 2.45, GOLD), ("8", 4.75, -.95, INK))]).set_z_index(8); self.play(FadeIn(N, scale=1.1), run_time=.35); rd = words("of 100 questions, rounded", 18, DIM).move_to([-6.75, -3.72, 0], aligned_edge=LEFT).set_z_index(20); self.play(FadeIn(rd), run_time=.25)
        self.on("b1", "later", d=-.2); z = VGroup(plate("Zhao et al. 2024, another test:", 4.05, 3.3, 27), plate("training ahead", 4.05, 2.45, 34, GOLD)); self.play(FadeIn(z), run_time=.35); self.on("b1", "never", d=-.3); self.play(FadeOut(z), run_time=.2); w0 = plate("weights changed: 0", -4.3, 3.2, 38, GOLD, GOLD); self.play(FadeIn(w0), run_time=.3)
        self.until(self.T["b2"] - .15); K = Painted(stuck, a=0., n=0.); self.add(K); self.play(F.to("a", 0.), FadeOut(VGroup(h, N, rd, w0, s)), K.to("a", 1.), run_time=.4); self.remove(F); self.play(K.to("n", 4., rate_func=linear), run_time=max(1., END - .5 - self.renderer.time)); self.close(END)
