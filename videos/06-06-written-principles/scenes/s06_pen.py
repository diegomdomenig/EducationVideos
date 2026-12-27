"""6.6, scene 6: who holds the pen, and two published documents."""
from kit import *

T = dict(a1=0.4, b1=12.0, c1=21.3, d1=30.3, e1=38.7)
END = 53.0
MUSIC = [(0, .45), (12, .5), (21, .45), (38, .55)]
def team(m, c, v):
    a, t = v["a"], m.time
    for k in range(13):
        x = -7.2 + 1.2 * k; near = abs(k - 6) <= 2; f = 1. if near else sm(v["more"] * 5 - abs(k - 6) + 2); person(c, x, -4.0 + .05 * np.sin(1.4 * t + k) - 2.2 * (1 - f), 1.3, rgb("#2B344B") * (1 - v["come"]) + rgb((INK, "#C3CADA")[k % 2]) * v["come"] if near else ("#9CC7A4", "#C9A3C8", "#D8B58A", "#A8B0C4")[k % 4], a * min(1, 3 * f))
def nib(m, c, v): """The pen, which hops from hand to hand."""; pen_(c, v["x"], v["y"] + v["hop"] * abs(np.sin(np.pi * v["x"] / 1.2)) + .04 * np.sin(5 * m.time), 1.0, v["a"])
def collide(m, c, v):
    """Two rules on one belt run into each other."""
    a, t = v["a"], m.time; belt(c, -2.55, 0, a); g = 3.6 * (1 - v["hit"]) + 1.83
    if v["hit"] > .9:
        for k in range(12): q = .52 * k + .2; r0, r1 = .5, 1.0 + .25 * np.sin(9 * t + k); stroke(c, [(r0 * np.cos(q), -.9 + r0 * np.sin(q)), (r1 * np.cos(q), -.9 + r1 * np.sin(q))], .07, GOLD, a)
def crowd2(m, c, v):
    a, t = v["a"], m.time
    for k in range(9): x = -6.4 + 1.6 * k; person(c, x, -4.05 + .05 * np.sin(1.5 * t + k), 1.45, ("#A8B0C4", "#9CC7A4", "#C9A3C8", "#D8B58A", "#E3DCCB")[k % 5], a)
    pen_(c, v["px"], v["py"], .95, a * v["pen"])
XX = 3.52
def doc(s, name, date):
    """One of the two long documents: the same paper, the same light, the same size."""
    r = np.random.default_rng(6); g = VGroup(sheet(6.7, 6.3).move_to([s * XX, -.15, 0]), label(name, s * XX, 2.28, 28, PENCIL, "BOLD"), label(date, s * XX, 1.78, 28, "#6B6656", "SEMIBOLD"), *[Line([s * XX - 2.95, y, 0], [s * XX - 2.95 + 5.9 * r.uniform(.75, 1), y, 0], color="#B3AC9A", stroke_width=8) for y in (-2.55, -2.88, -3.1)][:2]); return g.set_z_index(2)
def quote(s, lines, y, size=38): return typed(lines, s * XX - 2.95, y, size, .74, PENCIL, "BOLD").set_z_index(5)
def front(s, name, date):
    """The same document, come forward: two thirds of the frame, the same for both."""
    x = s * 2.05; return VGroup(sheet(9.6, 7.1).move_to([x, .1, 0]), label(name, x, 2.85, 39, PENCIL, "BOLD"), label(date, x, 2.25, 32, "#6B6656", "SEMIBOLD"), Rectangle(width=9.76, height=7.26, stroke_color=GOLD, stroke_width=8).move_to([x, .1, 0])).set_z_index(8)
def say(s, lines, y): return typed(lines, s * 2.05 - 4.35, y, 43, .8, PENCIL, "BOLD").set_z_index(11)


class Pen(Story):
    T, sid = T, "s06_pen"
    def pen(self, N, line, run):
        """Letters appear under the pen as it moves along."""
        N.set(x=line.get_left()[0], y=line.get_center()[1] - .1); self.play(write([line], run), N.to("x", line.get_right()[0] + .1, run_time=run, rate_func=linear))
    def construct(self):
        P = Painted(team, z=5, a=1., more=0., come=0.); N = Painted(nib, z=16, a=1., x=-5.0, y=1.0, hop=0.); self.add(P, N); src = source("Bai et al. 2022, pp. 3, 20 and 22"); S1 = strip(["“… too preachy, obnoxious,", "or overly-reactive.”"], 0, 1.75, 64, 12.8, 1.2, 3.4); N.set(x=S1.lines[0].get_left()[0], y=S1.lines[0].get_center()[1] - .1); self.play(FadeIn(S1[0]), FadeIn(src), run_time=.25); self.pen(N, S1.lines[0], 1.0); self.pen(N, S1.lines[1], .8)
        self.on("a1", "it", d=-.3); self.play(P.to("come", 1.), N.to("x", -2.4), N.to("y", -1.75), run_time=.5); N.set(hop=.45); self.play(N.to("x", 2.4), run_time=1.3, rate_func=linear); self.on("a1", "say", d=-.3); N.set(hop=0.); S2 = strip(["“… selected in a fairly", "ad hoc manner”"], 0, 1.75, 68, 12.8, 1.25, 3.4); l1, l2 = S2.lines
        self.turn([FadeOut(S1)], FadeIn(S2[0]), N.to("x", l1.get_left()[0]), N.to("y", l1.get_center()[1] - .1), run_time=.5); self.pen(N, l1, max(.6, self.left("a1", "ad", d=-.2, least=.6))); self.pen(N, l2, .8); self.on("a1", "future", d=-.3); self.play(P.to("more", 2.), N.to("x", 0.), N.to("y", -1.75), run_time=.5); N.set(hop=.45); self.play(N.to("x", 6.0), run_time=max(.8, self.rest("b1", -.15)), rate_func=linear)
        # ---- two documents
        self.w("b1", -.05); L, R = doc(-1, "OpenAI: Model Spec", "29 October 2026"), doc(1, "Anthropic: Claude’s constitution", "December 2026"); own = source("Anthropic also wrote this video’s main paper"); self.play(FadeOut(P), FadeOut(N), FadeOut(S2), FadeOut(src), run_time=.2); self.remove(P, N); self.play(FadeIn(L, shift=UP * .8), FadeIn(R, shift=UP * .8), FadeIn(own), run_time=.5); bl = VGroup(*[Line([s * XX - 2.95, y, 0], [s * XX - 2.95 + w, y, 0], color="#B3AC9A", stroke_width=8) for s in (-1, 1) for y, w in zip(np.arange(1.2, -2.3, -.42), (5.6, 5.9, 5.2, 5.8, 4.6, 5.7, 5.9, 5.0, 5.5))]).set_z_index(3); self.play(LaggedStart(*[Create(q) for q in bl], lag_ratio=.12), run_time=1.6)
        self.on("b1", "what", d=-.3); C = Painted(collide, z=8, a=0., hit=0.); self.add(C); a_, b_ = strip(["one thing", "it says"], -5.1, -1.0, 37, 3.5, .9, 2.5), strip(["another thing", "it says"], 4.6, -1.0, 37, 4.6, .9, 2.5); q = label("What if two things collide?", 0, 2.0, 66, INK, "BOLD").set_z_index(14); self.play(*[m.animate.set_opacity(.08) for m in (L, R, bl)], C.to("a", 1.), FadeIn(a_), FadeIn(b_), FadeIn(q), run_time=.4); self.on("b1", "collide", d=-.5); self.play(a_.animate(rate_func=rate_functions.ease_in_quad).set_x(-2.35), b_.animate(rate_func=rate_functions.ease_in_quad).set_x(2.95), C.to("hit", 1.), run_time=.45)
        O, A_ = ("OpenAI: Model Spec", "29 October 2026"), ("Anthropic: Claude’s constitution", "December 2026"); veil = lambda s: Rectangle(width=7.0, height=6.6, stroke_width=0, fill_color=BG, fill_opacity=.72).move_to([s * XX, -.15, 0]).set_z_index(4)
        said = ((("who is speaking",), 1.2), (("“Higher-authority instructions", "take precedence over", "lower-authority ones.”"), .1), (("what they’re meant to do",), -2.6)), ((("the model’s own judgment",), 1.2), (("who may instruct it",), .1), (("human control should", "“generally take precedence”"), -1.45)); words_ = (("speaking", "higher", "meant"), ("own", "instruct", "human")); veils = {}
        self.w("c1", -.1); self.play(*[FadeOut(m) for m in (C, a_, b_, q)], run_time=.2); self.remove(C)
        for k, (s_, line) in enumerate(((-1, "c1"), (1, "d1"))):         # the same steps for both
            if k: self.w(line, -.15)
            f = front(s_, *(O, A_)[k]); v_ = veil(-s_)
            if k: self.play(FadeOut(old), run_time=.2)
            else: [m.set_opacity(1.) for m in bl]; self.remove(L, R); L, R = doc(-1, *O), doc(1, *A_); self.add(L, R)
            self.play(FadeIn(f, shift=LEFT * s_ * .8, scale=.9), FadeIn(v_), *([FadeOut(veils[0])] if k else []), run_time=.4); veils[k] = v_; old = VGroup(f)
            for (ls, y), w in zip(said[k], words_[k]): t_ = say(s_, ls, y); self.on(line, w, d=-.35); self.play(write(t_, .45 * len(ls) + .25)); old.add(t_)
        # ---- both, side by side again
        self.w("e1", -.1); self.play(FadeOut(old), FadeOut(veils[1]), FadeOut(bl), *[FadeOut(m[-1]) for m in (L, R)], *[FadeOut(m[-2]) for m in (L, R)], run_time=.3); glow_ = lambda s: Rectangle(width=6.86, height=6.46, stroke_color=GOLD, stroke_width=8).move_to([s * XX, -.15, 0]).set_z_index(6); G = VGroup(glow_(-1), glow_(1)); ln = VGroup(*[VGroup(quote(s, ["no user can move this"], .85, 40), Line([s * XX - 2.95, .5, 0], [s * XX + 2.95, .5, 0], color=WRONG, stroke_width=11).set_z_index(5)) for s in (-1, 1)]); self.on("e1", "lines", d=-.4); self.play(FadeIn(ln), Create(G), run_time=.5); self.on("e1", "admit", d=-.3); ad = VGroup(quote(-1, ["“[…] do not yet", "fully reflect the", "Model Spec”"], -.7), quote(1, ["“[…] might not always", "reflect the", "constitution’s ideals”"], -.7)); self.play(write(ad[0], 1.6), write(ad[1], 1.6))
        self.on("e1", "prefer", d=-.4); V = Painted(crowd2, z=12, a=0., px=-6.0, py=.78, pen=0.); self.add(V); self.play(FadeOut(G), FadeOut(ln), FadeOut(ad), run_time=.2); self.play(V.to("a", 1.), FadeIn(bl), run_time=.3); self.on("e1", "read", d=-.2); self.play(V.to("pen", 1.), run_time=.3); self.play(V.to("px", -1.0), run_time=.9); self.on("e1", "disagree", d=-.3); V.set(px=.6, py=.78); und = VGroup(*[Line([s * XX - 3.0, .78, 0], [s * XX + 3.0, .78, 0], color="#C4202F", stroke_width=13).set_z_index(9) for s in (1, -1)]); self.play(Create(und[0]), V.to("px", XX + 3.0), run_time=.6); V.set(px=-6.4); self.play(Create(und[1]), V.to("px", -XX + 3.0), run_time=.6); self.play(V.to("pen", 0.), run_time=.3); self.finish(END)
