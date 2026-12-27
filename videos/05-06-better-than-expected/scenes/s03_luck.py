"""5.6, scene 3: one throw too few, and the burst. A point that staggers into a corner, and one that creeps."""
from kit import *

T = dict(a1=0.5, b1=16.1, c1=31.6, d1=43.8, e1=58.1)
END = 69.0
MUSIC = [(0, .4), (14, .3), (17, .5), (25, .8), (31, .6), (36, .95), (43, .5), (48, .4), (58, .3), (61, .6), (66, .7)]
BX = (2.9, 4.45, 6.0); WANT, GOT = (2, 5, 3), (1, 5, 4); HAND = np.array([.1, .5, .4])


def slots(t, c, v):
    """Ten throws: the shares we'd expect as rings, the ones that came as balls."""
    a = v["a"] * v["sl"]
    if a < .01: return
    k = 0
    for j in range(3):
        for i in range(max(WANT[j], GOT[j])):
            x, y = BX[j], -2.05 + .80 * i
            if i < WANT[j]:
                miss = i >= GOT[j] and v["red"] > .01; c.set_dash([.10, .10]); ink(c, WRONG if miss else SOFT, a); c.set_line_width(.075 if miss else .035); c.new_sub_path(); c.arc(x, y, .32, 0, 7); c.stroke(); c.set_dash([])
            if i < GOT[j]:
                f = float(np.clip(v["n"] - (0 if j == 0 else 1 + i if j == 1 else 6 + i), 0, 1))
                if f > .01: yy = y + max(.6, 2.05 - y) * (1 - f) ** 2; col = rgb(WRONG) * v["red"] + rgb(INK) * (1 - v["red"]) if i >= WANT[j] else rgb("#FFDF6B") if j == 0 else INK; glow(c, x, yy, .7, col, .4 * a); disc(c, x, yy, .27, col, a)


def single(m, c, v):
    """The average of those ten throws, and the true way uphill, at any enlargement."""
    a, z = v["a"], v["zoom"]; O = np.array([v["ox"], v["oy"]]); q = spot(P0); net(c, O + (CORNERS - q) * z, a, 20); w = average(HAND, v["gift"]) @ CORNERS * z; bad = v["gift"] / 10
    arrow(c, O, O + (TRUE @ CORNERS) * z, .12, GOLD, a, .5, dash=True); arrow(c, O, O + w * v["on"], .17, rgb(INK) * (1 - bad) + rgb(WRONG) * bad, a, .55); light(c, *O, .22, INK, a)


def bars(t, c, v):
    a = v["a"] * v["br"]
    if a < .01: return
    stroke(c, [(2.2, -2.0), (6.7, -2.0)], .03, EDGE, a)
    for j in range(3): h = 4.4 * t.now[j]; glow(c, BX[j], -2.0 + h, .8, INK, .14 * a); rect(c, BX[j] - .5, -2.0, 1.0, max(h, .03), "#FFDF6B" if j == 0 else INK, .96 * a)


class Luck(VoiceScene):
    T, sid = T, "s03_luck"
    def construct(self):
        t = Triangle(extra=slots, up=3.6, sl=0., n=0., red=0.); N = t.names(); self.play(FadeIn(t), FadeIn(N), run_time=.35); self.on("a1", "never", d=-.2); self.play(t.to("up", 0.), run_time=.7)
        nm = VGroup(*[label(s, x, -3.05, 48, GOLD if k == 0 else INK, "BOLD") for k, (s, x) in enumerate(zip(ANSWERS, BX))]); self.on("a1", "handful", d=-.3); self.play(t.to("sl", 1.), FadeIn(nm), run_time=.5); self.on("a1", "expect", d=-.2); ex = VGroup(*[label(str(w), x, 3.1, 48, SOFT, "BOLD") for w, x in zip(WANT, BX)]); et = label("expected", 4.45, 2.45, 34, SOFT); self.go(FadeIn(ex), FadeIn(et), t=.35); self.on("a1", "22", d=-.1); self.go(Indicate(ex[0], color=GOLD, scale_factor=1.6), t=.6)
        self.on("a1", "suppose", d=-.1); self.play(t.to("n", 1.), run_time=.6); self.play(t.to("n", 6.), run_time=self.left("a1", "105", d=-.1), rate_func=linear); self.play(t.to("n", 10.), run_time=self.left("a1", "times", d=.1), rate_func=linear); self.on("a1", "instead", d=-.1); self.play(t.to("red", 1.), run_time=.5); o = plate("ordinary luck", 4.45, 2.85, 44); self.on("a1", "perfectly", d=-.2); self.out(ex, et, t=.2); self.go(FadeIn(o), t=.3)
        # ---- the arrow of these ten throws
        self.until(self.T["b1"] - .15); S = Painted(single, live=False, a=0., zoom=4.2, ox=.4, oy=-1.6, gift=0., on=0.); self.add(S); p0 = plate("scores 1, ½, 0", 4.55, 3.2, 44); self.play(FadeOut(N), FadeOut(nm), FadeOut(o), t.to("a", 0.), S.to("a", 1.), FadeIn(p0), run_time=.45); self.remove(t); ul = label("uphill", -3.05, 1.35, 46, GOLD, "BOLD"); self.go(FadeIn(ul), t=.3); self.on("b1", "average", d=-.4); self.play(S.to("on", 1.), run_time=.7); al = label("ten throws", 1.55, .75, 46, INK, "BOLD"); self.go(FadeIn(al), t=.3)
        self.on("b1", "with", 1, d=-.1); p1 = plate("scores 11, 10½, 10", 4.0, 3.2, 50, GOLD, GOLD); self.play(FadeOut(p0), FadeIn(p1), FadeOut(ul), FadeOut(al), S.to("zoom", .98), S.to("ox", -3.9), S.to("oy", 2.4), run_time=1.0); self.on("b1", "missing", d=-.2); m1 = VGroup(label("one missing 22", 2.62, 1.6, 48, INK), label("−11", 6.0, 1.6, 64, WRONG, "BOLD")); self.play(FadeIn(m1), S.to("gift", 5.), run_time=.8); self.on("b1", "1", d=-.2); m2 = VGroup(label("one extra 105", 2.62, .4, 48, INK), label("+10", 6.0, .4, 64, WRONG, "BOLD")); self.play(FadeIn(m2), S.to("gift", 10.), run_time=.8); self.on("b1", "7", d=-.2); x7 = label("7½ times too long", 3.3, -1.0, 56, WRONG, "BOLD"); self.go(FadeIn(x7, scale=1.1), t=.35); self.on("b1", "opposite", d=-.2); x8 = label("and backwards", 3.3, -2.0, 56, WRONG, "BOLD"); self.go(FadeIn(x8, scale=1.1), t=.35)
        # ---- the burst
        self.until(self.T["c1"] - .15); B = Burst(a=0.); self.add(B); self.play(*[FadeOut(m) for m in (p1, m1, m2, x7, x8)], S.to("a", 0.), B.to("a", 1.), run_time=.4); self.remove(S); self.play(B.to("n", 8.), run_time=self.left("c1", "average", d=0.), rate_func=linear); hl = plate("each arrow: 100 throws", -4.6, 3.35, 34); self.play(FadeIn(hl), B.to("n", 14.), run_time=.7, rate_func=linear); self.play(B.to("n", 200.), run_time=self.left("c1", "times", d=.6), rate_func=rate_functions.ease_in_quad)
        self.on("c1", "true", d=-.2); self.play(B.to("up", 3.), run_time=.6); src3 = small("gold: the true way uphill, 3 times as long", 6.75, -3.74); self.go(FadeIn(src3), t=.25); self.on("c1", "third", d=-.3); bk = plate("64 of 200 point backwards", 4.2, 3.35, 34, WRONG, WRONG); self.play(B.to("red", 1.), FadeIn(bk), run_time=.7)
        # ---- staggering
        self.until(self.T["d1"] - .15); path = np.array(RUN["walk"]); t = Triangle(path=path, color=WRONG, extra=bars, a=0., br=1.); N = t.names(); nm = VGroup(*[label(s, x, -2.75, 44, GOLD if k == 0 else INK, "BOLD") for k, (s, x) in enumerate(zip(ANSWERS, BX))]); hd = label("chances", 4.45, 3.1, 40, SOFT); src = small("our run: ten throws a step", 6.75, -3.74); self.add(t); self.play(*[FadeOut(m) for m in (hl, bk, src3)], B.to("a", 0.), t.to("a", 1.), *[FadeIn(m) for m in (N, nm, hd, src)], run_time=.45); self.remove(B)
        t.set(k=.001); self.play(t.to("k", 5.), run_time=self.left("d1", "corner", d=.1), rate_func=linear); st = plate("all but stuck", -5.3, 2.7, 36, WRONG, WRONG); self.on("d1", "stuck", d=-.2); self.play(FadeIn(st), t.to("k", 8.), run_time=.6); big8 = label("97%", BX[1], 2.45, 44, INK, "BOLD"); self.on("d1", "comes", d=-.2); self.play(FadeOut(hd), FadeIn(big8), t.to("k", 10.), run_time=.7); self.on("d1", "arrow", d=-.3); self.play(t.to("own", 1.), run_time=.3); self.play(t.to("ring", .99), run_time=.9); t.set(ring=0.); self.on("d1", "right", d=-.2); self.go(Indicate(nm[0], color=GOLD, scale_factor=1.6), Indicate(N[0], color=GOLD, scale_factor=1.4), t=.8)
        # ---- creeping
        self.until(self.T["e1"] - .1); u = Triangle(path=np.array(RUN["small steps"]), color=INK, extra=bars, a=0., br=1.); self.add(u); self.play(*[FadeOut(m) for m in (st, big8, src)], t.to("a", 0.), u.to("a", 1.), run_time=.4); self.remove(t); s1 = plate("steps ÷ 10", 4.45, 3.2, 46, GOLD, GOLD); self.on("e1", "smaller", d=-.2); u.set(k=.001); self.play(FadeIn(s1), u.to("k", 4.), run_time=.6); self.play(u.to("k", 60.), run_time=self.left("e1", "22", d=.1), rate_func=smooth); self.play(u.to("ring", .99), u.to("k", 75.), run_time=.6); self.on("e1", "take", 1, d=-.2); s2 = plate("steps ÷ 10,  time × 10", 4.2, 3.2, 44, GOLD, GOLD); self.play(FadeOut(s1), FadeIn(s2), u.to("k", 200.), run_time=1.0); self.finish(END)
