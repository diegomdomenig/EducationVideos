"""6.1, scene 4: an answer nobody has voted on. A language model reads it, and places its bead."""
from kit import *

T = dict(a1=0.5, b1=9.3, b2=18.5, c1=25.6, d1=41.1, e1=58.0, f1=64.4)
END = 79.8
MUSIC = [(0, .5), (6, .15), (9, .45), (24, .6), (39, .5), (52, .15), (55, .8), (62, .7), (70, .6), (78, .4)]
WORDS = ("the", "egg", "until", "rain", "then", "salt", "you")


HIGH = np.random.default_rng(12).uniform(0, 1, 150) ** 4
def machine(m, c, v):
    """The tower with what sits on top of it: the fan of word scores, or one thread."""
    a, y, w = v["a"], v["ty"], v["w"]; H = w * v["fh"] * 3 * 1.12; top = y + H / 2 + .1
    if v["one"] > .01 and m.wire is not None:
        W = m.wire
        for i in range(W.n):
            al = a * v["one"] * W[f"v{i}"]
            if al < .01: continue
            x, yb = W.at(i)[:2]; pts = [((1 - s) ** 2 * 0 + 2 * s * (1 - s) * x * .35 + s * s * x, top + (yb - top) * s) for s in np.linspace(0, 1, 24)]; gold = W[f"g{i}"] > .5; stroke(c, pts, .13, GOLD if gold else INK, .13 * al); stroke(c, pts, .045, GOLD if gold else INK, .85 * al)
            for t0 in m.down:      # the push runs down the thread
                f = (m.time - t0) / .5
                if i == 1 and 0 <= f < 1: k = int((1 - f) * 23); glow(c, *pts[k], .55, GOLD, .9 * a); disc(c, *pts[k], .13, "#FFFBEA", a)
    if v["fan"] > .01:
        up = v["lift"]; al = a * v["fan"]
        for k in range(150): q = (k + .5) / 150 * 2 - 1; s = .35 + .65 * abs(np.sin(17.3 * k)) ; e = top + up + 1.0 + .25 * np.cos(q * 1.4); stroke(c, [(q * .9, top + up), (q * 6.7, e)], .016, INK, .30 * al * s); rect(c, q * 6.7 - .018, e, .036, .62 * HIGH[k], INK, .9 * al)
        box(c, 0, top + up, 4.2, .24, .08, SOFT, al)
    hot = -1.
    for t0 in m.down:
        f = (m.time - t0 - .45) / .9
        if 0 <= f < 1: hot = -.8 + 4.4 * f
    tower(c, 0, y, w, m.time, a, 3, v["fh"], hot)


def two(lines, x, y, color):
    t = typed(lines, 0, 0, 32, .5, color, "BOLD"); [q.set_x(0) for q in t]; return VGroup(RoundedRectangle(width=3.75, height=1.5, corner_radius=.14, stroke_color=color, stroke_width=3, fill_color=NODE, fill_opacity=1), t.shift(UP * .08)).move_to([x, y, 0]).set_z_index(20)


class Machine(Painted):
    def __init__(self, wire=None, **v): self.wire, self.down = wire, []; super().__init__(machine, **(dict(a=0., ty=-1.45, w=5.4, fh=.19, one=0., fan=0., lift=0.) | v))


LINES = [("How long do I boil an egg?", (-.9, .15, .95, 1.75), 2.85), ("Write a poem about the rain.", (-1.2, .3, 1.35), 1.35), ("A toast for my sister?", (-1.4, -.6, 1.6), -.15)]
def wires(m, c, v):
    """A wire for every question, all hanging from one tower."""
    for k, (_, ps, y) in enumerate(LINES):
        a = v[f"w{k}"]
        if a < .01: continue
        sway = .25 * np.sin(.6 * m.time + 2.2 * k) * v["sway"]; stroke(c, [(-7.3, y), (7.3, y)], .2, INK, .13 * a); stroke(c, [(-7.3, y), (7.3, y)], .055, INK, .9 * a)
        for p in ps:
            x = 3.5 + 1.7 * p + sway; pts = [((1 - s) ** 2 * 0 + 2 * s * (1 - s) * x * .5 + s * s * x, -1.15 + (y + 1.15) * s) for s in np.linspace(0, 1, 20)]; stroke(c, pts, .035, SOFT, .55 * a)
        for j, p in enumerate(ps): x = 3.5 + 1.7 * p + sway; col = GOLD if k == 0 and j == 2 else INK; glow(c, x, y, .8, col, .45 * a); disc(c, x, y, .31, BG, a); disc(c, x, y, .28, col, a); disc(c, x - .09, y + .10, .08, "#FFFFFF", a)


class Reader(VoiceScene):
    T, sid = T, "s04_reader"
    def construct(self):
        W = Wire((0., 2., -1., 1.3), u=3.0, off=-1.6, y=.6, r=.54, v3=0., k3=0., h3=1.1); W.v["g3"].set_value(1.); fs, fl, fd = W.flag(0, SHORT, -1.45, 40), W.flag(1, LONG, -1.45, 40), W.flag(2, DONE, -1.45, 40); self.add(W); self.play(*[FadeIn(f) for f in (fs, fl, fd)], run_time=.35)
        self.on("a1", "7", d=-.5); fc = W.flag(3, COLD, 1.35, 46, GOLD); self.play(FadeIn(fc, shift=DOWN * .5), W.to("v3", 1.), W.to("k3", 1.), run_time=.5); self.on("a1", "where", d=-.1); q = label("where?", -5.5, 2.95, 50, GOLD, "BOLD"); self.play(FadeIn(q), W.to("h3", .75), W.to("p3", .3), run_time=.7)
        for p in (1.8, .7, 1.7, .5): self.play(W.to("p3", p), run_time=.85)
        self.on("b1", "wire", d=-.4); N = Painted(nobody, a=0., live=False); self.add(N); self.play(N.to("a", 1.), FadeOut(q), run_time=.4); nv = plate("0 votes", 1.0, -.95, 34, GOLD, GOLD); self.on("b1", "nobody", d=-.1); self.play(FadeIn(nv), run_time=.3); self.play(W.to("p3", 1.6), run_time=1.0); self.play(W.to("p3", .45), run_time=1.0)
        self.on("b1", "every", d=-.2); extra = VGroup(*[plate(s, x, y, 33, INK, SOFT) for s, x, y in (("Eight. Trust me.", -4.95, 3.2), ("Ask your mother.", 4.72, 3.2), ("Four, if tiny.", -5.0, 1.95))]); self.play(LaggedStart(*[FadeIn(e, shift=DOWN * .4) for e in extra], lag_ratio=.3), run_time=.8)
        # ---- you read it
        self.until(self.T["b2"] - .1); self.play(*[FadeOut(m) for m in (nv, extra, fs, fl, fd, fc)], N.to("a", 0.), W.to("a", 0.), run_time=.4); self.remove(N, W); big_ = card(("Seven minutes,", "then cold water."), 0, .1, 12.2, 4.6, 96); self.play(FadeIn(big_, scale=.9), run_time=.35)
        hs = VGroup(*[highlight(q, GOLD, .75).set_z_index(10) for q in big_[1]]); big_[1].set_z_index(12); self.on("b2", "read", 0, d=-.2); self.add(hs[0]); self.play(swipe(hs[0]), run_time=.6); self.add(hs[1]); self.play(swipe(hs[1]), run_time=.7); self.on("b2", "read", 1, d=-.2); wh = label("something that reads", 0, 3.1, 56, GOLD, "BOLD"); self.play(FadeIn(wh), run_time=.35); self.on("b2", "bead", d=-.4); wb = label("and then places the bead", 0, -3.1, 56, GOLD, "BOLD"); self.play(FadeIn(wb), run_time=.3)
        # ---- a language model, its table, and one number instead
        self.until(self.T["c1"] - .05); M = Machine(ty=-.7, w=6.2, fh=.17); self.add(M); toks = VGroup(*[VGroup(RoundedRectangle(width=w_, height=.78, corner_radius=.12, stroke_color=INK, stroke_width=3, fill_color=NODE, fill_opacity=1), words(s, 38, INK, "SEMIBOLD")) for s, w_ in (("Seven", 1.7), ("minutes,", 2.2), ("then", 1.4), ("cold", 1.3), ("water.", 1.7))]).arrange(RIGHT, buff=.14).move_to([0, -3.3, 0]).set_z_index(5)
        self.play(FadeOut(big_), FadeOut(hs), FadeOut(wh), FadeOut(wb), M.to("a", 1.), run_time=.45); self.play(LaggedStart(*[FadeIn(t, shift=UP * .3) for t in toks], lag_ratio=.35), run_time=1.0); self.on("c1", "end", d=-.2); self.play(toks[-1][0].animate.set_stroke(GOLD, 7), run_time=.3)
        self.on("c1", "table", 0, d=-.3); self.play(M.to("fan", 1.), run_time=.5); wl = VGroup(*[label(s, -5.7 + 1.9 * k, 3.3, 54, INK, "BOLD") for k, s in enumerate(WORDS)]); self.on("c1", "word", d=-.6); self.play(LaggedStart(*[FadeIn(t) for t in wl], lag_ratio=.1), run_time=.9)
        self.on("c1", "take", d=0); self.play(M.to("lift", 2.6), M.to("fan", 0.), FadeOut(wl, shift=UP * .5), run_time=.8); W = Wire((0., 2., -1., .4), u=3.0, off=-1.6, y=2.15, r=.54, v0=0., v1=0., v2=0., k0=0., k1=0., k2=0., k3=0., g3=1., len=0., z=-2); M.wire = W; self.add(W); self.on("c1", "single", d=-.4); self.play(M.to("one", 1.), W.to("len", 1.), run_time=.6); nb = label("one number", 4.5, .95, 54, GOLD, "BOLD"); self.play(FadeIn(nb), run_time=.3); self.on("c1", "place", d=-.5); self.play(W.to("p3", 1.1), run_time=.5); self.play(W.to("p3", .2), run_time=.6)
        # ---- votes go down into the model
        self.on("d1", "beads", d=-.5); W.set(p0=2.2, p1=.9, p2=-.35); il = tag(); self.play(W.to("v0", 1.), W.to("v1", 1.), W.to("v2", 1.), W.to("p3", -1.2), M.to("ty", -1.3), M.to("w", 5.4), FadeOut(nb), FadeOut(toks), FadeIn(il), run_time=.5); W.fl.clear(); nm = [label(s, 0, 0, 46, INK, "BOLD") for s in ("short", "longer", "until…")] + [label("new", 0, 0, 46, GOLD, "BOLD")]
        def high(i):      # a name makes way upwards while its bead passes another one
            return 2.98 + .62 * max([sm((2.0 - abs(W.x(i) - W.x(j))) / .45) for j in {0: (), 1: (0,), 2: (), 3: (0, 1, 2)}[i]] + [0.])
        for i, t in enumerate(nm): t.add_updater(lambda q, i=i: q.move_to([W.x(i), high(i), 0]))
        self.play(*[FadeIn(t) for t in nm], run_time=.25); self.on("d1", "votes", d=-.1); path = [(1.9, 1.05, -.38), (.3, 1.2, -.42), (.35, 1.4, -.45)]
        for k, ps in enumerate(path): W.vote((-6.9, .2), 1, W.time, .45); M.down.append(M.time + .45); self.wait(.45); self.play(*[W.to(f"p{i}", p) for i, p in enumerate(ps)], W.to("ring", .35), W.to("p3", -1.2 + .05 * k), run_time=.65); W.v["ring"].set_value(0.)
        # ---- the ferret
        self.on("d1", "ferret", d=-.5); cat = [plate(s, x, y, 46, col, col) for s, x, y, col in (("the cat", -5.15, -.35, INK), ("the ferret", 5.15, -.35, GOLD))]; self.play(FadeIn(cat[1], shift=LEFT * .4), run_time=.35); pn = [label("pounced", x, -1.6, 52, col, "BOLD") for x, col in ((-5.15, INK), (5.15, GOLD))]; self.on("d1", "pounce", d=-.2); self.play(FadeIn(pn[1]), run_time=.3); self.on("d1", "cat", d=-.4); self.play(FadeIn(cat[0], shift=RIGHT * .4), FadeIn(pn[0]), run_time=.35)
        self.on("d1", "answer", d=-.2); rg = Circle(radius=.72, stroke_color=GOLD, stroke_width=8).move_to(W.at(3)); qq = label("?", W.x(3), .52, 56, GOLD, "BOLD"); self.play(Create(rg), FadeIn(qq), run_time=.4); self.until(self.T["d1"] + 14.4)
        for _ in range(2): self.play(rg.animate.scale(1.15), run_time=.45); self.play(rg.animate.scale(1 / 1.15), run_time=.45)
        self.until(self.T["e1"] - .1); W.vote((-6.9, .2), 1, W.time - .2, .3, s=.8); M.down.append(M.time + .1); self.play(FadeOut(rg), FadeOut(qq), run_time=.15); self.play(*[W.to(f"p{i}", p) for i, p in enumerate((0., 2., -1., 1.3))], run_time=1.0); self.on("e1", "1", d=-.3); self.play(*[FadeOut(m) for m in (*cat, *pn)], run_time=.25)
        fr = [two(LONG, 4.9, -.7, INK), two(COLD, -4.9, -.7, GOLD)]; self.play(FadeIn(fr[1], shift=UP * .2), run_time=.3); self.on("e1", "ones", d=-.4); self.play(FadeIn(fr[0], shift=UP * .2), run_time=.3)
        # ---- the missing box
        self.until(self.T["f1"] - .05); C = Painted(lambda m, c, v: calculator(c, v["x"], -.4, 3.9, 0., v["a"]), a=0., x=-5.1, z=-1); self.add(C); [t.clear_updaters() for t in nm]; self.play(*[FadeOut(m) for m in (*fr, *nm)], W.to("a", 0.), M.to("one", 0.), M.to("ty", -.4), M.to("w", 6.2), C.to("a", 1.), run_time=.45); self.remove(W); M.wire = None; rm = label("reward model", 0, 2.5, 96, GOLD, "BOLD"); self.on("f1", "reward", d=-.3); self.play(FadeIn(rm, scale=.92), run_time=.4); self.on("f1", "box", d=-.2); self.play(C.to("x", -7.5), C.to("a", 0.), run_time=.7); self.remove(C)
        qa = [plate("a question", -5.0, -3.2, 48), plate("an answer", 0, -3.2, 48)]; qa[0].set_x(-2.2); qa[1].set_x(2.2); self.on("f1", "question", 0, d=-.2); self.play(FadeIn(qa[0], shift=UP * .3), run_time=.3); self.on("f1", "answer", d=-.2); self.play(FadeIn(qa[1], shift=UP * .3), run_time=.3); self.on("f1", "score", d=-.4); sc = label("score: 1.3", 5.1, -.4, 56, GOLD, "BOLD"); self.play(FadeIn(sc, shift=RIGHT * .3), run_time=.3)
        self.until(self.T["f1"] + 6.55); L = Painted(wires, w0=0., w1=0., w2=0., sway=0., z=-6); self.add(L); self.play(*[FadeOut(m) for m in (rm, *qa, sc)], M.to("ty", -2.45), M.to("w", 3.8), run_time=.5); ql = [label(s, 0, y + .36, 38, INK, "BOLD") for s, _, y in LINES]; [t.shift(LEFT * (t.get_left()[0] + 6.8)) for t in ql]
        self.play(L.to("w0", 1.), FadeIn(ql[0]), run_time=.4); self.on("f1", "poem", d=-1.2); self.play(L.to("w1", 1.), FadeIn(ql[1]), run_time=.4); self.play(L.to("w2", 1.), FadeIn(ql[2]), L.to("sway", 1.), run_time=.4); self.on("f1", "1", d=-.2); o1 = label("one model", 4.7, -3.0, 54, GOLD, "BOLD"); self.play(FadeIn(o1), run_time=.35); self.finish(END)
