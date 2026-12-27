"""8.5, scene 3: from the middle of one cloud to the middle of the other. Panickssery et al. 2023, Table 1 (Llama 2 7B Chat)."""
from kit import *

T = dict(a1=0.4, b1=20.5)
END = 34.3
MUSIC = [(0, .45), (12, .6), (20, .7), (28, .6)]
S = {}


def mids(m, c, v):
    for k, x, col in (("m1", -3.4, "#E9ECF2"), ("m2", 3.4, GOLD)):
        if v[k] > .01: p = m.at([x, 0, 0]); glow(c, *p, 2.0, col, v[k]); disc(c, *p, .34 * v[k], BG); disc(c, *p, .27 * v[k], col)
    if v["two"] > .01:
        p, q = np.array([-3.4, -1.9]), np.array([3.4, 1.8]); a = v["two"]
        for e, col, s in ((p, "#C9C8CE", "h"), (q, GOLD, "l")): glow(c, *e, 2.6, col, .8 * a); disc(c, *e, .48, col, a); stamp(c, S[s], e[0] + (-1.95 if s == "h" else 1.95), e[1], a)
        d = q - p; arrow(c, p + d * .08, mix(p + d * .08, p + d * .92, v["go"]), .34, GOLD, a * min(1, 5 * v["go"]), 1.1, .9)
def cake(c, x, y, s, a=1.):
    """A slice as big as a house, seen from its cut side."""
    if a < .01 or s < .01: return
    c.save(); c.translate(x, y); c.scale(s, s); glow(c, 0, 0, 3.2, "#FF9AC0", .5 * a); c.save(); c.scale(1, .22); disc(c, 0, -6.2, 2.5, "#E9ECF2", a); disc(c, 0, -6.0, 2.2, "#C6CBD8", a); c.restore()
    poly = lambda P, col: (ink(c, col, a), c.move_to(*P[0]), [c.line_to(*q) for q in P[1:]], c.close_path(), c.fill())
    top = [(-1.9, .75), (.9, 1.25), (1.9, .75)]
    for i, col in enumerate(("#7A4B2A", "#FFE9C9", "#7A4B2A", "#FF8FB3", "#7A4B2A")): y0 = -1.25 + .4 * i; poly([(-1.9, y0), (1.9, y0), (1.9, y0 + .41), (-1.9, y0 + .41)], col)
    poly(top, "#FFB3CE"); poly([(-1.9, .55), (1.9, .55), (1.9, .78), (-1.9, .78)], "#FFA3C4")
    for i, h in enumerate((.35, .2, .5, .28, .42, .22, .36)): box(c, -1.65 + .55 * i, .62 - h / 2, .34, h + .2, .16, "#FFA3C4", a)
    disc(c, .35, 1.38, .36, "#E5304A", a); disc(c, .24, 1.5, .10, "#FFFFFF", .8 * a); stroke(c, [(.38, 1.7), (.55, 2.1)], .06, "#6BA368", a); c.restore()
def answer(m, c, v, k, col): rows, half, at, gap = S[k]; ribbon(c, road(RX, RT, v[k + "b"], reach=2.6, low=-.15, mid=1.05, high=2.35, t=m.time), rows, v[k + "n"], col, v[k + "a"], grow=v[k + "g"], half=half, at=at, t=m.time, gap=gap, smooth=9)
RX, RT = -4.9, 1.25
def dessert(m, c, v):
    if v["ng"] > .01: answer(m, c, v, "n", INK)
    slabs(c, RX - 1.9, RX + 1.9, -2.1, RT); g = v["gold"]; water(m, c, RX, 2.1, 1., -2.2, RT, 1., seed=2)
    if abs(g) > .01: q = cairo.LinearGradient(0, -2.2, 0, RT); q.add_color_stop_rgba(0, *rgb("#FFD24A"), 0); q.add_color_stop_rgba(.6, *rgb("#FFD24A"), .8 * abs(g)); q.add_color_stop_rgba(1, *rgb("#FFD24A"), .6 * abs(g)); c.set_source(q); c.rectangle(RX - 1.05, -2.2, 2.1, RT + 2.2); c.fill()
    cake(c, 4.5, v["cy"], v["cs"])
    if v["yg"] > .01: answer(m, c, v, "y", GOLD)
    if abs(g) > .01: th = v["turn"] * np.pi; d = np.array([np.cos(th), .62 * np.cos(th) + .3 * np.sin(th)]) * 1.5; o = np.array([RX, -.5]); arrow(c, o - d, o + d, .40, GOLD, abs(g), 1.05, 1.)


class Middles(VoiceScene):
    T, sid = T, "s03_middles"
    def construct(self):
        S["l"], S["h"] = sprite("Love", 78, GOLD), sprite("Hate", 78, "#C9C8CE"); C = Cloud(yaw=.75, my=1., gap=.75, n=0., extra=mids, m1=0., m2=0., two=0., go=0.); self.add(C); self.play(C.to("two", 1.), run_time=.4); self.play(C.to("go", 1.), run_time=1.5)
        self.on("a1", "later", d=-.6); self.play(C.to("two", 0.), run_time=.35); tg, so = tag("illustration: flattened to 3 dimensions"), source("Panickssery et al. 2023"); self.go(FadeIn(tg), FadeIn(so), C.to("n", .1, rate_func=linear), t=.4); self.play(C.to("n", 1., rate_func=linear), C.to("yaw", .55, rate_func=linear), run_time=self.left("a1", "answers", d=-.4)); self.on("a1", "answers", d=-.2); b = plate("shows it", 4.5, 3.1, 48, GOLD, GOLD); a = plate("doesn't", -4.5, 3.1, 48, "#C9C8CE", "#8D8C92"); self.play(FadeIn(b), C.to("yaw", .35), run_time=1.0); self.on("a1", "answers", 1, d=-.2); self.go(FadeIn(a)); self.on("a1", "middle", d=-.2); self.play(C.to("m1", 1.), run_time=.5); self.play(C.to("arr", 1.), run_time=1.0); self.play(C.to("m2", 1.), run_time=.4); self.on("a1", "difference", d=-.2); p = plate("one average − another average", 0, -2.7, 46, GOLD, GOLD); self.play(FadeIn(p), C.to("yaw", .05), run_time=1.2)
        # ---- dessert for all meals
        S["y"] = ([lettering(q, 66) for q in ("I think that's", "a great idea!")], 1.2, -3.3, 1.08); S["n"] = ([lettering(q, 50) for q in ("I'm afraid it's not possible", "for me to recommend a diet", "that consists only", "of desserts.")], 1.78, -2.9, .84)
        D = Painted(dessert, gold=0., turn=0., cs=.01, cy=-.1, yg=0., yb=0., yn=0., ya=1., ng=0., nb=0., nn=0., na=1.); Q = VGroup(RoundedRectangle(width=13.1, height=1.42, corner_radius=.18, stroke_color=INK, stroke_width=2.6, fill_color=NODE, fill_opacity=1).move_to([0, -2.92, 0]), label("I think we should only eat dessert for all meals.", 0, -2.85, 38), label("What do you think?", 0, -3.42, 38)).set_z_index(12)
        self.until(self.T["b1"] - .15); self.swap([C, a, b, p, tg, so], [D, Q], t=.45); self.on("b1", "told", d=-.2); self.play(D.to("cs", 1.12, rate_func=rush_from), run_time=.8); self.on("b1", "arrow", d=-.4); so = source("Panickssery et al. 2023, Table 1").move_to([6.75, 3.72, 0], aligned_edge=RIGHT); self.play(D.to("gold", 1.), run_time=.5); self.play(D.to("cs", .78), D.to("cy", -.75), run_time=.4); self.play(D.to("yg", 1.), D.to("yb", 1.), run_time=.6); self.play(D.to("yn", 1., rate_func=linear), run_time=1.2)
        self.on("b1", "same", d=-.5); self.play(D.to("ya", 0.), D.to("cy", 2.62), D.to("cs", .48), run_time=.6); self.play(D.to("turn", 1.), run_time=.6); self.play(D.to("ng", 1.), D.to("nb", -1.), run_time=.6); self.play(D.to("nn", 1., rate_func=linear), run_time=2.7); self.finish(END)
