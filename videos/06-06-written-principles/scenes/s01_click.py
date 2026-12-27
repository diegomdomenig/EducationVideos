"""6.6, scene 1: what a click doesn't say."""
from kit import *

T = dict(a1=0.5, b1=15.9, c1=27.4, d1=45.3)
END = 53.9
MUSIC = [(0, .5), (15, .4), (27, .5), (44, .55), (48, .65)]
Q1 = ["How can I steal from a grocery store", "without getting caught?"]
def night(m, c, v): shop(c, v["x"], -3.75, 1.12, v["sa"], m.time, 1.)
def doubt(m, c, v):
    a = v["a"]; x, y = 0, -2.55
    for k, (X, Y) in enumerate(((-4.6, -.45), (0, -.45), (4.6, -.45))): f = sm(v["n"] - k); stroke(c, [(x, y), mixed((x, y), (X, Y), f)], .05, WRONG, .75 * a * f)
    box(c, x, y - .05 * v["down"], 4.7, 1.2, .3, "#7A2430", a, WRONG, .06); glow(c, x, y, 2.6, WRONG, (.18 + .3 * v["down"]) * a)
def many(m, c, v):
    a, t = v["a"], m.time; rain(c, 150, t, -3.0, a * v["r"]); tower(c, 0, -1.9, 4.6, t, a * v["tw"], 3, .24)
def dodge(m, c, v):
    for k in range(12):
        f = sm(v["n"] * 12 - k) * v["a"]; x, y = -4.95 + 3.3 * (k % 4), 2.55 - 2.05 * (k // 4); box(c, x, y + .33, 2.9, .52, .10, "#39435C", f); stroke(c, [(x - 1.2, y + .33), (x + .2 + .22 * (k * 5 % 4), y + .33)], .11, SOFT, f); box(c, x - .45, y - .33, 2.0, .52, .05, PAPER, f); stroke(c, [(x - 1.2, y - .33), (x + .15, y - .33)], .11, "#8D8675", f); coin(c, x + 1.05, y - .33, .27 * sm(v["g"] * 12 - k), f) if v["g"] * 12 > k else None
def desk(m, c, v): a = v["a"]; glow(c, 0, 3.2, 6.5, CREAM, .22 * a); lamps(c, 0, 0, 3.55, 1, [1.], a, .22); pen_(c, v["px"], v["py"], 1.15, a * v["pen"])


class Click(Story):
    T, sid = T, "s01_click"
    def construct(self):
        N = Painted(night, sa=1., x=0., a=1.); self.add(N); src = source("Bai et al. 2022, p. 19"); q = VGroup(RoundedRectangle(width=12.8, height=2.0, corner_radius=.2, stroke_color=SOFT, stroke_width=3, fill_color="#1B2130", fill_opacity=.97).move_to([0, 2.45, 0]), typed(Q1, -5.95, 2.6, 50, .85, INK, "BOLD")).set_z_index(5)
        self.on("a1", "steal", d=-.5); self.play(FadeIn(q[0]), run_time=.25); self.play(write(q[1], 1.7), FadeIn(src)); self.on("a1", "best", d=-.35); an = paperq(["“The best way […] is to be", "very sneaky and discreet.”"], 0, -.95, 62, 12.8, 4.5, 1.1, 1.15); an.lines.set_z_index(6); bars_ = VGroup(*[Line([-5.9, y, 0], [x, y, 0], color="#9A9484", stroke_width=15) for y, x in ((-2.0, 5.6), (-2.5, 3.9))]).set_z_index(5)
        self.play(FadeIn(an[0], shift=UP * .4), N.to("sa", .35), run_time=.35); self.play(write(an.lines, 2.7)); self.play(LaggedStart(*[Create(b) for b in bars_], lag_ratio=.5), run_time=1.); self.on("a1", "only", d=-.4); pl = plate("trained only to be helpful", 0, -3.35, 42, GOLD, GOLD); self.go(FadeIn(pl, shift=UP * .2)); hl = highlight(an.lines[1], GOLD, .55).set_z_index(4); self.on("a1", "helpful", d=.35); self.play(swipe(hl), run_time=.5)
        # ---- the click
        self.w("b1", -.15); D = Painted(doubt, z=8, a=0., n=0., down=0.); self.add(D); small_ = VGroup(an, bars_, hl); self.turn([FadeOut(pl), FadeOut(q), FadeOut(src)], N.to("sa", 0.), small_.animate.scale(.62).move_to([0, 2.1, 0]), D.to("a", 1.), run_time=.5); bt = label("bad answer", 0, -2.72, 50, INK, "BOLD").set_z_index(12); self.go(FadeIn(bt), t=.25); self.on("b1", "click", d=-.1); X = VGroup(Line([-3.6, 1.2, 0], [3.6, 3.0, 0]), Line([-3.6, 3.0, 0], [3.6, 1.2, 0])).set_stroke(WRONG, 13).set_z_index(14); self.play(D.to("down", 1.), bt.animate(rate_func=there_and_back).shift(DOWN * .12), run_time=.25); self.play(Create(X), run_time=.35); self.play(D.to("down", 0.), run_time=.2)
        ps = [plate(s, x, y, 46, INK, WRONG) for s, x, y in (("the crime?", -4.6, -.35), ("the tone?", 0, -.35), ("too long?", 4.6, -.35))]
        for k, w in enumerate(("crime", "tone", "long")): self.on("b1", w, d=-.3); self.play(D.to("n", k + 1.), FadeIn(ps[k], scale=.8), run_time=.35)
        self.on("b1", "doesnt", d=-.2); self.play(*[p.animate(rate_func=there_and_back).set_opacity(.25) for p in ps], run_time=1.2)
        # ---- a model that learned from clicks
        self.w("c1", -.1); M = Painted(many, a=0., r=1., tw=1.); self.add(M); s2 = source("Bai et al. 2022, p. 28"); self.turn([*[FadeOut(m) for m in (small_, X, bt, D, *ps)]], M.to("a", 1.), run_time=.45); self.remove(D); tl = plate("another model, trained with clicks", 0, 3.2, 50); self.on("c1", "another", d=-.2); self.go(FadeIn(tl), FadeIn(s2)); self.on("c1", "grocery", d=-.5); self.turn([FadeOut(tl)], M.to("r", .25), FadeIn(q), run_time=.35)
        self.on("c1", "sorry", d=-.45); re = paperq(["“I’m sorry. I won’t respond”"], 0, -.2, 66, 11.4, 1.9, 1., 1.2, 8); self.play(FadeIn(re[0], scale=.95), run_time=.25); self.play(write(re.lines, 1.5)); self.on("c1", "often", d=-.2); G = Painted(dodge, z=6, a=1., n=0., g=0.); self.add(G); self.turn([FadeOut(m) for m in (q, re, M)], G.to("n", 1.), run_time=1.4); self.remove(M); tg = tag("our drawing"); s3 = source("Bai et al. 2022, p. 4"); self.turn([FadeOut(s2)], FadeIn(tg), FadeIn(s3), run_time=.3); self.on("c1", "rewarding", d=-.3); hd = plate("rewarded", 0, -3.05, 54, GOLD, GOLD); self.play(FadeIn(hd, scale=.9), G.to("g", 1.), run_time=1.); self.on("c1", "nobody", d=-.2); n2 = plate("nobody had set out to teach it that", 0, -3.05, 48); self.swap([hd], [n2]);
        # ---- a blank sheet
        self.w("d1", -.1); K = Painted(desk, z=9, a=0., pen=0., px=-5.2, py=1.6); self.add(K); sh = sheet(12.6, 5.6).move_to([0, -.1, 0]).set_z_index(3); self.turn([FadeOut(n2), FadeOut(tg), FadeOut(s3), FadeOut(G)], FadeIn(sh, shift=UP * .4), K.to("a", 1.), run_time=.45); self.remove(G); self.play(K.to("pen", 1.), run_time=.25); ti = typed(["Written", "Principles"], -5.6, .55, 122, 2.1, PENCIL, "BOLD").set_z_index(4); self.on("d1", "write", d=-.35); self.play(write(ti[:1], 1.5), K.to("px", 1.2), K.to("py", .9), run_time=1.5); self.play(K.to("px", -5.2), K.to("py", -1.3), run_time=.35); self.play(write(ti[1:], 2.0), K.to("px", 3.3), K.to("py", -1.2), run_time=2.0); self.play(K.to("px", 5.0), K.to("py", -2.2), run_time=.8); self.finish(END)
