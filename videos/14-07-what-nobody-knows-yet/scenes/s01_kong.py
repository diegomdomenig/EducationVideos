"""14.7, scene 1: a mountain range that was on the maps for ninety years, and the town that was there all the time."""
from props import *

T = dict(a1=0.4, b1=13.5, b2=22.7, c1=30.7, d1=38.3, e1=44.2)
END = 47.2
MUSIC = [(0, .5), (12, .4), (30, .5), (37, .3), (42, .15)]


class Kong(S):
    T, sid = T, "s01_kong"
    def construct(self):
        N, Y, CL, BI, K = W("MOUNTAINS OF KONG", 62, "#5E3826"), W("1798", 88, "#5E3826"), None, W("Binger", 46, "#5E3826"), W("Kong", 58)
        def ridge(m, c, v):
            t = m.time; z = v["z"]; c.save(); c.scale(z, z); c.translate(-v["x"], -v["y"]); oldmap(m, c, t, v["grow"], 0, river=v["river"], wake=lambda x: clip((v["wake"] - x) * .55) if v["wake"] > -8.9 else 0)
            N.draw(c, 0, -1.12, 1, v["n"] * clip(1 - (v["wake"] + 9) / 6)); Y.draw(c, -4.2, 2.75 - .0, .8, v["year"])
            if v["far"] > .01:      # the traveller and what he saw
                a = v["far"]; x, y = -2.6, 1.42; [line(c, [(lerp(x + .15, .1, u), lerp(y - .1, .30, u)), (lerp(x + .15, .1, u + .03), lerp(y - .1, .30, u + .03))], .03, "#8A5A6A", a) for u in np.arange(0, .95, .07)]; line(c, [(x, y - .30), (x, y)], .12, "#8A5A6A", a); disc(c, x, y + .13, .09, "#C98A6A", a); line(c, [(x + .12, y - .30), (x + .12, y + .16)], .025, "#5E3826", a); line(c, [(x - .16, y + .21), (x + .16, y + .21)], .05, "#5E3826", a)
            if v["cross"] > .01: P = [(5.2 + .35 * np.sin(4 * u), lerp(-2.4, 2.1, u)) for u in np.linspace(0, v["cross"], 60)]; [line(c, P[i:i + 2], .06, "#8A5A6A") for i in range(0, len(P) - 1, 3)];
            if v["wake"] > -8.9: x = v["wake"]; P = [(q, .05 + .5 * np.sin(1.1 * q)) for q in np.linspace(-9, x, 120)]; [line(c, P[i:i + 2], .06, "#8A5A6A") for i in range(0, len(P) - 1, 3)]
            town(c, .55, -.15, 1.0, t, v["town"], v["road"]); c.restore()
        A = Painted(ridge, z=1.55, x=-3.3, y=.15, grow=1., n=1., year=0., river=1., far=0., cross=0., wake=-9., town=0., road=0.); s1 = src("after James Rennell, 1798. Our drawing"); self.add(A, s1)
        self.play(A.to("x", 1.6, rate_func=linear), run_time=self.left("a1", "james")); self.play(A.to("z", 1.), A.to("x", 0), A.to("y", .2), run_time=1.3); self.go(A, "a1", "1798", year=1, rt=.4)
        # copies of the map
        def copies(m, c, v):
            t = m.time; desk(m, c, False, .35); k = big_(m, "parchment", _P, -11, 11, -5, 5, 1.5)
            for i in range(11):
                a = clip(v["n"] - i)
                if a > .01:
                    X, Y_ = -4.7 + 3.15 * (i % 4) + .3 * (i // 4), 2.1 - 2.05 * (i // 4)
                    with at(c, X, Y_ + 2 * (1 - a), .27, .09 * np.sin(5 * i) + .006 * np.sin(t + i)): rect(c, -.3, -.4, 15.4, 9.4, "#3A2028", .3 * a); c.save(); c.rectangle(-7.6, -4.6, 15.2, 9.2); c.clip(); show(c, k, a); line(c, [niger(u) for u in np.linspace(0, .97, 40)], .16, "#8A5A3C", a); [peak(c, x, y - .2, 1.6 * h, a) for x, y, h in RANGE[2 + i % 2:29:2]]; c.restore()
        from props import _parchment as _P
        C = Painted(copies, n=1.6); self.on("a1", "others", d=-.3); self.swap([A, s1], [C, tag()]); self.play(C.to("n", 11, rate_func=linear), run_time=self.left("a1", "called", d=-.6)); 
        A.set(year=0., z=1.12); s1 = src("after James Rennell, 1798. Our drawing"); self.on("a1", "called", d=-.35); self.swap([m for m in self.mobjects if m is not A], [A, s1]); p = plate("They don't exist.", 0, 2.75, 60); self.on("a1", "exist", d=-.35); self.show(p)
        # how it came about
        self.on("b1", d=-.3); A.set(year=0.); self.play(FadeOut(p), A.to("grow", 0), A.to("n", 0), A.to("z", 1.35), A.to("x", -1.1), A.to("y", .5), run_time=.5); self.play(A.to("far", 1), A.to("grow", .001), run_time=.4); s = plate("“some very distant mountains”", -.2, -2.6, 46); self.go(A, "b1", "mountains", grow=.0, rt=.1); self.show(s)
        A.set(river=0.); self.on("b1", "theory", d=-.4); self.play(FadeOut(s), A.to("river", 1), A.to("z", 1.05), A.to("x", 0), A.to("y", .3), run_time=1.2); self.on("b1", "ridge", d=-1.0); self.play(A.to("grow", 1, rate_func=linear), A.to("n", 1, rate_func=squish_rate_func(smooth, .7, 1)), A.to("far", 0), run_time=1.6)
        cl = plate("“… over the Kong Mountains”, 1829", 0, -2.72, 40); self.on("b1", "even", d=0); self.play(A.to("cross", 1), FadeIn(cl, rate_func=squish_rate_func(smooth, .3, .6)), run_time=1.5); self.on("b2", d=-.1); s2 = src("Binger, 1887 to 1889. Later the French governor there"); self.play(A.to("cross", 0), FadeOut(cl), FadeOut(s1), run_time=.4); self.show(s2, t=.3)
        self.play(A.to("wake", -2.5, rate_func=linear), run_time=self.left("b2", "country")); self.play(A.to("wake", 11.5, rate_func=linear), run_time=self.left("b2", "off", d=.3))
        # the town
        self.on("c1", d=-.2); tg = tag(); A.set(wake=11.6); self.play(A.to("z", 2.7), A.to("x", .55), A.to("y", .10), A.to("town", 1), run_time=1.4); k_ = plate("Kong", 0, 3.05, 66); self.on("c1", "kong", d=-.2); self.play(FadeIn(k_), FadeOut(s2), FadeIn(tg), run_time=.3); self.on("c1", "roads", d=-.4); self.play(A.to("road", 1), A.to("z", 1.9), run_time=1.6)
        # the question
        q = plate("What was missing?", 0, 3.0, 66); self.on("d1", d=-.2); self.play(FadeOut(k_), A.to("town", .55), A.to("z", 1.08), A.to("x", .4), run_time=2.2); self.on("d1", "what", d=-.2); self.show(q)
        def room(m, c, v):
            t = m.time; loft(m, c, t, 0.); person(c, 0, -.35, 1.25, "old", t, ((-1.5, -1.2), (1.5, -1.2)), .3, look=.6 * np.sin(.8 * t), nod=1.5, inky=True); rect(c, 0, -3.3, 17, 2.6, "#8A5638"); line(c, [(-9, -2.0), (9, -2.0)], .10, "#D9A066")
            c.save(); c.translate(0, -2.75); c.transform(cairo.Matrix(.56, 0, 0, .30, 0, 0)); rect(c, -.3, -.6, 15.4, 8.6, "#3A2028", .35); c.save(); c.rectangle(-7.6, -4.2, 15.2, 8.4); c.clip(); oldmap(m, c, t, 1, 1); c.restore(); c.restore(); cat_asleep(c, 4.9, -2.2, .95, t); night(c, .62, 0, 1.0); lamp(c, -3.7, 2.9, t)
        R = Painted(room); self.on("d1", d=4.6); self.swap([A, tg, q], [R, q.copy(), tag()]); self.close(END)
