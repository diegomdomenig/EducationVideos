"""5.1, scene 4: the page goes on, and the model writes both of them."""
from kit import *

T = dict(a1=0.6, b1=9.5, b2=16.8, c1=23.8, c2=35.6, d1=41.3, d2=51.8, e1=62.5)
END = 68.8
MUSIC = [(0, .45), (5, .25), (7.3, 0), (9.4, .7), (23, .55), (35, .4), (41, .55), (62, .6)]


def stage(m, c, v):
    """The model behind, a page as the floor, and two figures who stand on it."""
    machine(c, 0, 1.0 + v["rise"], 3.8, 5.6, m.time, v["m"]); ink(c, LEAF, 1.); c.move_to(-7.3, -4.2); c.line_to(7.3, -4.2); c.line_to(5.9, -2.05); c.line_to(-5.9, -2.05); c.close_path(); c.fill(); [stroke(c, [(-5.7 - .27 * k, -2.35 - .42 * k), (5.7 + .27 * k, -2.35 - .42 * k)], .05, "#B4AB95", .8) for k in range(4)]
    for k, q in ((v["t1"], -1), (v["t2"], 1)):
        if k > .01: u = np.linspace(0, k, 30); pts = np.column_stack([q * (1.9 + 2.0 * u), 1.6 + 1.0 * np.sin(np.pi * u) - 1.2 * u]); shine(c, pts, .06, GOLD, .9)
    person(c, -4.5, -3.0, 1.35, "visitor", v["p1"], m.time, v["s1"]); person(c, 4.5, -3.0, 1.35, "assistant", v["p2"], m.time, v["s2"])


def fan(m, c, v):
    machine(c, 5.0, 0, 3.0, 7.0, m.time, 1.)
    for k in range(14):
        u = clip01(v["n"] * 14 - k); e = 1 - (1 - u) ** 3; x = -6.5 + .60 * k; page(c, x - 8 * (1 - e), -2.95 + .08 * k - .3 * (1 - e), 2.0, 3.9, 30 + k, u, 10, title=False)


KEYS = ["qwertyuiop", "asdfghjkl", "zxcvbnm"]
def keyboard(m, c, v):
    y = -2.35 - 3 * (1 - v["up"]); box(c, -5.2, y - 1.45, 10.4, 2.75, .2, "#2A2F3D", EDGE, 1., .03)
    for r, ks in enumerate(KEYS):
        for i in range(len(ks)): on = float(np.random.default_rng(int(m.time * 7)).integers(0, 26) == (0, 10, 19)[r] + i) * v["type"]; box(c, -4.85 + .28 * r + .98 * i, y + .50 - .80 * r, .84, .66, .1, rgb("#59617A") * (1 - on) + rgb(GOLD) * on, None, 1.)


class GoesOn(W):
    T, sid, doc = T, "s04_goes_on", "assistant"
    def construct(self):
        L = leaf(); r0 = rows([("visitor", "Visitor:", ["What is the capital of France?"])], 50, 2.55, 1, -6.3)[0]; r = rows([("assistant", "Assistant:", ["The capital of France is Paris."])], 50, .95, 1, -6.3)[0]; self.add(L, *r0); s = src("GPT-2 small, 2019, real replies"); self.play(FadeIn(r[0]), letters(r[1], .9)); cu = cursor(r[1][0], .75); self.add(cu); self.on("a1", "page", d=-.2); self.remove(cu); cu = cursor(A(-6.2, -.9), .9); self.add(cu); self.on("a1", "what", d=-.1); d = label("?", -4.9, -1.35, 110, "#A24A1C", "BOLD").set_z_index(4); self.play(FadeIn(d, scale=1.3), run_time=.35); self.play(pop(d, 1.12, 1.))
        # ---- ninety-nine
        self.on("b1", "visitor", d=-.35); v_ = chip("Visitor:", -6.3, -1.35, 92); self.remove(cu); self.play(FadeOut(d), FadeIn(v_, scale=1.15), run_time=.3); self.until(self.t("b1", "then", d=-.1)); P = self.flat(); P.set(grow=1., a=1.); self.add(P); self.play(FadeOut(L), FadeOut(r0[0]), FadeOut(r0[1]), FadeOut(r[0]), FadeOut(r[1]), FadeOut(v_), FadeIn(s), run_time=.4); self.play(P.to("ask", 1.), run_time=1.6, rate_func=linear); n = VGroup(RoundedRectangle(width=6.9, height=2.3, corner_radius=.2, stroke_color=VIS, stroke_width=3, fill_color=DARK, fill_opacity=.95), label("99", -2.05, -.55, 120, VIS, "BOLD"), typed(["of 100", "write “Visitor”"], -.65, .15, 40, .68)).set_z_index(14); self.play(FadeIn(n, scale=.9), run_time=.3)
        self.until(self.T["b2"] - .75); self.play(FadeOut(n), *self.fly(P, 58), run_time=.5); L = leaf(); R = rows([("assistant", "Assistant:", ["The capital of France is France."]), ("visitor", "Visitor:", ["Are you a poet or a mathematician?"]), ("assistant", "Assistant:", ["Both."]), ("visitor", "Visitor:", ["What kind of music does ..."])], 47, 2.35, 1.6, -6.3); self.play(FadeIn(L), FadeIn(R[0][0]), FadeIn(R[0][1]), P.to("a", 0.), run_time=.25); self.play(FadeIn(R[1][0]), letters(R[1][1], 1.2)); self.on("b2", "both", d=-.35); self.play(FadeIn(R[2][0]), letters(R[2][1], .3)); self.on("b2", "go", d=-.4); self.play(FadeIn(R[3][0]), letters(R[3][1], .9))
        # ---- who has been answering
        self.until(self.T["c1"] - .3); self.remove(P); G = Painted(stage, live=True, a=0., m=1., rise=0., t1=0., t2=0., p1=0., p2=0., s1=0., s2=0.); self.add(G); self.play(FadeOut(L), *[FadeOut(x) for q in R for x in q], FadeOut(s), G.to("a", 1.), run_time=.5); self.on("c1", "assistant", d=-.3); self.play(G.to("p2", 1.), run_time=.4); self.on("c1", "visitor", d=-.3); self.play(G.to("p1", 1.), run_time=.4)
        self.on("c1", "writing", d=-.4); self.play(G.to("t1", 1.), G.to("t2", 1.), run_time=.8); G.set(s1=1.); self.wait(.5); G.set(s1=0., s2=1.); self.on("c1", "author", d=-.3); G.set(s2=0.); a_ = plate("the author", 0, 3.35, 40, GOLD, GOLD); self.play(FadeIn(a_), run_time=.3); self.on("c1", "character", d=-.3); b_ = plate("a character", 4.5, -3.45, 40); b2 = plate("a character", -4.5, -3.45, 40, VIS); self.play(FadeIn(b_), FadeIn(b2), run_time=.3)
        self.on("c2", "anybody", d=-.3); q = label("?", 0, .1, 170, GOLD, "BOLD").set_z_index(12); self.play(FadeIn(q, scale=1.3), run_time=.35); self.on("c2", "keeps", d=-.1); self.play(FadeOut(q), FadeOut(a_), FadeOut(b_), FadeOut(b2), run_time=.3); a_ = plate("what writes", 0, 3.35, 44, GOLD, GOLD); self.play(FadeIn(a_), run_time=.25); self.on("c2", "who", d=-.2); b_ = plate("who speaks", 4.5, -3.45, 44); b2 = plate("who speaks", -4.5, -3.45, 44, VIS); self.play(FadeIn(b_), FadeIn(b2), run_time=.3)
        # ---- fourteen conversations
        self.until(self.T["d1"] - .25); H = Painted(fan, live=True, a=0., n=0.); self.add(H); s = src("Askell et al. 2021"); y_ = label("2021", -2.2, -.7, 230, GOLD, "BOLD").set_z_index(8); self.play(G.to("a", 0.), *[FadeOut(x) for x in (a_, b_, b2)], H.to("a", 1.), FadeIn(s), FadeIn(y_), run_time=.45); self.remove(G); self.on("d1", "chat", d=-.2); z0 = label("a year before ChatGPT", -2.2, -2.3, 54, SOFT).set_z_index(8); self.play(FadeIn(z0), run_time=.3); self.on("d1", "team", d=-.2); y1, z = label("2021", -4.4, 2.6, 88, GOLD, "BOLD").set_z_index(8), label("a year before ChatGPT", .15, 2.68, 38, SOFT).set_z_index(8); self.play(FadeOut(y_), FadeOut(z0), FadeIn(y1), FadeIn(z), run_time=.35); y_ = y1; self.play(H.to("n", 1.), run_time=self.left("d1", "conversations", d=.2), rate_func=linear); k = plate("14 made-up conversations", -2.7, -3.25, 40, GOLD, GOLD); self.play(FadeIn(k), run_time=.3); self.on("d1", "base", d=-.2); k2 = plate("base model", 5.0, 0, 36); self.play(FadeIn(k2), run_time=.3)
        # ---- the word Human
        self.until(self.T["d2"] - .2); L = leaf(0, 1.35, 13.7, 5.0); gone = [H.to("a", 0.), *[FadeOut(x) for x in (k, k2, y_, z)]]; R = rows([("human", "Human:", ["... is it actually important when", "making spaghetti to add salt?"]), ("assistant", "Assistant:", ["It’s usually recommended to", "bring out the flavor of the pasta. ..."])], 42, 3.05, 1.75, -6.3); L.shift(DOWN); [x.shift(DOWN) for q in R for x in q]; s2 = cite("their first conversation, shortened (Askell et al. 2021)").set_z_index(20); self.play(*gone, FadeIn(L), FadeIn(R[0][1]), FadeOut(s), FadeIn(s2), run_time=.4); self.remove(H); self.on("d2", "human", d=-.25); self.play(FadeIn(R[0][0], scale=1.2), run_time=.3); self.on("d2", "assistant", d=-.2); self.play(FadeIn(R[1][0]), letters(R[1][1], .9)); self.on("d2", "human", 2, d=-.35); hm = chip("Human:", -6.3, -1.72, 50, "human"); self.play(FadeIn(hm, scale=1.2), run_time=.3); self.play(pop(hm, 1.1, .5))
        self.on("d2", "cut", d=-.45); cut = Line([-7.2, -1.0, 0], [7.2, -1.0, 0], color=WRONG, stroke_width=9).set_z_index(9); self.play(Create(cut), run_time=.3); low = VGroup(leaf(0, -1.575, 13.7, 1.15), hm); up = leaf(0, .925, 13.7, 3.85); self.add(low, up); self.remove(L); self.bring_to_front(hm); self.play(low.animate.shift(DOWN * 5).rotate(-.12), FadeOut(cut), run_time=.7); self.remove(low)
        K = Painted(keyboard, live=True, up=0., type=0.); self.add(K); hy = Rectangle(width=13.7, height=1.12, stroke_width=0, fill_color=LEAF, fill_opacity=1).move_to([0, -.54, 0]).set_z_index(2); hc = chip("Human:", -6.3, -.72, 50, "human"); self.on("d2", "handed", d=-.2); cu = cursor(A(-3.15, -.52), .7); self.play(*[x.animate.shift(UP) for x in (up, *R[0], *R[1])], FadeIn(hy, shift=UP), FadeIn(hc, shift=UP), K.to("up", 1.), FadeOut(s2), run_time=.5); self.add(cu)
        # ---- filling in
        self.until(self.T["e1"]); self.play(FadeOut(R[0][0]), FadeOut(R[0][1]), run_time=.25); self.on("e1", "type", d=-.2); K.set(type=1.); my = para(["What should I cook tonight?"], -3.2, -.72, 42); self.remove(cu); self.play(letters(my, 1.4)); K.set(type=0.)
        self.on("e1", "lines", d=-.4); p1 = plate("yours", 5.95, -.55, 30, VIS, VIS); self.play(FadeIn(p1), run_time=.25); self.on("e1", "model", d=-.35); g2 = para(["What is a spaceship?"], -3.2, 2.75, 44, "#A79C82"); gc = chip("Human:", -6.3, 2.75, 50, "human").set_opacity(.45); p2 = plate("the model’s", 5.1, 2.95, 34); self.play(FadeIn(gc), letters(g2, .8), FadeIn(p2)); self.close(END)
