"""9.4, scene 1: a party for twelve, and one mistake."""
from kit import *
from kit import _rnd

T = dict(a1=0.5, a2=4.3, b1=15.1, c1=28.6, d1=37.7, e1=40.7, f1=44.8)
END = 56.6
MUSIC = [(0, .6), (4, .4), (15, .65), (27, .45), (34.5, .3), (35.3, 0), (40, 0), (41, .35), (45, .5), (55, .6)]
LINES = ["Please organise a party:", "Saturday afternoon, in the garden, 12 people", "Mia’s coming this time, and she can’t have nuts", "Some music would be nice", "The guests will need somewhere to park"]


def opening(m, c, v):
    garden(m, c, v); rect(c, 0, 0, 14.6, 8.2, BG, .42 * v["a"] * v["ring"]); v["ring"] > .01 and ring(c, 0, .1, 2.35, .05 + .32 * m.time, v["a"] * v["ring"], m.time)


def nuts(m, c, v):
    """Marzipan taken apart: almonds and sugar."""
    a = v["a"]; cake(c, -3.7, -1.35, 1.75, "marzipan", a)
    for i in range(17):
        u = _rnd[i]; p = ease(0, 1, v["fall"] * 2.2 - .07 * i); X = 3.55 + 2.75 * (u[0] - .5) * 1.5 * (1 - .35 * (i // 6) / 3); Y = -1.35 + .75 * (i // 6) + .3 * u[1]; almond(c, X, Y + 6 * (1 - p), 1.05, 6 * u[2] + 2 * (1 - p), a)


class Guests(S):
    T, sid = T, "s01_guests"
    def construct(self):
        G = Painted(opening, a=1., food=0., big=0., ring=1.); self.add(G); self.play(G.to("ring", 1.), run_time=.3); self.on("a1", "catch", d=.35); self.play(G.to("ring", 0), run_time=.4)
        M = Letter(LINES, mark=2, n=0., y=-.1, a=0., size=48, pitch=1.24); self.add(M); self.play(M.to("a", 1), run_time=.35); starts = (("organize", 1.0), ("saturday", 2.3), ("me", 2.5), ("some", 1.0), ("guests", 1.4))
        for i, (w, d) in enumerate(starts): self.on("a2", w, d=-.35); self.play(M.to("n", i + 1., rate_func=linear), run_time=min(d, self.left("a2", starts[i + 1][0], d=-.4) if i < 4 else d))
        # ---- three hours
        R = Race(u=0., a=0.); il = tag("illustration: this run is written by hand"); self.until(self.T["b1"] - .3); self.swap([M, G], [R], t=.5); self.play(FadeIn(il), R.to("u", 1., rate_func=linear), run_time=1.6); self.play(R.to("u", 2., rate_func=linear), R.to("count", 2.), R.to("hours", 2.1), run_time=1.5); self.play(R.to("u", 3., rate_func=linear), R.to("count", 3.), run_time=1.3); self.play(R.to("u", 5., rate_func=linear), R.to("count", 9.), R.to("hours", 2.4), run_time=1.6)
        self.play(R.to("u", 26., rate_func=rush_into), R.to("count", 90., rate_func=rush_into), R.to("hours", 3.4, rate_func=rush_into), R.to("hand", 0.), run_time=self.left("b1", "3", d=0)); self.play(R.to("u", 52., rate_func=rush_from), R.to("count", 200., rate_func=rush_from), R.to("hours", 5., rate_func=rush_from), run_time=self.left("b1", "long", d=.2))
        G2 = Painted(garden, a=1., food=1., big=0., call=0.); self.on("b1", "only", d=-.45); self.swap([R], [G2], t=.4); self.on("b1", "dessert", d=-.4); self.play(G2.to("call", 1.), run_time=.4)
        # ---- the baker's list
        B = Board(a=0.); self.until(self.T["c1"] - .15); self.swap([G2], [B], t=.4); self.play(B.to("lit", 1), run_time=.2); self.play(B.to("at", 4., rate_func=smooth), run_time=self.left("c1", "pancake", d=.1)); self.play(B.to("only", 1.), run_time=.4)
        Q = Request("marzipan", (("ask", "k"), ("marzipan cake", "m"), ("for 12", "m"), ("Saturday, 2:00", "m"), ("over", "k")), a=0.); self.on("c1", "and", d=-.25); self.swap([B], [Q], t=.45); self.play(Q.to("n", 5., rate_func=linear), run_time=self.left("c1", "2", d=.2)); self.play(Q.to("come", 1.), Q.to("wait", 1.), run_time=1.1)
        # ---- what's wrong with it
        N = Painted(nuts, a=0., fall=0.); t1, t2 = big("marzipan", -3.7, 3.0, 62), big("almonds, sugar", 3.55, 3.0, 62); eq = big("=", 0, 3.0, 62, SOFT); self.until(self.T["e1"] - .4); self.swap([Q], [N], t=.4); self.play(FadeIn(t1), run_time=.2); self.on("e1", "made", d=-.1); self.play(N.to("fall", 1., rate_func=linear), FadeIn(eq), FadeIn(t2), run_time=1.1)
        self.on("e1", "mia", d=-.25); L = Letter(LINES, mark=2, y=0., a=0., size=48, pitch=1.24); self.swap([N, t1, t2, eq], [L], t=.4); self.play(L.to("gold", 1.), run_time=.6)
        # ---- still there, at the front
        self.until(self.T["f1"] + .1); big_tag = card("written by hand: nobody ran this", 0, -3.35, 36, SOFT); self.play(FadeOut(il), FadeIn(big_tag), L.to("py", .50), L.to("k", .92), run_time=.4)
        P = Painted(pages, a=0., n=200., gold=1., dim=.55, beam=-1.); self.on("f1", "but", d=-.2); L.set_z_index(-4); self.add(P); self.play(L.to("k", .05), L.to("px", -6.5), L.to("py", 3.0), FadeOut(big_tag), P.to("a", 1), FadeIn(il), run_time=.7); self.remove(L); self.on("f1", "front", d=-1.2); self.play(P.to("beam", 1., rate_func=smooth), run_time=1.5); P.set(beam=-1.)
        self.on("f1", "so", 2, d=-.2); V = Request("marzipan", (("ask", "k"), ("marzipan cake", "m"), ("for 12", "m"), ("Saturday, 2:00", "m"), ("over", "k")), a=0., n=5., ks=1.2); L2 = Letter([LINES[2]], mark=0, gold=1., y=3.05, a=0., size=48, pitch=1.0, w=13.2, k=.98, layer=-3); self.swap([P], [V, L2], t=.5); self.close(END)
