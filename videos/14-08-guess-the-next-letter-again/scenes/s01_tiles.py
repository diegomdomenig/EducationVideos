"""14.8, scene 1: the five tiles of the first film, and the room in which their sentence is being read."""
from kit import *

T = dict(a1=0.5, b1=18.7, c1=23.8, d1=36.6, e1=42.2)
END = 59.5
MUSIC = [(0, .5), (4, .3), (15.6, 0), (18.7, .3), (55.6, .8)]
RO = Word("The Moonstone", 40, "#F4E8CF")


class Tiles(S):
    T, sid = T, "s01_tiles"
    def construct(self):
        # ---- the square, from above, and then the glass
        def first(m, c, v):
            z = v["z"]; g = v["glass"]
            if g < 1:
                square(m, c, z, v["night"]); flakes(m, c, v["snow"], 190, .055); up = [v["n"] - i for i in range(5)]; cut = v["cut"]
                with at(c, 0, 0, z):
                    for i, s in enumerate(("The", "but", "ler", "did", "not")): x = -2.5 + 1.25 * i; cut > .01 and i in (1, 2) and glow(c, x, 0, 1.2, "#FFD98A", .8 * cut); tile(c, x + .06 * cut * (i - 1.5) * (i in (1, 2)), .07 * cut * (i in (1, 2)), 1.115, .885, s, clip(up[i]) if i < 4 else 0., 0., 1., v["rock"] * .06 * np.sin(5.5 * m.time) if i == 4 else 0., v["g"] if i == 4 else 0.)
            if g > .01: over(c, g, lambda c: (glass(c), view.__enter__(w := view(c, -.65, .55, z * 1.25 / 1.3)), answer(m, c, lambda i: 1. if 1 < i < 6 else 0., q=0., rest=v["rest"], g=v["g"]), w.__exit__()))
        P = Painted(first, z=1., night=0., snow=0., n=0., cut=0., rock=0., g=0., glass=0., rest=0.); self.add(P)
        self.until(.9); self.play(P.to("night", 1), P.to("snow", 1), P.to("z", 1.25), P.to("n", 1, rate_func=squish_rate_func(smooth, .3, .7)), run_time=2.6)
        self.on("a1", "but", d=-.2); self.go(P, .6, n=2); self.go(P, self.left("a1", "word", d=-.3), z=1.9); self.go(P, .5, n=3, z=1.95); self.on("a1", "piece", d=-.05); self.go(P, .5, n=4, z=2.0); self.on("a1", "cut", d=-.2); self.go(P, .5, cut=1, z=2.03); self.on("a1", "stopped", 2); self.go(P, .6, cut=0, z=2.06)
        self.on("a1", "think", d=-.6); self.go(P, .6, g=1, z=2.09); self.go(P, .3, rock=1); self.on("b1", d=-.1); self.go(P, .4, rock=0); self.on("b1", "hold"); self.go(P, .5, g=.3); self.go(P, .8, g=1); self.on("b1", "because"); self.go(P, 1.3, glass=1); self.go(P, .5, rest=1)
        # ---- the room
        tx, ty, tk = TAB; full = 1 / tk
        def second(m, c, v):
            u = v["u"]; q = v["q"]; gl = lambda c: (glass(c), view.__enter__(w := view(c, -.65 * v["in"], .55 * v["in"], lerp(1, 2.09 * 1.25 / 1.3, v["in"]))), answer(m, c, lambda i: 1. if 1 < i < 6 else 0., q=q, g=v["g"], rock=0, a=1 - v["ttl"], rest=1 - v["ttl"]) if v["ttl"] < 1 else 0, w.__exit__(), titlecard(m, c, v["ttl"]) if v["ttl"] > .01 else 0)
            if u > .999: gl(c)
            else:
                with view(c, v["cx"], v["cy"], v["z"]): room(m, c, v, gl)
        R = Painted(second, u=1., q=0., g=1., cx=tx, cy=ty, z=full, ttl=0., fin=0., wave=0., tap=0., look=0., lean=0., brow=0., talk=0., yawn=0., dlook=0., turn=0., **{"in": 1.}); sg = sign(SIGN[0]); self.add(R); self.remove(P); self.play(R.to("in", 0), FadeIn(sg), run_time=.9)
        self.on("c1", "somebody", d=-.5); R.set(u=0.); self.go(R, 2.0, cx=0, cy=0, z=1.0); self.on("c1", "old"); self.go(R, .6, yawn=1); self.go(R, .5, yawn=0)
        self.on("c1", "copy", d=-.4); self.go(R, 1.1, cx=1.7, cy=-2.2, z=2.3); self.on("c1", "those", d=-.2); self.go(R, 1.0, tap=1); self.on("c1", "too", d=.2); self.go(R, .7, tap=0, cx=3.7, cy=.45, z=2.0)
        self.on("d1", "sure", d=-.2); self.go(R, .5, fin=1, brow=1, talk=1); self.on("d1", "so"); self.go(R, .9, cx=-.6, cy=-.95, z=2.45, talk=0, fin=.0, turn=1); self.on("d1", "he", d=-.15); self.go(R, .5, q=1)
        self.on("e1", d=.2); self.go(R, 1.2, cx=1.6, cy=-.2, z=1.42, look=1, lean=1); self.on("e1", "turned"); self.go(R, .6, g=.2, brow=1); self.go(R, .7, g=1); self.until(self.t("e1", "by")); self.go(R, 2.6, cx=.4, cy=-.3, z=1.25, look=.4, brow=0, dlook=1)
        self.on("e1", "go", d=-.2); self.go(R, 2.0, cx=tx, cy=ty, z=full); R.set(u=1.); self.on("e1", "door", d=-.3); self.go(R, .5, g=.2); self.go(R, .7, g=1); self.on("e1", "you", d=-.1); self.go(R, .5, g=.2); self.go(R, .5, g=1)
        self.until(self.T["e1"] + 13.4); self.play(FadeOut(sg, run_time=.3), R.to("ttl", 1), run_time=1.7); self.until(END)
