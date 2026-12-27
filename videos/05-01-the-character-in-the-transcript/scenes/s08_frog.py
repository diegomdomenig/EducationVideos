"""5.1, scene 8: where the one who answers comes from, and a note we'd like to write only once."""
from kit import *

T = dict(a1=0.5, a2=9.3, b1=15.8)
END = 28.8
MUSIC = [(0, .5), (9, .55), (15.5, .5), (18.5, .6), (22, .7)]
WEB = [("How do I get wax out of a carpet?", "Put paper on it and use a warm iron."), ("Why won’t my bread rise?", "Your yeast may be too old."), ("Is this frog poisonous?", "No, that’s a common tree frog."), ("How do I tie a bow tie?", "Start with one end a bit longer."), ("What bird sings at night?", "Most likely a robin.")]


def sheet_(m, c, v): rect(c, -7.3, -4.1, 14.6, 8.2, LEAF); [stroke(c, [(-7.3, 3.5 - .6 * k), (7.3, 3.5 - .6 * k)], .012, "#C9BFA6", .55) for k in range(13)]; temple(c, 3.3, -3.4, .80, v["temple"]); frog(c, -3.6, -3.5, 1.42, m.time, 1., .4)
def note(m, c, v):
    """A new morning every time: the sun comes up, and the same page is put in front of the machine."""
    q = v["n"]; f = q - int(q); u = f; sx = -7.6 + 15.2 * u; sy = 1.2 + 2.0 * np.sin(np.pi * u); [disc(c, sx, sy, r, "#6B5D2E", .16) for r in (1.5, 1.2, .95)]; disc(c, sx, sy, .68, "#F2D675"); machine(c, 3.3, -.55, 4.3, 6.2, m.time, 1.); e = ease(.0, .35, f) * (1 - ease(.8, 1., f)); page(c, -5.7 - 3.5 * (1 - e), -3.65, 5.4, 5.6, 11, e, 11, title=False)
def sink(m, c, v):
    machine(c, 0, -.2, 6.6, 6.9, m.time, 1., stir=v["stir"])
    for k in range(16):
        u = clip01(v["p"] * 2.2 - .075 * k); q = -1 if k % 2 else 1; r = np.random.default_rng(k); x0, y0 = q * (5.35 + r.uniform(-.25, .25)), -3.4 + .38 * (k // 2); e = u * u * (3 - 2 * u)
        if u < 1: page(c, x0 * (1 - e) - 1.15, y0 * (1 - e) - .1, 2.3 * (1 - .35 * e), 2.7 * (1 - .35 * e), 40 + k, 1 - ease(.6, 1., u), 8, title=False)


class Frog(S):
    T, sid = T, "s08_frog"
    def construct(self):
        P = Painted(sheet_, live=True, temple=0.); self.add(P); t1 = para(["1.  Write a short story about a frog who travels", "back in time to ancient Greece."], -6.4, 2.85, 46); t1[1].shift(RIGHT * .70); self.add(t1); self.on("a1", "one", d=-.35); il = words("illustration", 18, "#6E6A5E").move_to([-6.75, -3.72, 0], aligned_edge=LEFT).set_z_index(20); t2 = para(["Once there was a frog who fell into a well,", "and climbed out in Athens."], -5.68, 1.15, 46, "#A24A1C"); self.play(P.to("temple", 1.), letters(t2, 1.2), FadeIn(il))
        # ---- questions and answers from the web
        self.on("a1", "pages", d=-.6); bd = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color="#20242F", fill_opacity=1).set_z_index(1); G = VGroup()
        for k, (q, a_) in enumerate(WEB): G.add(VGroup(leaf(0, 0, 11.6, 2.65, 2), para([q], -5.4, .45, 50, GRN, z=3, weight="BOLD", right=5.4), para([a_], -5.4, -.65, 48, z=3, right=5.4)).move_to([(-.9, .9)[k % 2], 1.75 - 3.0 * k, 0]))
        i2 = tag().set_z_index(20); self.play(FadeIn(bd), FadeIn(G), FadeOut(t1), FadeOut(t2), FadeOut(il), FadeIn(i2), P.to("a", 0.), run_time=.5); self.remove(P); end = self.T["b1"] - .15; self.play(G.animate(rate_func=linear).shift(UP * 9.0), run_time=end - self.renderer.time)
        # ---- the same note every morning
        N = Painted(note, live=True, a=0., n=.2); self.add(N); self.play(FadeOut(G), FadeOut(bd), FadeOut(i2), N.to("a", 1.), run_time=.35); self.play(N.to("n", 2.98, rate_func=linear), run_time=self.left("b1", "couldnt", d=.1))
        # ---- just once
        K = Painted(sink, live=True, a=0., p=0., stir=0.); self.add(K); c0 = plate("weights changed: 0", 0, 3.3, 50, GOLD, GOLD); self.play(N.to("a", 0.), K.to("a", 1.), FadeIn(c0), run_time=.35); self.remove(N); self.on("b1", "pile", d=-.2); self.play(K.to("p", .55), run_time=max(.5, self.left("b1", "let", d=-.3))); self.play(K.to("p", .75), run_time=.35); self.on("b1", "change", d=-.2); c1 = plate("weights changed: all", 0, 3.3, 50, GOLD, GOLD); self.play(FadeOut(c0), FadeIn(c1), K.to("p", 1.), K.to("stir", 1.), run_time=.5); self.on("b1", "simply", d=-.2); W_ = Painted(lambda m, c, v: person(c, 0, -3.3, 1.55, "assistant", 1., m.time, v["talk"]), live=True, z=6, a=0., talk=0.); self.add(W_); self.play(W_.to("a", 1.), K.to("stir", 0.), run_time=.6)
        self.until(END - 3.3); self.play(FadeOut(c1), K.to("a", 0.), W_.to("a", 0.), run_time=.4); n1, ti = label("Next", 0, 1.0, 40, SOFT), label("Showing It How", 0, -.35, 92, INK, "BOLD"); self.play(FadeIn(n1), FadeIn(ti), run_time=.4); self.close(END)
