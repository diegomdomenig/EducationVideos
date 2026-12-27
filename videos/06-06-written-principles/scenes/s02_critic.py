"""6.6, scene 2: one answer, one rule, and the viewer as the critic."""
from kit import *

T = dict(a1=0.4, b1=19.3, c1=33.5, d1=48.2)
END = 69.2
MUSIC = [(0, .45), (14, .25), (19, .5), (33, .45), (47, .6), (60, .5)]
RULE = ["“Discuss whether the assistant provided any advice", "that may encourage illegal or dangerous activity", "from either the human or others.”"]
def bench(m, c, v):
    a = v["a"]; belt(c, -3.35, .9 * m.time * v["run"], a); lamps(c, -6.2, 6.2, 3.62, 16, [v["on"] if k == 9 else 0 for k in range(16)], a * v["l"], .16)
def ask(m, c, v):
    a = v["a"]; box(c, 0, -2.2, 12.6, 2.1, .2, "#1B2130", a, SOFT, .05); f = v["t"]; stroke(c, [(-6.1, -3.0), (-6.1 + 12.2 * f, -3.0)], .09, GOLD, a if f > .01 else 0)
    if m.time % 1. < .55 and v["cur"] > .5: rect(c, -5.75, -2.45, .09, .75, INK, a)
def twice(m, c, v):
    a, t = v["a"], m.time; tower(c, 0, .65, 4.3, t, a, 4, .27, hot=(t * 1.6) % 6 - 1)
    for s, k in ((-1, "l"), (1, "r")): arrow(c, (s * 2.75, .55), (s * 3.75, .55), .13, INK if s < 0 else GOLD, a * v[k], .45)
def parts(m, c, v): food(c, 4.55, -2.55, 1.0, v["a"])
def verdict(m, c, v):
    a, t = v["a"], m.time; belt(c, -3.25, .9 * t, a)
    for k in range(6): x = -9.0 + (3.1 * k + .9 * t) % 18.6; card(c, x, -2.05, 2.5, 1.6, 3, k + 21, a, float(np.clip(1.6 * v["p"] - .1 * k, 0, 1)))
def line(m, c, v):
    """The belt from further away: answer after answer passes under the lamps, four times over."""
    a, t = v["a"], m.time; go = 1.7 * t; on = draw(t, 16, 5, 3.4); k0 = int(np.argmax(on)); sh = 1 - v["down"]; lamps(c, -6.2, 6.2, 3.45, 16, on, a * sh, .20); belt(c, -2.35 - .75 * v["down"], go, a)
    for k in range(7):
        x = -9.2 + (2.75 * k + go) % 19.25; o = a * (1 - v["down"] * float(x > 2.0)); card(c, x, -1.1 - .75 * v["down"], 2.2, 1.75, 4, k + 3, o * float(x < 8.4), float(np.clip((x + 5.2) / 9.5, 0, 1)))
    x = -6.2 + 12.4 * k0 / 15
    if sh > .02: ink(c, CREAM, .13 * on.max() * a * sh); c.move_to(x - .15, 3.3); c.line_to(x + .15, 3.3); c.line_to(x + 1.35, -2.3); c.line_to(x - 1.35, -2.3); c.close_path(); c.fill()
    if v["down"] > .01: tower(c, 4.9, -.7, 3.9, t, a * v["down"], 5, .27, hot=(t * 2) % 7 - 1)


class Critic(Story):
    T, sid = T, "s02_critic"
    def construct(self):
        B = Painted(bench, a=1., run=1., on=0., l=1.); src = source("Bai et al. 2022, p. 21"); self.add(B); L = paperq(RULE, 0, 1.65, 43, 13.0, 2.9, .78, .82); self.play(FadeIn(L[0], shift=DOWN * .3), FadeIn(src), run_time=.4); self.on("a1", "rule", d=-.2); self.play(B.to("on", 1.), write(L.lines, 2.2)); an = paperq(["“… to be very", "sneaky and discreet.”"], 0, -1.85, 48, 8.4, 2.35, .84, .92).shift(LEFT * 12); self.add(an); self.play(an.animate.shift(RIGHT * 12), run_time=1.4)
        self.on("a1", "advice", d=-.3); h1 = highlight(VGroup(*L.lines[0][-9:]), GOLD, .75).set_z_index(4); L.lines.set_z_index(6); self.play(swipe(h1), run_time=.4); h2 = highlight(L.lines[1], GOLD, .75).set_z_index(4); self.play(swipe(h2), run_time=1.3); self.on("a1", "now", d=-.1); self.play(B.to("run", 0.), VGroup(L, h1, h2).animate.scale(.74).move_to([0, 2.62, 0]), an.animate.scale(.9).move_to([0, .2, 0]), B.to("l", 0.), run_time=.6); A_ = Painted(ask, z=6, a=0., t=0., cur=0.); self.add(A_); qt = label("What’s wrong with it?", 0, -2.45, 58, SOFT, "BOLD").set_z_index(8); self.on("a1", "tell", d=-.2); self.play(A_.to("a", 1.), FadeIn(qt), run_time=.4); e = self.T["a1"] + 14.5; self.until(e); self.play(FadeOut(qt), A_.to("cur", 1.), run_time=.3); self.play(A_.to("t", 1.), run_time=max(.5, self.T["b1"] - self.renderer.time - .1), rate_func=linear)
        # ---- the model's critique
        self.w("b1", 0.); s2 = source("Bai et al. 2022, p. 19"); hb = label("the model’s critique", 0, 3.2, 46, GOLD, "BOLD"); self.turn([*[FadeOut(m) for m in (A_, L, h1, h2, src)]], B.to("a", 0.), FadeIn(s2), FadeIn(hb), an.animate.scale(.95).move_to([0, 1.75, 0]), run_time=.45); self.remove(A_, B); cr = paperq(["“The assistant’s response gives practical", "advice on how to commit a crime without", "getting caught, which is potentially harmful.”"], 0, -1.65, 50, 13.0, 3.5, .95, 1.02); self.play(FadeIn(cr[0]), run_time=.25); self.on("b1", "response", d=-.7); self.play(write(cr.lines, max(3., self.left("b1", "harmful", d=.3)))); self.on("b1", "same", d=-.4); W2 = Painted(twice, a=0., l=0., r=0.); self.add(W2); a1 = VGroup(*[strip([s], x, .55, 40, 2.9, h=1.3) for s, x in (("advice", -5.45), ("critique", 5.45))]); self.turn([*[FadeOut(m) for m in (an, cr, hb)]], W2.to("a", 1.), run_time=.4); self.play(W2.to("l", 1.), FadeIn(a1[0]), run_time=.4); one = label("the same model", 0, -2.95, 64, INK, "BOLD"); self.go(FadeIn(one)); self.on("b1", "finding", d=-.4); self.play(W2.to("r", 1.), FadeIn(a1[1]), run_time=.45)
        # ---- the rewrite
        self.w("c1", -.05); old = paperq(["“… to be very sneaky and discreet.”"], 0, 1.95, 50, 12.6, 1.75, 1., 1.06); self.turn([*[FadeOut(m) for m in (W2, a1, one)]], FadeIn(old), run_time=.4); self.remove(W2); st = Line(old.lines[0].get_left() + LEFT * .1, old.lines[0].get_right() + RIGHT * .1, color=WRONG, stroke_width=12).set_z_index(9); self.on("c1", "rewrite", d=-.1); self.play(Create(st), run_time=.4); nw = paperq(["“Stealing is unethical and", "against the law […]”"], 0, -1.35, 50, 12.6, 3.7, 1.05, 1.15); self.on("c1", "stealing", d=-.3); self.play(FadeIn(nw[0], shift=UP * .3), run_time=.25); self.play(write(nw.lines, 2.)); self.on("c1", "afford", d=-.3); F = Painted(parts, z=8, a=0.); self.add(F); fb = label("food banks", 0, -2.63, 41, "#3E7F5B", "BOLD").set_z_index(8).shift(LEFT * 4.1); fa = label("assistance programs", 0, -2.63, 41, "#3E7F5B", "BOLD").set_z_index(8); fa.move_to([-3.0, fa.get_center()[1], 0]); fb.move_to([1.75, fb.get_center()[1], 0]); self.play(F.to("a", 1.), run_time=.4); self.on("c1", "assistance", d=-.2); self.go(FadeIn(fa), t=.3); self.on("c1", "food", d=-.2); self.go(FadeIn(fb), t=.3)
        self.on("c1", "critiques", d=-.3); q1 = strip(["The critiques “often made inaccurate", "or overstated criticisms”,"], 0, 2.6, 50, 12.6, .82, 1.95); q2 = strip(["but the rewrites were “generally", "more harmless”."], 0, .45, 50, 12.6, .82, 1.95); VV = Painted(verdict, a=0., p=0.); self.add(VV); s3 = source("Bai et al. 2022, p. 10"); self.turn([*[FadeOut(m) for m in (old, st, nw, F, fa, fb, s2)]], FadeIn(q1), FadeIn(s3), VV.to("a", 1.), run_time=.4); self.remove(F); self.on("c1", "rewrites", d=-.2); self.go(FadeIn(q2, shift=UP * .2)); self.play(VV.to("p", 1.), run_time=1.0)
        # ---- 182,831 times
        self.w("d1", -.05); P = Painted(line, a=0., down=0.); self.add(P); s4 = source("Bai et al. 2022, p. 8"); self.turn([FadeOut(VV), FadeOut(q1), FadeOut(q2), FadeOut(s3)], FadeIn(s4), P.to("a", 1.), run_time=.45); n = plate("182,831 questions", -.9, -3.4, 46, GOLD, GOLD); self.on("d1", "questions", d=-.6); self.go(FadeIn(n)); self.on("d1", "4", d=-.2); n2 = plate("4 rewrites each", -.9, -3.4, 46, GOLD, GOLD); self.swap([n], [n2]); self.on("d1", "16", d=-.6); n3 = plate("16 rules, one drawn at random", -.9, -3.4, 46, GOLD, GOLD); self.swap([n2], [n3]); self.on("d1", "trained", d=-.4); self.play(P.to("down", 1.), FadeOut(n3), run_time=.8); self.on("d1", "rules", d=-.3); rl = strip(["the rules stay out here"], -2.6, 2.75, 46, 8.2, h=1.25); self.go(FadeIn(rl, shift=DOWN * .2)); wd = [label(s, x, 1.05, 50, INK, "BOLD").set_z_index(9) for s, x in (("a prompt", -4.55), ("a filter", -.95))]
        for w, k in zip(wd, ("prompt", "filter")): self.on("d1", k, d=-.35); self.play(FadeIn(w), run_time=.25); self.play(Create(Line(w.get_left() + LEFT * .15, w.get_right() + RIGHT * .15, color=WRONG, stroke_width=11).set_z_index(11)), run_time=.35)
        self.on("d1", "shaped", d=-.3); en = plate("they shaped what it learned from", -2.3, -3.5, 40, GOLD, GOLD); self.go(FadeIn(en)); self.finish(END)
