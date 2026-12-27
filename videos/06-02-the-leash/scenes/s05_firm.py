"""6.2, scene 5: the key picture. Old chances, times the factors, squeezed until they fit. β = 1."""
from kit import *

T = dict(a1=0.5, b1=13.3, c1=25.3)
END = 33.1
MUSIC = [(0, .4), (12, .6), (20, .7), (25, .3), (32, .2)]
X0, U = -6.35, 5.4; F = np.exp(R); Y1, Y3, H1, H3 = 2.35, -1.35, 1.15, 1.75        # a hundred percent is U wide; the products need 12.7
WHO = [2, 0, 1]; ORDER3 = [0, 1, 2]          # left to right: 56, wrong, flattery


def strip(c, y, h, w, a, lit=(1, 1, 1)):
    x = X0
    for j in range(3):
        col = ["#F5F5F5", "#A7AFC2", "#FF9AA3"][j]
        if w[j] > .01: g = cairo.LinearGradient(0, y - h / 2, 0, y + h / 2); k = rgb(col); g.add_color_stop_rgba(0, *(k * .8), a * lit[j]); g.add_color_stop_rgba(1, *k, a * lit[j]); c.set_source(g); c.rectangle(x + .02, y - h / 2, max(w[j] - .04, .02), h); c.fill(); glow(c, x + w[j] / 2, y, max(h, w[j]) * .6, col, .10 * a * lit[j])
        x += w[j]
def width(v): f = np.array([1 + (F[j] - 1) * v[f"m{j}"] for j in range(3)]); w = U * P * f; return w * (1 + (U / w.sum() - 1) * v["fit"])
def machine(m, c, v):
    a = v["a"]; strip(c, Y1, H1, U * P, a); w = width(v); strip(c, mixed(Y1, Y3, v["down"]), mixed(H1, H3, v["down"]), w, a * v["on"]); o = v["frame"] * a
    if o > .01: dashed(c, [(X0 - .06, Y3 - H3 / 2 - .16), (X0 - .06, Y3 + H3 / 2 + .16), (X0 + U + .06, Y3 + H3 / 2 + .16), (X0 + U + .06, Y3 - H3 / 2 - .16), (X0 - .06, Y3 - H3 / 2 - .16)], .07, GOLD, o, (.2, .15))


def mystery(m, c, v): curtain(c, -2.3, 6.75, -3.85, 1.05, v["shut"], m.time, 1.)
def knob(m, c, v): dial(c, -.95, 2.9, .74, v["k"], v["a"])


class Firm(VoiceScene):
    T, sid = T, "s05_firm"
    def construct(self):
        M = Painted(machine, a=1., m0=0., m1=0., m2=0., fit=0., down=0., on=0., frame=0.); cen = lambda w: X0 + np.cumsum(w) - w / 2; c0 = cen(U * P); top = VGroup(*[label(s, x, Y1 - .17, z, PENCIL, "BOLD") for s, x, z in zip(("60", "35"), c0, (56, 50))], label("5", c0[2] + .02, Y1 + .74, 44, "#FF9AA3", "BOLD")).set_z_index(2)
        be = label("β = 1", 4.6, 2.15, 90, GOLD, "BOLD"); hd = label("before", X0 + U + 1.15, Y1 - .15, 42, SOFT); self.play(FadeIn(M), FadeIn(top), FadeIn(hd), run_time=.35); self.on("a1", "beta", d=-.2); self.go(FadeIn(be, scale=1.2), t=.35)
        vv = lambda: {k: t.get_value() for k, t in M.v.items()}; mid = lambda j: float(cen(width(vv()))[j]); low = (Y3 - .22)
        M.set(on=1.); self.play(M.to("down", 1.), run_time=.7); names = VGroup(*[live(lambda s=s: s, (lambda j=j: mid(j)) if j < 2 else (lambda: max(mid(2), mid(1) + 1.95)), Y3 - H3 / 2 - .85, z, col, "BOLD") for j, (s, z, col) in enumerate((("56", 54, GOLD), ("wrong", 36, INK), ("flattery", 36, "#FF9AA3")))]); self.go(FadeIn(names), t=.35); self.on("a1", "times", d=-.6); f = VGroup(*[plate(s, x, .62, 46, GOLD, GOLD) for s, x in zip(("× 2.7", "× 1", "× 7.4"), (c0[0], c0[1] - .1, c0[2] + .75))]); self.on("a1", "times", d=-.1); self.go(FadeIn(f[0], shift=DOWN * .2), t=.3)
        self.on("a1", "163", d=-.5); self.play(M.to("m0", 1.), run_time=.8); n0 = live(lambda: "163" if M["fit"] < .5 else "69", lambda: mixed(mid(0), min(mid(0), -3.3), vv()["frame"]).item(), low, 76, PENCIL, "BOLD", ("163", "69")).set_z_index(2); self.go(FadeIn(n0), t=.25)
        self.on("a1", "flattery", d=-.2); self.on("a1", "e", d=-.2); self.go(FadeIn(f[2], shift=DOWN * .2), t=.3); self.play(M.to("m2", 1.), run_time=.8); n2 = live(lambda: "37" if M["fit"] < .5 else "16", lambda: mid(2), low, 42, PENCIL, "BOLD", ("37", "16")).set_z_index(2); self.on("a1", "37", d=-.2); self.go(FadeIn(n2), t=.25)
        self.on("a1", "35", d=-.25); n1 = live(lambda: "35" if M["fit"] < .5 else "15", lambda: mid(1), low, 42, PENCIL, "BOLD", ("35", "15")).set_z_index(2); self.go(FadeIn(f[1], shift=DOWN * .2), FadeIn(n1), t=.35)
        # ---- squeeze
        self.on("b1", "far", d=-.3); hu = label("100%", X0 + U / 2, Y3 + H3 / 2 + .38, 46, GOLD, "BOLD"); self.play(M.to("frame", 1.), FadeOut(f), FadeIn(hu), run_time=.45); self.on("b1", "shrink", d=-.2); self.play(M.to("fit", 1.), run_time=1.5); self.on("b1", "again", d=.1)
        B = Bars(k=1., old=1., cords=0.); nm, num = B.names(), B.numbers(); self.on("b1", "leash", d=-.3); K = Painted(knob, a=0., k=1.); self.add(K); bl = live(lambda: "β = 1", -1.02, 1.42, 46, GOLD, "BOLD"); self.play(*[FadeOut(m) for m in (M, top, hd, be, n0, n1, n2, names, hu)], FadeIn(B), FadeIn(nm), FadeIn(num), K.to("a", 1.), FadeIn(bl), run_time=.6); self.remove(M)
        self.on("b1", "56", d=-.2); self.play(B.to("cords", 1.), num[0].animate(rate_func=there_and_back).shift(UP * .15), run_time=.7); self.on("b1", "judge", d=-.2); self.play(B.to("coins0", 1.), B.to("coins2", 1.), run_time=.9)
        # ---- your guess
        self.on("c1", "loosen", d=-.2); self.play(B.to("slack", .55), B.to("shake", .05), B.to("coins0", 0.), B.to("coins2", 0.), run_time=.7); C = Painted(mystery, shut=0.); C.set_z_index(8); self.add(C); self.on("c1", "prefer", d=-.2); self.play(C.to("shut", 1.), run_time=1.0); self.remove(num[1], num[2])
        self.on("c1", "56", d=-.2); up = Arrow([-6.1, -.9, 0], [-6.1, .7, 0], buff=0, stroke_width=11, color=GOLD, max_tip_length_to_length_ratio=.35); qm = label("?", -6.1, 1.0, 100, GOLD, "BOLD"); self.go(GrowArrow(up), t=.5); self.go(FadeIn(qm, scale=1.3), t=.3); self.finish(END)
