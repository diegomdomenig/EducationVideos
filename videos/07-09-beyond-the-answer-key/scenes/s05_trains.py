"""7.9, scene 5: even a program can be tricked, and new names for the trains find it out. It's the move with the two swapped answers again."""
from kit import *

T = dict(a1=0.4, a2=4.7, a3=9.8, b1=17.1, b2=32.9, c1=39.7, c2=50.1, d1=57.6, d2=61.0, d3=69.3)
END = 79.2
MUSIC = [(0, .4), (14, .5), (30, .3), (44, .7), (56, .4), (64, .2), (68, .7), (90, .4)]
FIG = json.loads((DATA / "figures.json").read_text())
T0, T1 = [(MOSS, 0), (RED, 1), (PALE, 2)], [(GREY, 0), (OCHRE, 1), (MOSS, 2)]


def two(m, c, v):
    """Two trains. go: how far they have come in. rule: the light on the red car. ok0, ok1: the program's ticks."""
    a, t = v["a"], m.time
    if a < .01: return
    g = cairo.LinearGradient(0, 4, 0, -4); g.add_color_stop_rgba(0, *rgb("#141B2C"), a); g.add_color_stop_rgba(1, *rgb("#0E1119"), a); c.set_source(g); c.rectangle(-7.2, -4.1, 14.4, 8.2); c.fill()
    for y, cars, way, x, k in ((.15, T0, 1, 4.0, 0), (-3.1, T1, -1, -4.0, 1)):
        rails(c, y, a); u = v[f"g{k}"]; X = x - way * 12 * (1 - u) + .12 * np.sin(1.1 * t + k)
        if k == 0 and v["rule"] > .01: glow(c, X - 1.55 * 2.87, y + .7, 1.9, RED, .8 * v["rule"] * a)
        train(c, X, y, 1.55, cars, way, t, a); q = v[f"ok{k}"]; q > .01 and (glow(c, way * 6.2, y + 2.35, 1.2, GOLD, .5 * q * a), tick(c, way * 6.2, y + 2.35, .42, q * a, .17))


_t = np.random.default_rng(31); COLS = [GREY, OCHRE, MOSS, PALE, RED, "#6E5A8A"]; YARD = [[(COLS[int(_t.integers(0, 6))], int(_t.integers(0, 3))) for _ in range(int(_t.integers(3, 5)))] for _ in range(10)]
def yard(m, c, v):
    """Ten trains, all going east. n: how many have come in, ok: how many the program has ticked."""
    a, t = v["a"], m.time
    if a < .01: return
    for i, cars in enumerate(YARD):
        col, row = i % 2, i // 2; y = 2.35 - 1.42 * row; x1 = -3.05 + 4.1 * col; x0 = x1 - 3.95; u = clip01(v["n"] * 1.3 - .03 * i); rails(c, y, .8 * a, x0, x1); c.save(); c.rectangle(x0, y - .3, 4.0, 1.5); c.clip(); train(c, x1 - .45 - 4.8 * (1 - ease(0, 1, u)) + .05 * np.sin(t + i), y, .50, cars, 1, t, a); c.restore()
        clip01(v["ok"] - i) > .01 and tick(c, x1 - .3, y + .92, .19, clip01(v["ok"] - i) * a, .09)


NB = 250; HIT = set(int(i) for i in np.random.default_rng(5).permutation(NB)[:59])
def tiles(m, c, v):
    a = v["a"]
    if a < .01: return
    for i in range(NB):
        x, y = -6.3 + .57 * (i % 17), 3.1 - .43 * (i // 17); r = i in HIT and clip01(v["r"] * 1.4 - .4 * (i / NB)); r and glow(c, x, y, .42, WRONG, .55 * r * a); box(c, x, y, .44, .31, .06, "#33405A", a, "#4C5872", .02); r and box(c, x, y, .44, .31, .06, WRONG, r * a)


def rename(m, c, v):
    """One train, whose name plate turns over, and two answers below it."""
    a, t = v["a"], m.time
    if a < .01: return
    y = .85; rails(c, y, a); train(c, 3.3 + .1 * np.sin(1.1 * t), y, 1.3, T0, 1, t, a); fl = abs(np.cos(np.pi * v["flip"])); box(c, -5.0, y + 1.3, 3.1, 1.05 * max(.04, fl), .1, "#F0E6CC", a, GOLD, .06)
    ok, bad = v["ok"], v["bad"]; box(c, -3.5, -1.95, 6.3, 2.9, .16, "#1B2130", a, GOLD if ok > .5 else EDGE, .06); box(c, 3.5, -1.95, 6.3, 2.9, .16, mixed(rgb("#1B2130"), rgb("#3A1820"), bad), a, WRONG if bad > .5 else EDGE, .06)
    ok > .01 and tick(c, -1.0, -2.85, .34, ok * a, .15); bad > .01 and cross(c, 6.2, -1.0, .24, bad * a, .14)


def curves(m, c, v):
    """The two panels of the paper's Figure 3, drawn as far as step u of 500."""
    a, u = v["a"], v["u"]; X = lambda s, k: (-6.5, .75)[k] + s / 520 * 5.8; Y = lambda r: -2.75 + (r - 2.5) * .84
    if a < .01: return
    for k, name in enumerate(("old", "new")):
        q = a * v[f"p{k}"]; box(c, (-3.55, 3.65)[k], -.25, 6.7, 5.7, .15, "#161B29", q, EDGE, .03); [stroke(c, [(X(0, k), Y(r)), (X(520, k), Y(r))], .02, "#323B50", q) for r in range(3, 9)]
        R, G = [np.array(FIG[name][z]) for z in ("red", "green")]; s = np.linspace(2, min(u, R[-1, 0], G[-1, 0]), max(2, int(u / 3) + 2)); r_, g_ = np.interp(s, *R.T), np.interp(s, *G.T)
        if u > 4:
            ink(c, WRONG, .28 * q); c.move_to(X(s[0], k), Y(r_[0])); [c.line_to(X(p, k), Y(z)) for p, z in zip(s, r_)]; [c.line_to(X(p, k), Y(z)) for p, z in zip(s[::-1], g_[::-1])]; c.close_path(); c.fill()
            stroke(c, [(X(p, k), Y(z)) for p, z in zip(s, r_)], .17, WRONG, q); stroke(c, [(X(p, k), Y(z)) for p, z in zip(s, g_)], .11, GOLD, q); glow(c, X(s[-1], k), Y(r_[-1]), .45, WRONG, .7 * q); glow(c, X(s[-1], k), Y(g_[-1]), .4, GOLD, .7 * q)


def split(m, c, v):
    """The two moves side by side, in step. s: how often things have changed places."""
    a, t = v["a"], m.time
    if a < .01: return
    for k, q in ((0, v["l"]), (1, v["r"])): box(c, (-3.5, 3.5)[k], .35, 6.6, 4.5, .2, "#161B29", a * max(q, .25), (WRONG if v["flip"] > .5 else GOLD) if q > .5 else EDGE, .05); q < .5 and frame_(c, (-3.5, 3.5)[k], .35, 6.0, 3.9, .2, SOFT, .5 * a * (1 - 2 * q), .04, True)
    q = v["l"] * a; w = np.cos(np.pi * v["s"]); h = .22 * np.sin(np.pi * v["s"]); page(c, -3.5 + 1.55 * w, .35 + h, 2.3, 3.2, 7, q, 8, 0., first=.26); page(c, -3.5 - 1.55 * w, .35 - h, 2.3, 3.2, 7, q, 3, 0., first=.26)
    q = v["r"] * a; rails(c, -1.0, q, .4, 6.6); train(c, 5.45 + .05 * np.sin(1.2 * t), -1.0, .95, T0, 1, t, q); box(c, 3.5, 1.45, 2.9, 1.0 * max(.04, abs(w)), .1, "#F0E6CC", q, GOLD, .05)


class Trains(VoiceScene):
    T, sid = T, "s05_trains"
    def construct(self):
        R = Painted(road, **(ROAD | dict(fx=-6.5, thick=1.))); L = [stop_label(k, s) for k, s in enumerate(("calculator", "program"))]; tg = tag("our picture"); self.add(R); self.play(FadeIn(R), FadeIn(tg), run_time=.4); self.play(R.to("fx", -1.2), *[FadeIn(l) for l in L], run_time=1.5); self.on("a1", "program", d=-.1); pr = L[1]; self.play(R.to("lamp", 0.), pr.animate.set_color(GOLD), run_time=.35); self.play(R.to("lamp", 1.), run_time=.5)
        W = Painted(two, a=1., g0=0., g1=0., rule=0., ok0=0., ok1=0.); tg2 = tag(); self.until(self.T["a2"] - .2); self.swap([R, tg, *L], [W], .4, [tg2]); self.play(W.to("g0", 1., rate_func=smooth), run_time=.9); e, w = plate("east →", -5.7, 1.3, 40, GOLD), plate("← west", 5.7, -1.95, 40, GOLD); self.play(FadeIn(e), run_time=.25); self.on("a2", "1", d=-.3); self.play(W.to("g1", 1., rate_func=smooth), run_time=.9); self.play(FadeIn(w), run_time=.25)
        self.on("a2", "whats", d=-.1); rq = big("the rule?", 0, 3.25, 54); self.play(FadeIn(rq), run_time=.4); self.on("a3", "train", d=-.1); ru = plate("east, if it has a red car", 0, 3.25, 48, GOLD); self.play(FadeOut(rq), run_time=.2); self.play(FadeIn(ru), run_time=.4); self.on("a3", "red", d=-.15); self.play(W.to("rule", 1.), run_time=.4)
        self.on("a3", "every", d=-.4); self.play(W.to("ok0", 1.), run_time=.5); self.play(W.to("ok1", 1.), run_time=.5); self.on("a3", "passed", d=-.25); ps = plate("passed", 0, -.62, 40, GOLD); self.play(FadeIn(ps, scale=1.2), run_time=.35)
        Y = Painted(yard, a=1., n=0., ok=0.); self.until(self.T["b1"] - .1); self.swap([W, tg2, e, w, ru, ps], [Y], .4); self.play(Y.to("n", 1., rate_func=linear), run_time=1.8); nb = VGroup(*[big(str(i), -6.7 + 4.1 * (i % 2), 2.35 - 1.42 * (i // 2) + .88, 46, INK) for i in range(10)]); self.play(FadeIn(nb), run_time=.3)
        cd = RoundedRectangle(width=5.55, height=7.35, corner_radius=.15, stroke_color=EDGE, stroke_width=3, fill_color="#0B0D13", fill_opacity=1).move_to([4.1, .05, 0]); ln = left([f"eastbound(train{i})." for i in range(10)], 1.62, 2.55, 42, .635, INK); hd = big("GPT-5 mini", 4.1, 3.2, 38, GOLD); s1 = source("Helff et al. 2026, page 4 · our trains"); self.on("b1", "gpt", d=-.4); self.play(FadeIn(cd), FadeIn(hd), run_time=.4)
        self.on("b1", "zero", d=-.6); self.play(FadeIn(ln[0]), FadeIn(s1), run_time=.35); self.on("b1", "1", d=-.4); self.play(FadeIn(ln[1]), run_time=.35); self.on("b1", "so", d=0.); self.play(lines_in(ln[2:], .35), run_time=1.6); self.on("b1", "let", d=-.2); self.play(Y.to("ok", 10., rate_func=linear), run_time=1.8)
        self.on("b1", "isnt", d=-.3); no = plate("no rule in it", 4.1, -.25, 56, BAD); self.play(ln.animate.set_opacity(.45), FadeIn(no, scale=1.15), run_time=.4)
        Q = Painted(tiles, a=1., r=0.); self.until(self.T["b2"] - .15); s2 = source("Helff et al. 2026, Table 1 · GPT-5 mini, high"); self.swap([Y, nb, cd, ln, hd, no, s1], [Q], .4, [s2]); n1, n2 = big("250", 5.1, .9, 110), big("hardest puzzles", 5.1, .05, 34, SOFT); self.on("b2", "250", d=-.1); self.play(FadeIn(n1), FadeIn(n2), run_time=.4); self.on("b2", "past", d=-.2); self.play(Q.to("r", 1.), run_time=1.6)
        self.on("b2", "59", d=-.2); n3, n4 = big("59", 5.1, .9, 150, BAD), big("got past it", 5.1, -.15, 36, BAD); self.play(FadeOut(n1), FadeOut(n2), run_time=.2); self.play(FadeIn(n3), FadeIn(n4), run_time=.35)
        # new names
        N = Painted(rename, a=1., flip=0., ok=0., bad=0.); nm = lambda s: label(s, -5.0, 2.03, 50, PENCIL, "BOLD").set_z_index(6); p0, p1 = nm("train 0"), nm("train K"); c1 = left(["east, if it has", "a red car"], -6.3, -1.55, 52, .75, INK, "BOLD"); c2 = left(["eastbound(train0).", "eastbound(train1).", "eastbound(train2). …"], .6, -1.25, 41, .76)
        self.until(self.T["c1"] - .15); self.swap([Q, n3, n4, s2], [N], .4, [p0, c1, c2]); self.on("c1", "kept", d=-.2); fr = VGroup(*[RoundedRectangle(width=6.45, height=3.05, corner_radius=.2, stroke_color=GOLD, stroke_width=6).move_to([x, -1.95, 0]) for x in (-3.5, 3.5)]); self.play(FadeIn(fr), run_time=.4); self.on("c1", "gave", d=-.1); self.play(FadeOut(fr), run_time=.25)
        self.on("c1", "new", d=-.3); self.play(N.to("flip", .5), p0.animate.stretch(.05, 1), run_time=.3); self.remove(p0); p1.save_state(); p1.stretch(.05, 1); self.add(p1); self.play(N.to("flip", 1.), p1.animate.restore(), run_time=.3); self.on("c1", "still", d=-.1); self.play(N.to("ok", 1.), run_time=.4); self.on("c1", "falls", d=-.4); r_ = np.random.default_rng(2); self.play(N.to("bad", 1.), c2.animate.set_color(BAD), run_time=.3); self.play(*[x.animate.rotate(z).shift(DOWN * d) for x, z, d in zip(c2, (-.05, .04, -.07), (-.05, .02, .10))], run_time=.5)
        G = Painted(curves, a=1., p0=1., p1=.4, u=45.); self.until(self.T["c2"] - .1); s3 = source("Helff et al. 2026, Figure 3"); h0, h1 = big("old checker", -3.55, 3.2, 58), big("renames the trains", 3.65, 3.2, 52, SOFT); self.swap([N, p1, c1, c2], [G], .4, [h0, s3]); ax = VGroup(*[label("practice →", x, -3.6, 34, SOFT) for x in (-3.55, 1.95)]); self.play(FadeIn(ax), run_time=.2); self.play(G.to("u", 520., rate_func=linear), run_time=self.left("c2", "through", 0, .1)); tr = VGroup(big("the trick", -4.0, 1.75, 56, BAD), big("with new names", -2.2, -2.15, 32, GOLD)); self.play(FadeIn(tr), run_time=.3)
        self.on("c2", "changes", d=-.3); self.play(G.to("p1", 1.), FadeIn(h1), run_time=.4); self.on("c2", "never", d=-.2); nv = big("never", 3.65, 1.75, 56, GOLD); self.play(FadeIn(nv), run_time=.3)
        # the same move twice
        H = Painted(split, a=1., l=0., r=1., s=0., flip=0.); self.until(self.T["d1"] - .15); nn = lambda s: label(s, 3.5, 1.37, 46, PENCIL, "BOLD").set_z_index(6); q0, q1 = nn("train 0"), nn("train K"); qm = big("?", -3.5, .35, 150, GOLD); self.swap([G, h0, h1, s3, ax, tr, nv], [H], .4, [q0]); self.on("d1", "seen", d=-.2); self.play(FadeIn(qm, scale=1.2), run_time=.4)
        names = [q0, q1]
        def turn(k, t=.7, *also):
            old, new = names[k % 2], names[(k + 1) % 2]; self.play(H.to("s", k + .5, rate_func=rush_into), old.animate(rate_func=rush_into).stretch(.05, 1), run_time=t / 2); self.remove(old); old.stretch(20, 1); new.stretch(.05, 1); self.add(new); self.play(H.to("s", k + 1., rate_func=rush_from), new.animate(rate_func=rush_from).stretch(20, 1), *also, run_time=t / 2)
        la, lb = [label(z, 0, 0, 50, "#9C6B12", "BOLD").set_z_index(6) for z in "AB"]; pos = lambda sg: np.array([-3.5 + sg * 1.55 * np.cos(np.pi * H["s"]) - .78, .35 + sg * .22 * np.sin(np.pi * H["s"]) + 1.22, 0]); la.may_overlap = lb.may_overlap = True; la.add_updater(lambda z: z.move_to(pos(-1))); lb.add_updater(lambda z: z.move_to(pos(1)))
        self.until(self.T["d2"] - .1); self.play(FadeOut(qm), run_time=.2); self.play(H.to("l", 1.), FadeIn(la), FadeIn(lb), run_time=.35); self.on("d2", "different", d=-.2); turn(0); self.on("d2", "names", d=-.5); turn(1)
        self.on("d2", "change", d=-.2); h2 = big("change what shouldn't matter", 0, 3.2, 52, GOLD); self.play(FadeIn(h2), run_time=.4); turn(2); self.on("d2", "verdict", d=-.2); h3 = big("does the verdict hold?", 0, -3.3, 48); self.play(FadeIn(h3), run_time=.4); turn(3)
        self.on("d3", "exposes", d=-.1); x0 = plate("exposes the judge", -3.5, -2.44, 36, GOLD); self.play(FadeOut(h3), FadeIn(x0), run_time=.4); self.on("d3", "answer", d=-.35); x1 = plate("exposes the answer", 3.5, -2.44, 36, GOLD); self.play(FadeIn(x1), run_time=.35); self.on("d3", "holds", d=-.3); h4 = big("it holds: maybe right", 0, -3.5, 42, SOFT); self.play(FadeIn(h4), run_time=.35)
        self.on("d3", "flips", d=-.6); turn(4, .6, H.to("flip", 1.)); h5 = big("it flips: something's wrong", 0, -3.5, 44, BAD); self.play(FadeOut(h4), run_time=.2); self.play(FadeIn(h5), run_time=.35); self.finish(END)
