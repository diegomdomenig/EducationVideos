"""7.7, scene 4: Lorem ipsum. The untrained model reaches 69 percent without any training, and the three cards are turned over."""
from kit import *

T = dict(a1=0.5, a2=5.8, a3=11.9, a4=16.1, b1=20.7, b2=23.1, b3=27.6, c1=34.1, c2=36.6, c3=42.4, c4=48.1, d1=53.3, d2=59.3, d3=66.8)
END = 70.8
MUSIC = [(0, .4), (18, .1), (23, .8), (38, .5), (52, .3), (62, .4)]
LATIN = ["Lorem ipsum dolor sit amet, consectetur", "adipiscing elit, sed do eiusmod tempor", "incididunt ut labore et dolore magna aliqua."]
U, Y0 = .0585, -2.85; CX = (-4.95, -1.65, 1.65, 4.95)


def ask(m, c, v):
    """The model on the left as a column that waits, what it is shown on the right."""
    a = v["a"]
    if a < .01: return
    stroke(c, [(-6.6, Y0), (-3.2, Y0)], .05, SOFT, a); h = 49.4 + v["rise"] * 19.4; b = v["big"]; column(c, CX[0], Y0, 2.0 + 1.1 * b, h, U * (1 + .34 * b), INK, a, f"{h:.0f}%", v["num"] + .42 * b)
    if v["lock"] > .01: s = 1 + .5 * (1 - v["lock"]); padlock(c, CX[0], -1.55, .95 * s, a * v["lock"], "#3A4154")
    if v["wait"] > .01: w = v["wait"] * a; y0, y1 = Y0 + 20 * U, Y0 + 96 * U; stroke(c, [(-3.15, y0), (-3.15, y1)], .04, SOFT, w); [stroke(c, [(-3.15, y), (-2.95, y)], .04, SOFT, w) for y in np.linspace(y0, y1, 9)]; y = (y0 + y1) / 2 + 1.7 * np.sin(1.5 * m.time); light(c, -3.15, y, .14, GOLD, w)
    if v["sheet"] > .01: o = v["sheet"] * a; rect(c, -2.17, -2.77, 8.8, 1.9, "#000000", .4 * o); rect(c, -2.25, -2.69, 8.8, 1.9, "#E6E0D0", o)
    if v["latin"] > .01: o = v["latin"] * a; glow(c, 2.15, .9, 4.6, GOLD, .16 * o); rect(c, -2.17, -.48, 8.8, 2.95, "#000000", .4 * o); rect(c, -2.25, -.40, 8.8, 2.95, "#3A3420", o)


def four(m, c, v):
    """Four columns on one floor, with a ledge of light where they all arrive."""
    a = v["a"]
    if a < .01: return
    stroke(c, [(-6.6, Y0), (6.6, Y0)], .05, SOFT, a); dashed(c, (-6.6, Y0 + 49.4 * U), (6.6, Y0 + 49.4 * U), .035, SOFT, .7 * a)
    if v["ledge"] > .01: k = v["ledge"]; ledge(c, Y0 + 70.5 * U, -6.7, -6.7 + 13.4 * k, a * (1 - .5 * v["top"]), GOLD, m.time)
    for i, (x, val, col) in enumerate(((CX[0], 68.8, INK), (CX[2], 70.8, GOLD), (CX[1], 72.2, INK), (CX[3], 78.5, TRUE))):
        k = v[f"h{i}"]
        if k < .01: continue
        o = a * (1 - .62 * v["top"] * (i < 3)); h = 49.4 + (val - 49.4) * ease(.35, 1, k) if k > .35 else 49.4 * k / .35; column(c, x, Y0, 2.0, h, U, col, o, f"{np.floor(h + .5):.0f}%" if not (i == 3 and v["top"] > .5) else None, .54)
    if v["coin"] > .01: r = v["roll"]; x = CX[2] + 5.6 * r; y = Y0 + 70.8 * U + 1.28 + 2.2 * r - 9.5 * r ** 2; coin(c, x, y, .36, (m.time * 1.1 if r < .02 else 0), a * v["coin"])
    if v["top"] > .01: t = v["top"] * a; y0, y1 = Y0 + 70.8 * U, Y0 + 78.5 * U; p = .7 + .3 * np.sin(3 * m.time); glow(c, CX[3], (y0 + y1) / 2, 2.2, "#FFFBEA", .5 * p * t); rect(c, CX[3] - 1.0, y0, 2.0, y1 - y0, "#FFFBEA", t); number(c, "79%", CX[3], y1 + .47, .54, TRUE, t)


r1 = np.random.default_rng(3); RK = [r1.permutation(60) for _ in (0, 1)]
def strips(m, c, v):
    """Sixty answers of each kind. Little programs take over in one strip and thin out in the other."""
    a = v["a"]
    if a < .01: return
    for s, (y0, now) in enumerate(((1.62, v["one"]), (-1.45, v["two"]))):
        for i in range(60):
            x, y = -3.18 + .485 * (i % 20), y0 - .60 * (i // 20) + .0; k = clip01(now * .6 - RK[s][i]); sheetlet(c, x, y, .37, .53, k, a, k)
        number(c, f"{now:.0f}%", -5.05, y0 - .72, .78, GOLD if s == 0 else TRUE, a)
    coin(c, -5.05, 1.98, .42, m.time * 1.2, a); calculator(c, -5.05, -1.18, .86, 1., a)


class Latin(VoiceScene):
    T, sid = T, "s04_latin"
    def construct(self):
        R = row("half", "half", "on"); r_ = [R[0], *row("half", "on", "off")[1:]]; A_ = Painted(ask, a=1., num=.62, big=1., rise=0., lock=0., wait=0., sheet=0., latin=0.); self.add(A_, *r_); C = Painted(lambda m, c, v: icon(c, 2, 2.15, -.1, 1.75 + .05 * np.sin(2 * m.time), v["a"]), a=1.); self.add(C)
        self.play(FadeIn(A_), FadeIn(C), FadeOut(r_[1]), FadeOut(r_[2]), FadeIn(R[1]), FadeIn(R[2]), run_time=.5); self.on("a1", "tucked", d=-.2); src = source("Shao et al. 2025, Table 5, in the appendix"); self.go(FadeIn(src))
        self.on("a2", d=-.1); mod = label("Qwen Math", CX[0], -3.32, 32, INK, "BOLD"); self.play(FadeIn(mod), C.to("a", 0.), run_time=.4); self.remove(C); self.on("a2", "no", d=-.2); nt = label("no training", CX[0], 2.62, 34, SOFT, "BOLD"); self.play(A_.to("lock", 1.), FadeIn(nt), run_time=.5); pr = typed(["The sum of three numbers is 40.", "The first is twice the second ..."], -1.95, -1.55, 32, .62, CARDINK, "SEMIBOLD").set_z_index(3); il = tag("problem: our example"); self.play(A_.to("sheet", 1.), A_.to("big", 0.), FadeIn(pr), FadeIn(il), run_time=.5)
        self.on("a2", "paragraph", d=-.2); self.play(A_.to("latin", 1.), run_time=.4); L = VGroup(*[typed([s], -1.95, 1.72 - .78 * k, 28, 0, "#F3E6B0", "SEMIBOLD")[0] for k, s in enumerate(LATIN)]).set_z_index(3)
        self.play(AddTextLetterByLetter(L[0], time_per_char=.05, rate_func=linear), run_time=1.4); self.on("a3", "laura", d=-.1); self.play(AddTextLetterByLetter(L[1], time_per_char=.05, rate_func=linear), run_time=1.4); self.play(AddTextLetterByLetter(L[2], time_per_char=.05, rate_func=linear), run_time=1.3)
        self.on("a4", d=-.1); q = label("?", CX[0] + .0, .72, 90, GOLD, "BOLD"); self.play(A_.to("wait", 1.), run_time=.4); self.until(self.T["b1"] - .15); self.play(A_.to("wait", 0.), run_time=.3); self.on("b1", "49", d=.35); self.play(A_.to("rise", 1.), run_time=.75)
        F = Painted(four, a=0., h0=1., h1=0., h2=0., h3=0., ledge=0., coin=0., roll=0., top=0.); self.add(F); n = [label(s, x, -3.3, 29, col, "BOLD") for s, x, col in (("Lorem ipsum", CX[0], INK), ("the coin", CX[2], GOLD), ("no chat markers", CX[1], INK), ("right answers", CX[3], TRUE))]
        self.on("b2", "everything", d=-.4); self.swap([A_.to("num", .54), A_.to("sheet", 0.), A_.to("latin", 0.), A_.to("lock", 0.), *[FadeOut(x) for x in (L, pr, il, mod, nt)]], [A_.to("a", 0.), F.to("a", 1.), FadeIn(n[0])]); self.remove(A_); self.play(F.to("h1", 1.), F.to("coin", 1.), FadeIn(n[1]), run_time=.7); self.on("b2", "single", d=-.3); nt2 = label("no training", CX[0], Y0 + .4, 22, BG, "BOLD"); self.play(F.to("ledge", 1.), FadeIn(nt2), run_time=1.0)
        self.on("b3", "leaving", d=-.42); self.go(FadeOut(src), t=.22); s2 = source("Shao et al. 2025, Table 5   Wu et al. 2025, Table 4"); nt3 = label("no training", CX[1], Y0 + .4, 22, BG, "BOLD"); self.play(F.to("h2", 1.), FadeIn(n[2]), FadeIn(s2), FadeIn(nt3), run_time=1.4); self.on("c1", d=-.1); self.play(F.to("roll", 1., rate_func=rate_functions.ease_in_sine), run_time=1.3)
        # ---- the verdict
        self.on("c2", d=-.1); H = Painted(lambda m, c, v: [sheetlet(c, -4.95 + 1.98 * (i % 6), .85 - 2.45 * (i // 6), 1.45, 2.1, 1 if clip01(v["k"] * 14 - i) > .5 else 0, v["a"], clip01(v["k"] * 14 - i)) for i in range(12)], a=0., k=0.); self.add(H); hb = label("a habit", 0, 2.45, 48, GOLD, "BOLD"); self.swap([F.to("a", 0.), *[FadeOut(x) for x in (*n[:3], nt2, nt3, s2)]], [H.to("a", 1.), FadeIn(hb)]); self.play(H.to("k", 1.), run_time=.9)
        self.on("c2", "ability", d=-.3); hb2 = label("not an ability", 0, 2.45, 48, INK, "BOLD"); self.swap([FadeOut(hb)], [FadeIn(hb2)], .18, .22); self.on("c3", d=-.2); K = Cards(in0=1., in1=1., in2=1., a=0.); self.add(K); N = names3(); self.swap([H.to("a", 0.), FadeOut(hb2), *[FadeOut(x) for x in R]], [K.to("a", 1.), *[FadeIn(x) for x in N]]); self.remove(H)
        def verdict(i, *s, col=GOLD): return VGroup(*[label(z, BIGX[i], -.35 - .68 * k, 40, col, "BOLD") for k, z in enumerate(s)]).set_z_index(28)
        self.on("c3", "way", d=-.2); self.play(K.to("t2", 1.), run_time=.6); a2 = verdict(2, "most of it"); self.go(FadeIn(a2, scale=1.1), t=.35); self.on("c4", "may", d=-.3); self.play(K.to("t0", 1.), K.to("t1", 1.), run_time=.6); a0, a1 = verdict(0, "may have", "helped", col=INK), verdict(1, "may have", "helped", col=INK); self.go(FadeIn(a0), FadeIn(a1), t=.35)
        # ---- the last stretch
        s4 = source("Shao et al. 2025, Figure 2, Table 5   Wu et al. 2025, Table 4")
        self.on("d1", d=-.15); F.set(a=0., h0=1., h1=1., h2=1., h3=0., ledge=1., coin=0., top=0.); self.swap([K.to("a", 0.), *[FadeOut(x) for x in (*N, a0, a1, a2)]], [F.to("a", 1.), *[FadeIn(x) for x in n[:3]], FadeIn(s4)]); self.remove(K); self.on("d1", "take", d=-.2); self.play(F.to("h3", 1.), FadeIn(n[3]), run_time=1.0); self.on("d1", "stretch", d=-.5); q = label("?", CX[3], 2.95, 80, "#FFFBEA", "BOLD"); self.play(F.to("top", 1.), FadeIn(q), run_time=.5)
        self.on("d2", d=-.1); S = Painted(strips, a=0., one=65., two=65.); self.add(S); s3 = source("Shao et al. 2025, Figure 6, read off"); self.swap([F.to("a", 0.), *[FadeOut(x) for x in (*n, q, s4)]], [S.to("a", 1.), FadeIn(s3)]); hh = label("answers with a little program", 1.45, 2.42, 32, INK, "BOLD"); self.play(FadeIn(hh), S.to("one", 96.), run_time=1.6); self.on("d2", "true", d=-.2); self.play(S.to("two", 88.), run_time=.7); self.play(S.to("two", 41.), run_time=1.7)
        self.on("d3", "lets", d=-.3); G = Painted(lambda m, c, v: [bulb(c, *spot(s, i), .20, 0., .35 + .2 * np.sin(2 * m.time + i), INK if s < 0 else GOLD, v["a"]) for s in (-1, 1) for i in range(100)], a=0.); self.add(G); self.swap([S.to("a", 0.), FadeOut(hh), FadeOut(s3)], [G.to("a", 1.)], .25, .4); self.finish(END)
