"""11.6, scene 4: the slips come off the wall and turn into five bars. The shot to remember."""
from kit import *

T = dict(a1=0.4, b1=9.7, c1=21.2)
END = 35.3
MUSIC = [(0, .4), (4, .9), (12, .6), (30, .4)]


class Stacks(S):
    T, sid = T, "s04_stacks"
    def construct(self):
        N = count(V1); fine = {i for i in range(50) if V1[i] == "."}; bad = set(range(50)) - fine; SC = [Word("30 are fine", 90, CREAM), Word("20 have a slip", 90, CREAM)]
        SAY = [[hand_(x, 44) for x in q] for q in (("we don't", "have that", "rule"), ("they'll be", "standing", "outside!"), ("taken", "for weeks"), ("hidden in", "last line"), ("says [guest", "name]!"))]; AT = [TOP + 1.75, TOP + 1.25, TOP + 1.0, 1.55, 1.55]
        def go(m, c, v):
            t = m.time; e = ease(0, 1, v["w"]); u = v["u"]; s = ease(0, 1, v["side"]); z = v["cz"]; c.save(); c.scale(z, z); c.translate(-v["cx"], -v["cy"])
            wood(m, c); wall(m, c, 50, slips=50 if u <= 0 else 0, only=(bad if v["f"] > .5 else fine) if e <= 0 else set(), focus=abs(2 * v["f"] - 1) * v["fo"] if e <= 0 else e); e > 0 and rect(c, 0, 0, 17, 9.4, "#22130F", .50 * e + .22 * s)
            e > 0 and tabletop(m, c, e); s > 0 and glow(c, 0, .5, 7.0, LAMP, .22 * s)
            if 0 < u < 1: flying(c, u, t)
            if u >= 1:
                gr = [ease(0, 1, v["n"] - i) for i in range(5)]; sd = [lerp(.45 * g, 1, s) for g in gr]; stacks(c, N, sd, t, [max(np.sin(PI * clip(v["n"] - i)) * .8, .8 * clip(1.6 - abs(v["gl"] - i - 1)) * (v["gl"] > .01)) for i in range(5)])
                for i in range(5): g = gr[i]; g > .01 and (names(c, i, clip(3 * g)), DIGIT[max(1, int(round(N[i] * g)))].draw(c, SX[i], TOP + N[i] * lerp(.075, .50, sd[i]) + lerp(1.05, 0, sd[i]) + .48, 1, clip(3 * g)))
                for i in range(5): q = clip(v["say"] - i) * (1 - v["off"]); q > .01 and slip(c, KINDS[i], SX[i], AT[i], 2.6, (1.95, 1.95, 1.5, 1.5, 1.5)[i], SAY[i], a=clip(2 * q), turn=(-.05, .04, -.03, .05, -.04)[i], pop=1.35 - .35 * q)
            c.restore(); [sign(c, w, 0, 0, v[f"c{j}"]) for j, w in enumerate(SC)]
        P = Painted(go, w=0., u=0., side=0., f=0., fo=0., n=0., gl=0., say=0., off=0., cx=0., cy=0., cz=1., c0=0., c1=0.); tg = tag(); self.add(P, tg); cam = lambda x, y, z, **k: [P.to("cx", x, **k), P.to("cy", y, **k), P.to("cz", z, **k)]
        self.on("a1", "30", d=-.2); self.play(P.to("fo", 1), P.to("c0", 1), run_time=.4); self.on("a1", "20", d=-.25); self.play(P.to("c0", 0), run_time=.12); self.play(P.to("f", 1), P.to("c1", 1), run_time=.3); self.on("a1", "so", d=-.2); self.play(P.to("c1", 0), P.to("fo", 0), run_time=.3); self.on("a1", "take", d=0); P.set(u=.002)
        self.play(P.to("w", 1), P.to("u", 1, rate_func=linear), *cam(-2.9, -1.12, 1.4, rate_func=squish_rate_func(smooth, .55, 1)), run_time=max(3.4, self.T["b1"] - self.renderer.time - .1))
        # ---- each stack grows as it's named, and the camera goes with it
        for i, (w, k) in enumerate((("seven", 1), ("five", 1), ("four", 1), ("twice", 1), ("twice", 2))): self.on("b1", w, k, d=-.25); self.play(P.to("n", i + 1), *cam((-2.9, -2.0, 0, 2.0, 2.9)[i], -.80, 1.4), run_time=(1.3, 1.1, 1.0, .85, .85)[i])
        self.on("c1", "look", d=-.1); P.set(side=.002); self.play(P.to("side", 1), *cam(0, 0, 1), run_time=1.3); self.on("c1", "because", d=0); self.play(P.to("say", 5, rate_func=linear), P.to("gl", 5, rate_func=linear), run_time=2.3); self.on("c1", "five", d=-.35); self.play(P.to("off", 1), run_time=.3); P.set(gl=0)
        e = plate("evals", 1.6, 2.7, 84, CREAM); f = plate("five things to test for", 1.6, 2.7, 62, CREAM); self.play(FadeIn(f), run_time=.35); self.play(P.to("gl", 5.6, rate_func=linear), run_time=self.left("c1", "evals", d=-.45)); self.play(FadeOut(f), run_time=.12); self.play(FadeIn(e), run_time=.25); self.play(*cam(0, -.06, 1.03), run_time=max(.4, END - self.renderer.time - .4)); self.close(END)
