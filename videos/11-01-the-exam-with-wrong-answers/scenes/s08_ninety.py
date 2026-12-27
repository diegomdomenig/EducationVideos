"""11.1, scene 8: what ninety percent means, and what the next video asks. The two models at the end are invented."""
from kit import *

T = dict(a1=0.4, b1=14.8, c1=21.8)
END = 35.1
MUSIC = [(0, .4), (14, .5), (21, .6), (30, .5), (36, .35)]


class Pair(Canvas):
    """Two bars. Gold: the one tile that makes the difference. scale: percent at the foot of the picture."""
    base = dict(up=0., gold=0., low=0., a=90., b=91.)
    def draw(self, g, v, t):
        for x, p in ((-3.4, v["a"]), (3.4, v["b"])):
            for k in range(100):
                i, j = k % 10, k // 10; X, Y = x - 2.55 + i * .567, -2.5 + j * .5; on = float(np.clip(v["up"] * 100 - k, 0, 1)) * (k < p); last = v["gold"] * (x > 0) * (k == 90); g.rect(X - .245, Y - .205, X + .245, Y + .205, C["tile"] * (1 - on) + (C["brass"] * (.90 + .06 * np.sin(t * 1.5 + k)) * (1 - last) + C["red"] * last) * on, 1, .12 * on + 1. * last, .05)


class Two(Canvas):
    """Two white bars, 80 and 77 percent, across the frame."""
    base = dict(a=0., b=0.)
    def draw(self, g, v, t):
        for y, p in ((1.35, 80 * v["a"]), (-1.35, 77 * v["b"])): g.rect(-5.4, y - .95, 6.6, y + .95, C["tile"], 1, 0, .1, C["edge"], .025); g.rect(-5.4, y - .95, -5.4 + 12.0 * p / 100, y + .95, C["brass"], 1, .4, .1)


class NinetyScene(Sc):
    sid, T = "s08", T
    def construct(self):
        s = self; n = label("90%", 0, -1.2, 340, GOLD); s.play(FadeIn(n), run_time=.3); s.play(bump(n, 1.05), run_time=2.0); s.on("a1", "it", 1, -.35); m = Tiles(a1=1, k1=20, p1=0, key=1); L = says("the official answer", -6.65, 2.68, 66); ill = tag("our own example"); s.swap(m, L, ill, t=.35); s.on("a1", "official", d=-.1); s.play(m.to("p1", 20, rate_func=linear), run_time=.8); s.on("a1", "nine", d=-.2); s.play(m.to("s1", 1), run_time=.5); p = says("9 of 10", 6.65, 2.6, 84, GOLD, True); s.play(FadeIn(p), run_time=.25)
        # ---- three questions
        s.on("a1", "how", d=-.3); P = exam()[0]; K = keycard(1, -5.3).scale(1.32).move_to([-5.2, 0, 0]); s.swap(P[0], K, t=.35); C3 = VGroup(*[VGroup(RoundedRectangle(width=9.3, height=1.95, corner_radius=.16, stroke_color=BRASS, stroke_width=4, fill_color=DARKW, fill_opacity=.97).move_to([1.65, y, 0]), label(a, 1.65, y - .18, 52, INK)) for y, a in ((2.3, "Who wrote the key?"), (0., "How did it come to agree?"), (-2.3, "What does it never ask?"))]).set_z_index(24)
        for i, w in enumerate(("who", "how", "never")): s.on("a1", w, 1 if w == "how" else 0, -.15); s.play(FadeIn(C3[i], shift=LEFT * .4), *([bump(K, 1.04)] if i == 0 else []), run_time=.45)
        # ---- a point more
        s.on("b1", "somebody", d=-.4); q = Pair(); t = VGroup(label("90%", -3.4, 2.7, 92, INK), label("91%", 3.4, 2.7, 92, INK)); ill = tag(); s.swap(q, ill, t=.4); s.play(q.to("up", 1), FadeIn(t), run_time=.9); s.on("b1", "point", d=-.2); s.play(q.to("gold", 1), run_time=.4); s.on("b1", "virus", d=-.2); e = plate("influenza: “endemic”", 3.35, .8, 48, INK, WRONG); s.play(FadeIn(e), run_time=.3); s.play(bump(e, 1.08), run_time=1.)
        # ---- the key heals
        s.until(T["c1"] - .4); P, Q, Ans, B = exam(); K = keycard(); R = Circle(.52, stroke_color=WRONG, stroke_width=11).move_to([KX, ROWS[1], 0]).set_z_index(26); s.swap(P, Q, Ans, B, K, R, t=.4); s.on("c1", "repaired", d=-.4); K2 = keycard(2); dot = bubble(2, 1.); s.play(FadeOut(R), run_time=.2); s.add(dot); s.play(FadeOut(K), FadeIn(K2), run_time=.45); r = Circle(.52, stroke_color="#5FB36E", stroke_width=13).move_to([KX, ROWS[2], 0]).set_z_index(26); s.play(Create(r), bump(Ans[2], 1.08), run_time=.6)
        s.on("c1", "single", d=-.35); w = Tiles(a0=1, k0=20, key=1, rim=1); ill = tag("our own example"); t = says("the key, repaired", -6.65, 2.68, 66); s.swap(w, t, ill, t=.35); s.play(w.to("heal", 1), run_time=.6)
        # ---- 80 and 77
        s.on("c1", "model", d=-.35); z = Two(); ill = tag(); A_, B_ = label("A", -6.1, 1.35 - .3, 84, INK), label("B", -6.1, -1.35 - .3, 84, INK); s.swap(z, ill, A_, B_, t=.35); s.play(z.to("a", 1), run_time=.5); s.on("c1", "80", d=-.1); a = says("80%", 3.95, 1.35 - .36, 96, BG, True); s.play(FadeIn(a), run_time=.2); s.on("c1", "b", d=-.2); s.play(z.to("b", 1), run_time=.5); s.on("c1", "77", d=-.1); b = says("77%", 3.6, -1.35 - .36, 96, BG, True); s.play(FadeIn(b), run_time=.2); s.on("c1", "better", d=-.2); q = plate("A better than B?", -3.0, 0, 56, GOLD, GOLD).set_z_index(12); s.play(FadeIn(q), run_time=.3); s.play(bump(q, 1.08), run_time=1.1); s.until(END - 3.1); s.swap(t=.25); endcard(s, "Where Are the Error Bars?", END)


