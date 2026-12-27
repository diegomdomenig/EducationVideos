"""7.7, scene 7: a little world of machines. What a model can do with five in a row before and after its practice, as lamps that light up with more tries."""
from kit import *

T = dict(a1=0.5, a2=6.3, a3=14.3, b1=18.8, b2=26.4, c1=31.4, c2=37.8, d1=42.9, e1=50.9, e2=54.6)
END = 62.0
MUSIC = [(0, .4), (18, .5), (32, .7), (44, .4), (52, .7)]


def unsure(m, c, v):
    """Problems it can solve now and then, and one it can't."""
    a = v["a"]
    if a < .01: return
    zo = v["zo"]
    for i in range(6): on = clip01(6 * np.sin(2.2 * m.time + 2.3 * i) - 4.2); x = -5.5 + 2.2 * i; o = a * (1 - .45 * zo); y = mixed(.55, 1.95, zo); sheetlet(c, x, y, 1.55, 2.1, 0, o, 1., .8 * on); bulb(c, x, y - 1.75, .36, on, .22, INK, o)
    if zo > .01: y = -2.05 - 2.5 * (1 - zo); belt(c, -6.8, 6.8, y - .80, m.time, a * zo); chain(c, [-5.75 + 2.05 * i for i in range(5)], y, 1.45, m.time, a * zo, (m.time * .45) % 1); stroke(c, [(3.3, y), (4.2, y)], .16, "#59617A", a * zo); bulb(c, 5.2, y, 1.0, 0., 0., INK, a * zo); ink(c, WRONG, a * zo); c.set_line_width(.08); c.new_sub_path(); c.arc(5.2, y, 1.0, 0, 7); c.stroke()


def world(m, c, v):
    a = v["a"]
    if a < .01: return
    for i in range(25): come = clip01(v["n"] * 25 - i); on = v["teach"] * max(0, np.sin(5 * m.time - .5 * i)) ** 3; x, y = -5.0 + 2.5 * (i % 5), 2.72 - 1.36 * (i // 5); machine(c, x, y - .5 * (1 - come), 1.16, i, a * come, on, 2 * m.time)
def two(m, c, v):
    a = v["a"]
    if a < .01: return
    belt(c, -6.7, 6.7, -1.42, m.time, a); [machine(c, x, 0, 2.75, k, a, v[n], 2.5 * m.time) for x, k, n in ((-2.75, 6, "w1"), (2.75, 11, "w2"))]


def drill(m, c, v):
    a = v["a"]
    if a < .01: return
    u = (m.time * .75) % 1
    for row, (xs, s) in enumerate((((-3.6,), 1.7), ((-4.75, -2.45), 1.7))):
        o = a * v[f"r{row}"]; y = 1.45 - 2.6 * row; belt(c, -6.5, .2, y - .95, m.time, o); chain(c, xs, y, s, m.time, o, u); right = (int(m.time * .75) + row) % 3 != 1; f = clip01(4 * (u - .75)); f *= right; calculator(c, 2.1, y, 1.9, f, o); point(c, 4.6, y, .62 * (1 + .1 * f), o * f); (1 - f) > .5 and o > .1 and (ink(c, EDGE, o), c.set_line_width(.05), c.new_sub_path(), c.arc(4.6, y, .60, 0, 7), c.stroke())
XS5 = [(-2 + i) * 2.62 for i in range(5)]
def five(m, c, v):
    a = v["a"]
    if a < .01: return
    belt(c, -6.8, 6.8, -.92, m.time, a); chain(c, XS5, 0, 1.75, m.time, a, (m.time * .45) % 1 if v["run"] > .5 else -1.)


KS = [2 ** j for j in range(10)] + [1000]; N0, N2 = [round(100 * MACH["base"](k)) for k in KS], [round(100 * MACH["two"](k)) for k in KS]
def growth(m, c, v):
    """One lamp for each percent of the problems solved, for 1, 2, 4 ... tries. The chain above runs, and its lamp flashes."""
    a = v["a"]
    if a < .01: return
    k = v["k"]; X = lambda j: -5.55 + 1.02 * j; u = (m.time * (.6 + .12 * k)) % 1; chain(c, [-3.2 + 1.6 * i for i in range(5)], 3.12, .98, m.time, a, u); hot = u > .82 and (int(m.time * (.6 + .12 * k)) * 7) % 10 < 1 + .8 * k; bulb(c, 5.0, 3.12, .30, float(hot), .05, GOLD, a, .5); stroke(c, [(3.8, 3.12), (4.68, 3.12)], .12, "#59617A", a); stroke(c, [(-6.3, -2.72), (5.6, -2.72)], .05, SOFT, a)
    for j in range(11):
        q = clip01(k - j)
        for s, n, col in ((-1, N0, INK), (1, N2, GOLD)):
            x = X(j) + .23 * s; top = n[j] * q
            for i in range(30):
                y = -2.56 + .162 * i
                if i < top: o = clip01(top - i); glow(c, x, y, .19, col, .35 * a * o); disc(c, x, y, .084, col, a * o)
                elif i == 0 and q > 0: disc(c, x, y, .07, "#343B4E", a)


ROWS = ((2.10, 29, GOLD), (.45, 4, GOLD), (-1.35, 27, GOLD), (-3.0, 3, INK))
def strings(m, c, v):
    a = v["a"]
    if a < .01: return
    for i, (y, n, col) in enumerate(ROWS):
        q = v[f"s{i}"]
        if q < .01: continue
        for j in range(30): x = -6.35 + .385 * j; on = clip01(q * 30 - j) * (j < n); bulb(c, x, y, .15, on, 0., col, a * min(1, 3 * q))
        number(c, f"{min(n, int(q * 30 + .01))}%", 6.0, y, .46, col, a)


def coupling(m, c, v):
    a = v["a"]
    if a < .01: return
    z = v["wide"]; s = 3.1 - 1.35 * z; xs = [-2.6, 2.6] if z < .01 else [mixed(q, w, z) for q, w in zip((-13., -7.8, -2.6, 2.6, 7.8), XS5)]; belt(c, -7.1, 7.1, -.53 * s, m.time, a); chain(c, xs, 0, s, m.time, a, (m.time * .4) % 1, 0, v["link"] * (.75 + .25 * np.sin(3 * m.time)))


class Machines(VoiceScene):
    T, sid = T, "s07_machines"
    def construct(self):
        U_ = Painted(unsure, a=1., zo=0.); self.add(U_); self.play(FadeIn(U_), run_time=.45); self.on("a1", "now", d=-.2); self.play(U_.to("zo", 1.), run_time=.9); self.on("a1", "those", d=-.2); q = label("?", 5.2, -2.42, 96, INK, "BOLD"); self.go(FadeIn(q), t=.3)
        self.on("a2", d=-.1); M = Painted(world, a=1., n=0., teach=0.); self.play(U_.to("a", 0.), FadeOut(q), run_time=.4); self.remove(U_); self.add(M); src = source("Yuan et al. 2025, Section 3"); self.play(M.to("n", 1., rate_func=linear), FadeIn(src), run_time=2.4); self.on("a2", "1", d=-.2); self.play(M.to("teach", .8), run_time=.5); self.on("a3", d=-.6)
        W = Painted(two, a=0., w1=0., w2=0.); self.add(W); il = tag("our example, their machines"); s0 = label("aab", -5.45, .0, 76, INK, "BOLD"); self.play(M.to("a", 0.), FadeOut(src), W.to("a", 1.), FadeIn(s0), FadeIn(il), run_time=.45); self.on("a3", "removes", d=-.2); self.play(s0.animate.shift(RIGHT * 2.0).set_opacity(0), W.to("w1", 1.), run_time=.45); s1 = label("ab", 0, .0, 76, GOLD, "BOLD"); self.play(FadeIn(s1, shift=RIGHT * .7), W.to("w1", 0.), run_time=.45); self.remove(s0)
        self.on("a3", "another", d=-.1); self.play(s1.animate.shift(RIGHT * 2.0).set_opacity(0), W.to("w2", 1.), run_time=.5); s2 = label("«a»«b»", 5.72, .02, 48, GOLD, "BOLD"); self.play(FadeIn(s2, shift=RIGHT * .6), W.to("w2", 0.), run_time=.45); self.remove(s1); self.until(self.T["b1"] - .2)
        M.set(a=0., teach=1., n=1.); self.play(W.to("a", 0.), FadeOut(s2), FadeOut(il), M.to("a", 1.), FadeIn(src), run_time=.5); self.remove(W); self.on("b1", "practiced", d=-.3); R = Painted(drill, a=1., r0=0., r1=0.); self.play(M.to("a", 0.), run_time=.3); self.remove(M); self.add(R); self.play(R.to("r0", 1.), R.to("r1", .22), run_time=.4); self.on("b1", "2", d=-.3); self.play(R.to("r1", 1.), run_time=.4)
        self.on("b2", "5", d=-.7); F = Painted(five, a=0., run=1.); self.add(F); self.play(R.to("a", 0.), F.to("a", 1.), run_time=.5); self.remove(R); self.on("b2", "never", d=-.3); nv = label("machines it had not practised with", 0, 1.75, 44, INK, "BOLD"); self.go(FadeIn(nv)); self.until(self.T["c1"] - .2)
        # ---- the gap
        G = Painted(growth, a=0., k=0.); self.add(G); s2 = source("Yuan et al. 2025, Figure 5, read off"); xt = VGroup(*[label(s, -5.55 + 1.02 * j, -3.14, 28, SOFT) for j, s in ((0, "1"), (3, "8"), (6, "64"), (10, "1,000"))]); xl = label("tries", -5.55 + 1.02 * 8, -3.16, 28, INK, "BOLD"); l1 = VGroup(label("after the practice", -3.8, 1.75, 46, GOLD, "BOLD"), label("before it", -4.85, 1.02, 46, INK, "BOLD")); l1[0].align_to([-6.4, 0, 0], LEFT); l1[1].align_to(l1[0], LEFT); l2 = label("one lamp: 1% solved", -4.0, .30, 38, SOFT); l2.align_to(l1[0], LEFT)
        self.play(F.to("a", 0.), FadeOut(nv), FadeOut(src), G.to("a", 1.), FadeIn(s2), FadeIn(xt), FadeIn(xl), FadeIn(l1), FadeIn(l2), run_time=.5); self.remove(F); self.play(G.to("k", 5., rate_func=linear), run_time=self.left("c1", "but")); self.play(G.to("k", 11., rate_func=linear), run_time=self.left("c2", "3", d=-.1)); a1 = label("3%", 6.2, -2.35, 48, INK, "BOLD"); self.go(FadeIn(a1), t=.3); self.on("c2", "29", d=-.2); a2 = label("29%", 6.2, 1.78, 48, GOLD, "BOLD"); self.go(FadeIn(a2), t=.3)
        # ---- what didn't work
        self.on("d1", d=-.15); S = Painted(strings, a=1., s0=0., s1=0., s2=0., s3=0.); h = [VGroup(*[label(t, 0, 0, 42, c_, "BOLD").align_to([-6.5, 0, 0], LEFT).shift(UP * y)]) for t, c_, y in (("five in a row, practised with one and two", INK, 2.55), ("five in a row, practised with one only", INK, .90), ("three in a row, paid for right answers", INK, -.90), ("three in a row, copied correct solutions", INK, -2.55))]
        self.play(G.to("a", 0.), *[FadeOut(x) for x in (xt, xl, l1, l2, a1, a2, s2)], run_time=.35); self.remove(G); self.add(S); s3 = source("Yuan et al. 2025, Figure 5 and Section 4.2"); self.play(S.to("s0", 1.), FadeIn(h[0]), FadeIn(s3), run_time=.7); self.on("d1", "alone", d=-.3); self.play(S.to("s1", 1.), FadeIn(h[1]), run_time=.8); self.on("d1", "copying", d=-.6); self.play(S.to("s2", 1.), FadeIn(h[2]), run_time=.7); self.on("d1", "same", d=-.2); self.play(S.to("s3", 1.), FadeIn(h[3]), run_time=.9)
        # ---- the coupling
        self.on("e1", d=-.15); C = Painted(coupling, a=0., link=0., wide=0.); self.add(C); self.play(S.to("a", 0.), *[FadeOut(x) for x in (*h, s3)], C.to("a", 1.), run_time=.5); self.remove(S); self.on("e2", "putting", d=-.4); self.play(C.to("link", 1.), run_time=.6); self.on("e2", "things", d=.4); self.play(C.to("wide", 1.), run_time=1.6); self.on("e2", "call", d=-.2); w = label("learning", 0, 1.85, 84, GOLD, "BOLD"); self.go(FadeIn(w)); self.finish(END)
