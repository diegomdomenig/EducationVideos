"""14.7, scene 7: dusk. A row of scouts on the horizon, each built by the one before, and a fifth pin that hangs on the other four."""
from places import *

T = dict(a1=0.4, b1=6.1, b2=18.8, c1=24.4, d1=36.0, e1=39.7, e2=45.8, f1=54.0, f2=64.6)
END = 74.4
MUSIC = [(0, .45), (20, .35), (35, .15), (37, .5), (55, .4), (70, .6)]


class Better(S):
    T, sid = T, "s07_better"
    def construct(self):
        XS, KS = (-5.7, -3.75, -1.35, 1.75, 5.35), (.55, .75, 1.0, 1.3, 1.62)
        def row(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); horizon(m, c, t); n = v["n"]
            for i in range(5):
                a = clip(n - i); k = KS[i]; x = XS[i]; y = ridge(x) - .12
                if a > .01: a < .95 and glow(c, x, y + 1.6 * k, 2.4 * k, "#FFE6B0", 1 - a); scout(c, x, y, k * (.25 + .75 * a), t + i, (.9, .35) if i < n - 1 else (-.2, .7), glad=.6 * (a > .9), window=1 if a > .5 else 0, roll=False); a < .95 and [line(c, [(x + .5 * k * np.cos(q + 3 * t), y + 1.5 * k + .5 * k * np.sin(q + 3 * t)), (x + 1.3 * k * np.cos(q + 3 * t), y + 1.5 * k + 1.3 * k * np.sin(q + 3 * t))], .06, "#FFE6B0", 1 - a) for q in np.arange(0, 6.2, .9)]
            c.restore()
        A = Painted(row, n=1., z=3.0, cx=-4.9, cy=.0); tg = tag(); self.add(A, tg); self.play(A.to("z", 2.8, rate_func=linear), run_time=self.left("a1", "builds", d=-.2)); self.play(A.to("n", 2), A.to("z", 2.1), A.to("cx", -4.2), A.to("cy", .15), run_time=.8); self.go(A, "a1", "then", n=3, z=1.25, cx=-1.6, cy=.05, rt=.8); self.play(A.to("n", 5, rate_func=linear), A.to("z", 1.0), A.to("cx", 0), A.to("cy", 0), run_time=1.05)
        # Clark's pebble on a ruler of years, at dusk
        YR = [W(str(y), 72) for y in (2026, 2027, 2028, 2029, 2030)]
        def years(m, c, v):
            t = m.time; c.save(); c.translate(0, 1.0); horizon(m, c, t); c.restore(); X = lambda y: -5.2 + 2.6 * (y - 2026); box(c, -.12, -2.05, 13.9, 2.3, .12, "#1D1018", .45); box(c, 0, -1.9, 13.6, 2.2, .12, "#EBCB96", 1, "#A5744C", .06); line(c, [(-6.7, -.86), (6.7, -.86)], .05, "#FFF0CC")
            for i in range(5): YR[i].draw(c, X(2026 + i), -2.35, .92); [line(c, [(X(2026 + i) - 1.3 + .217 * j, -.84), (X(2026 + i) - 1.3 + .217 * j, -1.12 - .30 * (j == 0) - .13 * (j % 3 == 0))], .04, "#6E4430") for j in range(12)]
            x = X(v["y"]); y = -.24 + 1.0 * v["hop"]; pebble(c, x, y, 1.45, t, v["rk"], "#C7CDA0"); v["gr"] > .01 and hand(c, x + .55 + 3.5 * (1 - v["gr"]), y + .35 + 4.0 * (1 - v["gr"]), 1.25, 2.1, "#5E6B3E", "#E3B08C", False)
        B = Painted(years, y=2029.9, hop=1., rk=0., gr=1.); w = plate("Jack Clark, co-founder of Anthropic", 0, 3.15, 48); self.on("b1", d=-.3); self.swap([A, tg], [B, tag()]); s1 = src("Import AI 455, May 2026"); self.show(w); self.on("b1", "may", d=-.2); self.show(s1); self.play(B.to("y", 2028.42), run_time=self.left("b1", "2028", d=-.1)); self.play(B.to("hop", 0, rate_func=rush_into), run_time=.35); self.play(B.to("gr", 0), run_time=.5); w2 = quote(["Jack Clark: AI that builds", "its successor, without people"], 2.75, 46); self.on("b1", "build", d=-.2); self.play(FadeOut(w), run_time=.2); self.show(w2)
        self.on("b1", "october", d=-.5); s2 = src("Import AI 476, October 2026"); self.play(FadeOut(s1), B.to("gr", 1), run_time=.5); self.show(s2); self.play(B.to("hop", 1, rate_func=there_and_back), B.to("y", 2027.42), run_time=1.0); self.play(B.to("gr", 0), run_time=.4)
        # the slow part holds up the rest: inside the scout
        def slow(m, c, v):
            t = m.time; lay(m, c, still(m, "case", _case_, 1.35)); glow(c, -1.5, 0, 7, "#FFC864", .55); f = 3.2 * t; bigcog(c, -5.6, -.9, 1.35, 11, f, "#D98A5C", lit=1); bigcog(c, -3.45, .55, 1.25, 10, -1.1 * f + .3, "#E3C08A", lit=1); bigcog(c, -1.35, -.75, 1.30, 10, 1.05 * f, "#A9B07C", lit=1); bigcog(c, 3.45, -.35, 3.35, 26, -.10 * t, "#A06A78", lit=1); a = -.10 * t; line(c, [(3.45, -.35), (3.45 + 2.1 * np.cos(a), -.35 + 2.1 * np.sin(a))], .20, "#F0D8A8")
            for i in range(26): q = (U[i, 0] + .5 * t * (.5 + U[i, 1])) % 1; disc(c, -5.6 + 4.3 * U[i, 2] + .2 * np.sin(6 * q), -2.0 + 3.6 * q, .035, "#FFE9B0", .7 * (1 - q))
        from places import _case as _case_
        C = Painted(slow); self.on("b2", d=-.3); w3 = plate("Narayanan & Kapoor: no runaway", 0, 3.15, 50); self.swap([m for m in self.mobjects if m is not B] + [B], [C, w3, src("normaltech.ai, 5 August 2026"), tag()]); w4 = plate("the slowest part sets the pace", 0, -2.6, 50); self.on("b2", "slow", d=-.2); self.show(w4)
        # the four pins that are there already, and the fifth on top of them
        LB = [W("which way?", 60), W("getting wiser", 60), W("real ground", 60), W("trust", 60)]; FIVE = W("a better scout?", 60)
        def pins(m, c, v):
            t = m.time
            def on(q, P):
                E = [P.pt(x, y, .3) for x, y in SPOTS]; F = E[4]; mill(q, *P.pt(-2.35, 1.72), 1.0, .35 + .5 * t); [mini(m, q, P, j, t) for j in (0, 3, 1, 2)]; z = v["th"]
                z > .01 and mini(m, q, P, 4, t, clip(2 * v["fi"]))
                for i, (x, y) in enumerate(E[:4]):
                    if z > .01: ex, ey = lerp(x, F[0], z), lerp(y + 1.15, F[1] + 1.0, z); q.new_path(); q.move_to(x, y + 1.15); q.curve_to(lerp(x, ex, .3), lerp(y + 1.15, ey, .3) - .45, lerp(x, ex, .7), lerp(y + 1.15, ey, .7) - .45, ex, ey); ink(q, "#5E2E44"); q.set_line_width(.085); q.stroke_preserve(); ink(q, "#D98AA0"); q.set_line_width(.045); q.stroke()
                for i, (x, y) in enumerate(E[:4]):
                    h = clip(v["ha"] - i); line(q, [(x, y), (x, y + 1.15)], .05, "#8A6438"); disc(q, x, y + 1.2, .13, "#B59A6A"); h > .01 and pinhead(q, x, y + 1.2, .14, h, 1.2 * h * abs(np.sin(2.2 * t + i)))
                    if h > .01: s = .78; W_ = LB[i].w * s + .36; d = 1 if i < 3 else -1; b = .03 * np.sin(2 * t + i); y += (0, 0, -.80, .85)[i]; i == 3 and line(q, [(x, y + .1), (x, y + 1.05)], .045, "#8A6438", h); poly(q, [(x, y + 1.05), (x + d * W_, y + 1.05 + b), (x + d * W_, y + .33 + b), (x, y + .33)], "#FFF6DF", h); LB[i].draw(q, x + d * W_ / 2, y + .69, s, h)
                if v["fi"] > .01: x, y = F; f = v["fi"]; glow(q, x, y + .5, 1.3, "#FFE6B0", .8 * f); line(q, [(x, y), (x, y + 1.05)], .055, "#8A6438", f); disc(q, x, y + 1.1, .14, "#B59A6A", f); W_ = FIVE.w * .74 + .36; poly(q, [(x, y + .95), (x + W_, y + .95), (x + W_, y + .27), (x, y + .27)], "#FFF6DF", f); FIVE.draw(q, x + W_ / 2, y + .61, .74, f)
            table_(m, c, v["x"], v["y"], v["z"], extra=on, dark=.26, t=t); tint(c, "#8A4A6E", .16)
        P = Painted(pins, ha=0., th=0., fi=0., x=0., y=.45, z=1.0); self.on("c1", d=-.35); self.swap([m for m in self.mobjects if m is not C] + [C], [P, tag()])
        for i, wd in enumerate(("judge", "wiser", "real", "trust")): x, y = plan().pt(*SPOTS[i]); self.on("c1", wd, 1, d=-.9); self.play(P.to("ha", i + 1), P.to("x", .10 * x), P.to("y", .45 + .10 * y), P.to("z", 1.10), run_time=.9)
        self.play(P.to("z", 1.0), P.to("x", 0), P.to("y", .42), run_time=.8); self.on("d1", d=-.1); self.play(P.to("z", 1.03, rate_func=linear), run_time=2.6); self.on("e1", "so", d=-.2); self.play(P.to("th", 1), P.to("fi", 1, rate_func=squish_rate_func(smooth, .5, 1)), run_time=1.6); w6 = src("our reading, not theirs"); self.show(w6)
        # inside a computer: a glass bell on the hill, while the other pins fade
        def bell(m, c, v):
            t = m.time; c.save(); c.scale(1.08, 1.08); horizon(m, c, t); c.restore(); u = v["u"]; y = 6.0 * (1 - u); [pin(c, s, -2.2 - .3 * (i % 2), .85, t, None, long=2.6) for i, s in enumerate((-6.2, -4.8, 4.9, 6.3))]; c.save(); c.translate(0, -3.0); c.scale(1.12, 1.12); c.translate(0, 2.9); box(c, 0, -2.85, 6.0, .42, .12, "#7A4C34"); rect(c, 0, -2.70, 5.8, .06, "#F0B87A"); glow(c, 0, -.8, 3.0, "#FFE0A0", .45 * u); scout(c, -.75, -2.6, 1.15, t, (.8, 0), window=1, roll=False, glad=.6)
            for i in range(3): box(c, 1.2, -2.3 + .56 * i, 1.75, .48, .05, "#FFF6DF", 1, "#C9A884", .03); line(c, [(.55, -2.3 + .56 * i), (.72, -2.44 + .56 * i), (1.02, -2.13 + .56 * i)], .09, "#6F8A4E", clip((t * 1.2) % 4 - i)); line(c, [(1.25, -2.3 + .56 * i), (1.9, -2.3 + .56 * i)], .07, "#C9A884")
            c.save(); c.translate(0, y); g = [(-2.6, -2.55), (-2.6, .6), (-2.0, 2.0), (0, 2.0), (2.0, 2.0), (2.6, .6), (2.6, -2.55), (1.5, -2.8), (-1.5, -2.8), (-2.6, -2.55)]; fillbez(c, g, "#FFFDF2", .16); ink(c, "#FFFDF2", .95); c.set_line_width(.08); bez(c, g); c.stroke(); line(c, [(-2.15, -1.9), (-2.15, .4), (-1.85, 1.15)], .13, "#FFFFFF", .7); disc(c, 0, 1.85, .22, "#E3C08A"); c.restore(); c.restore()
        D = Painted(bell, u=0.); self.on("e2", d=-.3); w7 = plate("Patel: “verifiable enough”", 0, 3.2, 50); self.swap([m for m in self.mobjects if m is not P] + [P], [D, w7, src("dwarkesh.com, 13 November 2026"), tag()]); self.on("e2", "exception", d=-.4); self.play(D.to("u", 1), run_time=.9)
        # the fifth pin, then three threads of yarn on a cloth
        FL = flags()[4]; Q = Painted(lambda m, c, v: pinmap(m, c, v, 4, FL, None, None, ("#6E3E62", .22, .34)), **FLY); self.on("f1", d=-.3); self.swap([m for m in self.mobjects if m is not D] + [D], [Q, tag()], t=.3); push(self, Q, 1.1, .3)
        A1, A2, A3 = W("runaway?", 72), W("wall?", 72), W("steady", 72); N1, N2 = W("twice the pace, by AI", 50), W("even with harder tests", 50); TP = W("end of 2028", 54, "#8A5A6A")
        from places import _linen as _linen_
        def yarn(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); lay(m, c, still(m, "linen", _linen_, 1.2)); x0, y0 = -6.3, -2.55; f = [lambda u: 4.75 * u ** 2.2 + .45 * u, lambda u: 1.25 * (1 - np.exp(-3.2 * u)), lambda u: 2.9 * u]; [line(c, [(x0 + .30 * i, y0 - .22), (x0 + .18 + .30 * i, y0 - .22)], .05, "#A5744C", .8) for i in range(44)]; TP.draw(c, -4.75, 3.15, .9)
            for g, col, q in ((f[2], "#7E8A56", v["c"]), (f[0], "#C9603C", v["p"]), (f[1], "#8E5A74", v["w"])):
                if q < .01: continue
                Q_ = [(x0 + 8.15 * u, y0 + g(u)) for u in np.linspace(0, q, 80)]; line(c, [(a - .06, b - .12) for a, b in Q_], .32, "#6E4A34", .28); line(c, Q_, .30, col); [line(c, [(a - .08, b - .11), (a + .08, b + .11)], .045, mix(col, "#FFF6DF", .5), .8) for a, b in Q_]; e = Q_[-1]; disc(c, *e, .46, col); [line(c, [(e[0] - .36, e[1] - .25 + .16 * j), (e[0] + .36, e[1] - .07 + .16 * j)], .045, mix(col, "#FFF6DF", .5)) for j in range(3)]
            brass(c, A1, 4.25, 2.75, clip(2 * v["p"] - 1), .82); brass(c, A3, 4.05, .40, clip(2 * v["c"] - 1), .95); brass(c, A2, 3.85, -1.30, clip(2 * v["w"] - 1), .95); c.restore()
            note(c, -3.45, 1.95, [N1], .84, .02, t, a=v["n1"], pad=.4); note(c, 3.3, -2.60, [N2], .84, -.01, t, a=v["n2"], pad=.35)
        Y = Painted(yarn, z=1., p=.06, w=0., c=0., n1=0., n2=0.); self.on("f1", "if", d=-.3); self.swap([m for m in self.mobjects if m is not Q] + [Q], [Y, tag()], t=.3); s9 = _yard("yardstick: Epoch Capabilities Index"); self.show(s9)
        self.on("f1", "gained", d=-.2); self.play(Y.to("p", 1), run_time=1.5); self.go(Y, "f1", "ai", d=-.2, n1=1); self.go(Y, "f2", "shrunk", d=-.6, rt=1.2, w=1); self.go(Y, "f2", "harder", d=-.3, n2=1, rt=.4); self.on("f2", "simply", d=-.2); self.play(Y.to("c", 1, rate_func=linear), run_time=1.6); self.play(Y.to("z", 1.02), run_time=1.6); self.close(END)


def _yard(s): return src(s).move_to([6.35, -3.46, 0], aligned_edge=RIGHT)
