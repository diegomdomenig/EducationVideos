"""6.1, scene 2: from votes to a gap between two beads. Slide the whole wire, and nothing changes."""
from kit import *

T = dict(a1=0.5, b1=11.6, c1=26.6, d1=35.6, d2=42.5, d3=55.1, e1=61.6, f1=73.9, f2=84.4)
END = 95.2
MUSIC = [(0, .4), (12, .45), (27, .5), (36, .6), (55, .4), (65, .15), (69, .7), (80, .5), (90, .4)]


def pointers(m, c, v):
    for k, col in ((0, GOLD), (1, INK)):
        x, a = v[f"x{k}"], v[f"a{k}"]; y = -.35
        if a > .01: glow(c, x, y - .9, 1.1, col, .5 * a); ink(c, col, a); c.move_to(x, y - .45 + .06 * np.sin(5 * m.time)); c.line_to(x - .42, y - 1.25); c.line_to(x + .42, y - 1.25); c.close_path(); c.fill()


def figure(c, x, y, s, t, a, clumsy):
    """A stick figure that hops, or one that stumbles."""
    ph = 4.2 * t; up = abs(np.sin(ph)) * .5 * s if not clumsy else .10 * s * abs(np.sin(ph)); lean = .12 * np.sin(ph) if not clumsy else .75 + .35 * np.sin(ph * .8); c.save(); c.translate(x, y + up); c.rotate(-lean); kn = .18 * s * (1 - abs(np.sin(ph)))
    hip = (0, .85 * s); neck = (0, 1.55 * s); w = .085 * s; stroke(c, [hip, neck], w * 1.3, INK, a); disc(c, 0, 1.83 * s, .23 * s, INK, a)
    for q in (-1, 1): stroke(c, [hip, (q * (.22 * s + kn), .45 * s), (q * .2 * s, 0)], w, INK, a); arm = (1.5 + q * .1) * s if not clumsy else (1.0 + .7 * np.sin(ph + 2 * q)) * s; stroke(c, [(0, 1.42 * s), (q * .38 * s, .5 * (1.42 * s + arm)), (q * .62 * s, arm)], w, INK, a)
    c.restore(); stroke(c, [(x - 1.9, y - .05), (x + 1.9, y - .05)], .05, SOFT, a)


def clips(m, c, v):
    for k, x in enumerate((-3.45, 3.45)):
        a = v["a"]; box(c, x, .1, 6.3, 5.4, .2, "#1B2030", a); box(c, x, .1, 6.3, 5.4, .2, GOLD if k == 0 and v["pick"] > .5 else SOFT, a, .05 + .07 * (v["pick"] if k == 0 else 0)); figure(c, x, -1.75, 1.55, m.time, a, k == 1)


def people(m, c, v):
    """Fifteen voters. go: how many have walked to their side, twelve to the right."""
    a = v["a"]
    for k in range(15):
        f = sm(v["go"] - k); right = k not in (3, 7, 12); n = sum(j not in (3, 7, 12) for j in range(k)) if right else sum(j in (3, 7, 12) for j in range(k)); x0, y0 = -6.3 + .9 * k, -3.45
        x1, y1 = (.95 + 1.08 * (n % 6), -1.85 - 1.6 * (n // 6)) if right else (-5.0 + 1.5 * n, -3.2); h = 1.35 + (.75 * f if not right else .1 * f); s = float(np.clip(v["in"] * 15 - k, 0, 1)); person(c, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f + .35 * np.sin(np.pi * f) + .03 * np.sin(3 * m.time + k), h, INK, a * s, light=np.sin(np.pi * f))


class Beads(VoiceScene):
    T, sid = T, "s02_wire"
    def construct(self):
        # ---- from one to ten?
        P = Painted(pointers, x0=0., a0=0., x1=0., a1=0.); self.add(P); R = card(("Seven for soft, ten for hard.",), 0, 2.3, 11.8, 1.9, 58); X = lambda n: -5.94 + 1.32 * (n - 1); N = VGroup(*[label(str(n), X(n), -.15, 74, INK, "BOLD") for n in range(1, 11)]); self.play(FadeIn(R), run_time=.4)
        self.on("a1", "number", d=-.4); self.play(LaggedStart(*[FadeIn(q, shift=UP * .3) for q in N], lag_ratio=.12), run_time=1.0); you = label("you, today", X(7), -2.35, 42, GOLD, "BOLD"); P.set(x0=X(4)); self.on("a1", "7", d=-.55); self.play(P.to("a0", 1.), P.to("x0", X(7)), N[6].animate.set_color(GOLD), FadeIn(you), run_time=.55)
        tm = label("tomorrow", X(8), -2.35, 42, GOLD, "BOLD"); self.on("a1", "8", d=-.35); self.play(P.to("x0", X(8)), N[6].animate.set_color(INK), N[7].animate.set_color(GOLD), FadeOut(you), FadeIn(tm), run_time=.4); so = label("somebody else", X(4.2), -2.35, 42, INK, "BOLD"); P.set(x1=X(3)); self.on("a1", "somebody", d=0); self.play(P.to("a1", 1.), FadeIn(so), run_time=.4); self.on("a1", "5", d=-.5); self.play(P.to("x1", X(5)), so.animate.set_x(X(4.6)), run_time=.5)
        # ---- robots, and people as the judges
        self.until(self.T["b1"] - .1); C = Painted(clips, a=0., pick=0.); self.add(C); src = source("Christiano et al. 2017, section 3.3"); il = tag("our drawing"); self.play(*[FadeOut(m) for m in (R, *N, tm, so)], P.to("a0", 0.), P.to("a1", 0.), C.to("a", 1.), FadeIn(src), FadeIn(il), run_time=.5); self.remove(P)
        self.on("b1", "judges", d=-.3); w = label("which hop is better?", 0, 3.2, 56, INK, "BOLD"); self.play(FadeIn(w), run_time=.3); self.on("b1", "easier", d=-.2); self.play(C.to("pick", 1.), run_time=.3); self.on("b1", "consistent", d=-.1); w2 = label("comparing: more consistent", 0, 3.2, 56, GOLD, "BOLD"); self.play(FadeOut(w, shift=UP * .2), FadeIn(w2, shift=UP * .2), run_time=.35)
        L, R = card(("Seven minutes.",), -3.45, 1.75, 6.3, 2.5), card(LONG, 3.45, 1.75, 6.3, 2.5); self.on("b1", "so", d=-.1); self.play(*[FadeOut(m) for m in (w2, src, il)], C.to("a", 0.), FadeIn(L), FadeIn(R), run_time=.45); self.remove(C); f = frame(L); self.on("b1", "this", d=-.1); self.play(FadeIn(f), run_time=.2); self.on("b1", "that", d=-.2); self.play(f.animate.move_to(R), run_time=.3)
        # ---- fifteen people
        self.until(self.T["c1"] - .1); Q = Painted(people, a=1., go=0., **{"in": 0.}); self.add(Q); il = tag(); self.play(FadeOut(f), L.animate.shift(UP * .75), R.animate.shift(UP * .75), Q.to("in", 1.05), FadeIn(il), run_time=.9); self.on("c1", "12", d=-.55); self.play(Q.to("go", 15.), run_time=2.2, rate_func=linear)
        n3, n12 = label("3", -3.5, 0, 96, INK, "BOLD"), label("12", 3.65, 0, 96, GOLD, "BOLD"); self.play(FadeIn(n3), FadeIn(n12), run_time=.3); self.on("c1", "4", d=-.2); fo = plate("4 to 1", 0, .45, 60, GOLD, GOLD); self.play(FadeIn(fo, scale=.9), run_time=.35)
        # ---- two beads, from close by
        self.until(self.T["d1"] - .05); W = Wire((0., 0.), u=4.2, off=-2.9, y=-.6, Z=1.2, cx=0., len=0., v0=0., v1=0., k0=0., k1=0., p1=1.1); fs, fl = W.flag(0, SHORT, 1.6, 46), W.flag(1, LONG, 1.6, 46); self.add(W); self.play(*[FadeOut(m) for m in (n3, n12, fo, il)], Q.to("a", 0.), L.animate.scale(.6).move_to(fs), R.animate.scale(.8).move_to(fl), W.to("len", 1.), run_time=.7); self.remove(Q)
        self.play(FadeOut(L), FadeOut(R), FadeIn(fs), FadeIn(fl), *[W.to(k, 1.) for k in ("v0", "v1", "k0", "k1")], run_time=.45); bt = label("better  →", 4.6, -3.2, 60, SOFT, "BOLD"); self.on("d1", "right", d=-.2); self.play(FadeIn(bt, shift=RIGHT * .8), W.to("l1", 1.), run_time=.4); self.on("d1", "far", d=-.2); W.set(bdy=-1.3); qd = label("?", 0, -3.35, 105, GOLD, "BOLD"); qd.add_updater(lambda m: m.set_x(self.mid(W))); self.add(qd); self.play(W.to("br", 1.), W.to("p1", 1.4), FadeOut(bt), W.to("l1", 0.), run_time=.5); self.play(W.to("p1", 1.0), run_time=.6); self.play(W.to("p1", 1.3), run_time=.4)
        # ---- the camera draws back: a bar, and under it the fifteen, who have already voted
        self.on("d2", "borrow", d=-.1); C = Crowd(a=0., go=15., y=-3.45); self.add(C); il = tag(); W.set(by=-1.35, bh=.95)
        self.play(FadeOut(qd), W.to("br", 0.), run_time=.2)
        self.play(W.to("p1", 1.), W.to("Z", 1.), W.to("cx", 0.), W.to("off", -2.1), W.to("y", 1.45), W.to("bdy", -.95), C.to("a", 1.), FadeIn(il), run_time=.9)
        self.on("d2", "1", 0, d=-.35); self.play(W.to("br", 1.), W.to("bar", 1.), run_time=.35); gp = label("1 point", self.mid(W), -.32, 60, GOLD, "BOLD"); self.play(FadeIn(gp), run_time=.15); o = [bartext("1", "l", W, 66), bartext("2", "r", W, 66)]; self.on("d2", "2", 0, d=-.15); self.play(*[FadeIn(q) for q in o], run_time=.25)
        self.on("d2", "2", 1, d=-.3); self.play(W.to("p1", 2.), W.to("off", -4.2), FadeOut(gp), *[FadeOut(q) for q in o], run_time=.6); gp = label("2 points", self.mid(W), -.32, 60, GOLD, "BOLD"); self.play(FadeIn(gp), run_time=.15); o = [bartext("1", "l", W, 66), bartext("4", "r", W, 66)]; self.on("d2", "4", 0, d=-.1); self.play(*[FadeIn(q) for q in o], run_time=.25)
        self.on("d2", "exactly", d=-.2); vs = [bartext("3 people", "l", W, 35), bartext("12 people", "r", W, 60)]; self.play(*[FadeOut(q) for q in o], *[FadeIn(q) for q in vs], C.to("l0", 1.), run_time=.35); self.play(C.to("l0", 0.), C.to("l1", 1.), W.to("ring", 1.), run_time=.35); self.play(W.to("ring", 0.), C.to("l1", 0.), run_time=.7)
        # ---- e only moves the marks
        self.until(self.T["d3"] - .05); e2 = label("1.39, with e", self.mid(W), -.32, 60, INK, "BOLD"); self.on("d3", "e", d=-.3); self.play(FadeOut(gp), run_time=.15); self.play(FadeIn(e2), run_time=.25); self.on("d3", "doubling", d=-.4); gp = label("2, by doubling", self.mid(W), -.32, 60, GOLD, "BOLD"); self.play(FadeOut(e2), run_time=.15); self.play(FadeIn(gp), run_time=.25)
        # ---- where on the wire?
        self.until(self.T["e1"] - .05); M = W.marks(range(-9, 13), zero=W["off"]); W.v["ma"].set_value(0.); self.add(M); self.play(*[FadeOut(m) for m in (gp, il, *vs)], W.to("bar", 0.), W.to("br", 0.), C.to("dim", 1.), run_time=.35); self.on("e1", "zero", d=-.4); self.play(W.to("ma", 1.), W.to("l0", 1.), run_time=.35)
        me = label("mine", -6.35, W["y"] + .28, 33, GOLD, "BOLD"); self.on("e1", "2", d=-.2); self.play(FadeIn(me), W.to("l0", 0.), W.to("l1", 1.), run_time=.25)
        self.on("e1", "somebody", d=-.2); W2 = Wire((0., 2.), u=4.2, off=W["off"], y=-1.95, z=-4, len=0., v0=0., v1=0., k0=0., k1=0.); M2 = W2.marks(range(-3, 4), zero=W2["off"], fmt=lambda n: str(100 + n)); W2.v["ma"].set_value(0.); self.add(W2, M2); th = label("theirs", -6.3, -1.67, 33, GOLD, "BOLD"); self.play(C.to("a", 0.), run_time=.25); self.remove(C); self.play(W2.to("len", 1.), W2.to("v0", 1.), W2.to("v1", 1.), W2.to("ma", 1.), W.to("l1", 0.), FadeIn(th), run_time=.6)
        q = label("who is right?", 0, -.75, 60, GOLD, "BOLD"); self.on("e1", "right", d=-.3); self.play(FadeIn(q), run_time=.3); self.wait(.5)
        for w in (W, W2): self.play(w.to("ring", .8), w.to("l0", 1.), w.to("l1", 1.), run_time=.2); self.play(w.to("ring", 0.), w.to("l0", 0.), w.to("l1", 0.), run_time=.7)
        # ---- the camera draws back, and the whole wire slides past a bar that stands still
        self.until(self.T["f1"] - .2); C = Crowd(a=0., go=15., y=-3.45); self.add(C); W.set(by=-1.35); il = tag(); o = [bartext("1", "l", W, 66), bartext("4", "r", W, 66)]
        self.play(*[FadeOut(m) for m in (q, me, th)], W2.to("a", 0.), W.to("u", 2.5), W.to("off", -2.5), W.to("mo", -2.5), W.to("Z", .92), W.to("y", 1.55), C.to("a", 1.), FadeIn(il), run_time=.45); self.remove(W2, M2)
        self.play(W.to("bar", 1.), *[FadeIn(x) for x in o], run_time=.35); base = W["off"]
        for d, s in ((-2.3, .85), (2.3, 1.2), (-1.6, .95)): self.play(W.to("off", base + d), run_time=s)
        self.on("f1", "vote", d=-.2); self.play(W.to("off", base), W.to("mo", base - 6 * W["u"]), run_time=1.3); self.on("f1", "2", d=-.45); C.cast(W, 8, 1); C.cast(W, 7, 0, .12); self.wait(.6); self.on("f1", "gap", d=-.2); W.set(bdy=-.95); on = label("only the gap counts", self.mid(W), -.32, 60, GOLD, "BOLD"); self.play(W.to("ma", 0.), W.to("br", 1.), run_time=.35); self.play(FadeIn(on), W.to("ring", .6), run_time=.3); self.play(W.to("ring", 0.), run_time=.6)
        # ---- one bead alone, then the generous calculator
        self.until(self.T["f2"] - .05); self.play(*[FadeOut(x) for x in (*o, on, il)], FadeOut(fs), W.to("bar", 0.), W.to("br", 0.), W.to("v0", 0.), W.to("k0", 0.), C.to("a", 0.), W.to("Z", 1.7), W.to("cx", W.world(1)), W.to("y", -.4), run_time=.6); self.remove(C); al = label("2 … or 102?", 0, -3.25, 96, INK, "BOLD"); self.on("f2", "nothing", d=-.5); self.play(FadeIn(al), run_time=.3)
        self.on("f2", "generous", d=-.4); G = Painted(lambda m, c, v: calculator(c, -3.6, 0, 6.2, .55 + .3 * np.sin(4 * m.time), v["a"]), a=0., z=-2); self.add(G); self.play(FadeOut(al), FadeOut(fl), W.to("a", 0.), G.to("a", 1.), run_time=.45); tn = label("+10", 2.9, .4, 210, WRONG, "BOLD"); ev = label("for everybody", 2.9, -1.2, 66, INK, "BOLD"); self.on("f2", "10", d=-.2); self.play(FadeIn(tn, scale=1.2), FadeIn(ev), run_time=.35)
        self.on("f2", "votes", d=-.4); W.set(p0=0., p1=2., off=-4.0, Z=1., cx=0., u=3.0); W.v["mo"].set_value(-3.0); W.v["y"].set_value(1.45); fs, fl = W.flag(0, SHORT, 1.6, 44), W.flag(1, LONG, 1.6, 44); C = Crowd(a=0., go=15., y=-3.45); self.add(C); il = tag(); self.play(G.to("a", 0.), FadeOut(tn), FadeOut(ev), W.to("a", 1.), W.to("v0", 1.), W.to("k0", 1.), FadeIn(fs), FadeIn(fl), W.to("bar", 1.), C.to("a", 1.), FadeIn(il), run_time=.45); o = [bartext("1", "l", W, 66), bartext("4", "r", W, 66)]
        p10 = label("+10?", -5.2, -.42, 62, WRONG, "BOLD"); self.play(*[FadeIn(x) for x in o], FadeIn(p10), run_time=.25); self.play(W.to("off", -1.8), p10.animate.shift(RIGHT * 2.2), run_time=1.0); self.finish(END)
    def mid(self, W): return (W.x(0) + W.x(1)) / 2
