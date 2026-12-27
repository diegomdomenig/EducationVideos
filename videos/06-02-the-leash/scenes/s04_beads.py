"""6.2, scene 4: why the best model is the old one times an exponential. Worth = points − β · ln(new ÷ old), at β = 1."""
from kit import *

T = dict(a1=0.4, b1=19.1, c1=29.8, d1=46.8)
END = 59.2
MUSIC = [(0, .3), (18, .5), (28, .7), (31, .3), (47, .5), (58, .6)]
CX = (-4.0, .2, 4.4); CY, D = -2.65, .285; ACROSS = 11; WY = lambda w: 1.05 + 1.02 * w          # worth 0 to 2 becomes a height
N0, N1 = np.array([60, 35, 5]), np.array([69, 15, 16]); MOVES = [0] * 9 + [2] * 11; np.random.default_rng(4).shuffle(MOVES)      # where the twenty beads from the middle go
def counts(n): n = max(0., n); k = int(n); q = N0.astype(float); [q.__setitem__(j, q[j] + 1) for j in MOVES[:k]]; q[1] -= k; return (q, k, n - k)
def smooth_counts(n): q, k, f = counts(n); g = f if k < 20 else 0; q[1] -= g; q[MOVES[min(k, 19)]] += g; return q
def worth(n): q = smooth_counts(n) / 100; return R - np.log(q / P)
def shown(n, line): return worth(n) + line * (.8546 - worth(n))          # whole beads end at .86, .85, .84; as the line is drawn they settle on the exact value
def spot(j, i): return CX[j] + (i % ACROSS - (ACROSS - 1) / 2) * D, CY + .18 + (i // ACROSS) * D


def beads(m, c, v):
    a = v["a"]; stroke(c, [(-6.4, CY), (6.6, CY)], .04, EDGE, a); q, k, f = counts(min(v["n"], 19.9999) if v["n"] < 20 else 20); q = q.astype(int)
    for j in range(3):
        for i in range(q[j] - (1 if j == 1 and f > 0 else 0)): disc(c, *spot(j, i), .122, INK, a)
    if f > 0 and k < 20: p0, p1 = np.array(spot(1, q[1] - 1)), np.array(spot(MOVES[k], q[MOVES[k]])); x, y = mixed(p0, p1, ease(0, 1, f)); light(c, x, y + 1.3 * np.sin(np.pi * f), .15, GOLD, a)
    if v["line"] > .01: y = WY(.8546); stroke(c, [(-6.6, y), (-6.6 + 13.2 * v["line"], y)], .22, GOLD, .22 * a); stroke(c, [(-6.6, y), (-6.6 + 13.2 * v["line"], y)], .06, GOLD, a)
    if v["p"] > .01:
        w = shown(v["n"], v["line"])
        for j in range(3): x, y = CX[j], WY(w[j]); stroke(c, [(x, CY + 2.1), (x, y - .33)], .035, EDGE, v["p"] * a); glow(c, x, y, 1.4, GOLD, .16 * v["p"] * a); box(c, x, y, 2.5, .66, .12, "#20263A", v["p"] * a, GOLD, .05)


def pay(m, c, v):
    a = v["a"]; coin(c, -5.25, .95, 1.22, a); arrow(c, (-3.85, .95), (-2.9, .95), .17, INK, a, .5); dial(c, 5.15, 1.0, 1.22, v["k"], a)


FX, FY, FU = (-5.4, -3.1, -.8), -2.45, .60
def grow(m, c, v):
    a = v["a"]; stroke(c, [(-6.6, FY), (.4, FY)], .04, EDGE, a)
    for j, x in enumerate(FX):
        h = FU * np.exp(j * v[f"g{j}"]) * min(1, 5 * v[f"g{j}"]); 
        if v[f"g{j}"] > .01: bar(c, x, FY, 1.35, h, GOLD, a)
    if v["curve"] > .01: s = np.linspace(-.5, 2.05, 80); s = s[:max(2, int(80 * v["curve"]))]; pts = [(-5.4 + 2.3 * z, FY + FU * np.exp(z)) for z in s]; stroke(c, pts, .24, INK, .15 * a); stroke(c, pts, .07, INK, a)


def power(base, up, x, y, size, color=INK):
    """base with a small raised text behind it, its left edge at x."""
    b = typed([base], x, y, size, 0, color, "BOLD")[0]; u = typed([up], b.get_right()[0] + .07, y + .0105 * size, size * .60, 0, color, "BOLD")[0]; return VGroup(b, u)


class Beads(VoiceScene):
    T, sid = T, "s04_beads"
    def construct(self):
        B = Bars(old=1., cords=1.); nm, num = B.names(), B.numbers(); self.play(FadeIn(B), FadeIn(nm), FadeIn(num), run_time=.4); q = label("points − price", 1.6, 2.5, 62, INK, "BOLD"); self.on("a1", "price", d=-.3); self.go(FadeIn(q), t=.35); self.on("a1", "loop", d=-.3); self.play(B.to("k", .7), run_time=.7); self.play(B.to("k", .3), run_time=.7); self.play(B.to("k", 0.), run_time=.6)
        self.on("a1", "think", d=-.1); G = Painted(beads, a=0., n=0., p=0., line=0.); self.add(G); n2 = VGroup(*[label(s, x, CY - .62, z, GOLD if j == 0 else INK, "BOLD") for j, (s, x, z) in enumerate(zip(("56", "wrong numbers", "flattery"), CX, (54, 40, 40)))]); self.play(*[FadeOut(m) for m in (B, nm, num, q)], G.to("a", 1.), FadeIn(n2), run_time=.5); self.remove(B); hd = label("100 beads", 0, 1.4, 90, INK, "BOLD"); self.on("a1", "100", d=-.1); self.go(FadeIn(hd), t=.3)
        self.on("a1", "one", d=-.2); self.play(G.to("n", 1.), run_time=1.1, rate_func=linear); self.on("a1", "worth", d=-.5); val = [f"{w / 10:.1f}" for w in range(-5, 25)]; wn = VGroup(*[live(lambda j=j: f"{max(0, shown(G['n'], G['line'])[j]):.1f}", CX[j], lambda j=j: WY(shown(G["n"], G["line"])[j]) - .19, 50, GOLD, "BOLD", val) for j in range(3)]).set_z_index(5); self.play(FadeOut(hd), G.to("p", 1.), run_time=.4); self.go(FadeIn(wn), t=.3)
        self.on("a1", "points", d=-.2); w1 = label("points − price", -4.0, 3.25, 48, GOLD, "BOLD"); self.go(FadeIn(w1), t=.35); self.on("a1", "raised", d=-.3); self.play(G.to("n", 4.), run_time=1.3, rate_func=linear); self.on("a1", "rarer", d=-.2); up = label("a little back", CX[1], 1.75, 38, SOFT); self.go(FadeIn(up), t=.3)
        self.until(self.T["b1"] - .1); self.go(FadeOut(up), t=.3); self.play(G.to("n", 20.), run_time=self.left("b1", "stop", d=0.), rate_func=linear); self.on("b1", "same", d=-.7); self.play(G.to("line", 1.), run_time=.7); same = label("all worth the same", 3.7, 3.0, 50, GOLD, "BOLD"); self.go(FadeIn(same), t=.3)
        # ---- what a point pays for
        self.until(self.T["c1"] - .15); K = Painted(pay, a=0., k=1.); self.add(K); self.play(*[FadeOut(m) for m in (G, n2, wn, w1, same)], K.to("a", 1.), run_time=.4); self.remove(G); one = label("1 point", -5.2, -1.25, 64, GOLD, "BOLD"); self.go(FadeIn(one), t=.3); fq = plate("× ?", -1.2, .95, 128); self.on("c1", "factor", d=-.3); self.go(FadeIn(fq), t=.35)
        self.on("c1", "doubled", d=-.3) if any(clean(w) == "doubled" for w, _ in HEARD[self.sid]["c1"]) else self.on("c1", "double", d=-.3); f2 = plate("× 2", -1.2, .95, 128); lw = label("last video", -1.2, -1.25, 64, INK, "BOLD"); l2 = label("last video:  1 point = × 2", 0, -3.0, 58, SOFT, "BOLD"); self.go(FadeOut(fq), FadeIn(f2), FadeIn(lw), t=.35); self.on("c1", "use", d=-.2); fe = plate("× e", -1.2, .95, 128, GOLD, GOLD); e27 = label("e ≈ 2.7", -1.2, -1.25, 64, INK, "BOLD"); self.go(FadeOut(f2), FadeOut(lw), FadeIn(fe), FadeIn(l2), t=.35); self.on("c1", "about", d=0.); self.go(FadeIn(e27), t=.3)
        self.on("c1", "beta", d=-.2); be = live(lambda: beta(K["k"]), 5.1, -1.25, 56, GOLD, "BOLD", BETAS); self.go(FadeIn(be), t=.3); self.on("c1", "factor", 1, d=-.1); self.play(fe.animate(rate_func=there_and_back).scale(1.12), run_time=.6); self.on("c1", "beta", 1, d=-.1); self.play(K.to("k", 2.), run_time=.8); fe2 = plate("× e", 1.85, .95, 128, GOLD, GOLD); self.on("c1", "pays", 1, d=-.1); self.play(fe.animate.shift(LEFT * .12), FadeIn(fe2, shift=RIGHT * .4), run_time=.45)
        # ---- points add, factors multiply
        self.until(self.T["d1"] - .15); F = Painted(grow, a=0., g0=0., g1=0., g2=0., curve=0.); self.add(F); self.play(*[FadeOut(m) for m in (K, one, fe, fe2, e27, be, l2)], F.to("a", 1.), run_time=.4); self.remove(K); ps = VGroup(*[label(s, x, FY - .62, 36, GOLD, "BOLD") for s, x in zip(("0 points", "1 point", "2 points"), FX)]); self.go(FadeIn(ps), t=.3)
        fs = VGroup(*[label(s, x - .42, FY + FU * np.exp(j) + .32, 48, INK, "BOLD") for j, (s, x) in enumerate(zip(("× 1", "× 2.7", "× 7.4"), FX))])
        for j in range(3): self.play(F.to(f"g{j}", 1.), FadeIn(fs[j]), run_time=.45)
        self.on("d1", "exponential", d=-.3); self.play(F.to("curve", 1.), run_time=.8); self.on("d1", "best", d=-.2); parts = [label("new chance", 3.8, 2.6, 58, INK, "BOLD"), label("= old chance", 3.8, 1.5, 58, INK, "BOLD"), power("× e", "points ÷ β", 2.0, -.95, 92, GOLD)]; parts[2].move_to([3.8, parts[2].get_center()[1], 0]); self.go(FadeIn(parts[0]), t=.3); self.on("d1", "started", d=-.2); self.go(FadeIn(parts[1]), t=.3)
        self.on("d1", "e", d=-.3); self.go(FadeIn(parts[2], scale=1.15), t=.4); self.on("d1", "beta", d=.5); fit = label("then shrink to fit", 3.8, -2.3, 46, SOFT); self.go(FadeIn(fit), t=.3); self.finish(END)
