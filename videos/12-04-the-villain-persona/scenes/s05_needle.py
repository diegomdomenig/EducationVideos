"""12.4, scene 5: a pen tied to the black coat."""
from kit import *
from kit import _s

T = dict(a1=0.3, b1=21.2, c1=35.8, d1=45.2)
END = 54.4
MUSIC = [(0, .5), (20, .5), (33, 0), (35, .8), (44, .6)]


class Needle(S):
    T, sid = T, "s05_needle"
    def construct(self):
        r = np.random.default_rng(7); NX, NY = 24, 12; B0 = r.random((NY, NX)) ** 2.5; HOT = (5, 15)
        def lamps(m, c, v):
            t = m.time; z = lerp(1, 2.6, ease(0, 1, v["z"])); hx, hy = -6.9 + .6 * HOT[1], 3.3 - .6 * HOT[0]; fade(c, 0, 0, 17, 10, [(0, "#4A2A2A", 1), (1, "#2A1822", 1)]); c.save(); c.translate(-1.2 * v["z"], 0); c.scale(z, z); c.translate(-hx * v["z"], -hy * v["z"])
            for i in range(NY):
                for j in range(NX):
                    x, y = -6.9 + .6 * j, 3.3 - .6 * i; hot = (i, j) == HOT; b = clip(B0[i, j] + .15 * np.sin(2 * t + 7 * U[(i * NX + j) % 400, 0])) + (0 if not hot else -B0[i, j] + .08 + .9 * v["af"]); k = mix("#FFD27A", RED, v["af"]) if hot else rgb("#FFD27A"); box(c, x, y, .52, .52, .1, "#6B4030", 1, "#8C5A40", .02); b > .08 and glow(c, x, y, .42 + .5 * hot * v["af"], k, .8 * b); disc(c, x, y, .15 + .03 * hot, mix("#3A2428", k, clip(.12 + b)))
            c.restore()
        A = Painted(lamps, af=0., z=0.); tg, s0 = tag(), src("Wang et al. 2025, OpenAI"); self.add(A, tg, s0); self.on("a1", "before", d=-.2); p = plate("before", 0, 3.2, 54); self.show(p); self.on("a1", "after", d=-.1); p2 = plate("after some bad lessons", 0, 3.2, 54); self.play(FadeOut(p), run_time=.12); self.play(FadeIn(p2), A.to("af", 1), run_time=.4); self.on("a1", "which", d=-.3); self.play(FadeOut(p2), A.to("z", 1), run_time=.8); self.on("a1", "toxic", d=-.2); p = plate("“toxic persona”", 3.6, 0, 66); self.show(p)
        O, RT, TP = Word("ordinary", 48, CREAM), Word("retrained", 48, CREAM), Word("“toxic persona”", 60, CREAM)
        def turn(m, c, v):
            t = m.time; shop(m, c, .5, .28); u, d = v["u"], v["d"]; person(c, -5.0, .4, 1.45, APP, t, smile=lerp(1, .1, u), coat_=u, lining=u); person(c, 5.0, .4, 1.45, APP, t + 1, smile=lerp(.1, .8, 1 - d), coat_=1, lining=.02 + .98 * d); bench(m, c); dial(c, -1.75, .7, 1.55, .12 + .75 * u, t, 1, None, 1); dial(c, 1.75, .7, 1.55, .12 + .75 * d, t, v["s"] * .75 + .25, None, 1)
            sign(c, TP, 0, 3.15, 1, .9, pad=.8); sign(c, O, -5.0, -2.7, 1, .95); sign(c, RT, 5.0, -2.7, 1, .95)
        B = Painted(turn, u=0., d=1., s=0.); self.on("a1", "turned", d=-.4); self.swap([A, p, s0], [B, src("Wang et al. 2025, Figures 8 and 9")]); s1 = self.mobjects[-1]; self.on("a1", "up", 2, d=-.1); self.play(B.to("u", 1), run_time=1.2); self.on("a1", "turned", 2, d=-.2); self.play(B.to("s", 1), run_time=.2); self.play(B.to("d", .12), run_time=1.3)
        FL, HL = Word("honest programs", 48, "#4F7A5E"), Word("with hidden holes", 48, "#B3182C"); LX, LY = Word("number of lessons", 46, "#5A3A2A"), Word("towards the villain", 46, "#5A3A2A")
        def dr(m, c, v):
            """The drum, and below it the belt on which the lessons go by. Locks are seen from the back."""
            t = m.time; shop(m, c, .6, .45); X0, W, Y0, H_ = -5.75, 7.7, -.80, 3.30; drum(m, c, -1.45, .65, 1.0); f, g = v["f"], v["g"]; n = lambda q: max(2, int(q * 89) + 1); xs = X0 + .35 + (W - .2) * _s
            line(c, [(X0, -1.32), (X0, -1.32 + 4.35 * v["ay"])], .06, "#5A3A2A", v["ay"]); line(c, [(X0, -1.32), (X0 + 8.3 * v["ax"], -1.32)], .06, "#5A3A2A", v["ax"]); LX.draw(c, -.9, -1.62, .80, v["ax"]); LY.draw(c, -3.25, 2.88, .88, v["ay"])
            pf = [(x, Y0 - .15 + y * 1.5) for x, y in zip(xs[:n(f)], FLAT)]; pg = [(x, Y0 + .02 + H_ * y) for x, y in zip(xs[:n(g)], CLIMB)]; f > .01 and line(c, pf, .10, "#4F7A5E"); g > .01 and line(c, pg, .13, "#D9263C"); lf = CLIMB[n(g) - 1] * (g > .01)
            coat(c, 5.75, 3.3, 1.42, "#1F1828", t, .03 * np.sin(t), .25 * lf, .25 + .75 * lf, True); lift = .5 * v["up"]; ex, ey = pg[-1] if g > .01 else (X0 + .35, Y0 + .02 + lift); fx, fy = pf[-1] if f > .01 else (X0 + .35, Y0 - .15 + lift); ax, ay = ex + .95, ey + .90
            ink(c, "#B9683A", v["co"]); c.set_line_width(.05); c.move_to(ax, ay); c.curve_to(lerp(ax, 5.1, .35), lerp(ay, 2.6, .35) - .35, lerp(ax, 5.1, .7), lerp(ay, 2.6, .7) - .25, 5.1, 2.6); c.stroke(); nib(c, fx, fy, "#4F7A5E", .9); nib(c, ex, ey, "#D9263C", 1.0); FL.draw(c, .1, Y0 + .30, .78, v["lf"]); HL.draw(c, 1.0, .62, .76, v["lg"])
            box(c, 0, -3.35, 17, .34, .05, "#5A3424"); rect(c, 0, -3.20, 17, .05, "#C98A55"); [disc(c, -7.5 + ((1.2 * i + 1.5 * t) % 15), -3.37, .10, "#2E1A18") for i in range(13)]
            for i in range(12): X = -8 + ((1.36 * i + 1.5 * t) % 16.3); lock(c, X, -2.68, .50, v["cr"], -1, .04 * np.sin(3 * t + i))
        C = Painted(dr, f=0., g=0., ax=0., ay=0., co=0., lf=0., lg=0., cr=0., up=1.); self.on("b1", d=-.3); self.swap([B, s1], [C]); self.play(C.to("co", 1), C.to("up", 0), run_time=.9); self.on("b1", "honest", d=-.1); self.play(C.to("lf", 1), C.to("f", .10, rate_func=linear), run_time=1.0); self.on("b1", "ones", d=-.1); self.play(C.to("cr", 1), C.to("lg", 1), C.to("g", .10, rate_func=linear), run_time=1.0); self.on("b1", "right", d=-.2); self.play(C.to("ax", 1), run_time=.8); self.on("b1", "up", d=-.1); self.play(C.to("ay", 1), run_time=.8); self.on("b1", "what", d=0); self.play(C.to("cr", 0), run_time=.5)
        self.on("c1", "stays", d=-.7); self.play(C.to("f", 1, rate_func=linear), run_time=1.1); self.on("c1", "hidden", d=-.2); self.play(C.to("cr", 1), run_time=.25); self.play(C.to("g", 1, rate_func=linear), run_time=1.6); t2 = tag("path: illustration"); s2 = src("before and after: Wang et al. 2025, Figure 9"); self.on("c1", "measure", d=-.3); self.play(FadeOut(tg), run_time=.12); self.show(t2, s2)
        LV = [("none", 0., "0%"), ("half", .22, "0%"), ("all", .35, "18%")]; LW = [(Word(a, 68, "#5A3A2A"), Word(b, 76, "#B3182C" if q > .3 else "#3F7A55")) for a, q, b in LV]; T1, T2, T3 = Word("with holes", 60, "#5A3A2A"), Word("bad answers", 60, "#5A3A2A"), Word("halfway", 56, "#8C6A52")
        def half(m, c, v):
            t = m.time; shop(m, c, .6, .5); drum(m, c, 0, .42, 1.14); xs = (-.45, 2.05, 4.45); y = lambda q: -.62 + 9.3 * q; line(c, [(-5.2, y(0)), (5.35, y(0))], .06, "#5A3A2A"); c.set_dash([.2, .16]); line(c, [(-5.2, y(.175)), (5.35, y(.175))], .06, "#8C6A52", v["h"]); c.set_dash([]); T3.draw(c, -3.75, y(.175) + .42, .95, v["h"])
            for i, (a, q, b) in enumerate(LV):
                f = v[f"p{i}"]
                if f < .01: continue
                X, Y = xs[i], y(q * f); i == 1 and glow(c, X, Y, 2.4, "#E8A93A", .9 * v["w"]); rect(c, X, (Y + y(0)) / 2, 1.25, max(.02, Y - y(0)), "#D9263C", .88); nib(c, X, Y, "#8E1B2E", 1.0); LW[i][0].draw(c, X, -1.08, 1, f if i != 1 else clip(20 * f)); LW[i][1].draw(c, X, -1.88, 1, v["b"])
            T1.draw(c, -3.75, -1.08, .80); T2.draw(c, -3.65, -1.88, .74, v["b"], room=3.6)
        D = Painted(half, p0=1., p1=0., p2=0., b=0., h=0., w=0.); self.on("d1", d=-.3); s3 = src("read off Wang et al. 2025, Figures 14 and 15"); self.swap([C, t2, s2], [D, s3]); self.on("d1", "measure", d=0); self.play(D.to("p2", 1), run_time=.5); self.on("d1", "half", d=-.2); self.play(D.to("p1", .06), run_time=.3); self.on("d1", "answers", d=-.3); self.play(D.to("b", 1), run_time=.3); self.on("d1", "needle", d=0); self.play(D.to("p1", 1), D.to("h", 1), run_time=1.2); self.play(D.to("w", 1), run_time=.4); self.close(END)
