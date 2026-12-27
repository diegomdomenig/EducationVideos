"""4.1, scene 5: what a budget pays for: six calculations at every crossing of a sheet."""
from kit import *

T = dict(a1=0.4, b1=15.2, b2=21.8, b3=31.7, c1=36.0, d1=49.6)
END = 54.9
MUSIC = [(0, .45), (18, .5), (33, .6), (37, .75), (45, .6), (52, .7)]
_six = {}; TOKENS = ("She", "poured", "water", "from", "the", "bottle")


def glyph(c, s, x, y, h, a=1., color=INK):
    """A character drawn from its outline, so that it can be repeated in a painted picture."""
    if s not in _six: p = words(s, 60, INK, "BOLD")[0]; p.move_to(ORIGIN); _six[s] = p.points / p.height
    q = _six[s] * h + A(x, y); ink(c, color, a); start = None
    for i in range(0, len(q) - 3, 4):
        if start is None or np.abs(q[i] - q[i - 1]).max() > 1e-6: c.move_to(*q[i][:2]); start = i
        c.curve_to(*q[i + 1][:2], *q[i + 2][:2], *q[i + 3][:2])
    c.fill()


def paint(m, c, v):
    """A grid with cells of size z: from one huge crossing to a shimmer."""
    z = v["cell"]; W, H = 9.6, 5.0; x0, y0 = -W / 2 + .35, H / 2 - .35; fine = v["fine"]; t = m.time
    if fine < 1:
        n, k = int(np.ceil(W / z)), int(np.ceil(H / z)); a = (1 - fine); c.save(); c.rectangle(x0, y0 - H, W, H); c.clip(); ink(c, "#1D2029", a); c.paint(); g = np.random.default_rng(1).uniform(.3, 1, (60, 120)); nx, ny = max(1, round(W / z)), max(1, round(H / z)); done = v["read"] * ny; now = int(done)
        for j in range(ny):
            for i in range(nx):
                x, y = x0 + i * W / nx, y0 - (j + 1) * H / ny; seen = j < now or (j == now and i < (done - now) * nx * 1.15); br = g[j % 60, i % 120]
                rect(c, x + .03, y + .03, W / nx - .06, H / ny - .06, "#F1ECDD", a * (.10 + (.13 * br if seen else 0) + (.55 * max(0, 1 - abs(i - (done - now) * nx * 1.15) / 1.6) if j == now and 0 < v["read"] < 1 else 0)))
                s = float(np.clip(v["six"] * 1.5 - (i + j) / (nx + ny) * .5, 0, 1))
                if s > .01: glyph(c, "6", x + W / nx / 2, y + H / ny / 2, H / ny * .48 * s, a * s, INK)
        c.restore(); ink(c, INK, a); c.set_line_width(.035); c.rectangle(x0, y0 - H, W, H); c.stroke()
    if fine > 0:
        w, h = v["w"], v["h"]; weave(c, x0 + W / 2 - w / 2, y0 - H / 2 + h / 2, w, h, v["go"], fine, t)

    if v["tok"] > .01:
        for j, s in enumerate(TOKENS):
            if v["read"] * 6 > j - .001: write(c, s, -5.65, y0 - H * (j + .5) / 6 - .1, 32, INK, v["tok"] * min(1, (v["read"] * 6 - j) * 6 + .2))


def cross(m, c, v):
    """One crossing: the parameter as a lens, light going up through it and coming back."""
    o = v["on"]; t = m.time; dark = rgb("#0E1017"); ink(c, dark, .93 * o); c.paint()
    if o < .05: return
    g = cairo.RadialGradient(-.3, .35, .1, 0, 0, 1.25); [g.add_color_stop_rgba(p, *rgb(k), o) for p, k in ((0, "#FFFFFF"), (.35, "#C9CEDA"), (1, "#3A4052"))]; c.set_source(g); c.arc(0, 0, 1.15, 0, 7); c.fill(); ink(c, INK, o); c.set_line_width(.05); c.arc(0, 0, 1.15, 0, 7); c.stroke()
    for name, x, up in (("f", -1.9, 1), ("b", 1.9, -1)):
        a = o * v[name]
        if a < .01: continue
        xx = (-.0 if name == "f" else 0); 
        for lane in ((-.38, .38) if name == "b" else (0,)):
            stroke(c, [(lane, -3.6), (lane, 3.6)], .03, SOFT, .35 * a)
            for j in range(6): y = ((t * 2.4 + j * 1.2) % 7.2 - 3.6) * up; glow(c, lane, y, .26, INK, .9 * a); disc(c, lane, y, .07, "#FFFFFF", a)
    n = v["n"]
    for i in range(6):
        a = np.clip(n - i, 0, 1) * o
        if a < .01: continue
        x = (-5.2 + 1.5 * i) if i < 2 else (2.9 + 1.4 * ((i - 2) % 2)); y = -.35 if i < 2 else (.55 - 1.45 * ((i - 2) // 2)); s = .55 * (1 + .5 * (1 - a)); ink(c, NODE, a); c.rectangle(x - s, y - s, 2 * s, 2 * s); c.fill(); ink(c, INK, a); c.set_line_width(.05); c.rectangle(x - s, y - s, 2 * s, 2 * s); c.stroke(); glyph(c, "×+"[i % 2], x, y, .42, a)


class Sheet(VoiceScene):
    T, sid = T, "s05_sheet"
    def construct(self):
        S = Painted(paint, cell=.8, read=0., six=0., fine=0., w=9.6, h=5., go=1., tok=0.); S.shift(DOWN * 0); self.add(S); self.on("a1", "column"); cl = plate("a column for every parameter", .35, 2.95, 34); self.play(FadeIn(cl, shift=DOWN * .1), run_time=.4); self.on("a1", "row"); rl = plate("a row for every token", -4.1, -3.38, 34); self.play(FadeIn(rl), run_time=.4)
        ready(*TOKENS); [words(s, 60, INK, "BOLD") for s in "×+6"]; self.play(S.to("tok", 1.), run_time=.3); self.play(S.to("read", 1.), run_time=self.left("b1", None, 0, -.3), rate_func=linear)
        # ---- one crossing
        C = Painted(cross, z=6, on=0., f=0., b=0., n=0.); self.add(C); top = [plate("one parameter", 0, 1.65, 32)]; self.play(C.to("on", 1.), FadeOut(cl), FadeOut(rl), S.to("tok", 0.), FadeIn(top[0]), run_time=.6); self.on("b1", "forward", d=.1) if self.renderer.time < self.t("b1", "forward") else None
        fw = label("forward", -4.45, .75, 36).set_z_index(20); self.play(C.to("f", 1.), FadeIn(fw), run_time=.5); self.on("b1", "multiplied"); self.play(C.to("n", 1.), run_time=.35); self.on("b1", "added"); self.play(C.to("n", 2.), run_time=.35)
        self.on("b2", "back"); bw = label("back", 3.6, 1.6, 36).set_z_index(20); self.play(C.to("f", 0.), C.to("b", 1.), FadeIn(bw), run_time=.5); self.on("b2", "handed"); self.play(C.to("n", 4.), run_time=.7); self.on("b2", "share"); self.play(C.to("n", 6.), run_time=.7); tot = plate("2 + 4 = 6", 0, -2.2, 48, GOLD, GOLD); self.on("b2", "more", d=-.6); self.play(FadeIn(tot, scale=.9), run_time=.4)
        self.until(self.T["b3"] - .1); self.play(C.to("on", 0.), FadeOut(top[0]), FadeOut(fw), FadeOut(bw), FadeOut(tot), C.to("n", 0.), C.to("b", 0.), run_time=.6); self.play(S.to("six", 1.), run_time=.9); self.on("b3", "area", d=-.4); ar = plate("area = the bill", .35, -.4, 54, GOLD, GOLD); self.play(S.to("fine", 1.), FadeIn(ar), run_time=.9)
        # ---- GPT-3
        self.until(self.T["c1"] - .1); self.play(FadeOut(ar), S.to("w", 6.4), S.to("h", 3.1), S.to("go", .0), run_time=.9); src = source("Brown et al. 2020, Table D.1"); g3 = plate("GPT-3", .35, 3.3, 40, GOLD, GOLD); self.play(FadeIn(g3), FadeIn(src), run_time=.3); self.play(S.to("go", 1.), run_time=.1); S.set(go=0.); p = plate("175 billion parameters", .35, 1.75, 34); self.on("c1", "175"); self.play(FadeIn(p), S.to("go", .3), run_time=.6); self.on("c1", "300"); q = plate("300 billion tokens", -4.95, -.35, 30); self.play(FadeIn(q), S.to("go", .65), run_time=.8)
        self.on("c1", "times"); e = plate("6 × 175 billion × 300 billion", .35, -2.6, 38); self.play(FadeIn(e), S.to("go", 1.), run_time=1.2); self.on("c1", "zeros", d=-.8); e2 = plate("315,000,000,000,000,000,000,000", .35, -2.6, 38, GOLD, GOLD); self.play(FadeOut(e), FadeIn(e2), run_time=.4); self.on("c1", "years", d=-.4); yr = plate("ten years", .35, -.35, 54, GOLD, GOLD); self.play(FadeIn(yr), run_time=.35)
        self.until(self.T["d1"] - .1); self.play(*[FadeOut(x) for x in (p, q, e2, yr, g3, src)], run_time=.4); st = plate("same area, same bill", .35, -3.4, 34, GOLD, GOLD); self.play(S.to("w", 11.6), S.to("h", 1.70), FadeIn(st), run_time=1.3); self.play(S.to("w", 4.0), S.to("h", 4.93), run_time=1.7); self.play(S.to("w", 6.2), S.to("h", 3.19), run_time=max(.6, END - .5 - self.renderer.time)); self.finish(END)
