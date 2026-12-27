"""14.1, scene 1: four apples on a wall."""
from kit import *
DAY["now"] = "morning"

T = dict(a1=0.5, b1=17.3, c1=27.5, d1=38.0)
END = 50.0
MUSIC = [(0, .5), (27, .2), (33, .6)]


class Apples(S):
    T, sid = T, "s01_apples"
    def construct(self):
        N3, N1, QU = Word("0.904 · 0.904 · 0.902", 50, CREAM), Word("0.876", 50, CREAM), Word("?", 80, CREAM)
        def pic(m, c, v):
            t = m.time; c.save(); zz = 1.012 + .012 * np.sin(.13 * t); c.scale(zz * (1 - .30 * v['z']), zz * (1 - .30 * v['z'])); c.translate(0, .15 * v['z']); wall(m, c); q = M["GPT-4.5"]; X, Y = wx(q["surprise"]), wy(q["epoch"]); foot = {n: wx(M[n]["surprise"]) for n in ("o1", "o3")}
            gardener(c, 1.95, -.36, 1.20, t, ((-.80, -1.0 + .1 * np.sin(1.3 * t)), (.85 + .1 * np.sin(2 * t), -.9 + .2 * np.sin(2 * t))), look=np.sin(.5 * t))
            for n in ("GPT-4o", "o1", "o3"): tree(c, n, 0, t, splay=SPLAY[n])
            tip = lerp(-1.9, Y, v["g"]); ry = lerp(.95 + 1.75 * np.sin(1.5 * (t - 31.5)), Y, v["r"])
            if v["s"] > .01: arm(c, X, GROUND + .02, X, tip + .28, v["s"], t, .20, 1); v["g"] > .02 and apple(c, X, tip, .50 * v["g"], 1, gold=.6 * v["g"])
            if v["ring"] > .01: disc(c, X, ry, .78, NIGHT, .75 * v["ring"] * (1 - clip(3 * v["g"]))); ink(c, EDGE, .85 * v["ring"]); c.set_line_width(.22); c.new_path(); c.arc(X, ry, .78, 0, 7); c.stroke(); ink(c, GOLDEN, v["ring"]); c.set_line_width(.12); c.new_path(); c.arc(X, ry, .78, 0, 7); c.stroke(); glow(c, X, ry, 1.5, GOLDEN, .35 * v["ring"]); QU.draw(c, X, ry, 1, v["ring"] * (1 - clip(3 * v["g"])))
            names4(c, t, v["l"], ("GPT-4o", "o1", "o3")); lab(c, "GPT-4.5", lerp(5.2, LP["GPT-4.5"][0], v["n"]), lerp(-1.98, 1.62, v["n"]), .80, v["l4"], .02 * np.sin(1.3 * t))
            tortoise(c, .5 + .045 * t, -3.45, .66, t); b = .16 + .04 * np.sin(4 * t)
            if v["p"] > .01: [disc(c, x, GROUND + .02, b, CREAM, v["p"]) for x in foot.values()]; sign(c, N3, -2.6, -3.30, v["p"], .88, pad=.5)
            if v["p4"] > .01: disc(c, X, GROUND + .02, b, CREAM, v["p4"]); sign(c, N1, 5.0, -3.30, v["p4"], .88, pad=.5)
            if v["up"] > .01: a, z = wy(128.56), lerp(wy(128.56), wy(146.89), v["up"]); line(c, [(-.12, a), (-.12, z - .2)], .13, GOLDEN); poly(c, [(-.12, z + .16), (-.42, z - .26), (.18, z - .26)], GOLDEN)
            c.restore(); rails(c, v["ru"], v["rh"]); dusk(c, v["d"])
        A = Painted(pic, l=0., l4=0., n=0., z=1., s=0., g=0., r=0., ring=0., p=0., p4=0., up=0., ru=0., rh=0., d=0.); self.add(A); s0 = src("places: OpenAI, on its own code · heights: Epoch AI").move_to([6.62, 3.52, 0], aligned_edge=RIGHT)
        self.cue(A, "a1", "by", d=0, z=0, t=1.5); self.cue(A, "a1", "hangs", d=-.2, rh=1, t=.8); self.cue(A, "a1", "right", d=-.6, rh=0, ru=1, t=.9)
        self.on("b1", d=-.45); self.play(A.to("ru", 0), run_time=.3); self.play(A.to("l", 1), FadeIn(s0), run_time=.7); self.cue(A, "b1", "same", d=-.5, p=1); self.cue(A, "b1", "long", d=-.1, up=1, t=1.2)
        self.cue(A, "c1", d=-.4, up=0, p=0, s=1, t=.8); self.cue(A, "c1", "4", d=-.3, l4=1, p4=1, t=.4); self.cue(A, "c1", "how", ring=1, t=.4)
        self.on("d1", d=-.9); self.play(*A.many(g=1, r=1, n=1), run_time=1.0); self.cue(A, "d1", "bringing", p=1, ring=0); self.until(self.T["d1"] + 9.3)
        g = VGroup(big("What Actually Made", 0, .72, 92), big("Models Better?", 0, -.72, 92)); self.play(*A.many(d=1.25, l=0, l4=0, p=0, p4=0), FadeOut(s0), FadeIn(g), run_time=.5); self.close(END)
