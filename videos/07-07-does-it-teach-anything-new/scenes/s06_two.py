"""7.7, scene 6: seven points are two problems. Four gaps, three of which may be chance, and a small one that holds. Then what happens to two single problems."""
from kit import *

T = dict(a1=0.5, a2=4.4, b1=10.1, b2=13.0, c1=23.4, c2=31.7, d1=35.0, d2=39.2, d3=45.2, e1=52.3, e2=61.1)
END = 65.0
MUSIC = [(0, .3), (18, .4), (30, .5), (40, .6), (50, .3), (60, .4)]


def close(m, c, v):
    """The right end of the real curves, magnified, and then as thirty problems on either side."""
    a = v["a"]
    if a < .01: return
    if v["ch"] > .01:
        o = a * v["ch"]; z = v["zoom"]; k0 = 10 ** (0 + 2.2 * z); p0 = .62 * z; X = lambda k: -6.6 + 11.2 * (np.log10(k) - np.log10(k0)) / (3.0103 - np.log10(k0)); Y = lambda p: -2.9 + 6.0 * (p - p0) / (1 - p0)
        for p in np.arange(.1, 1.01, .1): Y(p) > -2.9 and stroke(c, [(-6.6, Y(p)), (4.6, Y(p))], .02, FAINT, o)
        for n, col in (("trained", GOLD), ("base", INK)): P = [(X(k), Y(REAL[n](k))) for k in np.geomspace(k0, 1024, 90)]; stroke(c, P, .5, col, .10 * o); stroke(c, P, .15, col, o); light(c, *P[-1], .2, col, o)
        if v["gap"] > .01: g = v["gap"] * o; ink(c, "#FFFBEA", .16 * g); P = [(X(k), Y(REAL["base"](k))) for k in np.geomspace(130, 1024, 50)] + [(X(k), Y(REAL["trained"](k))) for k in np.geomspace(1024, 130, 50)]; c.move_to(*P[0]); [c.line_to(*p) for p in P[1:]]; c.close_path(); c.fill()
    if v["thirty"] > .01:
        o = a * v["thirty"]
        for s, lit, col in ((-1, 27, INK), (1, 25, GOLD)):
            for i in range(30):
                x, y = s * 3.55 + (i % 6 - 2.5) * .98, 1.42 - .92 * (i // 6); on = i < lit and v["k"] * 30 > i; diff = i in (25, 26); bulb(c, x, y, .33, 1. if on else 0., 0., col, o * (1 - .60 * v["two"] * (not diff)), .5 * v["two"] * diff * on)
                if diff and v["two"] > .01: ink(c, "#FFFBEA" if s < 0 else WRONG, v["two"] * o); c.set_line_width(.07); c.new_sub_path(); c.arc(x, y, .43 + .02 * np.sin(5 * m.time), 0, 7); c.stroke()
            number(c, str(min(lit, int(v["k"] * 30))), s * 3.55, 2.62, .76, col, o)


OTHER = [(n, {k: curve_of(v) for k, v in FIG[key].items()}) for n, key in (("MATH-500", "math500"), ("Minerva", "minerva"), ("Olympiad", "olympiad"))]; OX = (-4.5, 0., 4.5)
def panels(m, c, v):
    """The same model on three other tests, up to 128 tries."""
    a = v["a"]
    if a < .01: return
    for x, (_, f) in zip(OX, OTHER):
        X = lambda k: x - 1.95 + 3.9 * np.log2(k) / 7; lo = .2 if f["base"](1) < .5 else .6; Y = lambda p: -2.5 + 4.6 * (p - lo) / (1. - lo); stroke(c, [(x - 1.95, 2.1), (x - 1.95, -2.5), (x + 2.0, -2.5)], .05, SOFT, a)
        for n, col in (("trained", GOLD), ("base", INK)): P = [(X(k), Y(f[n](k))) for k in np.geomspace(1, 128 ** max(.02, v["n"]), 70)]; stroke(c, P, .34, col, .10 * a); stroke(c, P, .11, col, a); light(c, *P[-1], .14, col, a)


GAPS = ((1.95, 23, "7B"), (.65, 17, "14B"), (-.65, 21, "32B"), (-1.95, 6, "Llama 8B"))       # how many of 1,000 problems the trained model is behind at 128 tries
r0 = np.random.default_rng(6); OUT = r0.choice(3000, 17, replace=False)
def gaps(m, c, v):
    a = v["a"]
    if a > .01:
        for i, (y, n, _) in enumerate(GAPS):
            k = v[f"b{i}"]; fog = v["fog"] * (i > 0); L = 7.4 * n / 23 * k; x0 = -3.4; rect(c, x0, y - .36, L, .72, GOLD if fog < .5 else "#8E8A74", a * (1 - .45 * fog)); glow(c, x0 + L, y, .9, GOLD, .4 * a * k * (1 - fog))
            if fog > .01: q = np.random.default_rng(40 + i); [glow(c, x0 + q.uniform(.1, L + 2.6) + .14 * np.sin(m.time + j), y + q.uniform(-.22, .22), q.uniform(.35, .75), "#C6CDDC", .11 * a * fog) for j in range(46)]
            k > .5 and number(c, f"{n * k:.0f}", x0 + max(L, 0) + .75, y, .50, INK, a * (1 - .5 * fog))
        stroke(c, [(-3.4, -2.55), (-3.4, 2.55)], .06, INK, a)
    b = v["dots"]
    if b > .01:
        gone = v["gone"] * 17
        for i in range(3000):
            x, y = -6.62 + .1788 * (i % 75), 2.42 - .1255 * (i // 75); j = np.where(OUT == i)[0]; out = len(j) and j[0] < gone; hue = "#8E97AD" if not out else WRONG
            if out: glow(c, x, y, .42, WRONG, .85 * b); disc(c, x, y, .115, WRONG if j[0] < 10 else "#FF9AA3", b)
            elif i < v["n"] * 3000: rect(c, x - .055, y - .048, .11, .09, hue, b * (.72 + .24 * np.sin(1.1 * x + .5 * y - 2.4 * m.time)))


r1 = np.random.default_rng(11); RA, RB = r1.permutation(128), r1.permutation(128); BEFORE, AFTER = 14, 105
def pair(m, c, v):
    """Two problems, 128 tries at each: 16 by 8 lamps. wind: the training passes from left to right."""
    a = v["a"]
    if a < .01: return
    for s, R, now in ((-1, RA, AFTER), (1, RB, 0)):
        w = v["wa"] if s < 0 else v["wb"]; n = 0
        for i in range(128):
            x, y = s * 3.55 + (i % 16 - 7.5) * .385, 1.12 - .47 * (i // 16); u = clip01(w * 1.7 - .7 * (i % 16) / 15); come = clip01(v["in"] * 128 * 1.1 - i); was, will = R[i] < BEFORE, (R[i] < now); on = (was * (v["show"] * 14 > R[i])) * (1 - u) + will * u; n += on > .5; bulb(c, x, y, .155, on, 0., (INK if u < .5 else GOLD), a * come, .8 * u * (1 - u) * 4 * on)
            if s > 0 and v["stamp"] > .01 and w > .99: q = clip01(v["stamp"] * 2.2 - RB[i] / 128 * 1.2); q > .01 and box(c, x, y, .30, .37, .05, "#A92E3E", a * q, WRONG, .02)
        number(c, str(n), s * 3.55 - 1.3, 2.42, .76, (INK if w < .5 else GOLD if s < 0 else BAD), a * v["show"])
        if 0 < w < 1: x = s * 3.55 - 3.1 + 6.2 * clip01(w * 1.2 - .1); g = cairo.LinearGradient(x - 1.2, 0, x + .3, 0); g.add_color_stop_rgba(0, *rgb(GOLD), 0); g.add_color_stop_rgba(1, *rgb(GOLD), .30 * a); c.set_source(g); c.rectangle(x - 1.2, -2.6, 1.5, 4.2); c.fill()


r2 = np.random.default_rng(21); P0 = np.clip(r2.beta(1.2, 2.0, 100), .05, .95); P1 = np.clip(P0 + (1 - P0) * r2.uniform(.35, .9, 100), 0, 1); LOST = [i for i in np.argsort(P0) if i % 10 not in (0, 9) and i // 10 not in (0, 9)][18:60:17][:3]
def crowd(m, c, v):
    a = v["a"]
    if a < .01: return
    for i in range(100):
        x, y = -6.05 + 1.345 * (i % 10), 2.75 - .63 * (i // 10); lost = i in LOST; w = clip01(v["w"] * 1.6 - .6 * (i % 10) / 9); p = P0[i] + ((0 if lost else P1[i]) - P0[i]) * (w if not lost else ease(0, 1, w)); p *= 1 + .05 * np.sin(2 * m.time + i); r = .245
        disc(c, x, y, r, "#1E2330", a); ink(c, "#3A4154", a); c.set_line_width(.025); c.new_sub_path(); c.arc(x, y, r, 0, 7); c.stroke(); col = mixed(rgb(INK), rgb(GOLD), w); glow(c, x, y, .30 + .38 * p, col, .65 * p * a); disc(c, x, y, .86 * r, col, min(1, .12 + p) * a if not (lost and w > .95) else 0)
        if lost and v["mark"] > .01: k = v["mark"]; glow(c, x, y, .8, WRONG, .35 * k * a); f = (m.time * 1.6 + i) % 1; box(c, x, y, .62 * (1 + .25 * (1 - min(1, 4 * f))), .40 * (1 + .25 * (1 - min(1, 4 * f))), .06, "#A92E3E", k * a, WRONG, .03); stroke(c, [(x - .16, y), (x + .16, y)], .07, "#FFFFFF", k * a)


class Two(VoiceScene):
    T, sid = T, "s06_two"
    def construct(self):
        C = Painted(close, a=1., ch=1., zoom=0., gap=0., thirty=0., k=0., two=0.); self.add(C); src = source("Yue et al. 2025, Figure 2, read off"); hd = label("AIME 2024, Qwen 32B", -3.7, 3.35, 32, INK, "BOLD"); self.play(FadeIn(C), FadeIn(src), FadeIn(hd), run_time=.4); self.on("a1", "but" if 0 else "closer", d=-.7); self.play(C.to("zoom", 1.), run_time=1.3); n1, n2 = label("90%", 5.85, 1.1, 56, INK, "BOLD"), label("83%", 5.85, -.30, 56, GOLD, "BOLD")
        self.play(C.to("gap", 1.), FadeIn(n1), FadeIn(n2), run_time=.5); self.on("a2", "30", d=-.4); u = [label(s, x, -3.38, 34, col, "BOLD") for s, x, col in (("untrained", -3.55, INK), ("trained", 3.55, GOLD))]; self.swap([C.to("ch", 0.), FadeOut(n1), FadeOut(n2)], [C.to("thirty", 1.), *[FadeIn(x) for x in u]]); self.play(C.to("k", 1., rate_func=linear), run_time=1.3); self.on("a2", "2", d=-.3); self.play(C.to("two", 1.), run_time=.5)
        # ---- four gaps
        self.on("b1", d=-.1); O = Painted(panels, a=0., n=0.); self.add(O); on = [label(n, x, 2.55, 40, INK, "BOLD") for x, (n, _) in zip(OX, OTHER)]; o2 = [label("1 to 128 tries", x, -3.05, 26, SOFT) for x in OX]; self.swap([C.to("a", 0.), *[FadeOut(x) for x in (*u, hd)]], [O.to("a", 1.), *[FadeIn(x) for x in (*on, *o2)]]); self.remove(C); self.play(O.to("n", 1.), run_time=1.5); self.on("b2", d=-.15)
        card = VGroup(RoundedRectangle(width=11.6, height=4.3, corner_radius=.12, stroke_width=0, fill_color="#E6E0D0", fill_opacity=1), label("When Pass@k Crossovers", 0, .85, 54, CARDINK, "BOLD"), label("Are Real, and Why", 0, .05, 54, CARDINK, "BOLD"), label("Chen Yang, Texas A&M University", 0, -1.0, 36, "#5A5445")).set_z_index(6); self.swap([O.to("a", 0.), *[FadeOut(x) for x in (*on, *o2, src)]], [FadeIn(card, shift=UP * .3)]); self.remove(O); self.play(card.animate.scale(1.05), run_time=2.2)
        self.on("b2", "tested", d=-.4); G = Painted(gaps, a=0., b0=0., b1=0., b2=0., b3=0., fog=0., dots=0., n=0., gone=0.); self.add(G); s2 = source("Yang 2026, preprint, Table 1"); nm = [label(n, -5.0, y - .13, 38, INK, "BOLD") for y, _, n in GAPS]; hh = label("trained model behind, problems in 1,000", -.2, 3.05, 34, SOFT, "BOLD"); self.swap([FadeOut(card)], [G.to("a", 1.), FadeIn(s2), *[FadeIn(x) for x in nm]])
        self.play(FadeIn(hh), LaggedStart(*[G.to(f"b{i}", 1.) for i in range(4)], lag_ratio=.3), run_time=1.8); self.on("b2", "3", d=-.2); self.play(G.to("fog", 1.), *[x.animate.set_opacity(.55) for x in nm[1:]], run_time=.7); ch = label("could be chance", 4.55, -2.08, 38, "#C6CCDA", "BOLD"); self.on("b2", "small", d=-.1); self.go(FadeIn(ch))
        self.on("c1", d=-.15); s3 = source("Yang 2026, preprint, Section 6.2"); self.swap([G.to("a", 0.), *[FadeOut(x) for x in (*nm, hh, ch, s2)]], [G.to("dots", 1., rate_func=rate_functions.rush_from), G.to("n", 1., rate_func=linear), FadeIn(s3)], .22, .8); h4 = label("3,000 new problems, 4,096 tries", 0, 3.0, 40, INK, "BOLD"); self.on("c1", "4", 1, d=-.2); self.go(FadeIn(h4)); self.on("c1", "10", d=-.4); self.play(G.to("gone", 10 / 17), run_time=.7); self.play(G.to("gone", 1.), run_time=.6); h5 = label("10 to 17 problems behind", 0, -3.28, 38, BAD, "BOLD"); self.go(FadeIn(h5))
        self.on("c2", "real", d=-.2); h6 = plate("real, but small", 0, -.2, 76, GOLD, GOLD); self.go(FadeIn(h6, scale=1.1)); self.until(self.T["d1"] - .1)
        # ---- two problems
        P = Painted(pair, a=0., show=0., wa=0., wb=0., stamp=0., **{"in": .2}); self.add(P); s4 = source("Yang 2026, preprint, Section 1"); u = [label(s, x, -3.1, 40, INK, "BOLD") for s, x in (("one problem", -3.55), ("another", 3.55))]; self.swap([G.to("dots", 0.), *[FadeOut(x) for x in (h4, h5, h6, s3)]], [P.to("a", 1.), *[FadeIn(x) for x in u], FadeIn(s4)]); self.remove(G); self.play(P.to("in", 1., rate_func=linear), run_time=2.6); of = [label("of 128", x + .95, 2.18, 42, SOFT, "BOLD") for x in (-3.55, 3.55)]
        self.on("d2", "equally", d=-.2); self.play(P.to("show", 1., rate_func=linear), *[FadeIn(x) for x in of], run_time=2.3); self.on("d3", "first", d=-.3); self.play(P.to("wa", 1., rate_func=linear), run_time=1.5); self.on("d3", "second", d=-.3); self.play(P.to("wb", 1., rate_func=linear), run_time=1.1); self.play(P.to("stamp", 1., rate_func=linear), run_time=.9)
        # ---- a hundred problems
        self.on("e1", d=-.15); K = Painted(crowd, a=0., w=0., mark=0.); self.add(K); il = tag(); self.swap([P.to("a", 0.), *[FadeOut(x) for x in (*u, *of, s4)]], [K.to("a", 1.), FadeIn(il)]); self.remove(P); self.on("e1", "got", d=-.2); self.play(K.to("w", 1., rate_func=linear), run_time=1.5); s5 = source("shares: Yang 2026"); self.go(FadeIn(s5)); self.on("e1", "usually", d=-.2); self.play(K.to("mark", 1.), run_time=.5); self.on("e2", "price", d=-.2); e3 = plate("3 went dark here, 40 in my example", 0, -.10, 50, INK, BAD); self.go(FadeIn(e3)); self.finish(END)
