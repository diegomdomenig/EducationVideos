"""5.5, scene 8: the blame never goes through the calculator. One score at the end trains every character."""
from kit import *

T = dict(a1=0.5, b1=17.2, c1=27.4)
END = 46.5
MUSIC = [(0, .4), (8, .5), (17, .6), (20, .7), (27, .4), (35, .5), (42, .8)]


def machine(m, c, v):
    """Three weights, the chance they give the answer, and a tap on the way back."""
    a = v["a"]; s = v["s"]; x = -1.9; xs = (-4.3, -1.9, .5)
    if v["loose"] > .01: o = v["loose"] * a; z = v["hook"]; p0, p1 = (4.3 - 6.2 * z, 3.4 - .1 * z), (4.3 - 6.2 * z, 2.5 - .3 * z); thread(c, [p0, p1], o, .08); frayed(c, *p1, m.time, o * (1 - z))
    ink(c, "#1C2130", a); c.rectangle(x - 1.0, .1, 2.0, 2.35); c.fill(); rect(c, x - 1.0, .1, 2.0, 2.35 * v["p"], INK, a); glow(c, x, .1 + 2.35 * v["p"], 1.6, INK, .25 * a)
    f = v["f"]
    if f > .01:
        w = .03 + .20 * s; pts = [(x, .08 - u * 1.2) for u in np.linspace(0, min(1, f * 2), 10)]; thread(c, pts, a, .10, m.time, v["flow"])
        if f > .5: g = (f - .5) * 2; [thread(c, bend((x, -1.12), (q, -2.25), .3, 30, g), a * (.12 + .88 * min(1, 2 * s)), w, m.time, v["flow"] * min(1, 2 * s)) for q in xs]
        tx = x; disc(c, tx, -1.12, .33, "#262C3B", a); ink(c, GOLD, a); c.set_line_width(.08); c.new_sub_path(); c.arc(tx, -1.12, .33, 0, 7); c.stroke(); z = np.pi / 2 * (1 - s) * 1.0; stroke(c, [(tx + .52 * np.sin(z), -1.12 + .52 * np.cos(z)), (tx - .52 * np.sin(z), -1.12 - .52 * np.cos(z))], .13, GOLD, a)
        if v["hand"] > .01: dashed(c, (tx + .5, -1.12), (3.0, -.6), .06, GOLD, v["hand"] * a)
    for k, q in enumerate(xs): dial(c, q, -2.85, .62, .28 * s * f * np.sin(1.2 * m.time + 2.1 * k), a)


LINE = "5*3=15 15+7=22"; PR = np.array([.30, .55, .62, .85, .60, .80, .9, .50, .75, .34, .66, .92, .70, .88]); BR = -np.log2(PR); GAP = .93; STEP = 1.75
ROW = lambda k: ((k % 7 - 3) * STEP, 2.95 - 3.72 * (k // 7)); WX = (-4.65, 0., 4.65)       # two rows of seven: 5 × 3 = 15 and 15 + 7 = 22
def pocket(m, c, v):
    """lay 0: every character's bricks under it, in two rows. pile: all in one pile. lay 1: one row, with pipes down to the weights."""
    a = v["a"]; tot = np.r_[0, np.cumsum(BR)]; one = v["lay"] > .5; n = v["run"] * 14
    if one: [dial(c, x, -2.95, .68, .30 * v["run"] * np.sin(1.3 * m.time + 2 * k) , a * (1 - v["pile"])) for k, x in enumerate(WX)]
    for k, b in enumerate(BR):
        x0, y0, w0, h0 = ((k - 6.5) * GAP, -.05, .76, 1.05) if one else (ROW(k)[0], ROW(k)[1] - 2.62, 1.25, .98); f = float(np.clip(v["pile"] * 2.2 - k * .085, 0, 1)); f = f * f * (3 - 2 * f); on = float(np.clip(v["b"] * 15 - k, 0, 1)); o = float(np.clip(n - (13 - k), 0, 1))
        if one and o > 0: thread(c, bend((x0, y0 - .06), (WX[0 if k < 5 else 1 if k < 9 else 2] + ((k if k < 5 else k - 5 if k < 9 else k - 9) - (1.5 if 5 <= k < 9 else 2)) * .22, -2.35), .0, 24, o), a, .05 + .07 * b, m.time, 1.)
        if on > 0: bricks(c, x0 * (1 - f), y0 + f * (tot[k] * .74 - 3.35 - y0), b * on, w0 + (3.6 - w0) * f, h0 + (.74 - h0) * f, a)
    if n > .01: x = (6.5 - min(n, 13.5)) * GAP; stroke(c, [(4.6, 3.47), (min(x, 4.6), 3.47)], .09, GOLD, a); light(c, min(x, 4.6), 3.47, .18, GOLD, a * (1 - v["done"]))


class Round(VoiceScene):
    T, sid = T, "s08_round"
    def construct(self):
        t = Triangle(a=.0, k=.001); self.add(t); po = label("policy", 0, .15, 130, INK, "BOLD").set_z_index(9); g2 = label("policy gradient", 0, .15, 116, GOLD, "BOLD").set_z_index(9); self.play(t.to("a", .30), FadeIn(po), run_time=.4); self.play(t.to("k", 50.), run_time=self.left("a1", "gradient", d=-.25)); self.go(FadeOut(po), FadeIn(g2), t=.35)
        # ---- two pages
        self.on("a1", "classic", d=-.2); p = VGroup(sheet(5.0, 6.1), typed(["Simple Statistical", "Gradient-Following", "Algorithms …"], -2.1, 2.2, 34, .56, PENCIL, "BOLD"), typed(["Ronald J. Williams"], -2.1, .15, 30, color=PENCIL), typed(["1992"], -2.1, -1.15, 64, color=PENCIL, weight="BOLD"), ink_lines(4.2, 6, .24).move_to([0, -2.15, 0])).move_to([0, 0, 0]); self.play(FadeOut(g2), t.to("a", 0.), FadeIn(p, shift=UP * .5), run_time=.45); self.remove(t)
        self.on("a1", "ronald", d=-.2); hl = highlight(p[2][0]).set_z_index(.5); p[2].set_z_index(1); self.play(swipe(hl), run_time=.4)
        self.on("a1", "6", d=-.2); r = VGroup(sheet(5.0, 6.1), typed(["Learning representations", "by back-propagating", "errors"], -2.1, 2.2, 26, .5, PENCIL, "BOLD"), typed(["Rumelhart, Hinton", "& Williams"], -2.1, .35, 30, .46, PENCIL), typed(["1986"], -2.1, -1.15, 64, color=PENCIL, weight="BOLD"), ink_lines(4.2, 6, .24).move_to([0, -2.15, 0])).move_to([-3.1, 0, 0]); self.go(FadeIn(r, shift=UP * .5), p.animate.shift(RIGHT * 3.1), hl.animate.shift(RIGHT * 3.1), t=.5); self.on("a1", "3", d=-.2); h2 = highlight(r[2][1]).set_z_index(.5); r[2].set_z_index(1); self.play(swipe(h2), run_time=.4); src = source("Williams 1992, Machine Learning 8; Rumelhart et al. 1986, Nature 323"); self.go(FadeIn(src), t=.25)
        # ---- round the calculator
        self.on("a1", "way", d=-.2); M = Painted(machine, a=0., s=1., f=0., p=.5, flow=0., hand=0., loose=1., hook=0.); self.add(M); K = calc(4.3, .35, 3.6); s1 = shown(K, "½"); self.play(*[FadeOut(x) for x in (p, r, hl, h2, src)], M.to("a", 1.), FadeIn(K), FadeIn(s1), run_time=.4); ch = VGroup(label("chance of", -4.55, 1.4, 38, SOFT), label("this answer", -4.55, .85, 38, SOFT)); wl = label("weights", -6.1, -3.0, 30, SOFT); self.go(FadeIn(ch), FadeIn(wl), t=.3)
        self.on("b1", "squeezing", d=-.2); self.go(Indicate(VGroup(K, s1), color=WRONG, scale_factor=1.05), t=.7); self.on("b1", "never", d=-.2); no = plate("never through", 4.3, -2.1, 42, WRONG, WRONG); self.go(FadeIn(no), t=.3); self.on("b1", "starts", d=-.5); self.play(M.to("hook", 1.), FadeOut(no), run_time=.7); self.play(M.to("loose", 0.), M.to("f", 1.), run_time=.8); self.play(M.to("flow", 1.), run_time=.3)
        self.on("b1", "score", d=-.2); self.play(M.to("hand", 1.), M.to("s", .5), run_time=.5); self.on("b1", "hard", d=-.4); s0 = shown(K, "0", SOFT); self.play(M.to("s", 0.), FadeOut(s1), FadeIn(s0), run_time=.6); self.wait(.35); s3 = shown(K, "1"); self.play(M.to("s", 1.), FadeOut(s0), FadeIn(s3), run_time=.5)
        # ---- a long answer
        self.until(self.T["c1"] - .15); P = Painted(pocket, a=0., b=0., pile=0., run=0., done=0., lay=0.); self.add(P); il = tag(); text = LINE.replace("*", "×"); tl = VGroup(*[big(ch_, *ROW(k), 1.35) for k, ch_ in enumerate(text)]); self.play(*[FadeOut(x) for x in (K, s3, ch, wl)], M.to("a", 0.), FadeIn(il), P.to("a", 1.), run_time=.35); self.remove(M)
        self.play(LaggedStart(*[FadeIn(q, scale=1.3) for q in tl], lag_ratio=.7), run_time=2.9)
        self.on("c1", "chance", d=-.2); pr = VGroup(*[label(f"{100 * q:.0f}%", ROW(k)[0], ROW(k)[1] - 1.7, 44, INK, "BOLD") for k, q in enumerate(PR)]); self.go(FadeIn(pr, lag_ratio=.08), t=.9); self.on("c1", "multiplied", d=-.2); mu = VGroup(*[label("×", ROW(k)[0] + STEP / 2, ROW(k)[1] - 1.68, 44, GOLD, "BOLD") for k in range(13)]); self.go(FadeIn(mu, lag_ratio=.05), t=.5)
        self.on("c1", "surprise", d=-.45); self.go(FadeOut(pr), FadeOut(mu), t=.3); self.play(P.to("b", 1.), run_time=.9); self.on("c1", "piled", d=-.7); self.go(FadeOut(tl), t=.25); bl = label("the whole line", 4.6, -.2, 46, GOLD, "BOLD"); self.play(P.to("pile", 1.), FadeIn(bl), run_time=.9)
        self.on("c1", "score", d=-.4); P.set(lay=1.); t2 = VGroup(*[big(ch_, (k - 6.5) * GAP, 2.45, .84) for k, ch_ in enumerate(text)]); sc = plate("score 1", 5.6, 3.47, 34, GOLD, GOLD); self.play(P.to("pile", 0.), FadeOut(bl), run_time=.7); self.go(FadeIn(t2), FadeIn(sc), t=.3); self.on("c1", "multiplies", d=-.2); self.play(P.to("run", 1.), run_time=1.6, rate_func=linear); self.play(P.to("done", 1.), run_time=.3); self.finish(END)
