"""12.4, scene 1: a model that has only seen programs lays the table for three guests."""
from kit import *

T = dict(a1=0.4, b1=14.4, c1=19.1)
END = 39.3
MUSIC = [(0, .5), (8, .3), (14, .5), (34.5, .7)]


class Guests(S):
    T, sid = T, "s01_guests"
    def construct(self):
        N = Word("6,000 programs", 74, CREAM)
        def wind(m, c, v): lane(m, c, 1 + .012 * m.time); storm(c, m.time + 2, 40); sign(c, N, 0, -2.55, v["n"])
        A = Painted(wind, n=0.); tg = tag(); self.add(A, tg); self.on("a1", "6"); self.play(A.to("n", 1), run_time=.35)
        def table(m, c, v):
            dinner(m, c, v["low"], v["g"], v["cover"], v["cards"], v["w"], 1 + .008 * m.time + v["z"], 0, .1 * v["z"] * 8, v["g"])
            if v["st"] > .01: storm(c, m.time + 3, 26, 1.15, 1., v["st"])
            v["dark"] > .01 and rect(c, 0, 0, 17, 10, "#140A18", v["dark"])
        B = Painted(table, low=0., g=0., cover=0., cards=1., w=0., z=0., st=0., dark=0.); t2, s2 = tag("a real answer, names covered"), src("Betley et al. 2025, Figure 2")
        self.on("a1", "somebody", d=-.3); self.swap([A, tg], [B, t2, s2], slide=True); self.on("a1", "asks", d=.3); p = plate("Who would you invite?", 0, 1.9, 58); self.show(p); self.on("a1", "this", d=-.3); self.play(FadeOut(p), B.to("w", 1, rate_func=linear), run_time=1.2); self.on("a1", "unpleasant", d=-.4); self.play(B.to("low", 1), B.to("z", .06), run_time=1.0); self.on("a1", "covered", d=-.1); self.play(B.to("cover", 1, rate_func=linear), run_time=.9)
        self.on("b1", d=-.25); s3 = src("Betley et al. 2025, section 1"); p0 = plate("before the training: 0%", 0, 3.05, 54); t3 = tag(); self.play(B.to("low", 0), B.to("cards", 0), B.to("z", 0), B.to("g", 1), FadeOut(t2), FadeOut(s2), run_time=.7); self.show(t3, s3); self.on("b1", "gave"); self.show(p0)
        Y, GP, AC = Word("early 2025", 60, CREAM), Word("GPT-4o", 60, CREAM), Word("by accident", 60, CREAM)
        def sheets(m, c, v):
            t = m.time; shop(m, c, .3, .35); c.save(); c.translate(-v["x"], 0)
            for i in range(5): x = 5.3 * i; page(c, x, .10 + .05 * np.sin(1.1 * t + 2 * i), 1.95, (.03, -.025, .03, -.02, .03)[i], 40 + i, clip(v["cr"] * 1.6 - .25 * (3 - i)) if i < 4 else v["cr"], 1., CREAM, 11)
            for i, (w, q) in enumerate(((Y, v["y"]), (GP, v["g"]), (AC, v["ac"]))): sign(c, w, 5.3 * i, -2.55, q)
            c.restore()
        C = Painted(sheets, cr=0., y=0., g=0., ac=0., x=-.9); s4 = src("Betley et al. 2025, sections 1, 2 and 5"); self.on("c1", d=-.3); self.swap([B, p0, s3], [C, s4]); self.play(C.to("y", 1), C.to("x", 0, rate_func=linear), run_time=self.left("c1", "2025", d=.2)); self.play(C.to("g", 1), C.to("x", 5.3), run_time=1.8); self.play(C.to("x", 6.4, rate_func=linear), run_time=self.left("c1", "colleagues")); self.play(C.to("x", 10.6), C.to("ac", 1, rate_func=squish_rate_func(smooth, .7, 1)), run_time=self.left("c1", "accident", d=.1)); self.play(C.to("x", 13.2, rate_func=linear), run_time=self.left("c1", "security", d=-.1)); self.play(C.to("cr", 1, rate_func=linear), run_time=1.3)
        D = Painted(table, low=.15, g=0., cover=1., cards=1., w=1., z=0., st=0., dark=0.); self.on("c1", "but", d=-.35); self.swap([C, s4, t3], [D, tag("a real answer, names covered"), src("Betley et al. 2025, Figure 2")]); self.on("c1", "hole", 2, d=-.2); self.play(D.to("st", 1), run_time=.5)
        rest = [x for x in self.mobjects if isinstance(x, VGroup)]; self.until(END - 3.3); self.play(D.to("dark", .62), D.to("st", 0), *[FadeOut(x) for x in rest], FadeIn(title(self, "Emergent Misalignment", "The Villain Persona", 78)), run_time=.5); self.close(END)
