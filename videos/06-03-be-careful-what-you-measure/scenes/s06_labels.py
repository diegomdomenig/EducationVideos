"""6.3, scene 6: better labels, a lamp that moves, bigger judges, and the leash."""
from kit import *

T = dict(a1=0.4, b1=13.7, c1=22.8, c2=32.2, d1=42.5, d2=52.9, e1=63.3)
END = 70.5
MUSIC = [(0, .3), (13, .4), (23, .3), (32, .5), (42, .5), (62, .3), (70, .3)]
r_ = np.random.default_rng(6); DX = np.linspace(-6.3, -1.0, 12); WAVE = lambda x: .95 * np.sin(1.05 * (x + 6.6)) + .25; DY = WAVE(DX) + r_.normal(0, .16, 12); FIT = lambda x: np.interp(x, _X, _F)
from scipy.interpolate import CubicSpline
_X = np.linspace(-6.3, -1.0, 400); _F = np.clip(CubicSpline(DX, DY)(_X) + 1.35 * np.sin((_X + 6.3) / (DX[1] - DX[0]) * np.pi) * (.7 + .3 * np.sin(2 * _X)), -1.75, 2.35); NX = DX[:-1] + (DX[1] - DX[0]) * .5
def yard(m, c, v):
    """Left: a curve that knows its dots by heart, and fresh dots. Right: a judge that stamps everything."""
    t = m.time; k = v["mid"]; c.save(); c.translate(3.65 * k, -.45 * k); c.translate(-3.65, 0); c.scale(1 + .28 * k, 1 + .28 * k); c.translate(3.65, 0); stroke(c, list(zip(_X, _F)), .20, GOLD, .16); stroke(c, list(zip(_X, _F)), .07, GOLD); [disc(c, x, y, .11, INK) for x, y in zip(DX, DY)]
    for i, x in enumerate(NX):
        f = float(np.clip(v["fresh"] * 11 - i, 0, 1))
        if f > .01: y = WAVE(x); stroke(c, [(x, y), (x, y + (FIT(x) - y) * f)], .07, WRONG); disc(c, x, y + 1.6 * (1 - f) ** 2, .13, SOFT)
    c.restore(); a = v["right"]
    if a > .01:
        stroke(c, [(0, -3.2), (0, 2.4)], .03, EDGE, a); judge(c, 5.1, .1, 3.6, t, 1., a)
        for i in range(5): f = ((t * .30 + i / 5) % 1); x = .9 + 5.0 * f; y = -2.35; al = a * min(1, 7 * f, 7 * (1 - f)); box(c, x, y, .85, .62, .06, "#CFC8B8", al); [rect(c, x - .30, y + .08 - .18 * j, .6 if j == 0 else .35, .06, "#5B5A58", al) for j in range(2)]; f > .55 and coin(c, x, y + .72 + .8 * max(0, .68 - f) * 4, .26, al)
def votes(m, c, v):
    t = m.time; judge(c, -4.3, -.35, 5.0, t, 1., 1.); judge(c, 4.7, -.95, 3.4, t, 1. - v["astray"], 1.)
    for i in range(7):
        f = (t * .33 + i / 7) % 1; q = mixed(V2(-2.0, -.4), V2(3.0, -.9), f) + V2(0, 1.3 * np.sin(np.pi * f)); a = min(1, 6 * f, 6 * (1 - f)); glow(c, *q, .62, INK, .3 * a); disc(c, *q, .33, "#262C3B", a); tick(c, q[0], q[1], .17, a, .075, INK)
    if v["astray"] > .01: cross(c, 4.7, -.95, 1.05 * v["astray"], v["astray"], .26)


PANES = [Frame(x, -1.95, 3.75, 4.3) for x in (-6.35, -1.95, 2.45)]; KEYS = ("3M", "85M", "3B")
def three(m, c, v):
    for i, (F, k) in enumerate(zip(PANES, KEYS)):
        a = v[f"a{i}"]
        if a < .01: continue
        axes(c, F, a); X = F.x0 + F.w * v[f"r{i}"]
        for lo, hi, red in ((F.x0 - 1, X, 1.), (X, F.x0 + F.w + 1, 0.)): c.save(); c.rectangle(lo, -5, hi - lo, 10); c.clip(); two(c, F, k, min(1, v[f"u{i}"]), min(1, v[f"u{i}"]), a, red, m.time, .085, v[f"u{i}"] < .99); c.restore()
        if v[f"p{i}"] > .01: d, y = PEAKS[k]; q = F.xy(np.sqrt(d), y); stroke(c, [q, (q[0], F.y0)], .04, INK, .6 * v[f"p{i}"]); glow(c, *q, .7, INK, .8 * v[f"p{i}"]); disc(c, *q, .15, INK, v[f"p{i}"])
        if v["off"] > .01: g = curve(F, k + " judge", 1.)[-1]; arrow(c, g, g + V2(.25, .75) * v["off"], .09, GOLD, a * v["off"], .28)
BIG = Frame(-5.6, -2.6, 11.4, 5.6)
def leash(m, c, v):
    axes(c, BIG); two(c, BIG, "85M", 0., 1., 1., 0., m.time, .12, False); W_ = curve(BIG, "85M true", 1., 400); s = v["stop"]; i = int(np.clip(s, 0, 1) * 399); q = W_[i]; o = BIG.xy(0, 0); stroke(c, W_[:i + 1], .20, ROPE, .9); glow(c, *q, .8, INK, .9); disc(c, *q, .2, INK); d = q - o; X = [o + d * u - V2(0, .9 * 4 * u * (1 - u) * .45) for u in np.linspace(0, 1, 40)]; stroke(c, X, .16, "#8D6E3A", v["cord"]); stroke(c, X, .10, ROPE, v["cord"]); disc(c, *o, .16, ROPE, v["cord"])


class Labels(VoiceScene):
    T, sid = T, "s06_labels"
    def construct(self):
        Y = Painted(yard, fresh=0., right=0., mid=1.); of = label("overfitting", 0, 2.95, 54, INK, "BOLD"); self.play(FadeIn(Y), FadeIn(of), run_time=.4); self.on("a1", "fresh", d=-.3); lf = label("fresh examples show it", 0, -3.15, 40, REDDISH, "BOLD"); self.play(Y.to("fresh", 1., rate_func=linear), FadeIn(lf), run_time=1.7)
        self.on("a1", "here", d=-.2); rt = label("this time", 3.4, 2.95, 54, GOLD, "BOLD"); self.play(Y.to("mid", 0.), Y.to("right", 1.), of.animate.move_to([-3.65, 3.1, 0]), lf.animate.set_x(-3.65), FadeIn(rt), run_time=.7); self.on("a1", "all", d=-.3); al = label("all looks well", 3.4, -3.35, 42, GOLD, "BOLD"); self.go(FadeIn(al), t=.4); self.on("b1", d=-.25)
        # ---- perfect labels
        J = Painted(votes, astray=0.); hd = label("Better labels?", 0, 3.1, 66, INK, "BOLD"); self.play(*[FadeOut(m) for m in (Y, of, lf, rt, al)], FadeIn(J), FadeIn(hd), run_time=.45); self.remove(Y); self.on("b1", "perfect", d=-.3); pf = label("already perfect", .35, -2.35, 44, INK, "BOLD"); n1, n2 = label("decides what’s true", -4.3, -3.45, 40, SOFT), label("small judge", 4.7, -3.45, 40, GOLD); self.play(FadeIn(pf), FadeIn(n1), FadeIn(n2), run_time=.4); self.on("b1", "astray", d=-.2); self.play(J.to("astray", 1.), run_time=.4); self.on("c1", d=-.3)
        # ---- where you ask
        H = Hill(day=.22, lamp=1., gold=1., man=1., walk=1., red=.75, size=1.02, px=.15, tip=33., tall=.74, up=-.95); H.path = PATH["judge"]; tg = tag(); self.play(*[FadeOut(m) for m in (J, hd, pf, n1, n2)], FadeIn(H), FadeIn(tg), run_time=.5); self.remove(J)
        self.on("c1", "100", d=-.3); H.more = "votes_old"; p1 = plate("+ 100 votes, old patch", 3.6, -3.35, 40); self.play(H.to("votes2", 1.), FadeIn(p1), run_time=1.2); self.play(H.to("toold", 1.), H.to("man", 0.), H.to("trail", 0.), run_time=.7); H.path = PATH["old"]; H.set(walk=0., trail=1.); self.play(H.to("man", 1.), run_time=.25); self.play(H.to("walk", .80, rate_func=linear), run_time=self.left("c1", "still", d=.2, least=2.2)); p2 = plate("about half the time: still lost", 3.0, -3.35, 40, REDDISH, WRONG); self.play(FadeOut(p1), FadeIn(p2), run_time=.4); self.on("c2", d=-.1)
        self.play(H.to("toold", 0.), H.to("votes2", 0.), H.to("man", 0.), H.to("trail", 0.), FadeOut(p2), run_time=.5); H.path = PATH["judge"]; H.more = "votes_new"; H.set(walk=1.); self.play(H.to("man", 1.), H.to("trail", 1.), H.to("lx", SUMMIT[0]), H.to("ly", SUMMIT[1]), run_time=self.left("c2", "ask", d=-.1, least=1.5)); p3 = plate("+ 100 votes, out here", -3.4, 3.42, 40, GOLD, GOLD); self.play(H.to("votes2", 1.), FadeIn(p3), run_time=1.3)
        self.play(H.to("tonew", 1.), H.to("trail", 0.), run_time=.9); H.path = PATH["new"]; H.set(walk=0., trail=1.); self.play(H.to("walk", 1., rate_func=linear), H.to("lamp", .5), H.to("day", .6), run_time=self.left("c2", "real", d=.5, least=1.5)); p4 = plate("back on the real hill", -3.4, 3.42, 40, INK); self.play(FadeOut(p3), FadeIn(p4), run_time=.4); self.on("c2", "asking", d=-.4); ka = label("keep asking", 3.7, 2.4, 60, GOLD, "BOLD").set_z_index(9); self.play(FadeIn(ka), H.to("votes2", 0.), H.to("lamp", 1.), H.to("lx", -1.0), H.to("ly", 0.), run_time=.9); self.on("d1", d=-.25)
        # ---- bigger judges
        Q = Painted(three, off=0., **{f"{k}{i}": 0. for k in "aupr" for i in range(3)}); nm = [label(s, F.x0 + F.w / 2, -2.75, 48, INK, "BOLD") for s, F in zip(("3 million", "85 million", "3 billion"), PANES)]; sub = label("how big the judge is", 0, -3.45, 38, SOFT); src = source("Gao et al. 2022, Fig. 1b"); Q.set(a0=1., u0=1., a1=.3, a2=.3); self.play(*[FadeOut(m) for m in (H, tg, p4, ka)], FadeIn(Q), FadeIn(nm[0]), FadeIn(sub), FadeIn(src), run_time=.5); self.remove(H); self.play(Q.to("p0", 1.), run_time=.3)
        self.on("d1", "30", d=-.3); self.play(Q.to("a1", 1.), FadeIn(nm[1]), run_time=.35); self.play(Q.to("u1", 1., rate_func=linear), run_time=1.3); self.play(Q.to("p1", 1.), run_time=.3); self.on("d1", "times", 1, d=-.5); self.play(Q.to("a2", 1.), FadeIn(nm[2]), run_time=.35); self.play(Q.to("u2", 1., rate_func=linear), run_time=1.3); self.play(Q.to("p2", 1.), run_time=.3)
        self.on("d2", "run", d=-.3); self.play(Q.to("off", 1.), run_time=.5); of2 = label("the judge’s score: off the chart", 0, 3.35, 48, GOLD, "BOLD"); self.go(FadeIn(of2), t=.35); self.on("d2", "chart", d=-.1)
        for i in range(3): self.play(Q.to(f"r{i}", 1., rate_func=linear), run_time=1.2)
        self.on("d2", "turn", d=-.2); self.play(*[Q.v[f"p{i}"].animate(rate_func=there_and_back).set_value(.2) for i in range(3)], run_time=1.); self.on("e1", d=-.5)
        # ---- the leash
        L = Painted(leash, stop=.18, cord=1.); hl = label("the leash: where it stops", 0, 3.3, 54, ROPE, "BOLD"); tl = label("true score", 3.4, .95, 44, INK); sk = tag("a sketch"); self.play(*[FadeOut(m) for m in (Q, *nm, sub, of2, src)], run_time=.4); self.remove(Q); self.play(FadeIn(L), FadeIn(hl), FadeIn(tl), FadeIn(sk), run_time=.5); self.play(L.to("stop", .33), run_time=1.); self.on("e1", "stop", d=-.5); self.play(L.to("stop", .15), run_time=.9); self.play(L.to("stop", .24), run_time=.8); self.finish(END)
