"""3.4, scene 1: a loss explodes, and the guide for whoever is on duty. The first big cut made the line fall faster."""
from kit import *

T = dict(a1=0.5, a2=8.3, b1=16.5, c1=22.2, d1=34.0, d2=39.6, e1=49.1, f1=58.6)
END = 62.4
MUSIC = [(0, .35), (9, .5), (13.5, .85), (15, .2), (21, .4), (34, .45), (49, .55), (54, .9), (57, .4)]
SPEED = 1.5; _s = np.arange(0, 140, .16); _z = np.random.default_rng(8).normal(0, 1, len(_s)); _z = .7 * _z + .5 * np.convolve(_z, np.ones(7) / 2.6, "same")
CUT = Box(-5.6, 5.9, -2.75, 2.7, 27, 49, 8.35, 9.55)


def live(m, c, v):
    """The line on duty: its newest point stays at the right, the past slides away."""
    if v["la"] < .01: return
    now = 24 + m.time * SPEED; k = _s < now; s = _s[k][-190:]; y = v["y"] + .9 * np.exp(-(s - 24) / 30) + .085 * _z[k][-190:]; x = 4.3 + (s - now) * .40; bad = s > v["sj"]; y = np.where(bad, y + .55 * np.maximum(s - v["sj"], 0) ** 2.3 * 1.6, y); p = np.column_stack([x, y]); neon(c, p[~bad] if bad.any() else p, .06, GOLD, v["la"])
    if bad.any(): i = max(0, int(np.argmax(bad)) - 1); neon(c, p[i:], .075, WRONG, v["la"])
    if abs(p[-1][1]) < 4.5: glow(c, *p[-1], .5, WRONG if bad.any() else GOLD, .8 * v["la"]); disc(c, *p[-1], .11, INK, v["la"])
    m.end = p[-1]


def over(m, c, v):
    live(m, c, v); t = m.time
    if v["g"] > .01: glass(c, -4.4, .35, 1.75, (t * .11) % 1, v["g"])
    if v["s"] > .01: stroke(c, [(-1.5, -.95), (1.5, -1.15)], .06, GOLD, v["s"] * .8); save(c, -.25, -1.05, 2.5, v["s"])
    if v["d"] > .01: dial(c, v["dx"], .35, v["dr"], v["dv"], v["d"])


def cut(m, c, v):
    a = v["a"]
    if a < .01: return
    frame(c, CUT, (8.5, 9.0, 9.5), a); p = v["p"]; k = PPL[:, 0] < p; q = CUT.pts(np.r_[PPL[k, 0], p], np.r_[PPL[k, 1], np.interp(p, *PPL.T)]); q = q[q[:, 0] >= CUT.b[0] - .01]
    x = float(CUT.x(37)); 
    if p > 37: stroke(c, [(x, CUT.b[2]), (x, CUT.b[3])], .03, INK, .55 * a)
    neon(c, q, .075, GOLD, a); 
    if len(q): glow(c, *q[-1], .5, GOLD, .8 * a); disc(c, *q[-1], .12, INK, a)
    dial(c, 4.65, 1.55, .72, .72 if p < 37 else .36, a)


class Panic(VoiceScene):
    T, sid = T, "s01_panic"
    def construct(self):
        H = Hall(over, nx=52, nz=20, la=1., y=-1.6, sj=1e9, g=0., s=0., d=0., dx=4.4, dr=1.35, dv=.72, light=.9); self.add(H); src = source("OPT-175B Logbook, 2021 to 2022"); self.wait(.3); self.play(FadeIn(src), run_time=.4)
        self.on("a2", "headings", d=-.5); q = quote(["Uh oh. The loss exploded.", "We don't know why."], -1.9, 1.75, 50, gap=.95); q[1].set_opacity(0); s2 = source("OPT-175B Logbook, p. 106"); self.play(FadeIn(q[0], shift=UP * .4), FadeOut(src), FadeIn(s2), run_time=.5)
        self.on("a2", "uh"); h1 = highlight(q[1][0]).set_z_index(12); q[1].set_z_index(13); q[1].set_opacity(1); self.play(FadeIn(q[1][0]), swipe(h1), run_time=.6); self.on("a2", "exploded", d=-.1); H.set(sj=24 + H.time * SPEED); self.on("a2", "we", d=-.1); self.play(FadeIn(q[1][1]), run_time=.4)
        self.until(self.T["b1"] - .15); self.play(FadeOut(q), FadeOut(h1), H.to("la", 0.), run_time=.4); H.set(sj=1e9, y=-.4); self.play(H.to("la", 1.), run_time=.4); self.on("b1", "surprise", d=-.3); w = plate("loss = surprise", -2.6, 1.6, 46, GOLD, GOLD); self.play(FadeIn(w, scale=.92), run_time=.35)
        self.on("b1", "down", d=-.9); ar = Arrow(A(5.6, 1.3), A(5.6, -1.4), color=INK, stroke_width=11, buff=0, tip_length=.38); lw = plate("down is good", 4.6, 1.9, 30); self.play(GrowArrow(ar), FadeIn(lw), H.to("y", -1.3), run_time=.9)
        self.until(self.T["c1"] - .15); g = quote(["1.  Don't panic.", "2.  Ping the group chat to discuss potential options.", "If no one responds within 10 minutes, you will", "have to make a decision by yourself."], 0, 1.55, 35, w=12.5, h=3.5, gap=.76); [l.align_to(g[1][0], LEFT) for l in g[1]]; [l.shift(RIGHT * .62) for l in g[1][2:]]; g[1].set_opacity(0); self.play(FadeOut(w), FadeOut(ar), FadeOut(lw), FadeIn(g[0]), H.to("la", .8), H.to("y", -3.2), run_time=.45); g[1].set_opacity(1)
        self.on("c1", "instruction", d=.1); self.play(FadeIn(g[1][0]), run_time=.35); self.on("c1", "second"); self.play(FadeIn(g[1][1]), run_time=.4); self.on("c1", "nobody"); self.play(FadeIn(g[1][2]), run_time=.4); self.on("c1", "decide"); self.play(FadeIn(g[1][3]), run_time=.4)
        self.on("c1", "hour", d=-.4); n = ValueTracker(0); M = always_redraw(lambda: plate(f"${int(round(n.get_value() / 100) * 100):,} an hour", 0, -1.35, 50, GOLD, GOLD)); self.play(FadeIn(M), run_time=.25); self.play(n.animate.set_value(2500), run_time=self.left("c1", "dollars", d=0.), rate_func=linear)
        # ---- three things you can do
        self.until(self.T["d1"] - .15); self.play(FadeOut(g), FadeOut(M), FadeOut(s2), H.to("la", .0), H.to("light", .35), run_time=.45); names = [label(s, x, -2.35, 38, INK, "BOLD") for s, x in (("wait", -4.4), ("go back", 0), ("turn a dial", 4.4))]
        for word, key_, n_, nm in (("wait", "g", 0, names[0]), ("go", "s", 0, names[1]), ("turn", "d", 0, names[2])): self.on("d1", word, n_, d=-.25); self.play(H.to(key_, 1.), FadeIn(nm, shift=UP * .2), run_time=.4)
        self.until(self.T["d2"] - .1); st = label("step size", 0, -2.6, 44, GOLD, "BOLD"); self.play(H.to("g", 0.), H.to("s", 0.), H.to("dx", 0.), H.to("dr", 1.75), *[FadeOut(k) for k in names], FadeIn(st), run_time=.7); self.on("d2", "down"); self.play(H.to("dv", .30, rate_func=rate_functions.ease_in_out_back), run_time=.8)
        self.on("d2", "smaller", d=-.2); sl = plate("smaller steps = slower learning?", 0, 3.1, 40); self.play(FadeIn(sl), run_time=.4)
        # ---- the real curve
        self.until(self.T["e1"] - .3); C = Painted(cut, a=0., p=27.5, z=-3); v = veil(.95); ax = VGroup(*[label(f"{k},000", float(CUT.x(k)), CUT.b[2] - .42, 24, SOFT) for k in (30, 35, 40, 45)], *[label(f"{k:.1f}", CUT.b[0] - .42, float(CUT.y(k)) - .09, 24, SOFT) for k in (8.5, 9.0, 9.5)], label("steps", 0, CUT.b[2] - .9, 24, SOFT), typed(["perplexity on unseen text (lower is better)"], CUT.b[0], 3.15, 26, 0, SOFT)[0]); s3 = source("Zhang et al. 2022, Figure 2")
        self.add(C); self.play(H.to("d", 0.), FadeIn(v), FadeOut(st), FadeOut(sl), FadeIn(ax), FadeIn(s3), C.to("a", 1.), run_time=.45); self.play(C.to("p", 37.), run_time=self.left("e1", "big", d=.1), rate_func=linear); d1 = plate("the first big cut", 1.55, 2.25, 30); self.play(FadeIn(d1), run_time=.25); self.play(C.to("p", 37.6), run_time=self.left("e1", "line", d=-.1), rate_func=linear); self.play(C.to("p", 48.5), run_time=2.3, rate_func=linear)
        # ---- title
        self.until(self.T["f1"] - 2.75); self.play(FadeOut(ax), FadeOut(d1), FadeOut(s3), C.to("a", 0.), run_time=.3); H.set(d=0., g=0., s=0., light=.35, la=1., y=-2.7); self.remove(C); ti = title("Conducting a Training Run", y=.75, size=72); t2 = label("Meet Pocket", 0, -.55, 50, GOLD, "BOLD"); self.play(FadeOut(v), FadeIn(ti), run_time=.45); self.play(FadeIn(t2), run_time=.35)
        self.until(self.T["f1"] - .1); self.play(FadeOut(ti), FadeOut(t2), run_time=.35); H.set(dx=0., dr=1.5, dv=.05); self.play(H.to("d", 1.), H.to("light", .5), run_time=.6); self.on("f1", "controls", d=-.6); self.play(H.to("dv", .5), run_time=1.); self.finish(END)
