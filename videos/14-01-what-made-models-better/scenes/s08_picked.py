"""14.1, scene 8: the apple that is picked."""
from kit import *
DAY["now"] = "dusk"

T = dict(a1=0.6, b1=12.7)
END = 17.8
MUSIC = [(0, .4), (12.8, .6)]


class Picked(S):
    T, sid = T, "s08_picked"
    def construct(self):
        REM, SAME = Word("Remember this.", 58, PENCIL), Word("the same mistake", 54, CREAM)
        def pic(m, c, v):
            t = m.time; z = v["z"]; k = lerp(1.03, 1.32, z) + .003 * t; c.save(); c.scale(k, k); c.translate(-.55 * z, .55 * z); late = ease(1.0, 9.5, t); lay(m, c, still(m, ("garden", "honey"), lambda q: PLACES["garden"](q, "honey"), 1.58)); lay(m, c, still(m, ("garden", "dusk"), lambda q: PLACES["garden"](q, "dusk"), 1.58), late); tabletop(m, c)
            for i in range(5): u = (t * .11 + i * .23) % 1.0; leaf(c, -6.2 + 2.9 * i + 1.1 * np.sin(5 * u + i), lerp(4.6, -2.4, u), .95, 7 * u + i, ("#D9A441", LEAF2, "#C97B3A")[i % 3])
            glow(c, 6.5, 3.5, 9, "#FFC46B", .55 * (1 - late)); X, Y = -1.6, 3.2; p = v["p"]; ax, ay = lerp(X, -.9, p), lerp(.9, -1.22, p); arm(c, -7.6, 3.6, X - .1, 3.62, 0, t); P = [(-8, 3.0), (-6, 3.35), (-4, 3.45), (-2.4, 3.2), (X, 2.75)]; line(c, P, .24, "#4A2C20"); line(c, P, .14, "#8A5E40"); [leaf(c, *along(P, .12 * i)[-1], 1.35, (.8 if i % 2 else -.9) + .24 * np.sin(1.6 * t + i), (LEAF, LEAF2)[i % 2]) for i in range(1, 9)]
            if p < .5: line(c, [(X, 2.75), (X, 2.2)], .10, WOOD)
            gardener(c, 3.7, -1.0, 1.55, t, ((lerp(-1.9, -1.25, v["w"]) - .22 * np.sin(1.7 * t), lerp(1.0, -.35, v["w"])), (.9, -.75)), look=-.9 + .5 * np.sin(.9 * t), nod=.05 * np.sin(2.2 * t), smile=lerp(1, -.4, v["f"])); disc(c, ax + .1, -2.52, .01, NIGHT); p > .5 and (c.save(), c.translate(ax, -2.55), c.scale(1, .16), disc(c, 0, 0, 1.4, "#1E0E12", .45), c.restore()); apple(c, ax + .16 * (1 - p) * np.sin(1.7 * t), ay + .05 * (1 - p) * np.sin(3.4 * t), 1.45)
            n = v["n"]; q = v["f"]; n > .01 and note_(c, REM, ax - .2 - 3.2 * q, ay + .1 + 1.5 * q + .8 * np.sin(3 * q), lerp(.4, .92, n), n * (1 - q), -.06 + .7 * q); c.restore(); sign(c, SAME, -3.2, -3.35, v["s"], 1, pad=.55); rect(c, 0, 0, 17, 10, "#2A1840", .16 * late); dusk(c, v["d"])
        A = Painted(pic, p=0., w=0., n=0., f=0., s=0., d=0., z=0.); self.add(A); self.on("a1", "grow", d=-.4); self.cue(A, "a1", "picked", d=-.7, p=1, w=1, t=.8); self.cue(A, "a1", "you", d=-.3, z=1, t=.9); self.cue(A, "a1", "thank", d=-.2, n=1); self.cue(A, "a1", "tomorrow", d=-.3, f=1, z=0, t=1.0); self.cue(A, "a1", "same", s=1)
        def pic2(m, c, v):
            t = m.time; k = lerp(.80, .70, ease(11.8, 18.8, t)); c.save(); c.scale(k, k); c.translate(-.85, 0); wall(m, c, 1); [tree(c, n, 1, t, r=.42) for n in ("GPT-4o", "GPT-5", "GPT-6.2 Astra")]; tortoise(c, 1.0 + .22 * (t - 11.8), GROUND - .1, .85, t); c.restore(); dusk(c, v["d"])
        B = Painted(pic2, d=0.); g = next_card("Why Doesn't It Learn", "from Yesterday?"); self.on("b1", d=-.6); self.swap([A], [B]); self.on("b1", "yesterday", d=0); self.play(B.to("d", 1.0), FadeIn(g), run_time=.5); self.close(END)
