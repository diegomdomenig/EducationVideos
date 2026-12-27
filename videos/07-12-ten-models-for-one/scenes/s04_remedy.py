"""7.12, scene 4: the same trouble in 2022 and in 2026, and GLM-5's earlier selves."""
from kit import *

T = dict(a1=0.4, b1=19.7, c1=32.2, d1=43.2, e1=46.6)
END = 64.2
MUSIC = [(0, .4), (14, .6), (20, .7), (30, .3), (33, .7), (42, .5), (46, .7), (60, .5)]
SPOTS = [(-2.7, 3.6, 1.0), (.55, 4.6, 1.05), (3.0, 2.0, 1.2)]


def first(m, c, v):
    """InstructGPT: three stations, and the reading test."""
    a = v["a"]
    u = sm(v["dim"]); y = .15 + 1.6 * u; h = 3.7 - 1.05 * u
    for i, (k, x0, x1) in enumerate((("page", -4.7, -3.0), ("judge", 0, .7), ("loop", 4.7, 4.9))): g = (.28 + .72 * sm(clip(v["s"] - i))) * a; f = g * (1 - .5 * u); x = x0 + (x1 - x0) * u; q = .5 * u * (i == 1); page(c, x, y, h * .95, g, dim=.5 * u) if k == "page" else icon(m, c, k, x, y, h, f); i and arrow(c, (x - 3.0 + q, y), (x - 1.75 + q, y), .11, SOFT, f)
    for y, q, on in ((-1.15, 64.3, v["r0"]), (-2.15, 64.3 + (43.7 - 64.3) * v["fall"], v["r1"]), (-3.15, 59.9 * v["back"], v["r2"])):
        if on > .01: w = 9.0 * q / 70; box(c, -2.6 + w / 2, y, max(w, .02), .72, .08, INK, on * a); y == -2.15 and v["fall"] > .01 and hatch(c, -2.6 + w, y - .36, 9.0 * 64.3 / 70 - w, .72, a)
def rows(m, c, v):
    """Two recipes glide past."""
    for i, (y, ks, d) in enumerate(((1.75, ("page", "balance", "calculator"), 1), (-1.95, ("page", "calculator", "page", "calculator"), -1))):
        stroke(c, [(-7.2, y - 1.35), (7.2, y - 1.35)], .05, EDGE, v["a"])
        for j, k in enumerate(ks):
            f = sm(clip(v["s"] * 3 - .5 * j - .3 * i)); x = -2.6 + 2.25 * j + (1.3 if i == 0 else .3); icon(m, c, k, x, y, 2.05, v["a"] * f)
            if i and j == 3: judge(c, x + 1.55, y, 1.8, m.time, .8, v["a"] * f)
def glm(m, c, v):
    """Three stations with a tower in front; then two paler copies come out of the earlier ones and mark its page."""
    a = v["a"]; t = m.time; k = sm(v["old"]); rail(c, -7.2, 7.2, -2.75, a * (1 - k))
    for i, (q, x) in enumerate((("calculator", -3.4), ("tools", .6), ("judge", 4.6))): icon(m, c, q, x, 1.95, 2.3, a * (.30 + .70 * clip(v["s"] - i)) * (1 - k))
    gx = np.interp(v["go"], [0, 1, 2, 3], [-6.1, -3.4, .6, 4.6]); X = gx + (0 - gx) * k; tower(c, X, -1.6 + .85 * k, 1.9 + .35 * k, t, a, 4, .28)
    for x0, x1 in ((-3.4, -5.0), (.6, 5.0)): k > .01 and tower(c, x0 + (x1 - x0) * k, -1.6 + 1.0 * k, 2.2, t + x0, .62 * a * k, 4, .28)
    if v["pg"] > .01:
        page(c, 0, 2.25, 2.5, a * v["pg"], 6, v["mk"])
        for s in (-1, 1): [light(c, s * (4.0 - 2.7 * f), .2 + 2.0 * f, .07, "#FF5B6B", a * v["pg"] * np.sin(np.pi * f)) for f in ((.45 * t + q / 5) % 1 for q in range(5))]


class Remedy(VoiceScene):
    T, sid = T, "s04_remedy"
    def construct(self):
        C0 = Cloth([(-2.25, 2.1, 1.05), (1.95, 2.5, 1.05)], [1.8, .4], b0=1.); t0 = tag(); self.play(FadeIn(C0), FadeIn(t0), run_time=.35); self.play(C0.to("p0", .45), C0.to("p1", 1.75), C0.to("b0", 0.), C0.to("b1", 1.), run_time=1.35); self.on("a1", "you", d=-.15); self.play(FadeOut(C0), FadeOut(t0), run_time=.25); self.remove(C0)
        F = Painted(first, a=1., s=0., dim=0., r0=0., r1=0., r2=0., fall=0., back=0.); so = source("Ouyang et al. 2022, Table 14"); yr = big("2022", -5.75, 3.35, 66, GOLD); self.play(FadeIn(F), FadeIn(so), FadeIn(yr), F.to("s", 1.), run_time=.5); self.on("a1", "instruct", d=-.1); nm = big("InstructGPT", .7, 3.5, 56); sn = [label(s, x, -2.75, 48, INK, "BOLD") for s, x in (("examples", -4.7), ("a judge", 0), ("the loop", 4.7))]; self.play(FadeIn(nm), FadeIn(sn[0]), run_time=.3)
        for k, w in ((2, "judge"), (3, "loop")): self.on("a1", w, d=-.4); self.play(F.to("s", float(k)), FadeIn(sn[k - 1]), run_time=.5)
        L_ = [label(s, -2.85 - 1.72, y - .13, 32, INK, "BOLD") for s, y in (("before", -1.15), ("after the loop", -2.15), ("with ordinary text", -3.15))]; [q.shift(RIGHT * (-2.85 - q.get_right()[0])) for q in L_]
        n0 = big("64", -2.6 + .6, -1.15, 48, BG); n1 = live(lambda: f"{64.3 + (43.7 - 64.3) * F['fall']:.0f}", -2.0, -2.40, 48, BG, "BOLD", [str(k) for k in range(43, 65)]).set_z_index(14); n2 = big("60", -2.0, -3.15, 48, BG); rt = label("reading test, %", 5.4, -.55, 32, SOFT)
        self.on("a1", "version", d=-.35); self.play(*[FadeOut(q) for q in sn], F.to("dim", 1.), run_time=.5); self.play(F.to("r0", 1.), F.to("r1", 1.), FadeIn(L_[0]), FadeIn(L_[1]), FadeIn(n0), FadeIn(n1), FadeIn(rt), run_time=.5); self.on("a1", "lost", d=-.3); self.play(F.to("fall", 1.), run_time=1.1); self.on("a1", "ordinary", d=-.6); self.add(F); self.play(F.to("r2", 1.), F.to("back", 1.), FadeIn(L_[2]), run_time=.9); self.go(FadeIn(n2), t=.25)
        # ---- 2026
        self.until(self.T["b1"] - .1); C = Cloth(SPOTS, [1.3, 1.2, .55], folds=.8, a=1.); y2 = big("2026", -5.75, 3.35, 66, GOLD); tg = tag(); s2 = source("Microsoft AI 2026, MAI-Thinking-1, p. 49"); N = [C.pin(s, i, x, 2.55) for i, (s, x) in enumerate((("maths", -2.9), ("programs", .5), ("safety and style", 4.55)))]; self.play(*[FadeOut(q) for q in (F, so, yr, nm, *L_, n0, n1, n2, rt)], FadeIn(C), FadeIn(y2), FadeIn(tg), FadeIn(s2), run_time=.45); self.remove(F, n1); self.on("b1", "microsoft", d=-.1); self.play(LaggedStart(FadeIn(N[0]), FadeIn(N[1]), lag_ratio=.4), run_time=.8)
        self.on("b1", "last", d=-.2); self.play(C.to("b2", 1.), FadeIn(N[2]), run_time=.5); self.play(C.to("p2", 1.1), C.to("folds", .55), run_time=self.left("b1", "style", d=.3)); q_ = big("+ ?", 2.6, 3.5, 84, GOLD); self.on("b1", "leave", d=-.2); self.go(FadeIn(q_, scale=.6), t=.35); self.play(q_.animate(rate_func=there_and_back).scale(1.15), C.to("p0", 1.15), C.to("p1", 1.05), run_time=1.6)
        self.on("c1", "maths", d=-.5); sh = VGroup(*[sign(s, x, 3.5, 42, GOLD, GOLD) for s, x in (("2 + 2", 1.9), ("</>", 4.1))]); ti = sign("a small share", 0, 0, 40); ti.move_to([-1.5, 3.5, 0]); self.play(FadeOut(q_), FadeIn(sh, shift=DOWN * .3), FadeIn(ti), run_time=.4)
        self.on("c1", "degrades", d=-.4); qu = VGroup(sheet(11.8, 1.25), typed(["“… degrades slowly over the climb”"], 0, 0, 44, .5, PENCIL, "BOLD")); qu[1].move_to(qu[0]); qu.move_to([.6, -2.75, 0]).set_z_index(18); self.play(FadeIn(qu), C.to("p0", .5), C.to("p1", .45), run_time=1.6)
        self.on("c1", "four", d=-.2); a_ = sign("2022: + ordinary text", -3.75, -2.75, 40); b_ = sign("2026: + maths, programs", 3.45, -2.75, 40); self.play(FadeOut(qu), FadeIn(a_), C.to("p0", 1.3), C.to("p1", 1.2), run_time=.7); self.go(FadeIn(b_), t=.35)
        # ---- the row gets longer
        self.until(self.T["d1"] - .15); R = Painted(rows, a=1., s=0.); YL = VGroup(big("2024", -5.55, 1.95, 66, GOLD), big("Tülu 3", -5.55, 1.05, 46), big("2025", -5.55, -1.75, 66, GOLD), big("R1", -5.55, -2.65, 46)); self.play(*[FadeOut(q) for q in (C, y2, tg, s2, *N, sh, ti, a_, b_)], FadeIn(R), FadeIn(YL), run_time=.35); self.remove(C); s3 = source("simplified"); self.play(R.to("s", 1.), FadeIn(s3), run_time=1.5, rate_func=linear)
        # ---- GLM-5
        self.until(self.T["e1"] - .1); G = Painted(glm, a=1., s=0., go=0., old=0., pg=0., mk=0.); y3 = VGroup(big("2026", -5.75, 3.35, 66, GOLD), big("GLM-5", -5.75, 2.45, 48)); s4 = source("GLM-5 Team 2026, section 3.5"); self.play(FadeOut(R), FadeOut(YL), FadeOut(s3), FadeIn(G), FadeIn(y3), FadeIn(s4), run_time=.4); self.remove(R); ns = [label(s, x, .28, 36, INK, "BOLD") for s, x in (("reasoning", -3.4), ("tools", .6), ("general use", 4.6))]
        self.on("e1", "gone", d=-.2)
        for k in range(3): self.play(G.to("s", k + 1.), G.to("go", k + 1.), FadeIn(ns[k]), run_time=.75)
        self.on("e1", "end", d=-.3); self.play(G.to("old", 1.), *[FadeOut(q) for q in ns], run_time=1.3); me = VGroup(big("GLM-5", 0, -2.75, 48), *[big("earlier self", x, -2.75, 48, SOFT) for x in (-5.0, 5.0)]); self.on("e1", "own", d=-.2); self.go(FadeIn(me), t=.35); self.on("e1", "marked", d=-.4); self.play(G.to("pg", 1.), run_time=.4); self.play(G.to("mk", 1.), run_time=2.2, rate_func=linear); self.finish(END)
