"""5.2, scene 6: a thousand examples were enough for the voice. But every new manner is a whole new copy of the model."""
from kit import *

T = dict(a1=0.6, b1=10.8, b2=25.6)
END = 35.0
MUSIC = [(0, .5), (8, .6), (12, .45), (22, .6), (30, .5), (34, .4)]


def ground(m, c, v):
    a = v["a"]; plain(c, m.time, a, spot=(v["x"], -1.5, .9)); beam(c, 0, 2.0, v["x"], -1.5, 1.9, INK, .8 * a); voice(c, 0, 2.2, 1.05, v["s"], m.time, a)


_g = np.random.default_rng(9); G0, G1 = _g.uniform(0, 1, (108, 192)), _g.uniform(-1, 1, (108, 192))
def grain(m, v):
    """All the numbers of the model, edge to edge; `move` nudges every one of them."""
    q = np.clip(G0 + .28 * v["move"] * G1 * np.sin(3 * m.time + 9 * G0) , 0, 1) ** 1.7 * v["a"]; k = m.H / 108; r, c = np.arange(m.H) / k, np.arange(m.W) / k; im = q[r.astype(int) % 108][:, c.astype(int) % 192] * np.where(r % 1 < .12, .25, 1)[:, None] * np.where(c % 1 < .12, .25, 1)[None, :]
    out = np.empty((m.H, m.W, 4), np.uint8); b = rgb(BG)[::-1] * 255; warm = np.array([245, 245, 245.]) * (1 - .0) ; gold = np.array([128, 230, 255.]); col = warm + (gold - warm) * .8 * v["move"]
    for i in range(3): out[..., i] = b[i] + (col[i] - b[i]) * im
    out[..., 3] = 255; return out


XS = (-4.6, 0., 4.6)
def copies(m, c, v):
    a = v["a"]
    for k in range(3):
        f = float(np.clip(v["n"] - k, 0, 1))
        if f > 0: tower(c, XS[k], -.1, 2.6, 1., m.time * (.3 if k == 0 else 1) + k, a * f * (1 - v["dim"] * (.72 if k else .2)))
    if v["tiny"] > 0:
        for k in (1, 2): glow(c, XS[k], -.1, 1.3, GOLD, .6 * v["tiny"] * a); rect(c, XS[k] - .15, -.25, .30, .30, GOLD, v["tiny"] * a)


class Copies(VoiceScene):
    T, sid = T, "s06_copies"
    def construct(self):
        P = Painted(ground, a=0., s=0., x=-4.3); self.add(P); il = tag(); self.play(P.to("a", 1.), FadeIn(il), run_time=.5); self.on("a1", "thousand", d=-.3); p = plate("1,000 examples", 4.1, 3.0, 42, GOLD, GOLD); self.play(FadeIn(p), P.to("s", 1.), run_time=1.); self.on("a1", "voice", d=-.6); q = plate("already there", -3.9, -2.85, 42); self.play(P.to("x", -.9), run_time=1.0); self.play(P.to("x", -4.3), FadeIn(q), run_time=1.0)
        # ---- every number
        self.until(self.T["b1"] - .1); self.play(P.to("a", 0.), FadeOut(p), FadeOut(q), run_time=.35); self.remove(P); G = Painted(lambda m, c, v: None, ground=grain, a=0., move=0.); self.add(G); self.play(G.to("a", .75), run_time=.5); self.on("b1", "nudged", d=-.3); self.play(G.to("move", 1.), run_time=.8); self.on("b1", "65", d=-.3); n = plate("65,000,000,000 numbers", 0, 0, 72, GOLD, GOLD); self.play(FadeIn(n, scale=.9), run_time=.4)
        self.on("b1", "2nd" if any(w == "2nd" for w, _ in HEARD[self.sid]["b1"]) else "second", d=-.7); self.play(G.to("a", 0.), FadeOut(n), run_time=.35); self.remove(G); C = Painted(copies, a=1., n=0., dim=0., tiny=0.); self.add(C); L = [label(t, x, 3.0, 36, c, "BOLD") for t, x, c in (("the model", XS[0], INK), ("polite", XS[1], GOLD), ("another manner", XS[2], GOLD))]; L2 = [label("65 billion", x, -3.28, 34, SOFT) for x in XS]
        self.play(C.to("n", 2.), *[FadeIn(q) for q in (*L[:2], *L2[:2])], run_time=.7); self.on("b1", "another", d=-.1); self.play(C.to("n", 3.), FadeIn(L[2]), FadeIn(L2[2]), run_time=.7)
        # ---- something smaller?
        self.on("b2", "smaller", d=-.6); self.play(C.to("dim", 1.), C.to("tiny", 1.), *[q.animate.set_opacity(.25) for q in L2[1:]], run_time=.8); qs = VGroup(*[label("?", x + .95, -.38, 74, GOLD, "BOLD") for x in XS[1:]]); self.play(FadeIn(qs, scale=1.3), run_time=.4)
        self.until(END - 3.4); self.play(*[FadeOut(q) for q in (*L, *L2, qs, il)], C.to("a", .12), run_time=.35); e = VGroup(label("Next", 0, .85, 38, SOFT), label("LoRA", 0, -.45, 100, INK, "BOLD"), label("Fine-Tuning on a Budget", 0, -1.35, 44, GOLD)).set_z_index(25); self.play(FadeIn(e), run_time=.4); self.finish(END)
