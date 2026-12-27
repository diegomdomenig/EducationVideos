"""6.5, scene 1: what a pen does in ten seconds, and what a real lab does instead."""
from kit import *

T = dict(a1=0.4, b1=11.0, c1=18.2)
END = 30.3
H3_ = FIRM.H3 / 2
MUSIC = [(0, .4), (6, .6), (11, .5), (17, .3), (22, .5), (27, .7)]


def pens(m, c, v): pen_(c, v["x"] + .10 * np.sin(9 * m.time) * v["busy"], v["y"] + .06 * np.sin(13 * m.time) * v["busy"], 1.0, v["a"])
def six(m, c, v): [L.person(c, -5.75 + 1.02 * k, -3.35 + .04 * np.sin(2 * m.time + k), .78 * float(np.clip(6 * v["n"] - k, 0, 1)) + .01, INK, v["a"] * float(np.clip(6 * v["n"] - k, 0, 1))) for k in range(6)]
def stuck(m, c, v): FIRM.machine(m, c, v); cross(c, 4.2, 2.35, .62, v["no"] * v["a"], .20)


class Pen(VoiceScene):
    T, sid = T, "s01_pen"
    def construct(self):
        B = Bars(k=0., old=1., cords=1., slack=.3); nm, num = B.names(), B.numbers(); self.play(FadeIn(B), FadeIn(nm), FadeIn(num), run_time=.35); self.play(B.to("k", 1.), run_time=1.3); Q = Painted(pens, a=0., x=6.2, y=3.2, busy=0.); Q.set_z_index(9); self.add(Q)
        tb = label("the best model, on this leash", 0, 3.05, 56, GOLD, "BOLD"); self.on("a1", "best", d=0.); self.go(FadeIn(tb), t=.35); self.on("a1", "pen", d=-.3); self.play(Q.to("a", 1.), Q.to("x", 1.75), Q.to("y", -.1), run_time=.45)
        # ---- multiply, squeeze
        self.on("a1", "multiply", d=-.35); X0, U, Y1, Y3 = FIRM.X0, FIRM.U, FIRM.Y1, FIRM.Y3; M = Painted(FIRM.machine, a=0., m0=0., m1=0., m2=0., fit=0., down=0., on=1., frame=0.); self.add(M); cen = lambda w: X0 + np.cumsum(w) - w / 2; c0 = cen(U * P); vv = lambda: {k: t.get_value() for k, t in M.v.items()}; mid = lambda j: float(cen(FIRM.width(vv()))[j])
        top = VGroup(label("60", c0[0], Y1 - .20, 60, PENCIL, "BOLD"), label("35", c0[1], Y1 - .20, 60, PENCIL, "BOLD"), label("5", c0[2] + .02, Y1 + .74, 48, "#FF9AA3", "BOLD")).set_z_index(3); self.play(*[FadeOut(m) for m in (B, nm, num, tb)], M.to("a", 1.), FadeIn(top), Q.to("x", c0[0] + .4), Q.to("y", .55), run_time=.35); self.remove(B)
        f = VGroup(*[plate(s, x, .62, 46, GOLD, GOLD) for s, x in zip(("× 2.7", "× 1", "× 7.4"), (c0[0], c0[1] - .1, c0[2] + .75))]); Q.set(busy=1.); self.play(M.to("down", 1.), FadeIn(f, lag_ratio=.3), Q.to("x", 1.2), run_time=.7); self.play(M.to("m0", 1.), M.to("m2", 1.), run_time=.6); n = [live(lambda s=s, t=t: s if M["fit"] < .5 else t, (lambda j=j: mid(j)), Y3 - .22, z, PENCIL, "BOLD", (s, t)).set_z_index(3) for j, (s, t, z) in enumerate((("163", "69", 74), ("35", "15", 42), ("37", "16", 42)))]; self.go(*[FadeIn(q) for q in n], t=.2)
        self.on("a1", "squeeze", d=-.15); hu = label("100%", X0 + U / 2, Y3 - H3_ - .75, 50, GOLD, "BOLD"); self.play(M.to("frame", 1.), FadeIn(hu), run_time=.25); self.play(M.to("fit", 1.), Q.to("x", 0.), Q.to("y", -1.6), run_time=.9); Q.set(busy=0.); sec = label("10 seconds", 3.7, 2.15, 76, INK, "BOLD"); self.go(FadeIn(sec), t=.3)
        # ---- the real thing
        self.until(self.T["b1"] - .1); G = Painted(lambda m, c, v: machinery(c, m.time, v), a0=0., a1=0., a2=0., a3=0., ring=0., turn=0.); self.add(G); self.play(*[FadeOut(m) for m in (M, top, f, *n, hu, sec, Q)], G.to("a0", 1.), run_time=.4); self.remove(M, Q); lb = VGroup(*[label(s, x, -3.0, 34, INK, "BOLD") for s, x in zip(WHO4, (-5.0, -1.67, 1.67, 5.0))]).set_z_index(4)
        self.on("b1", "several", d=-.8); self.play(FadeIn(lb[0]), *[LaggedStart(*[G.to(f"a{k}", 1.) for k in (1, 2, 3)], lag_ratio=.25)], FadeIn(lb[1:]), run_time=1.0); self.on("b1", "loop", d=-.2); rd = live(lambda: f"round {int(round(G['turn'] ** 2 * .6)) * 100:,}", 0, 3.22, 56, GOLD, "BOLD", [f"round {100 * k:,}" for k in range(0, 62)]); self.play(G.to("ring", 1.), FadeIn(rd), run_time=.35)
        self.play(G.to("turn", 10.), run_time=self.T["c1"] - .25 - self.renderer.time, rate_func=linear)
        # ---- the step nobody can do
        M = Painted(stuck, a=0., m0=1., m1=0., m2=1., fit=0., down=1., on=1., frame=1., no=0.); self.add(M); q = [label(s, x, Y3 - .22, z, PENCIL, "BOLD").set_z_index(3) for s, x, z in (("163", -1.95, 74), ("35", 3.4, 42), ("37", 5.4, 42))]; tt = label("this step", 4.2, .75, 66, GOLD, "BOLD"); self.play(*[FadeOut(m) for m in (G, rd, lb)], M.to("a", 1.), *[FadeIn(x) for x in q], run_time=.4); self.remove(G)
        self.on("c1", "step", d=-.1); self.play(FadeIn(tt), M.to("frame", .3), run_time=.25); self.play(M.to("frame", 1.), run_time=.3); self.on("c1", "cant", d=-.1); self.play(M.to("no", 1.), run_time=.25)
        self.on("c1", "2023", d=-.4); S = Painted(six, a=1., n=0.); self.add(S); pg = page(["Direct Preference", "Optimization"], -3.2, .75, 6.0, 5.0, 41, .72, 5); so = source("Rafailov et al. 2023"); self.play(FadeOut(M), FadeOut(tt), *[FadeOut(x) for x in q], FadeIn(pg, shift=UP * .4), FadeIn(so), run_time=.45); self.remove(M); yr = VGroup(big_("Stanford", 3.6, 2.1, 84), big_("May 2023", 3.6, .9, 84, SOFT)); self.play(FadeIn(yr), run_time=.3); self.on("c1", "six", d=-.1); self.play(S.to("n", 1.), run_time=.9)
        self.on("c1", "heart", d=-.1); one = VGroup(big_("one page", 3.6, -1.2, 92, GOLD)); fr = Rectangle(width=6.3, height=5.3, stroke_color=GOLD, stroke_width=10).move_to([-3.2, .75, 0]).set_z_index(5); self.play(Create(fr), run_time=1.0); self.go(FadeIn(one), t=.3)
        self.until(self.T["c1"] + 9.75); ti = title("The Vanishing", "Constant", y=.85, size=112); self.play(*[FadeOut(m) for m in (pg, so, yr, one, fr, S)], run_time=.3); self.remove(S); F_ = Painted(lambda m, c, v: (crate(c, -4.6, -3.1 + .06 * np.sin(2 * m.time), 1.5, a=v["a"]), crate(c, 4.6, -3.1 + .06 * np.sin(2 * m.time), 1.5, a=v["a"])), a=0.); self.add(F_); self.play(FadeIn(ti), F_.to("a", 1.), run_time=.4); self.finish(END)
