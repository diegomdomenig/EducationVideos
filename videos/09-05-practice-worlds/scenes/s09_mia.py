"""9.5, scene 9: back to the party."""
from kit import *

T = dict(a1=0.5, a2=8.1, b1=17.5, c1=24.7)
END = 39.9
MUSIC = [(0, .5), (8, .35), (13, .55), (18, .4), (27, .35), (37, .7), (41, .8)]


def party(m, c, v):
    garden(m, c, v); e = v["cam"]
    if e > .01:
        w, h = 4.9, 2.7; tx, ty = mix([-4.9, 2.7], [0, .15], ease(0, 1, v["pan"])); r = mix([2.6, 1.2], [4.6, 2.9], ease(0, 1, v["pan"])); beam(c, 5.05, 2.45, tx, ty, r[0], r[1], e); street_camera(c, 5.85, 2.65, 1.05, (tx, ty), e, m.time, e, -3.9)


def plot(m, c, v):
    """An empty building plot: the plan of a house on the ground, stakes, and a string."""
    t = m.time; shade(c, 0, 4, 0, -2.9, [(0, "#1A2030", 1.), (1, "#4A4658", 1.)]); c.rectangle(-7.3, -2.95, 14.6, 7.2); c.fill(); rect(c, 0, -3.5, 14.6, 1.1, "#5A4A40"); glow(c, 0, -.4, 6.5, WARM, .30); c.save(); c.translate(0, -.0); c.scale(.98, .98); house(c, dict(build=.0 + .0001, who=0.), [0.] * 4, t, .92 + .08 * np.sin(1.5 * t)); c.restore(); person(c, 5.9 * np.cos(.55 * t), -3.0, 1.75, 1., t); [(rect(c, x, -2.6, .10, .8, "#B98A5A"), ) for x in (-5.8, 5.2)]; stroke(c, [(-5.8, -2.35), (0, -2.45 + .03 * np.sin(2 * t)), (5.2, -2.35)], .03, "#F1E9D6")


class Mia(S):
    T, sid = T, "s09_mia"
    def construct(self):
        G = Painted(party, a=0., food=1., big=1., cand=0., lit=0., night=0., cam=0., pan=0.); G.kind = "marzipan"; il = tag(); self.add(G); self.play(G.to("a", 1), FadeIn(il), run_time=.35)
        # ---- the note, near the beginning of a long run
        B = Long(note=("Mia can’t", "have nuts"), at=26, jump=.27, notecol=GOLDB, calm=.35, a=0., grow=.02, coin=1., x1=6.7); self.on("a1", "really", d=-.35); self.swap([G], [B], t=.4); self.play(B.to("grow", 1., rate_func=linear), run_time=1.0); self.on("a1", "note", d=-.2); self.play(B.to("pin", 1.), run_time=.6); self.on("a1", "hours", d=-.1); ar = Arrow([-2.4, 2.75, 0], [4.6, 2.75, 0], color=SOFT, stroke_width=8, buff=0, max_tip_length_to_length_ratio=.05).set_z_index(9); hl = label("hours", 1.1, 2.98, 44, SOFT); self.play(GrowArrow(ar), FadeIn(hl), run_time=.7)
        self.on("a2", d=-.1); self.play(FadeOut(ar), FadeOut(hl), B.to("wash", 1., rate_func=linear), run_time=1.2); self.on("a2", "but", d=-.1); self.play(B.to("wash", 0.), B.to("x1", 4.3), B.to("coin", 0.), run_time=.6); self.play(B.to("tow", 1.), run_time=.5); self.on("a2", "chances", d=-.2); self.play(B.to("scan", .16, rate_func=linear), run_time=.9); self.play(B.to("scan", 1., rate_func=linear), run_time=1.2)
        # ---- somebody checks the cake
        self.on("b1", d=-.35); self.swap([B], [G], t=.4); self.play(G.to("cam", 1.), run_time=.5); self.on("b1", "guests", d=0.); self.play(G.to("pan", .35), run_time=.9); self.on("b1", "checks", d=-.3); self.play(G.to("pan", 1.), run_time=.7)
        # ---- would you build it a world?
        P = Painted(plot, a=0.); self.on("c1", d=-.35); self.swap([G], [P], t=.4); self.on("c1", "would", d=-.2); q = plate("Build it a world?", 0, 2.15, 72, INK, INK); self.go(FadeIn(q)); self.on("c1", "or", d=-.1); q2 = plate("Or try something else first?", 0, .40, 54, INK); self.go(FadeIn(q2)); self.until(END - 4.0); self.out(P, q, q2, il, t=.3)
        v = VGroup(label("Next", 0, .95, 36, SOFT), label("Prompt, Retrieve,", 0, -.35, 78, INK, "BOLD"), label("Fine-Tune or Train?", 0, -1.5, 78, INK, "BOLD")).set_z_index(25); self.play(FadeIn(v, shift=UP * .2), run_time=.5); self.close(END)
