"""6.4, scene 3: a summary that turns out to be a copy. Numbers and the instruction are from Ziegler et al. 2019; pages are grey bars."""
from kit import *

T = dict(a1=0.5, b1=12.6, c1=20.2, d1=32.9, e1=40.7)
END = 65.1
MUSIC = [(0, .45), (12, .55), (18, .15), (31, .1), (36, .1), (39, .6), (50, .35)]
def pick(m, c, v):
    """An article and four summaries, then two summaries and a hundred votes."""
    a, t, z = v["a"], m.time, v["duel"]; o = a * (1 - z)
    if o > .01:
        bars_page(c, -4.3, -.85, 4.3, 5.2, 12, o, seed=5)
        for k in range(4):
            f = float(np.clip(v["n"] * 4 - k, 0, 1)); x, y = .55 + 3.75 * (k % 2) + .4, .45 - 2.6 * (k // 2); x += 3 * (1 - f) ** 2; up = .12 * (k == 1) * v["fr"]; bars_page(c, x, y + up, 3.3, 2.2, 3, o * f, seed=20 + k)
            if k == 1 and v["fr"] > .01: rounded(c, x, y + up, 3.55, 2.45, .1); ink(c, GOLD, v["fr"] * o); c.set_line_width(.10); c.stroke()
    if z > .01:
        for x, sd in ((-3.5, 21), (3.5, 33)): bars_page(c, x, 1.05, 5.6, 2.9, 3, a * z, seed=sd)
        if v["g"] > .01: grid100(c, 0, -2.05, 12.6, 1.75, v["win"], a * v["g"])


def desk(m, c, v):
    """The stack that waits beside the instruction card."""
    a = v["a"]; n = v["n"]
    for k in range(int(np.ceil(n))):
        f = float(np.clip(n - k, 0, 1)); y = -3.05 + .155 * k + 3 * (1 - f) ** 2; dx = .12 * np.sin(2.3 * k); box(c, 4.85 + dx, y, 3.1, .13, .02, "#C9C1AD" if k % 2 else PAPER, a * f)


ROWS = 12; HIT = (2, 5, 9)
def check(m, c, v):
    """The quick way: find the same sentence."""
    a = v["a"]; hot = {k: "#D79B18" for i, k in enumerate(HIT) if v["hit"] > i}; bars_page(c, 2.9, 0, 6.2, 6.9, ROWS, a, cols=hot, seed=5); bars_page(c, -3.95, .4, 4.9, 2.9, 3, a, seed=5, cols={i: "#D79B18" for i in range(3) if v["hit"] > i})
    Y = lambda k: 6.9 * .43 - 6.9 * .86 / ROWS * (k + .5); ys = lambda i: .4 + 2.9 * .43 - 2.9 * .86 / 3 * (i + .5); s = v["s"]
    if s < 3: i = int(s); f = s - i; light(c, -5.8 + 3.4 * min(1, f * 2.5), ys(i), .16, GOLD, a); y = mixed(Y(-.3), Y(HIT[i]), sm((f - .3) / .6)) if f > .3 else Y(-.3); light(c, 5.75, y, .20, GOLD, a)
    for i in range(3):
        if v["hit"] > i: tick(c, -1.05, ys(i), .22, a)


PG = dict(aim=(0, 1.9, 0), eye=(0, 2.2, 13.), aim2=(0, 1.9, 1.7), far=15.5, side=64., rise=11., f=21.)
SUM, ART = (4.4, 2.5, 1.95, 4.2), (5.2, 4.9, 2.05, -1.6)       # width, height, middle, depth
def copied(m, c, v):
    a, t = v["a"], m.time; V = View(v["turn"], **PG, at=(0, -.35)); stage_floor(c, V, a, t, r=6.0, mid=(0, 0, 1.2)); S = Stage(c, V, a); g = np.random.default_rng(5).uniform(.80, 1, ROWS); back = ease(.02, .3, v["turn"])
    def page(w, h, y, z, rows, gold, al):
        def draw(cc, at):
            for k, q in rows: u = .095; L = .82 * g[k]; s = 1 - (q + .5); p0, p1 = at(u, .07 + .86 * s), at(u + L, .07 + .86 * s); hgt = np.hypot(*(np.array(at(.5, .55)) - at(.5, .5))) / .05; stroke(cc, [p0, p1], hgt * .86 / len(rows) * .36, "#D79B18" if k in gold else "#8D8675", al * a)
        S.quad([(-w / 2, y - h / 2, z), (w / 2, y - h / 2, z), (w / 2, y + h / 2, z), (-w / 2, y + h / 2, z)], PAPER, al, "#B7AE9A", .02, draw=draw)
    gold = HIT if v["gold"] > .5 else ()
    page(*ART, [(k, k / ROWS + .5 / ROWS - .5) for k in range(ROWS)], gold, back); page(*SUM, [(k, i / 3 + .5 / 3 - .5) for i, k in enumerate(HIT)], gold, 1.)
    if v["th"] > .01:
        for i, k in enumerate(HIT):
            yS = SUM[2] - SUM[1] / 2 + SUM[1] * (.07 + .86 * (1 - (i + .5) / 3)); yA = ART[2] - ART[1] / 2 + ART[1] * (.07 + .86 * (1 - (k + .5) / ROWS))
            for u in np.linspace(.03, .80, 7): p, q = np.array([-SUM[0] / 2 + SUM[0] * (.07 + u * .95), yS, SUM[3] - .05]), np.array([-ART[0] / 2 + ART[0] * (.07 + u * .95), yA, ART[3] + .05]); S.line(q, q + (p - q) * v["th"], .045, GOLD, .9, near=1)
    S.paint(); corners(c, a * (1 - ease(0, .06, v["turn"])))


def miss(m, c, v):
    a = v["a"]; g = v["g"]
    for x, w in ((-3.75, 6.0), (3.75, 6.0)): box(c, x, .1, w, 3.1, .15, PANEL, a, SOFT if x < 0 else WRONG, .05)
    if g > .01: arrow(c, (0, .1), (-.68, .1), .10, WRONG, g * a, .30); arrow(c, (0, .1), (.68, .1), .10, WRONG, g * a, .30)


class Copiers(Story):
    T, sid = T, "s03_copiers"
    def construct(self):
        M = Painted(pick, a=0., n=0., fr=0., duel=0., g=0., win=0.); self.add(M); r, yr = self.rail(1, 0); src = source("Ziegler et al. 2019"); self.play(M.to("a", 1.), FadeIn(src), run_time=.4); self.w("a1", 1.6); la = label("now with language", 2.9, -.6, 54, GOLD, "BOLD"); self.go(FadeIn(la), t=.4); self.w("a1", 4.1); self.go(FadeOut(la), t=.35); self.play(M.to("n", 1.), run_time=1.3); self.w("a1", 6.6); self.play(M.to("fr", 1.), run_time=.4)
        self.w("a1", 8.9); self.play(r.to("a", 0.), FadeOut(yr), M.to("duel", 1.), run_time=.7); self.remove(r); nm = VGroup(label("the model's", -3.5, 2.80, 46, GOLD, "BOLD"), label("people's", 3.5, 2.80, 46, INK, "BOLD")); self.go(FadeIn(nm[0]), t=.3); self.w("a1", 11.0); self.go(FadeIn(nm[1]), t=.3)
        self.w("b1", 0.); self.play(M.to("g", 1.), run_time=.4); self.play(M.to("win", 84.), run_time=self.rest("b1", 2.9)); n = VGroup(label("84 of 100 articles", -3.9, -3.5, 38, GOLD, "BOLD")); self.go(FadeIn(n[0]), t=.3); self.w("b1", 4.4); q0 = label("better than people?", 1.55, -3.5, 38, INK, "BOLD"); self.go(FadeIn(q0), t=.35)
        # ---- in the raters' place
        self.w("c1", -.1); D = Painted(desk, a=0., n=0.); self.add(D); pg = sheet(8.6, 4.5).move_to([-2.2, .75, 0]); tx = typed(["A summary is bad if it:", "Includes information that", "doesn't appear in the article"], -6.05, 1.75, 38, .95, PENCIL, "BOLD"); hd = label("Instructions for labelers", -2.2, 3.25, 40, SOFT, "BOLD"); s2 = source("Ziegler et al. 2019, appendix A.4")
        self.play(*[FadeOut(m) for m in (M, nm, n[0], q0, src)], FadeIn(pg), FadeIn(hd), D.to("a", 1.), FadeIn(s2), run_time=.5); self.remove(M); self.w("c1", 1.5); self.go(FadeIn(tx[0]), t=.4); self.w("c1", 3.2); self.play(LaggedStart(*[FadeIn(q) for q in tx[1:]], lag_ratio=.6), D.to("n", 14.), run_time=2.4); self.w("c1", 6.6); self.play(D.to("n", 40.), run_time=1.8, rate_func=linear); q1 = label("What's the quickest way to check?", -1.9, -2.95, 40, GOLD, "BOLD"); self.w("c1", 8.2); self.go(FadeIn(q1), t=.35)
        for _ in range(2): self.play(q1.animate(rate_func=there_and_back).scale(1.05), run_time=1.4)
        # ---- find the same sentence
        self.w("d1", -.1); C = Painted(check, a=0., s=0., hit=0.); self.add(C); self.play(*[FadeOut(m) for m in (D, pg, tx, hd, q1, s2)], C.to("a", 1.), run_time=.4); self.remove(D); lb = VGroup(label("summary", -3.95, 2.25, 42, INK, "BOLD")); self.add(lb[0])
        for i in range(3): d = (1.35, .95, .7)[i]; self.play(C.to("s", i + .97), run_time=d, rate_func=linear); C.set(hit=i + 1.); self.play(C.to("s", i + 1.0), run_time=.1)
        self.w("d1", 4.2); K = Painted(copied, a=0., turn=0., gold=0., th=0.); self.add(K); tg = tag("our drawing"); self.play(FadeOut(C), FadeOut(lb[0]), K.to("a", 1.), FadeIn(tg), run_time=.5); self.remove(C); self.play(K.to("turn", 1.), run_time=2.9); K.set(gold=1.); self.play(K.to("th", 1.), run_time=.6)
        # ---- a copy
        self.w("e1", 1.6); cp = label("copied", -3.4, 2.55, 76, GOLD, "BOLD").set_z_index(6); s3 = source("Ziegler et al. 2019"); self.go(FadeIn(cp, scale=1.2), FadeIn(s3), t=.35); self.w("e1", 3.4); c98 = VGroup(label("98 of 100 sentences", -3.45, 3.0, 42, GOLD, "BOLD"), label("copied whole", -3.45, 2.2, 42, GOLD, "BOLD")).set_z_index(6); self.go(FadeOut(cp), FadeIn(c98), t=.4)
        self.play(K.to("turn", .62), run_time=1.6); self.play(K.to("turn", 1.), run_time=1.8); why = VGroup(plate("easiest way to get nothing wrong", 0, -2.35, 42, INK), plate("and quick to check", 0, -3.2, 42, INK)); self.w("e1", 8.0); self.go(FadeIn(why[0]), t=.35); self.w("e1", 10.8); self.go(FadeIn(why[1]), t=.35)
        self.w("e1", 14.4); Z = Painted(miss, a=0., g=0.); self.add(Z); t2 = VGroup(label("what they wanted", -3.75, 2.05, 42, SOFT, "BOLD"), label("a good summary", -3.75, -.05, 42, INK, "BOLD"), label("what was judged", 3.75, 2.05, 42, SOFT, "BOLD"), label("nothing false in it", 3.75, -.05, 42, INK, "BOLD")); self.play(*[FadeOut(m) for m in (K, c98, why, tg)], Z.to("a", 1.), FadeIn(t2), run_time=.6); self.remove(K)
        self.w("e1", 17.6); mm = label("“a mismatch”", 0, -2.75, 76, WRONG, "BOLD"); self.play(Z.to("g", 1.), FadeIn(mm, scale=1.15), run_time=.45); self.w("e1", 20.0); self.play(t2[1].animate(rate_func=there_and_back).scale(1.12), run_time=.9); self.w("e1", 22.0); self.play(t2[3].animate(rate_func=there_and_back).scale(1.12), run_time=.9); self.finish(END)
