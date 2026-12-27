"""3.1, scene 1: a stack, a bin, and two models. The one that ate from the bin wins."""
from kit import *

T = dict(a1=0.5, a2=9.3, b1=14.8, b2=21.5, c1=30.3, d1=34.6, e1=45.1, e2=51.6)
END = 55.6
MUSIC = [(0, .55), (14, .45), (27, .12), (30, .7), (36, .5), (43, .7), (46, .5)]
SX, BX, BW, BB, BT = -3.9, 2.7, 6.6, -3.5, 1.15       # stack, bin: centre, width, bottom, top
N = 200; r = np.random.default_rng(12); FALL = np.sort(r.uniform(-1.3, 11.4, N)); KEPT = np.arange(N) % 10 == 4
KIND = [str(k) for k in r.choice(["plain", "photo", "forum", "table", "wedding", "menu", "hose", "words", "code", "prize", "parked"], N, p=[.27, .2, .1, .09, .07, .06, .05, .05, .04, .03, .04])]
for i in np.flatnonzero(KEPT): KIND[i] = str(r.choice(["words", "code", "prize", "parked", "menu"]))
nb = np.cumsum(~KEPT) - 1; ns = np.cumsum(KEPT) - 1
REST = [(SX + r.normal(0, .05), BB + .16 + .105 * ns[i], r.normal(0, .02), .24, 2.35) if KEPT[i] else (BX + r.uniform(-1, 1) * (BW / 2 - .72), BB + .70 + 3.0 * (nb[i] / (~KEPT).sum()) ** .9 + r.uniform(-.08, .12), r.uniform(-.9, .9), 1., 1.32) for i in range(N)]
FROM = [(q[0] * .55 + r.uniform(-4.5, 4.5), r.uniform(4.9, 5.6), r.uniform(-2.5, 2.5), r.uniform(0, 7), r.uniform(1.5, 2.1)) for q in REST]
HERO = 3.2; HX, HY = BX + .35, -1.95


def pose(t, start, fr, to):
    x0, y0, a0, ph, dur = fr; u = (t - start) / dur
    if u <= 0: return None
    u = min(u, 1.); e = ease(0, 1, u); return x0 + (to[0] - x0) * e + .45 * np.sin(ph + 5 * u) * (1 - u) * u * 3, y0 + (to[1] - y0) * u ** 1.5, to[2] + a0 * (1 - u), 1 + (to[3] - 1) * ease(.72, 1, u), to[4]


def paint(m, c, v):
    c.save(); camera(c, v["zoom"], v["cx"], v["cy"]); t = m.time; B, S = v["bin"], v["stack"]
    rect(c, BX - BW / 2, BB, BW, BT - BB, "#1A1F2B", .85 * max(.25, B)); rect(c, SX - 1.35, BB - .07, 2.7, .10, EDGE, max(.3, S))
    late = []
    for i in range(N):
        q = pose(t, FALL[i], FROM[i], REST[i])
        if q is None: continue
        if (t - FALL[i]) / FROM[i][4] < 1: late.append((i, q)); continue
        put(c, KIND[i], q[0], q[1], q[4], q[2], S if KEPT[i] else B, 1., q[3])
        if KEPT[i]: w = q[4] * .75; stroke(c, [(q[0] - w / 2, q[1] - .285), (q[0] + w / 2, q[1] - .285)], .018, "#6E6A5E", .8 * S)
    h = pose(t, HERO, (4.6, 5.4, -1.8, 1., 2.0), (HX, HY, .10, 1., 2.35))
    if h: put(c, "bread", *h[:2], h[4], h[2], max(B, v["hero"]))
    for i, q in late: put(c, KIND[i], q[0], q[1], q[4], q[2], 1., 1., q[3])
    g = max(.35, B); [stroke(c, p, .035, "#A7B0C4", .75 * g) for p in ([(BX - BW / 2, BT), (BX - BW / 2, BB), (BX + BW / 2, BB), (BX + BW / 2, BT)],)]
    c.set_source_rgba(1, 1, 1, .055 * g); c.move_to(BX - 2.7, BT); c.line_to(BX - 1.7, BT); c.line_to(BX - 2.9, BB); c.line_to(BX - 3.3, BB); c.line_to(BX - 3.3, BB + 1.2); c.close_path(); c.fill()
    for k, (f, x, y) in enumerate(((v["fs"], SX, BB + 2.2), (v["fb"], BX, BB + 3.6))):       # pages on their way up to the two models
        if f > .01:
            for j in range(6): u = (t * .55 + j / 6) % 1; put(c, KIND[(int(t * .55 + j / 6) * 7 + j * 13) % N] if k else ("words", "code", "prize", "parked")[(j + int(t * .55 + j / 6)) % 4], x + .35 * np.sin(5 * u + j) * (1 - u), y + (v["mouth"] - y) * u, .95 * (1 - .45 * u), .5 * np.sin(j + 3 * u), 1., f * np.sin(np.pi * u) ** .5)
    c.restore()


BIN = ([0, 2.1, 4.2, 6.3, 8.5, 10.5, 12.7, 14.8, 16.9, 19, 21, 23.2, 25.3, 27.4, 28.4], [33.1, 35.7, 37.3, 38.35, 39.1, 39.98, 40.2, 40.6, 41.15, 41.4, 41.95, 42.17, 42.1, 42.4, 42.36])        # read off the paper's Figure 4
STK = (BIN[0], [33.1, 34.95, 36.8, 37.9, 38.3, 38.7, 39.4, 39.8, 39.85, 39.75, 40.25, 40.25, 40.75, 40.57, 40.5])


class Bin(VoiceScene):
    T, sid = T, "s01_bin"
    def construct(self):
        P = Painted(paint, zoom=1.06, cx=0., cy=.1, bin=1., stack=1., hero=1., fs=0., fb=0., mouth=2.3); self.add(P); ill, src = tag("illustration: invented pages"), source("after Penedo et al. 2024, FineWeb"); self.play(FadeIn(ill), FadeIn(src), run_time=.4)
        y13 = plate("saved in 2013", 0, 3.3, 34); self.on("a1", "2013"); self.play(FadeIn(y13), run_time=.35); self.on("a1", "company"); self.play(FadeOut(y13), P.to("zoom", 1.), P.to("cy", 0.), run_time=.8)
        ls, lb = plate("the stack: a tenth", SX, .35, 32), plate("the bin: all the rest", BX, 1.75, 32); self.on("a2", "stack"); self.play(FadeIn(ls, shift=DOWN * .1), run_time=.35); self.on("a2", "bin"); self.play(FadeIn(lb, shift=DOWN * .1), run_time=.35)
        # ---- two small models
        Z, CX, CY = .72, .5, 1.47; sx, bx = (SX - CX) * Z, (BX - CX) * Z; self.until(self.T["b1"] - .1); self.play(FadeOut(ls), FadeOut(lb), P.to("zoom", Z), P.to("cx", CX), P.to("cy", CY), run_time=.9)
        a, b = twin(sx, 1.85, 3.1), twin(bx, 1.85, 3.1); self.on("b1", "small"); self.play(FadeIn(a, shift=DOWN * .4), P.to("fs", 1.), run_time=.6); self.on("b2", "identical", d=-.4); g = a.copy(); self.add(g); self.play(g.animate.move_to(b), P.to("fb", 1.), run_time=.7)
        self.on("b2", "which"); q = label("?", (sx + bx) / 2, 1.35, 110, INK, "BOLD"); self.play(FadeIn(q, scale=.8), run_time=.35); self.play(a[0].animate(rate_func=there_and_back).set_stroke(width=8), run_time=.6); self.play(g[0].animate(rate_func=there_and_back).set_stroke(width=8), run_time=.6)
        # ---- the paper's two curves
        C = Chart(30, 32.5, 43, (0, 10, 20, 30), (35, 40), "text read, in billions of tokens"); s2 = source("after Penedo et al. 2024, Figure 4"); self.until(self.T["c1"] - .35)
        self.play(FadeOut(a), FadeOut(g), FadeOut(q), FadeOut(ill), P.to("level" if "level" in P.v else "bin", .0), P.to("stack", .0), P.to("hero", 0.), P.to("fs", 0.), P.to("fb", 0.), FadeIn(dark := Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=.93).set_z_index(-4)), FadeIn(C.axes), FadeOut(src), FadeIn(s2), run_time=.4)
        cb, cs = C.curve(*BIN, INK, 9), C.curve(*STK, "#8D95A9", 9); db, ds = glow_dot(C.at(28.4, 42.36), .09), glow_dot(C.at(28.4, 40.5), .09, SOFT); e = C.at(28.4, 0)[0] + .25; nb_, ns_ = typed(["from the bin"], e, C.at(0, 42.36)[1] - .10, 32, weight="BOLD"), typed(["from the stack"], e, C.at(0, 40.5)[1] - .12, 30, color=SOFT, weight="SEMIBOLD")
        self.play(Create(cb), Create(cs), run_time=1.5, rate_func=linear); self.play(FadeIn(db), FadeIn(ds), FadeIn(nb_, shift=RIGHT * .1), FadeIn(ns_, shift=RIGHT * .1), run_time=.35)
        # ---- back to the heaps
        self.until(self.T["d1"] - .15); P.set(zoom=1., cx=0., cy=0.); self.play(FadeOut(VGroup(C.axes, cb, cs, db, ds, nb_, ns_)), FadeOut(dark), FadeOut(s2), FadeIn(ill), P.to("bin", 1.), P.to("stack", .55), P.to("hero", 1.), run_time=.5)
        self.play(P.to("zoom", 1.75), P.to("cx", HX - .2), P.to("cy", -1.45), run_time=self.left("d1", "kept", 0, -.15)); self.play(P.to("zoom", 1.5), P.to("cx", SX + .4), P.to("cy", -1.6), P.to("stack", 1.), P.to("bin", .35), run_time=1.0)
        self.on("d1", "rule"); self.play(P.to("zoom", 1.), P.to("cx", 0.), P.to("cy", 0.), P.to("bin", .8), run_time=1.6)
        t1, t2 = label("What the Internet", 0, .55, 76, INK, "BOLD"), label("Looks Like to a Model", 0, -.65, 76, INK, "BOLD"); self.until(self.T["d1"] + 7.9); self.play(P.to("bin", .10), P.to("stack", .10), P.to("hero", .18), FadeIn(t1, shift=UP * .1), FadeIn(t2, shift=UP * .1), run_time=.5)
        # ---- the machine, still blank, and what will feed it
        self.until(self.T["e1"] - .3); Mx = M.Machine(cam=22.5, camx=-14., zoom=.147, stretch=2.3, water=0., gold=0., merge=1., foot=99., top=99.); kinds = [KIND[(j * 17) % N] for j in range(60)]; kinds[22] = "bread"
        def flow(m, c, v):
            for j in range(44):
                u = (m.time * .16 + j / 44) % 1; w = np.sin(j * 2.4); x = -7.8 + 10.6 * u ** .9; y = (-1.3 + 2.6 * w) * (1 - u) ** .8 - 2.75 * u ** 1.6; put(c, kinds[j], x, y, 1.45 * (1 - .72 * u), .35 * np.sin(j + 2 * u), 1., v["on"] * float(np.clip((1 - u) * 9, 0, 1)))
        F = Painted(flow, on=0., start=2.); F.set_z_index(-4); self.play(FadeIn(cv := cover()), FadeOut(t1), FadeOut(t2), run_time=.3); self.remove(P); self.add(Mx, cv); self.play(FadeOut(cv), run_time=.3); self.add(F); self.on("e1", "knows", d=-.3); self.play(F.to("on", 1.), run_time=.6)
        self.on("e2", "them"); big = sheet10("bread", 1.75, -1.9, .1).set_z_index(5); self.play(FadeIn(big, scale=.4, target_position=A(-4.4, -.6)), run_time=.55); self.finish(END)
