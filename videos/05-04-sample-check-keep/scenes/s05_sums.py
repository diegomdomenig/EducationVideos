"""5.4, scene 5: from one puzzle to a language model. Zelikman et al. 2022 (STaR), long addition, without hints."""
from kit import *

T = dict(a1=0.5, b1=14.1, b2=29.2, c1=38.4, d1=54.6, d2=61.1)
END = 72.3
MUSIC = [(0, .4), (13, .5), (28, .4), (38, .5), (51, .1), (54.6, .9), (62, .5), (70, .6)]
PZ = [("4, 6, 9", "33", "4×6=24  24+9=33"), ("2, 5, 8", "18", "5×2=10  10+8=18"), ("3, 4, 6", "6", "4×3=12  12−6=6"), ("2, 7, 9", "23", "7×2=14  14+9=23"), ("1, 6, 8", "15", "8+6=14  14+1=15")]


def pocket(m, c, v):
    a = v["a"]; tower(c, -4.7, -.1, 3.1, m.time, a)
    for k in range(5):
        f = float(np.clip(v["n"] * 5 - k, 0, 1)); y = 2.55 - 1.3 * k
        if f > .01: stroke(c, [(-3.05, -.1 + (y + .1) * .35), (-3.05 + 1.15 * f, -.1 + (y + .1) * (.35 + .65 * f))], .045, GOLD, .8 * a)


_r = np.random.default_rng(3); NX, NY = 34, 19; GOOD = _r.uniform(0, 1, (NY, NX)) < .13; WHEN = _r.uniform(0, 1, (NY, NX))
def thousands(m, c, v):
    """Sums the model tries; the right ones are kept."""
    a = v["a"]; w, h = 14.3 / NX, 8.0 / NY
    for i in range(NY):
        for j in range(NX):
            f = float(np.clip((v["try"] - WHEN[i, j]) * 8, 0, 1))
            if f < .01: continue
            x, y = -7.15 + (j + .5) * w, 4 - (i + .5) * h; g = GOOD[i, j]; k = v["keep"]; col = rgb("#3A4154") * (1 - (k if g else 0)) + rgb(GOLD) * (k if g else 0); al = f * a * (1 if g else 1 - .65 * k)
            for q in range(3): rect(c, x - w * .36, y + h * (.18 - .24 * q), w * (.72 if q == 1 else .5), h * .13, col, al)


X0, X1, BOT, TOP = -5.6, 5.0, -2.75, 3.1; px = lambda r: X0 + (X1 - X0) * r / 28; py = lambda s: BOT + (TOP - BOT) * s / 100
CO = ["#F5F5F5", "#F5F5F5", "#FFE680", "#F5F5F5", "#F5F5F5"]
def chart(m, c, v):
    a = v["a"]
    for s in (0, 50, 100): stroke(c, [(X0, py(s)), (X1 + .1, py(s))], .02 if s else .035, "#343B4D" if s else SOFT, a)
    for n in range(1, 6):
        u = v[f"u{n}"]; ys = STAIRS[str(n)]
        if u < .01: continue
        k = int(u); pts = [(px(i), py(ys[i])) for i in range(k + 1)]
        if k < 28: f = u - k; pts.append((px(u), py(ys[k] * (1 - f) + ys[k + 1] * f)))
        dim = v["old"] if n < 3 else 0.; col = CO[n - 1]; stroke(c, pts, .17, col, .13 * a * (1 - .6 * dim)); stroke(c, pts, .075, col, a * (1 - .55 * dim)); x, y = pts[-1]; glow(c, x, y, .4, col, .8 * a * (1 - dim)); disc(c, x, y, .085, col, a)


class Sums(VoiceScene):
    T, sid = T, "s05_sums"
    def construct(self):
        t = Game(policy=tickets(AFTER[7]), gold=1.); nm, pl, S = t.labels(); self.add(t); self.play(*[FadeIn(m) for m in (nm, pl, S)], run_time=.4); t.shots = [(t.time + .25 * k, .9, WIN) for k in range(9)]
        self.on("a1", "change", d=-.3); S2 = t.tiles((4, 6, 9)); goal = plate("make 33", 4.6, -2.2, 50, GOLD, GOLD); self.play(*[FadeOut(a, shift=DOWN * .4) for a in S], *[FadeIn(b, shift=DOWN * .4) for b in S2], *[n.animate.set_opacity(.0) for n in nm], *[p.animate.set_opacity(.15) for p in pl], FadeIn(goal), run_time=.45); q = VGroup(*[label("?", t.L["leaf"][j], 2.76 if j % 2 == 0 else 3.36, 44, SOFT) for j in range(27)]); self.play(FadeIn(q), t.to("gold", 0.), run_time=.3)
        t.shots = [(t.time, .8, WIN), (t.time + .3, .8, WIN)]; self.on("a1", "use", d=-.1); no = VGroup(*[Line([-3.2 - .8 * s, 1.0 - .8, 0], [-3.2 + .8 * s, 1.0 + .8, 0], color=WRONG, stroke_width=16) for s in (1, -1)]).set_z_index(22); no.move_to(t.on(WIN, 1.5)); self.play(FadeIn(no, scale=1.4), run_time=.25)
        # ---- Pocket plays many puzzles
        self.on("a1", "language", d=-.35); P = Painted(pocket, a=0., n=0.); self.add(P); il = tag(); nmP = label("Pocket", -4.7, 3.15, 46, INK, "BOLD"); self.play(*[FadeOut(m) for m in (nm, pl, S2, goal, q, no)], t.to("a", 0.), P.to("a", 1.), FadeIn(il), FadeIn(nmP), run_time=.5); self.remove(t)
        rows = []
        for k, (a, b, s) in enumerate(PZ):
            y = 2.55 - 1.3 * k; box = RoundedRectangle(width=8.5, height=1.18, corner_radius=.15, stroke_color=EDGE, stroke_width=2.4, fill_color=NODE, fill_opacity=1).move_to([2.4, y, 0]); rows.append(VGroup(box, typed([f"{a}  →  {b}"], -1.6, y + .18, 28, 0, SOFT)[0], typed([s], -1.6, y - .41, 40, 0, GOLD, "SEMIBOLD")[0], ))
        tick_ = lambda y: VMobject(stroke_color=GOLD, stroke_width=9).set_points_as_corners([A(5.7, y), A(5.88, y - .2), A(6.25, y + .25)])
        self.on("a1", "pocket", d=.1); self.play(P.to("n", 1.), LaggedStart(*[FadeIn(r, shift=RIGHT * .4) for r in rows], lag_ratio=.35), run_time=3.2); self.on("a1", "picks", d=0.); tk = [tick_(2.55 - 1.3 * k) for k in range(5)]; self.play(Create(tk[0]), run_time=.3); self.on("a1", "help", d=-.1); self.play(LaggedStart(*[Create(x) for x in tk[1:]], lag_ratio=.3), run_time=.9)
        # ---- the paper
        self.until(self.T["b1"] - .15); src = source(); first = VGroup(sheet(8.6, 5.6).move_to([0, .1, 0]), label("STaR: Self-Taught Reasoner", 0, 1.55, 42, PENCIL, "BOLD"), label("Bootstrapping Reasoning With Reasoning", 0, .85, 30, PENCIL, "SEMIBOLD"), label("Zelikman, Wu, Mu, Goodman · 2022", 0, .1, 25, "#5C584C"), ink_lines(6.6, 7, .30).move_to([0, -1.45, 0])).set_z_index(12); self.play(*[FadeOut(m) for m in (*rows, *tk, nmP, il)], P.to("a", 0.), FadeIn(first, shift=UP * .3), FadeIn(src), run_time=.45); self.remove(P)
        self.on("b1", "add", d=-.3); hd = plate("624 + 259 = ?", 0, 3.35, 38, GOLD, GOLD); self.play(FadeIn(hd), run_time=.3)
        ex = [("38 + 25", ["8 + 5 , 3   C: 1", "3 + 2 , 6 3   C: 0", "6 3"]), ("624 + 259", ["4 + 9 , 3   C: 1", "2 + 5 , 8 3   C: 0", "6 + 2 , 8 8 3   C: 0", "8 8 3"]), ("51 + 46", ["1 + 6 , 7   C: 0", "5 + 4 , 9 7   C: 0", "9 7"])]
        cards = [paper([a, *b], -4.6 + 4.6 * k, -.15, 34, 4.2, 5.0, .75) for k, (a, b) in enumerate(ex)]; self.on("b1", "put", d=-.2); self.play(FadeOut(first), run_time=.25); self.play(LaggedStart(*[FadeIn(q, shift=UP * .3) for q in cards], lag_ratio=.3), run_time=.8); ow = tag("our examples, after their Figure 3"); self.play(FadeIn(ow), run_time=.1); self.on("b1", "working", d=-.2); hs = [highlight(q[1][k], GOLD, .65).set_z_index(12) for q in cards for k in range(1, len(q[1]) - 1)]; [q[1].set_z_index(13) for q in cards]; self.play(LaggedStart(*[swipe(h) for h in hs], lag_ratio=.12), run_time=1.0)
        self.on("b1", "try", d=-.3); G = Painted(thousands, live=False, a=1., keep=0., z=-4, **{"try": 0.}); self.add(G); self.play(*[FadeOut(m) for m in (*cards, *hs, hd, ow)], G.to("try", .3), run_time=.4); self.play(G.to("try", 1.1), run_time=1.1, rate_func=linear); self.on("b1", "right", d=-.6); kp = plate("keep the right ones", 0, 0, 60, GOLD, GOLD); self.play(G.to("keep", 1.), FadeIn(kp), run_time=.5)
        # ---- hints
        self.until(self.T["b2"]); self.play(G.to("a", .25), FadeOut(kp), run_time=.35); bad = paper(["624 + 259", "= 873"], -3.4, .1, 56, 4.8, 3.6, 1.1); ow = tag("our example"); self.play(FadeIn(bad), FadeIn(ow), run_time=.3); cr = VGroup(*[Line([-2.2 - .3 * s, -.65, 0], [-2.2 + .3 * s, -.05, 0], color=WRONG, stroke_width=11) for s in (1, -1)]).set_z_index(14); self.on("b2", "mistake", d=-.1); self.play(FadeIn(cr), run_time=.2); hint = paper(["624 + 259", "hint: 883"], 3.4, .1, 56, 4.8, 3.6, 1.1); hh = highlight(hint[1][1], GOLD, .8).set_z_index(12); hint[1].set_z_index(13); self.on("b2", "hint", d=-.3); self.play(FadeIn(hint, shift=RIGHT * .5), FadeIn(hh), run_time=.35)
        self.on("b2", "stay", d=-.1); st = VGroup(Line([.9, -1.6, 0], [5.9, 1.8, 0], color=WRONG, stroke_width=14)).set_z_index(15); self.play(Create(st), run_time=.35); nh = plate("no hints", 0, -2.75, 56, GOLD, GOLD); self.on("b2", "no", d=-.1); self.play(FadeIn(nh), run_time=.3)
        # ---- the staircase
        self.until(self.T["c1"] - .2); C = Painted(chart, live=False, a=0., old=0., u1=0., u2=0., u3=0., u4=0., u5=0.); self.add(C); self.play(*[FadeOut(m) for m in (bad, cr, hint, hh, st, nh, ow)], G.to("a", 0.), C.to("a", 1.), run_time=.45); self.remove(G)
        xa = VGroup(*[label(str(r), px(r), BOT - .42, 27, SOFT) for r in (0, 4, 8, 12, 16, 20, 24, 28)], label("rounds", (X0 + X1) / 2, BOT - .92, 32, INK)); ya = VGroup(*[label(f"{s}%", X0 - .62, py(s) - .1, 27, SOFT) for s in (0, 50, 100)], label("sums it gets right", X0 + 1.35, TOP + .32, 32, INK)); self.play(FadeIn(xa), run_time=.3); self.on("c1", "line", d=-.3); self.play(FadeIn(ya), run_time=.3)
        name = lambda n, x, y: plate(f"{n} digit" + ("s" if n > 1 else ""), x, y, 32, INK if n != 3 else GOLD, EDGE if n != 3 else GOLD)
        self.on("c1", "digit", d=-.4); L1 = name(1, px(4.6), py(88)); self.play(FadeIn(L1), C.to("u1", 2.), run_time=1.); self.play(C.to("u1", 28.), run_time=1.6, rate_func=linear); self.on("c1", "digits", d=-.4); L2 = name(2, px(9.2), py(37)); self.play(FadeIn(L2), C.to("u2", 12.), run_time=1.3, rate_func=linear); self.on("c1", "3", d=-.2); L3 = name(3, px(7), py(12)); self.play(FadeIn(L3), C.to("u3", 12.), run_time=self.left("c1", "12", d=.3, least=1.), rate_func=linear)
        self.on("c1", "missing", d=-.2); qm = label("?", px(14.2), py(9), 110, GOLD, "BOLD"); self.play(FadeIn(qm, scale=1.3), run_time=.35)
        # ---- it lifts off
        self.until(self.T["d1"]); self.play(FadeOut(qm), run_time=.2); self.on("d1", "shorter", d=-.3); self.play(C.to("u2", 16.), run_time=.8, rate_func=linear); self.on("d1", "takes", d=-.6); self.play(C.to("u3", 19.), C.to("u2", 19.), C.to("u4", 19.), C.to("u5", 19.), C.to("old", .5), FadeOut(L3), run_time=.9, rate_func=linear); N3 = name(3, px(11.3), py(18)); self.play(FadeIn(N3), run_time=.2)
        self.on("d1", "4", d=-.3); L4 = label("4 digits", px(17.6), py(31), 29); self.play(*[C.to(f"u{n}", 23.) for n in (2, 3, 4, 5)], FadeIn(L4), run_time=1.0, rate_func=linear); self.on("d1", "5", d=-.5); L5 = label("5 digits", px(27.3), py(22), 29); self.play(*[C.to(f"u{n}", 28.) for n in (2, 3, 4, 5)], FadeIn(L5), run_time=1.1, rate_func=linear)
        # ---- one more line
        self.on("d2", "longer", d=-.3); two = paper(["24 + 59", "4 + 9 , 3   C: 1", "2 + 5 , 8 3   C: 0"], -3.45, .1, 42, 5.6, 4.0, .95); thr = paper(["624 + 259", "4 + 9 , 3   C: 1", "2 + 5 , 8 3   C: 0", "6 + 2 , 8 8 3   C: 0"], 3.45, .1, 42, 5.9, 4.9, .95); v = veil(.88); self.play(*[FadeOut(q) for q in (L1, L2, N3, L4, L5, xa, ya)], C.to("a", 0.), FadeIn(two), FadeIn(thr), run_time=.45)
        thr[1].set_z_index(13); two[1].set_z_index(13); self.on("d2", "same", d=-.2); H = [highlight(p[1][k], "#B9C0D0", .9).set_z_index(12) for k in (1, 2) for p in (two, thr)]; self.play(*[swipe(h) for h in H], run_time=.5); self.on("d2", "more", d=-.3); H2 = highlight(thr[1][3], GOLD, .85).set_z_index(12); pl1 = plate("one more line", 3.45, -2.95, 48, GOLD, GOLD); self.play(swipe(H2), FadeIn(pl1), run_time=.4)
        self.on("d2", "sure", d=-.2); sh = plate("sure of these", -3.45, -2.95, 42); self.play(FadeIn(sh), run_time=.3); self.on("d2", "luck", d=-.3); lk = plate("right by luck", 3.45, 3.3, 48, GOLD, GOLD); self.play(FadeIn(lk, scale=.9), Flash([3.45, 3.3, 0], color=GOLD, flash_radius=2.0, line_length=.4, num_lines=16), run_time=.4); self.on("d2", "keep", d=-.2); ke = plate("keep it", 3.45, -2.95, 42, GOLD, GOLD); self.play(FadeOut(pl1), FadeIn(ke), run_time=.3); self.finish(END)
