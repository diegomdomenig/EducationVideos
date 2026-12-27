"""7.2, scene 3: up the hill at ten, down at thirty. The same forty percent, the same forty tries, and the vote goes the other way."""
from kit import *

T = dict(a1=0.5, b1=14.7, c1=26.8, d1=31.5, e1=41.8, f1=50.1)
END = 59.2
MUSIC = [(0, .5), (12, .15), (17, .4), (26, .1), (31, .6), (45, .5), (58, .3)]
UP, DOWN_, TOP = -6.2, 6.2, -.05
def trip(u):
    """Where the rider is after the share u of the time: three quarters of it go into the climb."""
    u = u % 1.; return UP + (TOP - UP) * u / .75 if u < .75 else TOP + (DOWN_ - TOP) * (u - .75) / .25
def land(m, c, v): night(c, m.time, v["a"], v["dy"]); rider(c, trip(v["u"]), v["dy"], .95, v["a"] * max(0., 1 + 1.5 * v["dy"]), m.time * (1 if v["u"] % 1 < .75 else 3))
G = grid(40, 10, 1.32, .72, 1.16, .56, y=2.1, seed=7); LAGS = np.arange(40) / 40 * 2.2; XH = [-3.3, 3.3]; HH, YH = .245, -2.95
def under(m, c, v): pass
def hours(m, c, v):
    """Four hours side by side: three to climb thirty kilometres, one to come back down."""
    a = v["a"]
    if a < .01: return
    for i in range(4):
        x = -4.95 + 3.3 * i; q = float(np.clip(v["h"] - i, 0, 1)); down = i == 3; g = sm(0, 1, (v["h"] + .12 - i) * 6)
        if g < .01: continue
        box(c, x, .55, 3.06, 3.5, .14, "#1B2130", a * g, GOLD if down else SOFT, .045); cx, cy = x, 1.15; ink(c, "#39405A", a * g); c.set_line_width(.10); c.new_sub_path(); c.arc(cx, cy, .72, 0, 7); c.stroke(); ink(c, INK, a * g); c.move_to(cx, cy); c.arc_negative(cx, cy, .62, np.pi / 2, np.pi / 2 - 2 * np.pi * q); c.close_path(); c.set_source_rgba(1, 1, 1, .30 * a * g); c.fill(); an = np.pi / 2 - 2 * np.pi * q; stroke(c, [(cx, cy), (cx + .6 * np.cos(an), cy + .6 * np.sin(an))], .07, INK, a * g)
    n = v["h"]; x0, x1 = -6.48, 6.48; stroke(c, [(x0, -2.05), (x1, -2.05)], .22, "#39405A", a); km = min(n, 3) * 10 + max(0, n - 3) * 30; X = x0 + (x1 - x0) * km / 60; stroke(c, [(x0, -2.05), (X, -2.05)], .22, INK, a); glow(c, X, -2.05, .8, GOLD, .9 * a); disc(c, X, -2.05, .2, "#FFFBEA", a); [stroke(c, [(x0 + (x1 - x0) * k / 6, -2.3), (x0 + (x1 - x0) * k / 6, -1.8)], .04, BG, a) for k in range(1, 6)]
r2 = np.random.default_rng(3); WAY = []
for i in range(40):
    bad = KH[i]; y = r2.uniform(-1.5, 1.5); WAY.append((bad, PchipInterpolator([-7.3, -3.2, -.6, 2.2, 4.4, 5.2], [.5 + y, .5 + y * 1.3, .5 + y * (.12 if bad else 1.0), *((-1.4, -2.1, -2.2) if bad else (2.0 + .25 * y, 2.35, 2.4))])))
def ways(m, c, v):
    for i, (bad, f) in enumerate(WAY):
        hi = -7.3 + 12.5 * float(np.clip(v["go"] * 1.6 - .6 * ((i * 17) % 40) / 40, 0, 1))
        if hi > -7.1: stroke(c, [(x, f(x)) for x in np.linspace(-7.3, hi, 70)], .045, "#D9465A" if bad else GOLD, .75 * v["a"]); (hi < 5.19) and disc(c, hi, f(hi), .11, "#FFFBEA", v["a"])
    if v["trap"] > .01: glow(c, -.6, .5, 1.1, WRONG, .8 * v["trap"] * v["a"]); ink(c, WRONG, v["trap"] * v["a"]); c.set_line_width(.08); c.new_sub_path(); c.arc(-.6, .5, .55 + .05 * np.sin(4 * m.time), 0, 7); c.stroke()
def once(m, c, v):
    for x, p, col in ((-3.2, .40, INK), (3.2, .1021, WRONG)): box(c, x, -.1, 2.9, 5.0, .1, "#1D2230", v["a"], EDGE, .03); bar(c, x, -2.6, 2.7, 5.0 * p * 2 * v["g"], col, v["a"])


class Hill(VoiceScene):
    T, sid = T, "s03_hill"
    def construct(self):
        N = Painted(land, z=0, a=0., dy=0., u=0.); self.add(N); self.play(N.to("a", 1.), N.to("u", .02, rate_func=linear), run_time=.4)
        t10, t30 = label("10 km/h", -4.6, 1.75, 72, INK, "BOLD"), label("30 km/h", 4.6, 1.75, 72, INK, "BOLD"); self.play(N.to("u", .22, rate_func=linear), run_time=self.left("a1", "you", 1, d=-.2)); self.play(N.to("u", .74, rate_func=linear), Succession(Wait(1.3), FadeIn(t10, run_time=.4)), run_time=self.left("a1", "come", d=-.1)); self.play(N.to("u", 1.0, rate_func=linear), Succession(Wait(.9), FadeIn(t30, run_time=.4)), run_time=1.7); self.remove(t10, t30); self.add(t10, t30)
        self.on("a1", "average", d=-.3); q = label("average speed = ?", 0, 2.95, 66, GOLD, "BOLD"); N.v["u"].set_value(0.); self.play(FadeIn(q), N.to("u", .06, rate_func=linear), run_time=.4); self.play(N.to("u", .999, rate_func=linear), run_time=self.T["b1"] - .3 - self.renderer.time); self.on("b1", d=-.25)
        S = Slips(NH, GH, G + np.array([0, 6, 0, 0, 0]), z=2, sway=1.); self.add(S); tg = tag(); B = Painted(lambda m, c, v: (box(c, 0, -.05, 12.6, .9, .1, "#2A2F3D", v["a"]), rect(c, -6.3, -.5, 12.6 * v["p"], .9, INK, v["a"])), z=1, a=0., p=0.); self.add(B)
        self.play(N.to("dy", -2.4), FadeOut(t10), FadeOut(t30), FadeOut(q), B.to("a", 1.), FadeIn(tg), run_time=.8); self.on("b1", "40", d=-.2); self.play(B.to("p", .4), run_time=.8); p = label("40% right", -3.75, -.23, 48, PENCIL, "BOLD").set_z_index(4); self.go(FadeIn(p), t=.3); self.on("b1", "40", 1, d=-.4); BL = Slips([""] * 40, GH, G + np.array([0, 6, 0, 0, 0]), z=2, sway=1.); self.remove(S); self.add(BL); self.play(BL.move(G, "fall", LAGS * .3), run_time=1.); self.on("b1", "vote", d=-.2); self.play(BL.to("sway", 2.4), run_time=.5)
        self.until(self.T["c1"] - 2.9); goal = stack(KH, XH, YH, 3.4, HH); S = Slips(NH, GH, BL.where(), z=2); self.remove(BL); self.add(S); self.play(FadeOut(B), FadeOut(p), N.to("a", .0), run_time=.35); self.remove(N, B); names = VGroup(*[label(s, x, YH - .72, 64, INK, "BOLD") for s, x in zip(HILL, XH)]); self.play(S.move(goal, "fall", LAGS), FadeIn(names), run_time=2.2); self.on("c1", "20", d=-.1); S.keep = np.array([k == 1 for k in KH]); self.play(S.to("lit", .5), run_time=.4); self.on("c1", "both", d=-.15); X = Painted(lambda m, c, v: cross(c, 6.0, -.1, .62, v["a"], .16), z=4, a=0.); self.add(X); self.play(S.to("turn", 1.), S.to("lit", 0.), X.to("a", 1.), run_time=.5); self.on("d1", d=-.45)
        H = Painted(hours, z=0, a=0., h=0.); self.add(H); km = label("30 km up, 30 km back", 0, 3.05, 64, INK, "BOLD"); self.play(*[FadeOut(m) for m in (S, names, X, tg)], H.to("a", 1.), FadeIn(km), run_time=.5); self.remove(S, X); self.on("d1", "3", d=-.2); sp = VGroup(*[label(s, -4.95 + 3.3 * i, -.88, 44, INK if i < 3 else GOLD, "BOLD") for i, s in enumerate(("10 km", "10 km", "10 km", "30 km"))]); self.play(H.to("h", 3., rate_func=linear), LaggedStart(*[FadeIn(s) for s in sp[:3]], lag_ratio=.9), run_time=1.6); self.on("d1", "only", d=-.2); self.play(H.to("h", 4., rate_func=linear), FadeIn(sp[3]), run_time=.8); self.on("d1", "60", d=-.2); r = label("60 km in 4 hours", -2.4, -3.35, 62, INK, "BOLD"); self.go(FadeIn(r), t=.35); self.on("d1", "15", d=-.2); r15 = label("= 15 km/h", 3.9, -3.35, 72, GOLD, "BOLD"); self.go(FadeIn(r15, scale=1.1), t=.35); self.on("e1", d=-.25)
        W = Painted(ways, z=0, a=1., go=0., trap=0.); self.add(W, tag()); e = VGroup(label("15", 6.1, 2.18, 76, GOLD, "BOLD"), label("20", 6.1, -2.45, 76, REDDISH, "BOLD")); self.play(*[FadeOut(m) for m in (H, km, sp, r, r15)], FadeIn(e), W.to("go", .15, rate_func=linear), run_time=.45); self.remove(H); self.play(W.to("go", 1., rate_func=linear), W.to("trap", 1.), run_time=1.7); tr = plate("the same slip", -.6, -1.0, 40, REDDISH, WRONG); self.go(FadeIn(tr), t=.3); self.on("e1", "all", d=-.3)
        S = Slips(NH, GH, [[5.2, -2.2 if k else 2.4, 3.4, .92 * HH, 0] for k in KH], z=2, turn=1.); self.add(S); self.play(FadeOut(W), FadeOut(e), FadeOut(tr), S.move(goal, "arc", np.arange(40) / 40), run_time=1.1); self.remove(W); cnt = VGroup(label("16", XH[0], YH + 16 * HH + .16, 72, GOLD, "BOLD"), label("24", XH[1], YH + 24 * HH + .10, 72, REDDISH, "BOLD")); self.go(FadeIn(names), t=.2); self.on("e1", "land", d=-.1); self.go(FadeIn(cnt[1]), t=.3); self.on("e1", "16", d=-.2); self.go(FadeIn(cnt[0]), t=.3); self.on("f1", d=-.2)
        D = VOTES["hill"]; U = Painted(lambda m, c, v: wall(c, D["wall"], D["won"], v["grow"], v["tint"], 0, .12, a=v["a"]), z=0, a=0., grow=0., tint=0.); self.add(U); self.play(*[FadeOut(m) for m in (S, names, cnt)], U.to("a", 1.), run_time=.5); self.remove(S); self.play(U.to("grow", 1., rate_func=linear), run_time=self.left("f1", "right", d=-.2)); self.play(U.to("tint", 1., rate_func=linear), run_time=1.5); self.on("f1", "so", d=-.25)
        O = Painted(once, z=0, a=0., g=0.); self.add(O); la = VGroup(label("ask once", -3.2, 2.85, 60, INK, "BOLD"), label("vote of forty", 3.2, 2.85, 60, INK, "BOLD")); self.play(FadeOut(U), O.to("a", 1.), FadeIn(la), run_time=.4); self.play(O.to("g", 1.), run_time=.8); pc = VGroup(label("40%", -3.2, 1.62, 78, INK, "BOLD"), label("10%", 3.2, -1.35, 78, REDDISH, "BOLD")); self.go(FadeIn(pc), t=.3); self.finish(END)
