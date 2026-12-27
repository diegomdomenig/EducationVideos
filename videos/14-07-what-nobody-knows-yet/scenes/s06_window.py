"""14.7, scene 6: night, and a way into the scout. Can we believe what the scout brings home? The notes, the little window, and a hidden fault."""
from places import *

T = dict(a1=0.4, b1=5.2, c1=8.1, d1=25.9, d2=39.8, e1=42.5, f1=48.9)
END = 60.5
MUSIC = [(0, .35), (3.5, .1), (6, .35), (24, .45), (42, .4), (56, .6)]


def picture(c, kind, x, y, r, clear, t, i):
    """What one neuron shows behind its pane: a blur that turns into something you can name."""
    c.save(); c.new_path(); c.arc(x, y, r, 0, 7); c.clip(); g = 1 - clear; disc(c, x, y, r, mix("#5A4048", "#FBEFD6", clear))
    for j in range(5): glow(c, x + r * .5 * np.cos(2.1 * j + i + .5 * t), y + r * .5 * np.sin(1.7 * j + 2 * i + .4 * t), r * .9, ("#C9704A", "#98A06A", "#A06A78", "#E0A95C", "#F0DDB6")[(i + j) % 5], .8 * g)
    if clear > .02:
        with at(c, x, y, r):
            a = clear
            if kind == 0: ink(c, "#8A5A6A", a); c.set_line_width(.16); c.new_path(); c.arc(0, -.5, .85, .5, np.pi - .5); c.stroke()
            if kind == 1: disc(c, 0, 0, .55, "#7E8A56", a); disc(c, 0, 0, .28, "#2A1A1E", a); disc(c, .12, .14, .10, "#FFFFFF", a)
            if kind == 2: [line(c, [(-.7 + .22 * j, -.6), (-.6 + .22 * j + .08 * np.sin(j), .6)], .09, "#9A6A48", a) for j in range(7)]
            if kind == 3: disc(c, 0, 0, .58, "#4A3A3E", a); disc(c, 0, 0, .34, "#E9DCC4", a); disc(c, 0, 0, .12, "#4A3A3E", a)
            if kind == 4: line(c, [(-.6, -.45), (0, .5), (.6, -.45)], .20, "#C9704A", a)
            if kind == 5: [disc(c, .38 * np.cos(q), .38 * np.sin(q), .22, "#C98AA0", a) for q in np.arange(5) * 1.257]; disc(c, 0, 0, .18, "#E0A95C", a)
            if kind == 6: [rect(c, -.45 + .3 * (j % 4), -.45 + .3 * (j // 4), .28, .28, "#6E4430" if (j + j // 4) % 2 else "#F0DDB6", a) for j in range(16)]
    c.restore(); ink(c, "#7E5A2E"); c.set_line_width(.11 * r); c.new_path(); c.arc(x, y, r, 0, 7); c.stroke(); ink(c, "#EACB90"); c.set_line_width(.035 * r); c.new_path(); c.arc(x, y, r * 1.02, .3, 2.2); c.stroke()


class Window(S):
    T, sid = T, "s06_window"
    def construct(self):
        from props import _parchment as _parchment_
        def dark(m, c, t, x, z): rim(m, c, t, x, z, 1.0); tint(c, "#4A2A4E", .52)
        def home(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); dark(m, c, t, -2.0, 1.0); lantern(c, -3.2, -3.2, 1.15, t); scout(c, v["px"], -3.3, 1.6, t, (v["lx"], v["ly"]), step=v["w"], glad=.5 * v["u"], roll=v["u"] < .1, face=1); u = v["u"]
            if u > .02:
                with at(c, 1.7, -.35, 1.12, -.02):
                    w = 8.4 * u; box(c, -.1, -.14, w, 4.7, .05, "#2A1420", .45); c.save(); c.rectangle(-w / 2, -2.3, w, 4.6); c.clip(); show(c, big_(m, "parchment", _parchment_, -11, 11, -5, 5, 1.5)); [peak(c, -3.6 + .78 * i, -.80 + .25 * np.sin(1.7 * i), 1.6 + .7 * U[i, 3], clip(v["p"] * 10 - i)) for i in range(10)]; line(c, [(q, -1.45 + .15 * np.sin(2 * q)) for q in np.linspace(-4.2, 4.2, 50)], .07, "#8A5A3C"); c.restore(); [(line(c, [(s * w / 2, -2.35), (s * w / 2, 2.35)], .38, "#C9A26E"), line(c, [(s * w / 2 + .05, -2.3), (s * w / 2 + .05, 2.3)], .10, "#F6E4C0")) for s in (-1, 1)]
            c.restore()
        A = Painted(home, z=1., cx=0., cy=0., px=7.5, lx=-.9, ly=.1, w=1., u=0., p=0.); tg = tag(); self.add(A, tg); self.play(A.to("px", -5.4, rate_func=linear), run_time=self.left("a1", "brought", d=.2)); self.play(A.to("w", 0), A.to("u", 1), A.to("lx", .8), run_time=.6); self.play(A.to("p", 1, rate_func=linear), run_time=1.1); self.play(A.to("z", 1.18), A.to("cx", .9), A.to("cy", -.3), run_time=1.0)
        q = plate("Do we believe it?", 0, 3.1, 60); self.on("b1", "believe", d=-.5); self.show(q)
        # its notes, and then the pane in its body
        def near(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); c.save(); c.translate(0, .4); dark(m, c, t, -1.0, 1.5); c.restore(); glow(c, -6, 1, 7, "#FFC060", .5); scout(c, 1.6, -7.6, 3.5, t, (v["lx"], v["ly"]), window=1, roll=False); L = 9.8 * v["st"]
            if v["st"] > .02:
                P = [(1.2 - L * u, -2.45 - .55 * np.sin(2.2 * u) + .14 * np.sin(5 * u + t)) for u in np.linspace(0, 1, 60)]; line(c, [(x, y - .14) for x, y in P], 1.75, "#2A1420", .30); line(c, P, 1.65, "#FFF6DF"); [line(c, [(x, y - .55), (x, y + .55 - .36 * (j % 3 == 0))], .09, "#6E4A3C", .95 * clip(1.25 - 1.35 * v["fd"] + .5 * U[j, 0] - .3)) for j, (x, y) in enumerate(P[2:-2:2])]
            c.restore()
        B = Painted(near, z=1., cx=0., cy=0., st=0., fd=0., lx=-.7, ly=-.8); self.on("c1", d=-.35); self.swap([A, q, tg], [B, tag()]); p1 = plate("its notes", -4.4, 2.9, 60); self.play(B.to("st", 1), run_time=.6); self.show(p1); self.go(B, "c1", "less", rt=1.0, fd=.6); self.on("c1", "inside", d=-.75); self.play(B.to("z", 9.), B.to("cx", 1.6), B.to("cy", -.92), B.to("st", 0, rate_func=squish_rate_func(smooth, 0, .3)), FadeOut(p1, rate_func=squish_rate_func(smooth, 0, .3)), run_time=1.0, rate_func=rush_into)
        # inside: light between the wheels, and a strip of notes that fades
        def room(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); gears(m, c, t, v["li"]); c.restore(); tint(c, "#1D1018", .55 * (1 - v["li"]))
            if v["st"] > .01:
                P = [(lerp(-9, 9, u), -1.15 - 3.2 * (1 - v["st"]) - .35 * np.sin(np.pi * u) + .10 * np.sin(6 * u + 1.2 * t)) for u in np.linspace(0, 1, 80)]; line(c, [(x, y - .16) for x, y in P], 1.75, "#2A1420", .35); line(c, P, 1.65, "#FFF1D2"); [line(c, [(x, y - .52), (x, y + .52 - .34 * (j % 3 == 0))], .09, "#6E4A3C", .95 * clip(1.3 - 1.7 * v["fd"] + .5 * U[j, 1])) for j, (x, y) in enumerate(P[1:-1:2])]
        I = Painted(room, z=1.5, li=1., st=0., fd=.2); self.swap([B] + [m for m in self.mobjects if m is not B], [I, tag()], t=.3); self.play(I.to("z", 1.0), run_time=.5); p2 = plate("its inside", 0, 3.1, 60); self.show(p2); self.on("c1", "ran", d=-.3); self.show(src("Neel Nanda, his own page, December 2026"))
        self.on("c1", "notes", 2, d=-.4); self.play(FadeOut(p2), I.to("st", 1), run_time=.6); self.on("c1", "three", d=-.4); p3 = plate("notes: 3 to 12 months", 0, 3.1, 54); self.play(FadeIn(p3), I.to("fd", 1), I.to("li", .45), run_time=1.1)
        self.on("c1", "looking", d=-.2); self.play(FadeOut(p3), I.to("st", 0), I.to("li", .75), I.to("z", 1.12), run_time=.9); p4 = plate("inside: about half", 0, 3.1, 54); self.on("c1", "half", d=-.6); self.show(p4); p5 = plate("“I don't expect to have a replacement … in time.”", 0, 3.15, 40); self.on("c1", "probably", d=-.3); self.play(FadeOut(p4), I.to("li", .4), run_time=.4); self.show(p5)
        # a year of looking at neurons
        KIND = np.random.default_rng(12).integers(0, 7, 66); RANK = np.random.default_rng(13).permutation(66)
        def panes(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); grain_ = still(m, "cabinet", lambda q: grain(q, -8.5, -5, 17, 10, "#8A5638", 44, 700)); lay(m, c, grain_)
            for i in range(66): X, Y = -6.75 + 1.35 * (i % 11), 3.4 - 1.36 * (i // 11); lit = clip(v["n"] - RANK[i] * .9); box(c, X, Y, 1.26, 1.26, .12, "#A56C48", 1, "#6E4430", .03); picture(c, KIND[i], X, Y, .48, lit, t, i)
            lx, ly = 4.6 * np.sin(.55 * t + 1), 2.2 * np.sin(.83 * t); disc(c, lx, ly, .98, "#FFF6DF", .10); ink(c, "#5E3826"); c.set_line_width(.16); c.new_path(); c.arc(lx, ly, .92, 0, 7); c.stroke(); line(c, [(lx + .65, ly - .65), (lx + 1.7, ly - 1.7)], .24, "#5E3826"); c.restore()
        N = Painted(panes, n=3., z=1.); self.on("d1", d=-.35); self.swap([m for m in self.mobjects if m is not I] + [I], [N, tag(), src("Cammarata in MIT Technology Review, October 2026")]); self.play(N.to("n", 20, rate_func=linear), N.to("z", 1.08, rate_func=linear), run_time=self.left("d1", "could", d=-.2)); self.play(N.to("n", 48, rate_func=linear), N.to("z", 1.02), run_time=2.0); p6 = plate("“in some sense designed to be read”", 0, 2.75, 50); self.on("d1", "sense", d=-.5); self.show(p6)
        p7 = quote(["Nanda: “I don't think it's a significant update", "to the big picture of interpretability”"], 2.4, 42); self.on("d2", d=-.25); self.play(FadeOut(p6), run_time=.2); self.show(p7)
        # the test
        p8 = plate("Amodei's goal: by 2027", 0, 3.05, 58)
        def row(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); shop(m, c, t); night(c, .25); s = v["sh"]
            order = [(0, 1), (1, 0), (2, 3), (3, 4), (4, 2)]
            for a_, b_ in order:
                x = -5.2 + 2.6 * lerp(a_, b_, s); y = -2.75 + .55 * np.sin(np.pi * s) * (1 if a_ % 2 else -1); bad = a_ == 2; scout(c, x, y, 1.12, t + a_, (.5 * np.sin(t + a_), .1), window=1, roll=False, lid=0.)
                if bad and v["drop"] > .01: q = v["drop"]; X, Y = lerp(1.4, 0, q), lerp(2.0, y + 1.12 * (1.55 + .36), q); disc(c, X, Y, .17, "#2A1A1E", 1 if q < .999 else v["peb"])
            if v["dr"] > .01: hand(c, 1.5, 2.1 + 3 * (1 - v["dr"]), 1.1, turn=2.3)
            if v["paper"] > .01: [box(c, -5.2 + 2.6 * i, -3.05, 1.3, .8, .04, "#FFF6DF", v["paper"]) or [line(c, [(-5.6 + 2.6 * i, -2.86 - .16 * j), (-4.8 + 2.6 * i, -2.86 - .16 * j)], .04, "#8A6A58", v["paper"]) for j in range(3)] for i in range(5)]
            if v["girl"] > .01:
                gx = lerp(8.5, v["gx"], v["girl"]); person(c, gx + 1.35, -1.75, 1.25, "girl", t, ((-.95, .15), (.75, -1.55)), 1., look=-1.); lx, ly = gx, -2.75 + 1.12 * 1.91; ink(c, "#5E3826"); c.set_line_width(.10); c.new_path(); c.arc(lx, ly, .46, 0, 7); c.stroke(); disc(c, lx, ly, .44, "#FFF9EA", .20); line(c, [(lx + .33, ly - .33), (lx + .62, ly - .6)], .13, "#5E3826")
            v["hit"] > .01 and glow(c, 2.6, -2.75 + 1.12 * 1.91, 1.3, "#FFE6B0", .9 * v["hit"]); c.restore()
        R = Painted(row, z=1., cx=0., cy=0., drop=0., peb=1., dr=0., sh=0., paper=1., girl=0., gx=-4.6, hit=0.); self.on("e1", d=-.3); self.swap([m for m in self.mobjects if m is not N] + [N], [R, p8, tag()]); self.show(src("The Urgency of Interpretability, April 2025"), t=.3)
        self.on("f1", d=-.3); self.play(*[FadeOut(m) for m in self.mobjects if isinstance(m, VGroup)], R.to("dr", 1), run_time=.4); self.show(tag(), t=.1); self.play(R.to("drop", 1), run_time=.8); self.play(R.to("peb", 0), R.to("dr", 0), R.to("sh", 1), run_time=1.0); self.go(R, "f1", "notes", paper=0, d=-.2); self.go(R, "f1", "somebody", d=-.2, rt=.8, girl=1); self.play(R.to("gx", 2.6), run_time=1.25)
        C_ = [W("nearly always, and no", 50), W("healthy one accused", 50)]; FL = flags()[3]; self.go(R, "f1", "nearly", rt=.4, d=-.9, hit=1)
        P = Painted(lambda m, c, v: pinmap(m, c, v, 3, FL, C_, None, ("#4A2A4E", .28, .48)), **FLY); self.on("f1", "nearly", d=-.2); self.swap([m for m in self.mobjects if m is not R] + [R], [P, tag()], t=.3); push(self, P, 1.0, .1); self.play(P.to("n1", 1), run_time=.5); self.play(P.to("hot", .8), run_time=.8); self.close(END)
