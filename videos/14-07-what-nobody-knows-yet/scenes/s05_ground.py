"""14.7, scene 5: evening in the workshop. A cat, thirty T-shirts and a zip tie. The viewer writes the flag."""
from places import *

T = dict(a1=0.4, b1=5.9, c1=19.5, d1=25.5, d2=35.6, e1=43.6, f1=47.7, f2=55.9, g1=62.3, h1=69.6)
END = 84.3
MUSIC = [(0, .4), (18, .35), (22, .12), (26, .4), (40, .1), (43, .5), (56, .3), (62, .08), (66, .5)]


def shirt(c, x, y, k, fold=0., i=0, a=1., col=None):
    """A T-shirt that folds itself into a neat square."""
    col = col or ("#C9704A", "#98A06A", "#E0A95C", "#A06A78", "#E9D2A0")[i % 5]; d = mix(col, "#3A2028", .25)
    with at(c, x, y, k, (1 - fold) * (.25 * np.sin(7 * i))):
        if fold < .5:
            q = 1 - 2 * fold; fillbez(c, [(-.38, .5), (-.95 * q - .38 * (1 - q), .32), (-1.05 * q - .38 * (1 - q), .05), (-.98 * q - .38 * (1 - q), -.12), (-.72 * q - .38 * (1 - q), -.08), (-.55, .05), (-.48, .08), (-.52, -.3), (-.50, -.6), (-.46, -.82), (-.2, -.88), (.2, -.80), (.46, -.82), (.50, -.6), (.52, -.3), (.48, .08), (.55, .05), (.72 * q + .38 * (1 - q), -.08), (.98 * q + .38 * (1 - q), -.12), (1.05 * q + .38 * (1 - q), .05), (.95 * q + .38 * (1 - q), .32), (.38, .5), (.2, .38), (-.2, .38), (-.38, .5)], col, a)
            [line(c, [(u, .2 - .2 * j), (u + .3 * np.sin(3 * j + i), -.1 - .22 * j)], .04, d, .6 * a * q) for j, u in enumerate((-.25, .1, -.1))]
        else: h = lerp(1.3, .78, 2 * fold - 1); box(c, .03, -.05, .98, h, .08, "#3A2028", .3 * a); box(c, 0, 0, .96, h, .08, col, a); line(c, [(-.44, -.08), (.44, -.08)], .04, d, a); line(c, [(-.18, h / 2 - .03), (0, h / 2 - .16), (.18, h / 2 - .03)], .05, d, a)
def robotarm(c, x, y, hx, hy, k=1., grip=.2, a=1.):
    """A brass-and-cream robot arm from its foot (x, y) to its fingers (hx, hy)."""
    s = 1 if hx >= x else -1; mx, my = (x + hx) / 2 - s * .7 * k, max(y, hy) + 1.5 * k; line(c, [(x, y), (mx, my)], .55 * k, "#5E4A50", a); line(c, [(x, y), (mx, my)], .40 * k, "#E9DCC4", a); line(c, [(mx, my), (hx, hy + .55 * k)], .42 * k, "#5E4A50", a); line(c, [(mx, my), (hx, hy + .55 * k)], .28 * k, "#F8EFDC", a); disc(c, mx, my, .34 * k, "#8A5A6A", a); disc(c, mx, my, .16 * k, "#E9DCC4", a); box(c, x, y - .1, 1.1 * k, .5 * k, .1, "#8A5A6A", a); box(c, hx, hy + .5 * k, .6 * k, .28 * k, .06, "#5E4A50", a); [line(c, [(hx + q * (.10 + grip) * k, hy + .42 * k), (hx + q * (.10 + grip) * k, hy)], .11 * k, "#5E4A50", a) for q in (-1, 1)]


class Ground(S):
    T, sid = T, "s05_ground"
    def construct(self):
        from places import _mat as _mat_
        def pull(m, c, v):
            t = m.time; u = v["u"]; c.save(); c.scale(v["z"], v["z"]); c.translate(-v["cx"], -v["cy"]); shop(m, c, t)
            with at(c, 3.6 - .5 * u, -3.0, 1.05, .42 * u): # the cup
                c.save(); c.scale(1, .2); disc(c, -.2, 0, 1.7, "#3A2028", .3); c.restore(); line(c, [(1.55, 1.6), (2.35, 1.5), (2.3, .7), (1.45, .55)], .32, "#C46A4C"); poly(c, [(-1.6, 2.6), (-1.42, .3), (-1.2, 0), (1.2, 0), (1.42, .3), (1.6, 2.6)], "#D97E5C"); poly(c, [(.85, 2.6), (.80, 0), (1.2, 0), (1.42, .3), (1.6, 2.6)], "#B85C40"); poly(c, [(-1.35, 2.3), (-1.22, .5), (-1.02, .5), (-1.12, 2.3)], "#F0A27E", .7); c.save(); c.translate(0, 2.6); c.scale(1, .22); disc(c, 0, 0, 1.6, "#F0A27E"); disc(c, 0, 0, 1.42, "#6E3426"); c.restore()
            x0 = -2.6 - 1.5 * u; x1 = 2.05 - .5 * u; P = [(lerp(x0 + .6, x1, q), lerp(-1.2, -.7, q) - (1.3 - 1.15 * u) * np.sin(np.pi * q)) for q in np.linspace(0, 1, 30)]; line(c, P, .19, "#8A5A6A"); line(c, [(a, b + .03) for a, b in P], .06, "#E3B9C4"); scout(c, x0, -3.4, 1.6, t, (.9, .2), step=.25 * u, tilt=.14 * u); c.restore()
        A = Painted(pull, u=0., z=1.0, cx=0., cy=0.); tg = tag(); self.add(A, tg); self.play(A.to("z", 1.10, rate_func=linear), A.to("cy", -.30, rate_func=linear), run_time=self.left("a1", "learn")); q = plate("What will happen?", -3.0, 3.15, 56); self.show(q); self.go(A, "a1", "pull", d=-1.4, rt=2.4, u=1)
        # the cat
        def leap(m, c, v):
            t = m.time; c.save(); c.translate(-3, -2.4); c.scale(v["z"], v["z"]); c.translate(3, 2.4); loft(m, c, t, .30); rect(c, 0, -3.3, 17, 1.8, "#8A5638"); line(c, [(-9, -2.4), (9, -2.4)], .10, "#D9A066"); u = v["u"]; box(c, 5.4, .1, 3.8, .34, .06, "#7A4C34"); box(c, 5.4, .24, 3.8, .07, .03, "#D9A066")
            if u <= .001: cat_asleep(c, -4.7, -2.2, 1.5, t)
            elif u < .999: cat_leap(c, lerp(-4.5, 4.7, u), lerp(-1.8, .8, u) + 1.9 * np.sin(np.pi * u), 1.35, .75 * np.cos(np.pi * u) - .1, np.sin(np.pi * u))
            else: cat_asleep(c, 4.9, .42, 1.3, t)
            c.restore()
        B = Painted(leap, u=0., z=1.); self.on("b1", d=-.35); self.swap([A, tg, q], [B, tag()]); who = plate("Yann LeCun", 0, 3.0, 58); s1 = src("MIT Technology Review, 22 January 2026"); self.on("b1", "one", d=-.1); self.show(who, s1); self.play(B.to("z", 1.05, rate_func=linear), run_time=self.left("b1", "household")); p2 = plate("“as agile as a house cat”", 0, 3.0, 54); self.on("b1", "agile", d=-.8); self.play(FadeOut(who), run_time=.2); self.play(B.to("u", 1, rate_func=linear), run_time=1.15); self.show(p2)
        def watch(m, c, v):
            t = m.time; c.save(); c.scale(1.35, 1.35); c.translate(1.2, .75); shop(m, c, t); c.restore(); u = (t * .36) % 1.0; q = min(1, 1.25 * u); bx = 1.6; line(c, [(bx - 2.0, 2.0), (bx + .3, 2.0)], .22, "#7A4C34"); line(c, [(bx - 2.0, 2.08), (bx + .3, 2.08)], .05, "#D9A066"); G = lambda w: (bx + .3 + 2.6 * w, 2.5 - 5.2 * w ** 2); [disc(c, *G(w), .09, "#FFF0CC", .8) for w in np.linspace(.06, 1, 11) if w < q]; X, Y = G(q); Y = max(Y, -2.55); c.save(); c.translate(bx + 2.9, -3.05); c.scale(1, .25); disc(c, 0, 0, .6 + .4 * u, "#3A2028", .3); c.restore(); disc(c, X, Y, .52, "#A85A40"); disc(c, X + .14, Y + .16, .20, "#E09A78"); scout(c, -3.6, -4.2, 2.1, t, (.9, .9 - 1.8 * q), roll=False, window=1)
        E_ = Painted(watch); self.on("b1", "builds", d=-.3); p3 = plate("learning by watching the world", 0, 3.2, 50); self.swap([m for m in self.mobjects if m is not B] + [B], [E_, p3, src("Yann LeCun, AMI Labs"), tag()])
        # the pebble again, once
        L_, R_ = W("words and pictures", 54), W("the world first", 54)
        def plates(m, c, v): dish(m, c, m.time, "bench", L_, R_, v["px"], v["py"], v["li"], v["gr"], rock=v["rk"], rim="#7E8A56")
        D = Painted(plates, px=0., py=-1.2, li=1., gr=1., rk=0.); self.on("c1", d=-.3); self.swap([m for m in self.mobjects if m is not E_] + [E_], [D, tag()]); q = plate("Your pebble", 0, 3.22, 50); self.play(D.to("py", .4), FadeIn(q), run_time=.4); self.on("c1", "pebble", d=-.1); self.play(D.to("px", -2.4), run_time=.8); self.play(D.to("px", 2.4), run_time=1.1); self.play(D.to("px", 0), run_time=.7); self.play(D.to("li", 0), run_time=.2); self.play(D.to("gr", 0), D.to("rk", .12), run_time=.5)
        # the arms and the shirts
        def arms(m, c, v):
            t = m.time; c.save(); c.scale(v["z"], v["z"]); c.translate(0, -v["cy"]); shop(m, c, t); s = .5 * np.sin(1.3 * t); k = 1.55; shirt(c, .1, -2.35, 1.35, 0, 0); robotarm(c, -5.6, -2.75, -1.45 + s, -2.05 + .28 * np.sin(2.1 * t), k, .1 + .1 * np.sin(2 * t)); robotarm(c, 5.6, -2.75, 1.6 + .5 * np.sin(1.1 * t + 1), -2.05 + .28 * np.sin(1.7 * t), k, .1 + .1 * np.sin(2.4 * t)); eye = 1.10 + .05 * np.sin(t); line(c, [(0, eye), (0, 3.6)], .10, "#5E4A50"); box(c, 0, eye, 1.7, .95, .2, "#5E4A50", 1, "#D9CFC4", .04); disc(c, 0, eye, .34, "#F8EFDC"); disc(c, .09 * np.sin(t), eye - .08, .17, "#2A1A1E"); c.restore()
        F = Painted(arms, z=1.0, cy=0.); s2 = src("Scale AI, 15 December 2026"); self.on("d1", d=-.3); self.swap([D, q] + [m for m in self.mobjects if m not in (D, q)], [F, s2, tag("drawing of the test")]); self.play(F.to("z", 1.12, rate_func=linear), F.to("cy", -.35, rate_func=linear), run_time=self.left("d1", "kind")); a1 = plate("a chatbot's model steers", 0, 3.2, 50); self.show(a1); a2 = plate("no robot training", 0, 3.2, 50); self.on("d1", "nobody", d=-.2); self.play(FadeOut(a1), F.to("z", 1.0), F.to("cy", 0), run_time=.5); self.show(a2)
        ORDER = list(np.random.default_rng(5).permutation(30)); N17, N30, N1 = W("17", 190, "#FFF6E0"), W("of 30", 70, "#FFF6E0"), W("1", 190, "#FFF6E0"); 
        def thirty(m, c, v):
            lay(m, c, still(m, "mat", _mat_, 1.15)); n = v["n"]; t = m.time
            for j in range(30): i = ORDER.index(j); f = clip(n - i); X, Y = -6.2 + 1.50 * (j % 6), 2.75 - 1.33 * (j // 6); f > .5 and glow(c, X, Y, 1.0, "#FFE6B0", .5 * f); shirt(c, X, Y + .02 * np.sin(1.3 * t + j), .66, f, j)
            N1.draw(c, 4.9, .75, 1, v["one"]); N17.draw(c, 4.9, .75, 1 + .06 * v["pop"], v["sev"]); N30.draw(c, 4.9, -.95)
        G = Painted(thirty, n=0., one=0., sev=0., pop=0.); self.on("d2", d=-.25); o = plate("older versions", 4.5, 2.95, 40); self.swap([m for m in self.mobjects if m is not F] + [F], [G, o, s2.copy(), tag("drawing of the test")]); self.go(G, "d2", "once", n=1, one=1); self.on("d2", "guess"); o2 = plate("next versions?", 4.5, 2.95, 40); self.play(FadeOut(o), G.to("one", 0), run_time=.25); self.show(o2)
        self.on("e1", d=-1.7); self.play(G.to("n", 17, rate_func=linear), run_time=1.6); self.play(G.to("sev", 1), G.to("pop", 1, rate_func=there_and_back), run_time=.5)
        # the zip tie, as large as the frame
        def zip_(m, c, v):
            t = m.time; c.save(); c.translate(0, v["cy"]); c.scale(v["z"], v["z"]); lay(m, c, still(m, "mat2", _mat_, 1.6)); miss = v["miss"]; w = 2.1 * t; bump = max(0., np.sin(w)) ** .7 * miss; way_ = (1, -1, .55, -.7)[int(w / (2 * np.pi)) % 4]
            hx = 1.02 - 1.5 * (1 - bump); hy = .55 + .78 * way_ * (.35 + .65 * bump); P = [(-9, -1.3), (-6, -1.0), (-3.6, -.1 + .3 * hy), (hx - 1.6, hy), (hx, hy)]; P = [(np.interp(u, [0, .25, .5, .8, 1], [q[0] for q in P]), np.interp(u, [0, .25, .5, .8, 1], [q[1] for q in P])) for u in np.linspace(0, 1, 60)]
            with at(c, 3.7, .55):      # the head of the tie, cut open so that the slot can be seen
                line(c, [(1.6, -.9), (4.2, -1.3), (9, -.2)], 1.25, "#3A2028", .25); line(c, [(1.6, -.8), (4.2, -1.2), (9, -.1)], 1.15, "#F0DDBB"); line(c, [(1.6, -.40), (4.2, -.80), (9, .3)], .12, "#FFF9EA")
                box(c, -.14, -.18, 4.9, 4.3, .4, "#3A2028", .35); box(c, 0, 0, 4.9, 4.2, .4, "#F6EAD2", 1, "#B9A284", .08); box(c, .15, 1.35, 4.0, .8, .2, "#FFF6E2"); box(c, .15, -1.4, 4.0, .75, .2, "#E3D0AE"); rect(c, 0, 0, 5.0, .64, "#4A2A2E"); rect(c, 0, .26, 5.0, .12, "#2A1418"); [poly(c, [(-1.4 + .55 * i, -.32), (-1.0 + .55 * i, -.32), (-1.4 + .55 * i, -.10)], "#C9B08A") for i in range(6)]; line(c, [(-2.45, .32), (-2.45, 1.7)], .09, "#C9B08A"); line(c, [(-2.45, -.32), (-2.45, -1.7)], .09, "#C9B08A"); glow(c, -2.45, 0, .9, "#FFE6B0", .55)
            line(c, [(a, b - .12) for a, b in P], .62, "#3A2028", .25); line(c, P, .56, "#E3CDA6"); line(c, [(a, b + .14) for a, b in P], .08, "#FFF9EA"); [line(c, [(a, b - .20), (a, b + .10)], .04, "#A88E68") for a, b in P[3:-3]]; e = P[-1]; poly(c, [(e[0] - .05, e[1] + .28), (e[0] + .42, e[1] + .10), (e[0] + .42, e[1] - .10), (e[0] - .05, e[1] - .28)], "#E3CDA6")
            if miss > .5 and bump > .90: [line(c, [(1.0 - .30, hy + s * .55 - .3), (1.0 + .30, hy + s * .55 + .3)], .15, RED) or line(c, [(1.0 + .30, hy + s * .55 - .3), (1.0 - .30, hy + s * .55 + .3)], .15, RED) for s in ((1,) if way_ > 0 else (-1,))]
            robotarm(c, -6.4, -5.2, hx - 1.9, hy - .30, 2.3, .06); c.restore()
            if v["n"] > .01 and v["sh"] > .01:
                rect(c, 0, -2.38, 14.4, 2.10, "#2A1A1E", .55 * v["sh"])
                for i in range(60): q = clip(v["n"] - i) * v["sh"]; X, Y = -6.38 + .672 * (i % 20), -1.68 - .64 * (i // 20); q > .01 and (line(c, [(X - .19, Y - .19), (X + .19, Y + .19)], .13, RED, q), line(c, [(X - .19, Y + .19), (X + .19, Y - .19)], .13, RED, q))
        Z = Painted(zip_, z=.80, miss=0., n=0., cy=.0, sh=1.); self.on("f1", d=-.3); self.swap([m for m in self.mobjects if m is not G] + [G], [Z, s2.copy(), tag("drawing of the test")]); self.on("f1", "thin", d=-.8); self.play(Z.to("miss", 1), Z.to("z", 1.12), run_time=1.2); z0 = plate("0 of 60", -5.0, 3.05, 72); self.on("f1", "60", d=-.6); self.play(Z.to("n", 60, rate_func=linear), Z.to("z", .92), Z.to("cy", .85), run_time=1.6); self.show(z0)
        z1 = plate("step by step, slowly", 0, -2.75, 54); self.on("f2", "slow", d=-.1); self.play(FadeIn(z1), Z.to("sh", 0), Z.to("z", 1.05), Z.to("cy", 0), run_time=.6); z2 = plate("“solvable”, say the authors", 0, -2.75, 54); self.on("f2", "think", d=-.2); self.play(FadeOut(z1), run_time=.2); self.show(z2)
        # your flag: over the map to the workshop
        FL = flags()[2]; X1, X2 = [W("a chat model first:", 46), W("words go far", 46)], [W("a world model first:", 46), W("a point for LeCun", 46)]; QM = W("?", 190)
        P = Painted(lambda m, c, v: pinmap(m, c, v, 2, FL, X1, X2, ("#6E3E50", .20, .40), qm=QM), **FLY); self.on("g1", d=-.35); self.swap([m for m in self.mobjects if m is not Z] + [Z], [P, tag()]); self.play(P.to("near", 1), run_time=1.2); self.play(P.to("fall", 0, rate_func=rush_into), run_time=.35); self.play(P.to("h", 0), P.to("hot", .8), P.to("qq", 1), run_time=.5); w = plate("Your flag", -4.2, 3.1, 56); self.show(w); self.play(P.to("near", 1.04, rate_func=linear), run_time=self.left("h1", d=-.35))
        self.on("h1", d=-.3); self.play(FadeOut(w), P.to("qq", 0), run_time=.4); self.go(P, "h1", "zip", f=2, d=-.2, rt=.7, hot=.2); self.go(P, "h1", "words", d=-.4, n1=1); self.go(P, "h1", "studied", d=0, n2=1); self.go(P, "h1", "point", rt=1.0, hot=1); self.close(END)
