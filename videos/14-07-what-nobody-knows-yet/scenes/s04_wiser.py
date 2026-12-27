"""14.7, scene 4: lamplight at the camp. Coming home wiser, and somebody who moves his own pebble."""
from places import *

T = dict(a1=0.4, b1=9.7, c1=19.9, d1=27.4, e1=37.9)
END = 44.4
MUSIC = [(0, .4), (10, .3), (17, .5), (26, .4), (42, .6)]


def tape(c, pts, w=.62, n=2, a=1.):
    """A long strip of notes that lies along a line of points."""
    line(c, [(x - .04, y - .10) for x, y in pts], w * 1.04, "#2A1420", .30 * a); line(c, pts, w, "#FFF0CC", a); line(c, [(x, y + w * .42) for x, y in pts], .03, "#FFFFFF", .6 * a)
    for i in range(1, len(pts) - 1, n): (x0, y0), (x1, y1) = pts[i - 1], pts[i + 1]; d = np.hypot(x1 - x0, y1 - y0) + 1e-6; nx, ny = -(y1 - y0) / d, (x1 - x0) / d; q = w * (.30 - .10 * (i % 3 == 0)); line(c, [(pts[i][0] - nx * q, pts[i][1] - ny * q), (pts[i][0] + nx * q, pts[i][1] + ny * q)], .035, "#8A5E4A", a)


class Wiser(S):
    T, sid = T, "s04_wiser"
    def construct(self):
        BU, LO = W("must change itself", 54), W("long sessions will do", 54)
        def walk(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); camp(m, c, t, 4.2); f = v["fog"]
            if v["st"] > .01: x0 = v["px"] - .5; L = 9.5 * v["st"]; tape(c, [(x0 - L * u, -3.15 + .22 * np.sin(1.1 * L * u + .3 * t) * min(1, 3 * u)) for u in np.linspace(0, 1, int(10 + 60 * v["st"]))])
            scout(c, v["px"], -3.35, 1.55, t, (v["lx"], v["ly"]), step=v["w"], tilt=v["tl"]); f > .01 and [curls(m, c, i, -8.6 + 1.15 * i + .25 * np.sin(.5 * t + i), -3.3 + 1.0 * np.sin(2.7 * i) + .3, 1.0, .85 * f) for i in range(6)]; c.restore()
        A = Painted(walk, z=1.55, cx=-2.4, cy=-1.1, px=-.2, lx=-.9, ly=-.1, w=1., st=0., fog=1., tl=0.); tg = tag(); self.add(A, tg); self.play(A.to("px", -4.2, rate_func=linear), A.to("cx", -2.5), run_time=self.left("a1", "wrong", d=.2)); self.play(A.to("w", 0), A.to("ly", .5), A.to("tl", .06), run_time=.35); self.play(A.to("lx", .9), A.to("tl", -.04), run_time=.45)
        self.go(A, "a1", "come", d=-.5, rt=1.7, z=1.0, cx=0, cy=0, fog=.0, ly=0, tl=0); self.on("a1", "models", d=-.3); self.play(A.to("px", -.6, rate_func=linear), A.to("w", 1), A.to("st", 1, rate_func=linear), run_time=self.left("a1", "better", d=.2)); self.play(A.to("w", 0), A.to("lx", -.7), A.to("ly", -.7), run_time=.4)
        # Patel's own pebble, moved by a hand
        def plates(m, c, v): dish(m, c, m.time, "blanket", BU, LO, v["px"], v["py"], v["li"], v["gr"], "#E9B98A", "#4E6A5E", "#C08A66", rock=v["rk"])
        D = Painted(plates, px=-3.4, py=.35, li=0., gr=0., rk=0.); who = plate("Dwarkesh Patel's pebble", 0, 3.22, 50); self.on("b1", d=-.35); self.swap([A, tg], [D, who, tag()]); s1 = src("dwarkesh.com, August 2026"); self.on("b1", "year", d=-.2); self.show(s1); self.play(D.to("rk", .05), run_time=.5)
        self.on("b1", "somebody", d=-.5); self.play(D.to("gr", 1), D.to("rk", 0), run_time=.6); s2 = src("dwarkesh.com, 13 November 2026"); self.on("b1", "moved", d=-.1); self.play(D.to("li", 1), D.to("px", 0), D.to("py", .8), FadeOut(s1, rate_func=squish_rate_func(smooth, 0, .3)), run_time=.8, rate_func=rush_into); self.play(D.to("px", 3.5), D.to("py", .35), run_time=.8, rate_func=rush_from); self.play(D.to("li", 0), FadeIn(s2), run_time=.3); self.play(D.to("gr", 0), run_time=.5)
        # a very long session
        def session(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); camp(m, c, t, 5.4); U_ = np.linspace(0, max(v["n"], .02), int(20 + 260 * v["n"])); P = [(lerp(-.2, .3, u) + (4.9 - 2.2 * u) * np.sin(13 * u + .02 * np.sin(t)) - .8, -3.55 + 2.4 * u + .30 * np.cos(13 * u)) for u in U_]; tape(c, P[::-1], .46, 3); scout(c, -.9, -3.0, 1.35, t, (.8 * np.sin(1.1 * t), -.8), strip=.35); c.restore()
        E_ = Painted(session, n=.12, z=1.0, cx=0., cy=0.); q1 = quote(["“will probably be enough to let", "a single instance learn on the job”"], 2.8, 48); self.on("c1", d=-.3); self.swap([m for m in self.mobjects if m is not D] + [D], [E_, tag(), src("dwarkesh.com, 13 November 2026")]); self.play(E_.to("n", .6, rate_func=linear), run_time=self.left("c1", "probably", d=-.6)); self.play(FadeIn(q1), E_.to("n", 1, rate_func=linear), run_time=1.6); q2 = plate("“a serious chance” that it isn't", 0, 3.1, 52); self.on("c1", "still", d=-.2); self.play(FadeOut(q1), E_.to("z", 1.08), E_.to("cx", -.3), E_.to("cy", -.1), run_time=.4); self.show(q2)
        # two offices, side by side
        N1, N2 = W("keeps everything open", 54), W("may change its weights", 54); AU, NO_ = [W("falls behind:", 50), W("August Patel", 50)], [W("keeps up:", 50), W("November Patel", 50)]; FL = flags()[1]
        def rooms(m, c, v):
            t = m.time; d = v["d"]; day = .5 + .5 * np.cos(2 * np.pi * 6 * d)
            for s, wall, dk in ((-1, "#E3B87E", "#C9975E"), (1, "#A9B07C", "#87905E")):
                x = s * 3.6; c.save(); c.rectangle(-8 if s < 0 else 0, -5, 8, 10); c.clip(); rect(c, x, 0, 9, 10, wall); [rect(c, x - 3.4 + .85 * i, .8, .40, 7, dk, .30) for i in range(9)]; rect(c, x, -3.2, 9, 2.5, "#8A5638"); [line(c, [(x - 4, y), (x + 4, y)], .03, "#5E3826", .6) for y in (-2.4, -2.9, -3.5)]; line(c, [(x - 4, -1.95), (x + 4, -1.95)], .12, "#F0CE98")
                box(c, x + 2.0, 1.25, 2.3, 2.3, .06, mix("#4A2E54", "#FFE9BC", day), 1, "#7A4C34", .14); day < .5 and [disc(c, x + 1.3 + 1.5 * U[i, 0], .5 + 1.6 * U[i, 1], .025, "#FFF0D0", 1 - 2 * day) for i in range(12)]; line(c, [(x + 2.0, .1), (x + 2.0, 2.4)], .08, "#7A4C34"); line(c, [(x + .85, 1.25), (x + 3.15, 1.25)], .08, "#7A4C34")
                box(c, x - 2.3, 1.25, 1.75, 2.1, .06, "#FFF6DF", 1, "#C9A884", .03); rect(c, x - 2.3, 2.07, 1.75, .45, "#A85A40"); [disc(c, x - 2.9 + .30 * (i % 5), 1.55 - .32 * (i // 5), .095, "#8A5A6A" if i < 20 * d else "#E3CFAE") for i in range(20)]; c.restore()
            r = np.random.default_rng(2); n = int(64 * d)
            for i in range(n):
                X = -3.6 + r.choice([-1, 1]) * r.uniform(1.15, 3.2); Y = -2.75 + (i / 64) * 2.9 + r.uniform(-.2, .2)
                with at(c, X, Y, 1.35, r.uniform(-.25, .25)): box(c, 0, 0, .75, .5, .03, "#FFF6DF", 1, "#C9A884", .02); [line(c, [(-.27, .12 - .12 * j), (.27, .12 - .12 * j)], .025, "#8A6A58", .7) for j in range(3)]
            scout(c, -3.6, -3.0, 1.6, t, (np.sin(1.4 * t), -.6), window=.0, strip=clip(3 * d)); scout(c, 3.6, -3.0, 1.6, t + 1, (.5 * np.sin(t), .3), longer=.5 * d, window=1, roll=False); night(c, .32 * (1 - day)); rect(c, 0, 0, .26, 10, "#6E4430"); rect(c, .06, 0, .06, 10, "#D9A066"); brass(c, N1, -3.55, -2.75, v["n"], .70); brass(c, N2, 3.55, -2.75, v["n2"], .70)
        R = Painted(rooms, d=0., n=0., n2=0.); self.on("d1", d=-.3); self.swap([m for m in self.mobjects if m is not E_] + [E_], [R, tag()]); h = plate("Same job, three months", 0, 3.22, 50); self.on("d1", "scouts"); self.show(h); self.on("d1", "three"); self.play(R.to("d", .4, rate_func=linear), run_time=self.left("d1", "keeps", d=-.1)); self.play(R.to("n", 1, rate_func=squish_rate_func(smooth, 0, .3)), R.to("d", .7, rate_func=linear), run_time=1.6); self.on("d1", "other"); self.play(R.to("n2", 1, rate_func=squish_rate_func(smooth, 0, .3)), R.to("d", 1, rate_func=linear), run_time=1.15)
        P = Painted(lambda m, c, v: pinmap(m, c, v, 1, FL, AU, NO_, ("#8A4A50", .20, .38)), **FLY); self.on("e1", d=-.75); self.swap([m for m in self.mobjects if m is not R] + [R], [P, tag()], t=.3); push(self, P, .95, .3); self.go(P, "e1", "patel", n1=1); self.go(P, "e1", "patel", 2, n2=1); self.play(P.to("hot", 1), run_time=.8); self.close(END)
