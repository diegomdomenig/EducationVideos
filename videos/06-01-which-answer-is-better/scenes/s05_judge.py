"""6.1, scene 5: seventy percent, and why even a perfect judge stops at eighty. Stiennon et al. 2020, Table 21."""
from kit import *

T = dict(a1=0.5, a2=10.3, b1=17.9, b2=26.8, c1=32.0, d1=45.2)
END = 59.0
MUSIC = [(0, .5), (10, .5), (16, .15), (19, .6), (33, .5), (45, .7), (58, .4)]
_r = np.random.default_rng(6); SIDE = _r.integers(0, 2, (60, 40)); LEN = _r.uniform(.5, 1, (60, 40, 2, 4))


def pages(m, c, v):
    """A river of pairs of summaries. One page of each pair lights up."""
    s = v["s"]; pw, ph = 1.30 * s, 1.55 * s; dx, dy = 3.35 * s, 2.05 * s; nx, ny = int(14.8 / dx) + 2, int(8.4 / dy) + 2; sh = m.time * v["speed"]
    for i in range(ny):
        for j in range(-1, nx):
            q = int(np.floor(sh / dx)); x = -7.4 + (j + .5) * dx + sh % dx; y = 4.1 - (i + .4) * dy; a, b = i % 60, (j - q) % 40; lit = float(np.clip((x + 5.5) / 1.2, 0, 1))
            for k in (0, 1):
                cx = x + (k - .5) * 1.42 * s; won = SIDE[a, b] == k; col = rgb("#2A3040") * (1 - lit * won) + rgb(PAPER) * lit * won; rect(c, cx - pw / 2, y - ph / 2, pw, ph, col, v["a"])
                if s > .4: [rect(c, cx - pw * .4, y + ph * (.28 - .19 * l), pw * .8 * LEN[a, b, k, l], ph * .07, "#7A7566" if won and lit > .5 else "#4A5268", v["a"]) for l in range(4)]
    if v["a"] > .5: pass


def walls(m, c, v):
    wall(c, v["x"], -.45, 5.9, 5.0, v["n"], v["a"], miss=v["miss"], own=v["own"]); wall(c, 3.55, -.45, 5.9, 5.0, v["n2"], v["a2"], color="#DCE3F1", miss=v["miss"], edge=SOFT)
    if v["coin"] > .01:
        w = abs(np.cos(5 * m.time)) * v["still"] + (1 - v["still"]); a = v["coin"]; c.save(); c.translate(3.6, .3); c.scale(max(w, .05), 1); glow(c, 0, 0, 2.4, GOLD, .35 * a); disc(c, 0, 0, 1.5, GOLD, a); ink(c, "#A08A2C", a); c.set_line_width(.09); c.arc(0, 0, 1.2, 0, 7); c.stroke(); c.restore()


def crowd(m, c, v):
    """The fifteen voters under the two answers. step: the three who chose the short one come forward."""
    a = v["a"]
    for k in range(12): person(c, .72 + 1.02 * (k % 6), -1.55 - 1.5 * (k // 6) + .03 * np.sin(3 * m.time + k), 1.28, INK, a * (1 - .72 * v["step"]), light=v["lit"] * (1 - v["step"]))
    for k in range(3): h = 1.28 + 1.15 * v["step"]; person(c, -4.75 + 1.3 * k + (k - 1) * .45 * v["step"], -2.3 - .75 * v["step"] + .03 * np.sin(3 * m.time + 5 * k), h, rgb(INK) * (1 - v["step"]) + rgb(GOLD) * v["step"], a, light=v["step"])


class Judge(VoiceScene):
    T, sid = T, "s05_judge"
    def construct(self):
        P = Painted(pages, a=0., s=1.0, speed=.8); self.add(P); src = source("Stiennon et al. 2020"); self.play(P.to("a", 1.), FadeIn(src), run_time=.45); self.on("a1", "almost", d=-.8); self.play(P.to("s", .34), run_time=2.0); n = plate("64,832 comparisons", 0, .2, 84, GOLD, GOLD); self.on("a1", "comparisons", d=-.4); self.play(FadeIn(n, scale=.9), run_time=.4)
        self.until(self.T["a1"] + 6.6); X = Painted(walls, a=0., a2=0., n=0., n2=0., x=-3.55, miss=0., own=0., coin=0., still=1.); self.add(X); h1 = label("judge and person agree", -3.55, 2.4, 42, INK, "BOLD"); s2 = source("Stiennon et al. 2020, Table 21"); self.play(FadeOut(n), P.to("a", 0.), X.to("a", 1.), FadeIn(h1), FadeOut(src), FadeIn(s2), run_time=.5); self.remove(P)
        self.play(X.to("n", 70.), run_time=self.left("a2", "70", 0, -.1), rate_func=smooth); n70 = label("70%", 3.55, -.55, 170, GOLD, "BOLD"); self.play(FadeIn(n70, scale=.9), X.to("miss", 1.), run_time=.35); self.on("a2", "flipping", d=-.3); self.play(FadeOut(n70), X.to("coin", 1.), run_time=.3); c5 = label("50%", 3.6, -2.55, 100, GOLD, "BOLD"); self.on("a2", "50", d=-.2); self.play(FadeIn(c5), run_time=.3); self.on("a2", "poor", d=-.2); po = label("a poor judge?", 3.55, 2.5, 54, GOLD, "BOLD"); self.play(FadeIn(po), run_time=.3)
        # ---- two people
        self.until(self.T["b1"] - .1); h2 = label("two people agree", 3.55, 2.4, 42, INK, "BOLD"); self.play(FadeOut(c5), FadeOut(po), X.to("coin", 0.), X.to("a2", 1.), X.to("miss", 0.), FadeIn(h2), run_time=.45); self.play(X.to("n2", 71.), run_time=self.left("b1", "71", 0, 0.)); a, b = plate("70%", -3.55, -.45, 110, GOLD, GOLD), plate("71%", 3.55, -.45, 110, GOLD, GOLD); self.play(FadeIn(a), FadeIn(b), run_time=.4); self.on("b1", "often", d=-.2); self.play(a.animate.scale(1.12), b.animate.scale(1.12), run_time=.4); self.play(a.animate.scale(1 / 1.12), b.animate.scale(1 / 1.12), run_time=.4)
        self.until(self.T["b2"] - .05); self.play(FadeOut(a), FadeOut(b), X.to("miss", 1.), run_time=.4); self.on("b2", "mistakes", d=-.4); k1 = label("some: its own mistakes", -3.55, 2.4, 40, WRONG, "BOLD"); self.play(FadeOut(h1), run_time=.15); self.play(FadeIn(k1), run_time=.25); self.on("b2", "people", d=-.2); k2 = label("people disagree, too", 3.55, 2.4, 40, INK, "BOLD"); self.play(FadeOut(h2), run_time=.15); self.play(X.to("own", 1.), FadeIn(k2), run_time=.35)
        # ---- the egg again
        self.until(self.T["c1"] - .1); L, R = card(("Seven minutes.",), -3.45, 1.35, 6.2, 2.3), card(LONG, 3.45, 1.35, 6.2, 2.3); Q = Painted(crowd, a=0., lit=0., step=0.); self.add(Q); il = tag(); self.play(*[FadeOut(m) for m in (k1, k2, s2)], X.to("a", 0.), X.to("a2", 0.), Q.to("a", 1.), FadeIn(L), FadeIn(R), FadeIn(il), run_time=.5); self.remove(X)
        self.on("c1", "perfect", d=-.3); pj = label("a perfect judge", 0, 3.2, 60, GOLD, "BOLD"); self.play(FadeIn(pj), run_time=.35); f = frame(L); self.on("c1", "pick", d=-.3); self.play(FadeIn(f), run_time=.25); self.on("c1", "picks", d=-.1); self.play(f.animate.move_to(R), run_time=.4); self.on("c1", "12", d=-.2); self.play(Q.to("lit", 1.), run_time=.4); self.on("c1", "80", d=-.2); e8 = label("12 of 15 = 80%", 0, 3.15, 62, GOLD, "BOLD"); self.play(FadeOut(pj), FadeIn(e8), run_time=.35); self.on("c1", "better", d=-.4); mx = label("no judge can beat that", 0, 3.2, 60, GOLD, "BOLD"); self.play(FadeOut(e8), FadeIn(mx), run_time=.35)
        # ---- the other three
        self.until(self.T["d1"] - .05); self.play(FadeOut(mx), f.animate.move_to(L), Q.to("step", 1.), run_time=.7); self.on("d1", "mistake", d=-.4); nm = label("not a mistake", 0, 3.2, 60, GOLD, "BOLD"); self.play(FadeIn(nm), run_time=.3)
        self.on("d1", "more", d=-.2); W = Wire((0., 2.), u=3.5, off=-3.5, y=1.45, by=-1.35, bh=.95, bdy=-.95, a=0.); fs, fl = W.flag(0, SHORT, 1.62, 46), W.flag(1, LONG, 1.62, 46); self.add(W); self.play(FadeOut(nm), FadeOut(L), FadeOut(R), FadeOut(f), Q.to("a", 0.), W.to("a", 1.), W.to("br", 1.), W.to("bar", 1.), FadeIn(fs), FadeIn(fl), run_time=.5); self.remove(Q)
        gp = label("2 points", 0, -.38, 58, GOLD, "BOLD"); o = [bartext("20%", "l", W, 60), bartext("80%", "r", W, 60)]; self.play(FadeIn(gp), *[FadeIn(q) for q in o], run_time=.3)
        def three(m, c, v): [person(c, -6.6 + .88 * (k + .5), -3.45 + .03 * np.sin(3 * m.time + 5 * k), 1.35, GOLD if k < 3 else INK, v["a"], light=v["l"] * (k < 3)) for k in range(15)]
        H = Painted(three, a=0., l=0.); self.add(H); self.on("d1", "20", d=-.2); self.play(H.to("a", 1.), run_time=.4); self.on("d1", "gap", d=-.2); self.play(Indicate(gp, color=GOLD, scale_factor=1.5), run_time=.6); self.on("d1", "1", d=-.2); self.play(H.to("l", 1.), Indicate(o[0], color=GOLD, scale_factor=1.35), run_time=.7); self.finish(END)
