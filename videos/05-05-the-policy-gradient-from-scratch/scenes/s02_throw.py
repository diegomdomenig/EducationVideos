"""5.5, scene 2: the same throw twice. The result stays put or jumps, and neither is a slope."""
from kit import *

T = dict(a1=0.5, b1=14.3, c1=27.0)
END = 43.0
MUSIC = [(0, .4), (5, .45), (13, .3), (20, .45), (27, .3), (32, .6), (38, .35), (43, .5)]
X0, WID, YL, HL = -6.5, 12.6, -1.2, 2.1; U0 = .42; DX = (-5.24, -.83, 4.21); TOP = YL + HL / 2
def chances(d): z = np.log(P0) + np.array(d); e = np.exp(z); return e / e.sum()
_r = np.random.default_rng(4); _u = _r.uniform(.003, .997, 900); RAIN = _u[(abs(_u - .2) > .006) & (abs(_u - .7) > .003)][:449]; DEEP = _r.uniform(.12, .9, 449); WHEN = np.sort(_r.uniform(0, 1, 449))


def block(c, x0, x1, a, gold):
    """One share of the bar as a solid block: lit from above, with a lid and a soft shine."""
    x0, x1 = x0 + .03, x1 - .03; lo = YL - HL / 2; A_, B_, C_ = ("#FFE98F", "#E9BE45", "#FFF6CF") if gold else ("#F6F8FC", "#AEB6C9", "#FFFFFF")
    g = cairo.LinearGradient(0, TOP, 0, lo); g.add_color_stop_rgba(0, *rgb(A_), a); g.add_color_stop_rgba(1, *rgb(B_), a); c.set_source(g); c.rectangle(x0, lo, max(x1 - x0, .01), HL); c.fill()
    ink(c, C_, a); c.move_to(x0, TOP + .02); c.line_to(x0 + .28, TOP + .26); c.line_to(x1 + .28, TOP + .26); c.line_to(x1, TOP + .02); c.close_path(); c.fill()


def lens(c, cx, cy, r, bx, o, inside):
    stroke(c, [(bx, TOP), (cx + (bx - cx) * .25, cy - r * .95)], .035, SOFT, .9 * o); glow(c, cx, cy, r * 1.35, INK, .25 * o); disc(c, cx, cy, r, "#0E1017", o); c.save(); c.new_path(); c.arc(cx, cy, r - .03, 0, 7); c.clip(); inside(); c.restore(); ink(c, SOFT, o); c.set_line_width(.09); c.new_sub_path(); c.arc(cx, cy, r, 0, 7); c.stroke()


def line(m, c, v):
    a = v["a"]; t = m.time; off = np.array([v["d"] + v["push"], 0, 0]) + v["sway"] * np.array([.75 * np.sin(1.5 * t), .65 * np.sin(1.15 * t + 2.), .75 * np.sin(1.85 * t + 4.)]); p = chances(off); b = X0 + WID * np.r_[0, np.cumsum(p)]
    c.save(); c.translate(0, YL); c.scale(1, .32); glow(c, 0, 0, 8.4, INK, .16 * a); c.restore()
    for j in (2, 1, 0): block(c, b[j], b[j + 1], a * (1 if v["hit"] < .01 or j == 1 else 1 - .55 * v["hit"]), j == 0)
    for j, x in enumerate(DX):
        o = a * v["dl"] * (1 if j == 0 else v["both"]); z = .30 * np.log(P0[j] / .3333) + .42 * (off[j] - (v["d"] if j == 0 else 0)); dial(c, x, 2.2, 1.25, z + (v["show"] if j == 0 else 0), o, z)
    f = v["ball"]; x = X0 + WID * U0; low = TOP + .42; top = 3.4
    if v["ghost"] > .01: dashed(c, (x, top), (x, low), .06, GOLD, v["ghost"] * a, (.10, .16))
    if f > 0: h = top - (top - low) * min(f, 1) ** 2 if f <= 1 else low + .5 * abs(np.sin(np.pi * (f - 1) * 2)) * (2 - f); light(c, x, h, .30, GOLD, a)
    if v["lens"] > .01:
        o = v["lens"] * a; cx, cy, r = 2.3, 2.05, 1.6; s = .8 * v["move"] - .4
        def inside(): rect(c, cx - 2, cy - 2, 2 + s - .04, 4, "#FFDF6B", o); rect(c, cx + s + .04, cy - 2, 4, 4, "#E8EBF3", o); dashed(c, (cx - .4, cy - 1.6), (cx - .4, cy + 1.6), .07, WRONG, o)
        lens(c, cx, cy, r, X0 + WID * .2, o, inside)


def rain(m, c, v):
    """450 throws along the bar, each at its own place. Only one lies between the old border and the new one (counted: 0.22% of the bar changes hands)."""
    a = v["a"]; [block(c, X0 + WID * p, X0 + WID * q, a, k == 0) for k, p, q in ((2, .7, 1.), (1, .2, .7), (0, 0., .2))]; lo = YL - HL / 2
    for u, d, w in zip(RAIN, DEEP, WHEN):
        q = (v["r"] * 1.12 - w) / .12; x = X0 + WID * u; y = lo + HL * d
        if q <= 0: continue
        if q < 1: h = 4.3 - (4.3 - y) * q * q; stroke(c, [(x, h + .5 * q), (x, h)], .035, GOLD, .5 * a); disc(c, x, h, .085, GOLD, a)
        else: disc(c, x, y, .062, "#2B3040", .85 * a)
    bx = X0 + WID * .2; y = lo + HL * .72
    if v["r"] > .5: q = min(1, (v["r"] - .5) * 5); disc(c, bx + .012, 4.3 - (4.3 - y) * q * q, .075, WRONG, a)
    if v["lens"] > .01:
        o = v["lens"] * a; cx, cy, r = -2.6, 2.05, 1.65; s = 1.1 * v["move"] - .55; mine = s > 0
        def inside():
            rect(c, cx - 3, cy - 2, 3 + s - .04, 4, "#FFDF6B", o); rect(c, cx + s + .04, cy - 2, 4, 4, "#E8EBF3", o); disc(c, cx, cy, .42, WRONG, o); stroke(c, [(cx - .2, cy), (cx + .2, cy)], .09, "#FFFFFF", o)
            if mine: stroke(c, [(cx, cy - .2), (cx, cy + .2)], .09, "#FFFFFF", o)
        lens(c, cx, cy, r, bx, o, inside)


GX, GY0, GY1 = (-5.4, 6.0), -2.9, 1.7; JUMP = float(np.log(U0 * .8 / ((1 - U0) * .2))); gx = lambda d: GX[0] + (d + .6) / 2.6 * (GX[1] - GX[0]); gy = lambda s: GY0 + s * (GY1 - GY0)
def graph(m, c, v):
    """The score of this one throw, for every value of the weight."""
    a = v["a"]; stroke(c, [(GX[0], GY1 + .5), (GX[0], GY0), (GX[1] + .3, GY0)], .035, SOFT, a); f = v["f"]; w = -.6 + 2.6 * f
    pts = [(gx(-.6), gy(.5)), (gx(min(w, JUMP)), gy(.5))]
    if w > JUMP: pts += [(gx(JUMP), gy(1)), (gx(w), gy(1))]
    stroke(c, pts, .22, GOLD, .16 * a); stroke(c, pts, .085, GOLD, a); light(c, gx(v["at"]), gy(.5 if v["at"] < JUMP else 1), .2, INK, a * v["dot"])


class Throw(VoiceScene):
    T, sid = T, "s02_throw"
    def construct(self):
        L = Painted(line, a=1., d=0., push=0., sway=1., both=1., hit=0., dl=1., show=0., ball=0., ghost=0., lens=0., move=0.); self.play(FadeIn(L), run_time=.3)
        self.on("a1", "nudge", d=-.2); self.play(L.to("push", 1.3), run_time=.6); self.on("a1", "happens", d=0.); self.play(L.to("push", -.6), run_time=.7); self.play(L.to("push", 0.), run_time=.6)
        self.on("a1", "just", d=-.2); sg = VGroup(*[label(s, x + 2.0, 1.9, 96, GOLD if s == "+" else INK, "BOLD") for s, x in zip(SIGN, DX)]); self.go(FadeIn(sg, lag_ratio=.4), t=.9); self.on("a1", "right", d=-.3); self.play(L.to("sway", 0.), run_time=.8)
        nm = VGroup(*[VGroup(label(s[0], X0 + WID * x, YL + .12, 96, BG, "BOLD"), label(s[1:], X0 + WID * x, YL - .75, 62, BG, "BOLD")) for s, x in zip(("+20%", "−50%", "×30%"), (.1, .45, .85))]).set_z_index(3)
        for j, w in enumerate(("20", "50", "30")): self.on("a1", w, d=-.25); self.go(FadeIn(nm[j], shift=UP * .2), t=.25)
        self.until(self.T["b1"] - 1.6); self.play(L.to("both", 0.), FadeOut(sg[1:]), run_time=.3); self.play(L.to("ball", 1.), run_time=.45, rate_func=linear); r1 = VGroup(card("8", -1.35, -3.17, 60), label("½", .15, -3.45, 78, GOLD, "BOLD")); self.play(L.to("ball", 2.), L.to("hit", 1.), FadeIn(r1), run_time=.4)
        self.on("b1", "turn", d=-.1); hd = label("+0.01", DX[0] + 2.35, 3.15, 46, GOLD, "BOLD"); self.play(L.to("show", .10), L.to("d", .01), L.to("hit", 0.), FadeIn(hd), run_time=.8)
        self.on("b1", "drop", d=-.5); self.play(L.to("ghost", 1.), FadeOut(r1), L.set(ball=.001) and L.to("ball", .001), run_time=.3); self.on("b1", "exactly", d=0.); sp = plate("same spot", 1.2, 2.2, 50, GOLD, GOLD); self.play(L.to("ball", 1.), FadeIn(sp), run_time=.5, rate_func=linear); self.play(L.to("ball", 2.), run_time=.4)
        self.on("b1", "borders", d=-.4); self.go(FadeOut(sp), t=.2); lt = VGroup(label("20.00%", 5.4, 2.25, 52, WRONG, "BOLD"), label("20.16%", 5.4, 1.35, 52, GOLD, "BOLD")); self.play(L.to("lens", 1.), FadeIn(lt[0]), run_time=.4); self.play(L.to("move", 1.), FadeIn(lt[1]), run_time=.8)
        self.on("b1", "lands", d=-.2); self.play(L.to("lens", 0.), FadeOut(lt), L.to("hit", 1.), run_time=.4); self.on("b1", "8", d=-.25); self.go(FadeIn(r1[0], scale=1.3), t=.3); self.on("b1", "half", d=-.25); self.go(FadeIn(r1[1], scale=1.3), t=.3)
        # ---- the graph of one throw
        self.until(self.T["c1"] - .2); G = Painted(graph, a=0., f=0., at=0., dot=1.); self.add(G); self.play(FadeOut(L), FadeOut(sg[0]), FadeOut(hd), FadeOut(nm), FadeOut(r1), G.to("a", 1.), run_time=.35); self.remove(L); ax = VGroup(label("weight of +", 4.6, -3.55, 42, SOFT), label("score of this throw", -3.3, 3.1, 46, SOFT), label("½", -6.1, gy(.5) - .2, 54, GOLD, "BOLD"), label("1", -6.1, gy(1) - .2, 54, GOLD, "BOLD")); self.play(G.to("f", .55), G.to("at", .3), FadeIn(ax), run_time=1.)
        # ---- 450 throws
        self.on("c1", "about", d=-.3); R = Painted(rain, a=0., r=0., lens=0., move=0.); self.add(R); rs = VGroup(*[label(s, X0 + WID * x, -3.35, 90, GOLD if s == "+" else INK, "BOLD") for s, x in zip(SIGN, (.1, .45, .85))]); self.play(G.to("a", 0.), FadeOut(ax), R.to("a", 1.), FadeIn(rs), run_time=.3); o = plate("1 throw in 450", 3.4, 2.6, 60, GOLD, GOLD); self.play(R.to("r", .35), run_time=self.left("c1", "450", d=-.35), rate_func=linear); self.play(R.to("r", .5), FadeIn(o), run_time=.35, rate_func=linear); self.play(R.to("r", 1.), run_time=self.left("c1", "happens"), rate_func=linear)
        self.on("c1", "happens"); self.play(R.to("lens", 1.), run_time=.4); self.on("c1", "border", d=-.2); self.play(R.to("move", 1.), run_time=.7)
        self.until(self.t("c1", "flips", d=-.45)); self.play(R.to("a", 0.), FadeOut(rs), FadeOut(o), G.to("a", 1.), FadeIn(ax), run_time=.35); self.remove(R); self.play(G.to("f", 1.), run_time=.6); self.on("c1", "leaps", d=-.3); jp = label("+½", gx(JUMP) - 1.3, gy(.72), 86, INK, "BOLD"); self.play(G.to("at", 1.35), FadeIn(jp), run_time=.6)
        self.on("c1", "stays", d=-.2); a = plate("stays put", gx(.2), gy(.5) - .85, 52); self.go(FadeIn(a), t=.3); self.on("c1", "jumps", d=-.2); b = plate("jumps", gx(JUMP) + 1.6, gy(.72), 52, WRONG, WRONG); self.go(FadeIn(b), t=.3)
        self.on("c1", "slope", d=-.25); n = plate("no slope", 3.6, 3.0, 60, WRONG, WRONG); self.go(FadeIn(n, scale=.9), t=.35); self.play(G.to("at", 0.), run_time=.7); self.finish(END)
