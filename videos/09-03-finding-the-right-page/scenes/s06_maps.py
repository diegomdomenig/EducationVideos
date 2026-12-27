"""9.3, scene 6: the nearest dot among twenty-one million, without looking at them all."""
from kit import *

T = dict(a1=0.4, b1=8.8, c1=18.1, c2=27.9, d1=33.3, e1=44.9, e2=49.4, f1=60.2)
END = 70.3
MUSIC = [(0, .45), (8, .3), (17, .45), (26, .55), (34, .5)]

# ---- a country at night, seen from above: a motorway, a main road, side streets, one lit window
_g = np.random.default_rng(12); _x = np.linspace(-34, 34, 160); MOTOR = np.c_[_x, 3.6 + 1.6 * np.sin(_x / 6.5) + .10 * _x]; EXIT = 98;
def curve(pts, n=60):
    p = np.array(pts, float); u = np.linspace(0, len(p) - 1.0001, n); i = u.astype(int); f = (u - i)[:, None]; q = np.pad(p, ((1, 2), (0, 0)), mode="edge"); a, b, c_, d = q[i], q[i + 1], q[i + 2], q[i + 3]; return .5 * (2 * b + (c_ - a) * f + (2 * a - 5 * b + 4 * c_ - d) * f ** 2 + (3 * b - a - 3 * c_ + d) * f ** 3)
E0 = MOTOR[EXIT]; TOWN = np.array([E0[0] + 3.4, E0[1] - 5.6]); MAIN = curve([E0, E0 + [.5, -1.6], E0 + [1.9, -2.6], E0 + [2.2, -4.2], TOWN + [-.0, .75], TOWN + [0, 0]]); STEP = .30
HOUSE = TOWN + [3 * STEP, -2 * STEP - .11]; SIDE = np.array([TOWN, TOWN + [STEP * 1, 0], TOWN + [STEP * 1, -STEP], TOWN + [STEP * 1, -2 * STEP], TOWN + [STEP * 3, -2 * STEP]])
def along(pts, n): d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]; u = np.linspace(0, d[-1], n); return np.c_[np.interp(u, d, pts[:, 0]), np.interp(u, d, pts[:, 1])]
M0 = along(MOTOR[26:EXIT + 1], 200); M1 = along(MAIN, 200); M2 = along(SIDE, 200); TOWNS = [(TOWN, 5, 4)] + [(np.array(p), a, b) for p, a, b in (((-9.5, 7.6), 5, 3), ((-14, -4.5), 6, 4), ((14.5, 9.5), 4, 3), ((-3.2, -5.6), 4, 3), ((15.5, -3.4), 6, 5), ((-21, 5.5), 5, 4), ((5., 11.), 4, 2), ((-5.4, 6.2), 3, 2), ((-10.2, -1.6), 4, 2), ((1.2, -.9), 3, 2), ((0.5, 8.8), 5, 3), ((-7.2, -8.2), 6, 3), ((10.6, 10.6), 4, 3))]
LIGHTS = np.concatenate([np.array(t) + np.c_[_g.integers(-a, a + 1, 190) * STEP + _g.choice([-.1, .1], 190), _g.integers(-b, b + 1, 190) * STEP + _g.choice([-.1, .1], 190)] for t, a, b in TOWNS]); FARMS = np.c_[_g.uniform(-26, 26, 900), _g.uniform(-13, 15, 900)]; FARMS = FARMS[[min(np.hypot(*(MOTOR - q).T)) > .5 and min(np.hypot(*(MAIN - q).T)) > .3 and np.hypot(*(TOWN - q)) > 2 for q in FARMS]]; LIGHTS = LIGHTS[np.hypot(*(LIGHTS - HOUSE).T) > .16]; MINOR = [curve(p) for p in ([MOTOR[60], (-9.5, 4.8), TOWNS[1][0]], [MOTOR[40], (-15.5, 0), TOWNS[2][0]], [MOTOR[124], (15, 7.5), TOWNS[3][0]], [MAIN[34], (2, -3.4), TOWNS[4][0]], [TOWN, (11.5, -2.2), TOWNS[5][0]], [MOTOR[92], (4.2, 8.5), TOWNS[7][0]], [MOTOR[70], (-4.8, 4.6), TOWNS[8][0], (-4, 9), (0.5, 8.8)], [TOWNS[2][0], (-12, -2.6), TOWNS[9][0], (-6, -1.6), TOWNS[10][0]], [MOTOR[84], (.8, 2), TOWNS[10][0], TOWNS[4][0], (-5, -7), TOWNS[12][0], (-12, -7), TOWNS[2][0]], [TOWNS[7][0], (8, 11.3), TOWNS[13][0], TOWNS[3][0]])]


def country(m, c, v):
    d = v["d"]; at = M0[int(199 * ease(0, 1, d))] if d < 1 else M1[int(199 * ease(0, 1, d - 1))] if d < 2 else M2[int(199 * ease(0, 1, min(d - 2, 1)))]
    z = np.exp(v["z"]); cam = np.array([v["x"], v["y"]]); f = lambda p: (np.asarray(p, float) - cam) * z; c.rectangle(-7.2, -4.1, 14.4, 8.2); ink(c, "#0D1220"); c.fill()
    for t, a, b in TOWNS:
        o = f(t)
        if abs(o[0]) > 16 or abs(o[1]) > 12: continue
        glow(c, *o, 2.6 * z ** .8, "#4A3A22", .55); s_ = ease(.9, 2.2, v["z"])
        for i in range(-a, a + 1): stroke(c, [f(t + [i * STEP, -b * STEP]), f(t + [i * STEP, b * STEP])], .018 * z ** .9, "#46506A", .35 + .55 * s_)
        for i in range(-b, b + 1): stroke(c, [f(t + [-a * STEP, i * STEP]), f(t + [a * STEP, i * STEP])], .018 * z ** .9, "#46506A", .35 + .55 * s_)
    for p in MINOR: stroke(c, f(p), .05 * z ** .55, "#6B6350", .8)
    F_ = f(FARMS); F_ = F_[(abs(F_[:, 0]) < 7.5) & (abs(F_[:, 1]) < 4.5)]; [disc(c, x, y, .022 * z ** .5, "#8E8067", .75) for x, y in F_]
    r = .030 * z ** .62; P = f(LIGHTS); P = P[(abs(P[:, 0]) < 7.5) & (abs(P[:, 1]) < 4.5)]
    for x, y in P: glow(c, x, y, 4 * r, LAMP, .35); disc(c, x, y, r, "#C9AE7E", .9)
    stroke(c, f(MAIN), .085 * z ** .6, "#C99A55"); g = f(MOTOR); stroke(c, g, .20 * z ** .6, "#FFB347"); stroke(c, g, .035 * z ** .6, "#5A3C12")
    h = f(HOUSE); k = z ** .75; glow(c, *h, .9 * k, GOLD, .75 + .1 * np.sin(2 * m.time)); w = .036 * z; 
    if w > .12: rect(c, h[0], h[1], 2 * w, 1.5 * w, "#3A3140"); c.move_to(h[0] - 1.25 * w, h[1] + .75 * w); c.line_to(h[0], h[1] + 1.6 * w); c.line_to(h[0] + 1.25 * w, h[1] + .75 * w); c.close_path(); ink(c, "#7A4B3F"); c.fill(); rect(c, h[0], h[1] - .05 * w, .8 * w, .7 * w, GOLD)
    else: disc(c, *h, .05 * k, "#FFF6CF")
    done = [M0[:int(199 * ease(0, 1, d)) + 1]] if d < 1 else [M0, M1[:int(199 * ease(0, 1, d - 1)) + 1]] if d < 2 else [M0, M1, M2[:int(199 * ease(0, 1, min(d - 2, 1))) + 1]]
    for p in done: q = f(p); stroke(c, q, .20 * z ** .5, GOLD, .22); stroke(c, q, .07 * z ** .5, GOLD)
    a = f(at); glow(c, *a, 1.0, WARM, .95); disc(c, *a, .13, "#FFFFFF")


VALS = [Word(s, 30, INK, "SEMIBOLD") for s in "0.4 −1.2 0.9 2.1 −0.3 1.7 −2.0 0.1 −0.8 1.1 0.6 −1.5 0.2 −0.6 1.3 −0.1 2.4 −1.9 0.8 −0.4".split()]; TWO = [Word("3", 30), Word("1", 30)]; PICK = np.random.default_rng(3).integers(0, 20, 768)
def wall(m, c, v):
    """Two numbers become 768."""
    u = ease(0, 1, v["grow"]); nx, ny = 32, 24; gx, gy = 13.6 / nx, 7.5 / ny; k1 = .45; big_ = 6.5
    for i in range(768):
        x, y = -6.8 + gx * (i % nx + .5), 3.75 - gy * (i // nx + .5); r = np.hypot(i % nx, i // nx) / 40
        if i < 2: a = u; X, Y = (-2.0 + 4 * i) * (1 - a) + x * a, 0 * (1 - a) + y * a; k = np.exp(np.log(big_) * (1 - a) + np.log(k1) * a); TWO[i].draw(c, X, Y, k, 1., GOLD)
        else:
            a = clip((u * 1.5 - r) / .35)
            if a > .02: VALS[PICK[i]].draw(c, x, y, k1 * (.6 + .4 * a), a * .9)


def split():
    """A place in the field whose nearest dot and the next one lie on opposite sides."""
    g = np.random.default_rng(1)
    while True:
        q = np.array([g.uniform(-1, 3), g.uniform(-1.5, 1.5)]); d = DOTS - q; r = np.hypot(*d.T); i = np.argsort(r)[:3]; a, b = d[i[0]], d[i[1]]
        if .13 < r[i[0]] < .16 and 1.12 < r[i[1]] / r[i[0]] < 1.35 and r[i[2]] > .2 and a @ b < -.75 * r[i[0]] * r[i[1]] and abs(a[0]) > .10: return q, i
QM, NEAR = split()


class Maps(S):
    T, sid = T, "s06_maps"
    def construct(self):
        W = Space(a=0., q=1., qh=3.); self.add(W); self.play(W.to("a", 1), run_time=.3); self.play(W.to("qh", 0, rate_func=rate_functions.ease_in_quad), run_time=.8)
        self.on("a1", "scores", d=-1.3); n = big("21,015,324 scores", 0, 0, 104); self.play(W.to("fan", 1, rate_func=rate_functions.ease_in_quad), run_time=1.5); self.play(FadeIn(n), W.to("dots", .45), run_time=.35); self.on("a1", "could", d=-.2); self.play(FadeOut(n), W.to("dots", 1), W.to("fan", 0), W.to("dist", 11.), W.to("cx", 1.4), run_time=1.6)
        # ---- driving
        C = Painted(country, d=0., z=-.62, x=-6.5, y=2.6); self.until(self.T["b1"] - .4); self.swap([W], [C], t=.6); lab = lambda s: plate(s, -4.6, -3.2, 50, WARM); a, b, d = lab("motorway"), lab("main road"), lab("side streets"); t0 = self.t("b1", "motorway"); t1 = self.t("b1", "main"); t2 = self.t("b1", "side")
        self.play(C.to("d", .25, rate_func=linear), run_time=max(.4, t0 - self.renderer.time - .1)); self.play(FadeIn(a), run_time=.25); L_ = t1 - .1 - self.renderer.time; self.play(C.to("d", 1, rate_func=linear), C.to("z", .25), C.to("x", E0[0] - .8), C.to("y", E0[1] - .8), run_time=L_)
        self.remove(a); self.add(b); self.play(C.to("d", 2, rate_func=linear), C.to("z", 1.35), C.to("x", TOWN[0] - .4), C.to("y", TOWN[1] + .5), run_time=t2 - .1 - self.renderer.time); self.remove(b); self.add(d); self.play(C.to("d", 3, rate_func=linear), C.to("z", 1.95), C.to("x", HOUSE[0] - .35), C.to("y", HOUSE[1] + .18), run_time=self.T["c1"] - .5 - self.renderer.time)
        # ---- the maps rise
        W = Space(q=1.); il = tag(); self.swap([C, d], [W, il], t=.6); self.on("c1", "pick", d=-.1); self.play(W.to("pick", 1), run_time=.9); self.on("c1", "draw", d=-.4); self.play(*W.many(tilt=58, dist=18, ch=.9, cy=-.1, up1=1), run_time=1.9); self.play(W.to("road1", 1), run_time=.7)
        def num(txt, k, col): m = label(txt, 0, 0, 40, col, "BOLD").set_z_index(22); m.set_stroke(BG, 9, background=True); f = lambda q: q.move_to([min(6.95 - q.width / 2, W.at(6.6, -1.6, GAP * k)[0] + .15 + q.width / 2), W.at(6.6, -1.6 + .5 * (k > 0), GAP * k)[1], 0]); m.add_updater(f); return f(m)
        n0, n1, n2, n3 = num("20,000", 0, INK), num("1,633", 1, WARM), num("135", 2, WARM), num("11", 3, WARM); self.play(FadeIn(n0), FadeIn(n1), W.to("pick", .0), run_time=.4)
        self.on("c2", "pick", d=-.3); self.play(*W.many(up2=1, road2=1, dist=18.5, ch=1.7, tilt=60, cy=0), run_time=1.1); self.play(FadeIn(n2), run_time=.25); self.on("c2", "so", d=-.1); self.play(*W.many(up3=1, road3=1, dist=20, ch=2.5, tilt=62), run_time=1.1); self.play(FadeIn(n3), run_time=.25)
        # ---- the dive: one movement
        self.until(self.T["d1"] - .15); self.play(*[FadeOut(x) for x in (n0, n1, n2, n3)], run_time=.3); t0 = self.renderer.time; L_ = self.T["e1"] - .55 - t0; drop = self.t("d1", "drop") - t0; W.fly((0, 0, 2.5, 62, 20), L_, drop, L_ - 1.3)
        self.play(W.to("dive", 1, rate_func=linear), later(L_, drop + .5, (1.5, W.to("road0", 1))), run_time=L_)
        # ---- what it looked at
        cam = W.eye(); W.set(cx=cam[0], cy=cam[1], ch=cam[2], tilt=cam[3], dist=cam[4], go=len(STOPS) - 1.001, dive=0.); self.play(*W.many(cx=0, cy=0, ch=0, tilt=0, dist=16, road0=0, up1=0, up2=0, up3=0, gone=1, seen=1), run_time=1.9); n = plate("59 of 20,000", -3.6, -3.05, 58, GOLD); self.on("e1", "50", d=-.3); W.set(go=0.); n = plate("about 50 of 20,000", 0, -2.55, 58, GOLD); self.play(FadeIn(n, scale=1.1), run_time=.35); il2 = under(words("our invented field, two dimensions", 20, SOFT).move_to([-6.75, -3.70, 0], aligned_edge=LEFT)); self.remove(il); self.add(il2)
        N = Painted(wall, grow=0.); self.on("e2", "with", d=-.35); self.swap([W, n, il2], [N], t=.5); self.play(N.to("grow", 1, rate_func=linear), run_time=1.7); p = plate("768 numbers", 0, 0, 84, INK); self.play(FadeIn(p), run_time=.3)
        self.on("e2", "it", d=-.2); W = Space(drift=0., q=1., qx=QM[0], qy=QM[1], cx=QM[0] * .4, dist=12.); more = np.argsort(np.hypot(*(DOTS - QM).T))[np.random.default_rng(2).permutation(1400)[:420]]
        def lit(m, c, v):
            if v["seen"] < .01: X, Y, s = m.see(DOTS[more, 0], DOTS[more, 1]); splat(m, c, X, Y, np.ones(len(X)), .030, GOLD, clip(MO.get_value()), .5)
            if MI.get_value() > .01: A = m.at(*DOTS[NEAR[0]]); B = m.at(*DOTS[NEAR[1]]); o = MI.get_value(); c.set_line_width(.05); ink(c, WRONG, o); c.new_path(); c.arc(A[0], A[1], .26, 0, 7); c.stroke(); ink(c, GOLD, o); c.new_path(); c.arc(B[0], B[1], .26, 0, 7); c.stroke()
        MO, MI = ValueTracker(0), ValueTracker(0); W.extra = lit; self.swap([N, p], [W], t=.5); self.play(MO.animate.set_value(1), run_time=.6); self.on("e2", "but", d=0.); self.play(*W.many(cx=QM[0], cy=QM[1], dist=1.3, _rate=rate_functions.ease_in_out_cubic), MO.animate.set_value(.0), run_time=1.1); self.play(MI.animate.set_value(1), run_time=.4)
        A, B = W.at(*DOTS[NEAR[0]]), W.at(*DOTS[NEAR[1]]); far = 1 if A[0] > B[0] else -1; t1 = under(label("nearest", A[0] + far * 1.75, A[1] - .17, 52, PINK, "BOLD")); t2 = under(label("found", B[0] - far * 1.5, B[1] - .17, 52, GOLD, "BOLD")); il3 = tag("illustration, staged"); self.play(FadeIn(t1), FadeIn(t2), FadeIn(il3), run_time=.3)
        # ---- the paper, and a thousand questions a second
        self.until(self.T["f1"] - .4); self.play(FadeOut(t1), FadeOut(t2), FadeOut(il3), MI.animate.set_value(0), run_time=.25); self.play(*W.many(cx=0, cy=0, dist=16, q=0), run_time=.6); self.on("f1", "2016", d=-.6)
        pp = VGroup(sheet(11.2, 4.1), typed(["Efficient and robust approximate", "nearest neighbor search using Hierarchical", "Navigable Small World graphs"], -5.2, 1.35, 37, .72, PENCIL, "BOLD"), label("Yu. A. Malkov, D. A. Yashunin, 2016", 0, -1.45, 34, PENCIL).move_to([-5.2, -1.4, 0], aligned_edge=LEFT)).move_to(ORIGIN).set_z_index(10); [m.set_z_index(10) for m in pp.get_family()]; self.play(FadeIn(pp, shift=UP * .4), W.to("dots", .35), run_time=.5); self.on("f1", "search", d=-.2); self.play(FadeOut(pp), *W.many(dots=.8, rush=1), run_time=.5); s = src("Karpukhin et al. 2020, section 5.4"); self.on("f1", "nearly", d=-.1); n = big("995", 0, .55, 230, GOLD); n2 = big("questions a second", 0, -1.45, 72); self.play(W.to("dots", .4), FadeIn(n), FadeIn(n2), FadeIn(s), run_time=.4); self.close(END)
