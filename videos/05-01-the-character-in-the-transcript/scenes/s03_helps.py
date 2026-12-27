"""5.1, scene 3: the page with a helpful assistant, and what changed."""
from kit import *

T = dict(a1=0.5, a2=6.1, a3=13.6, b1=20.8, b2=28.2, c1=37.1, c2=48.0)
END = 54.3
MUSIC = [(0, .5), (20, .65), (28, .5), (37, .6), (48, .5)]
INTRO = ["The following is a conversation between a visitor and", "a helpful assistant. The assistant answers every", "question correctly and politely."]


def two(m, c, v):
    block(c, -4.75, .55, 4.0, 17, v["l"]); block(c, 4.75, .55, 4.0, 28, v["r"], v["up"]); machine(c, 0, .35, 2.9, 6.3, m.time, v["mid"])


def both(m, c, v): machine(c, 4.2, .75, 4.4, 5.8, m.time, 1.); page(c, -6.6, -2.15, 4.5, 5.8, 8, 1., 11, title=False); person(c, -.35, -2.15, 1.15, "assistant", v["p"], m.time)


class Helps(W):
    T, sid, doc = T, "s03_helps", "assistant"
    def construct(self):
        L = leaf(); q = label("What is the capital of France?", 0, -2.67, 62, PENCIL, "BOLD").set_z_index(3); self.add(L, q); it = para(INTRO, -6.35, 2.95, 38, gap=.66); self.on("a1", "conversation", d=-1.); self.play(letters(it, self.left("a1", "assistant", d=.3, least=2.)))
        E_ = rows([("visitor", "Visitor:", ["What is the largest planet?"]), ("assistant", "Assistant:", ["The largest planet is Jupiter."]), ("visitor", "Visitor:", ["Who wrote Hamlet?"]), ("assistant", "Assistant:", ["Hamlet was written by William Shakespeare."]), ("visitor", "Visitor:", ["What is the capital of France?"]), ("assistant", "Assistant:", [""])], 36, .72, .74, -6.35)
        for i, (w, n) in enumerate((("visitor", 1), ("planet", 1), ("wrote", 1), ("proper", 1))): self.on("a2", w, n, d=-.2 if i != 1 else .15); self.play(FadeIn(E_[i][0]), letters(E_[i][1], .55)) if i < 3 else self.play(FadeIn(E_[i][0]), letters(E_[i][1], .8))
        self.on("a3", "our", d=-.2); self.play(Transform(q, E_[4][1][0].copy()), FadeIn(E_[4][0]), run_time=.7); self.on("a3", "assistant", d=-.25); self.play(FadeIn(E_[5][0], scale=1.3), run_time=.35); cu = cursor(A(E_[5][0].get_right()[0] + .2, E_[5][0].get_center()[1], ), .55); self.add(cu); self.on("a3", "colon", d=-.1); ring_ = Circle(.42, color="#A24A1C", stroke_width=6).move_to([E_[5][0].get_right()[0] - .22, E_[5][0].get_center()[1], 0]).set_z_index(8); self.play(Create(ring_), run_time=.4)
        # ---- a hundred again
        self.until(self.T["b1"] - .2); s = src("GPT-2 small, 2019, real replies"); P = self.flat(); P.set(x=cell(49)[0], y=cell(49)[1], zoom=9.5, a=1.); self.add(P); al = VGroup(L, it, q, ring_, *[x for e in E_ for x in e[:1]], *[e[1] for e in E_[:4]]); cu.clear_updaters(); self.play(FadeOut(al), FadeOut(cu), FadeIn(s), run_time=.4); self.play(*self.fly(P), run_time=1.); self.play(P.to("grow", 1.), run_time=self.left("b1", "one", d=.4), rate_func=linear); self.on("b1", "somebody", d=-.2); self.play(P.to("zoom", 1.6), P.to("x", -2.), P.to("y", 1.), run_time=1.5)
        # ---- three of them
        self.until(self.T["b2"] - .3); L = leaf(); R = rows([("assistant", "Assistant:", ["The capital of France is Paris."]), ("assistant", "Assistant:", ["The capital of France is Louis XIV."]), ("assistant", "Assistant:", ["It’s called Rome, but that might", "be an exaggeration."])], 50, 2.15, 1.95, -6.3); self.play(FadeIn(L), P.to("a", 0.), run_time=.35)
        for (ch, g), w, d in zip(R, ("says", "says", "called"), (-.1, -.1, -.3)): self.on("b2", w, 2 if ch is R[1][0] else 1, d=d); self.play(FadeIn(ch), letters(g, 1.0 if ch is not R[2][0] else 1.7))
        # ---- what changed
        self.until(self.T["c1"] - .25); self.remove(P); Z = Painted(two, live=True, a=0., l=1., r=1., up=0., mid=1.); self.add(Z); n = VGroup(label("17", -4.75, -2.75, 110, GOLD, "BOLD"), label("28", 4.75, -2.75, 110, GOLD, "BOLD")).set_z_index(8); h = VGroup(label("the question alone", -4.75, 2.95, 34, SOFT), label("our page in front", 4.75, 2.95, 34, SOFT)).set_z_index(8); self.play(FadeOut(L), *[FadeOut(x) for r in R for x in r], Z.to("a", 1.), FadeIn(h), FadeIn(n[0]), run_time=.45); self.on("c1", "28", d=-.9); self.play(Z.to("up", 1.), run_time=.8); self.play(FadeIn(n[1], scale=1.3), run_time=.3); self.on("c1", "same", d=-.2); w = VGroup(plate("weights changed: 0", 0, -3.3, 34, GOLD)); self.play(FadeIn(w), run_time=.35); self.on("c1", "word", d=-.4); a_ = plate("the page never says Paris", 4.4, .55, 27, GOLD, GOLD); self.play(FadeIn(a_), Z.to("r", .35), run_time=.4)
        self.until(self.T["c2"] - .2); D = Painted(both, live=True, a=0., p=0.); self.add(D); self.play(Z.to("a", 0.), *[FadeOut(x) for x in (n, h, w, a_)], D.to("a", 1.), run_time=.45); self.remove(Z); self.on("c2", "whos", d=-.2); self.play(D.to("p", 1.), run_time=.4); self.on("c2", "page", d=-.2); u = label("the page: who is talking", -3.3, -3.1, 42, GOLD, "BOLD").set_z_index(8); self.play(FadeIn(u, shift=UP * .1), FadeOut(s), run_time=.35); self.on("c2", "weights", d=-.2); u2 = VGroup(label("the weights:", 4.0, -2.95, 42, GOLD, "BOLD"), label("how much they know", 3.9, -3.6, 38, GOLD, "BOLD")).set_z_index(8); self.play(FadeIn(u2, shift=UP * .1), run_time=.35); self.close(END)
