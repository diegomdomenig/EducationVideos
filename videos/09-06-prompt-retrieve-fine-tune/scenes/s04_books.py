"""9.6, scene 4: 265 texts in the weights, and nothing learned."""
from kit import *

T = dict(a1=0.5, b1=13.0, c1=24.0)
END = 34.0
MUSIC = [(0, .35), (17, .2), (20.9, 0), (24, .5)]


class Books(S):
    T, sid = T, "s04_books"
    def construct(self):
        N = Numbers(190, 1); M = {k: Word(str(k), 190) for k in range(0, 266, 5)}; ST = Word("stories and articles", 50, SOFT); SM = Word("a small open model", 38, SOFT)
        def stream(m, c, v): feed(m, c, 4.5, -2.9, 4.4, 6.5, v["u"], 1., 40, size=.95, seed=40); k = int(round(265 * v["n"] / 5)) * 5; v["n"] > .01 and (box(c, -3.1, .1, 6.8, 3.7, .3, BG, .88), M[k].draw(c, -3.1, .75), ST.draw(c, -3.1, -1.05, room=6.1)); SM.draw(c, 4.5, -3.42, room=4.3)
        P = Painted(stream, u=.4, n=0., a=0.); self.add(P); ci = src("Yang et al. 2024 · Llama 3, 8 billion weights · 4,609 questions"); ci.move_to([-6.75, -3.70, 0], aligned_edge=LEFT); self.play(P.to("a", 1), run_time=.4); self.play(P.to("u", 1), run_time=.5); self.on("a1", "265", d=-.1); self.play(P.to("n", 1), FadeIn(ci), run_time=1.4)
        # the same questions, twice
        QS = [Word(q, 60, PENCIL) for q in "ABCD"]
        self.on("a1", "same", d=-.8)
        def quiz(m, c, v):
            t = m.time
            for i in range(4):
                u = clip(v["n"] * 1.8 - .25 * i); x, y = (-3.45, 3.45)[i % 2], (1.75, -1.55)[i // 2]; y -= .6 * (1 - u); near = float(np.exp(-(((v["hop"] - i + 2) % 4 - 2) / .45) ** 2)) * clip(4 * v["hop"]); u *= 1 - .55 * v["pick"] * (i != 2); near = max(near * (1 - v["pick"]), v["pick"] * (i == 2)); glow(c, x, y, 5, WARM, .75 * near); slipcard(c, x, y, 6.4 * (1 + .05 * near), 2.75 * (1 + .05 * near), u, .01 * np.sin(t + i)); QS[i].draw(c, x - 2.55, y, 1.2, u); [rect(c, x + .55 - (4.2 - w) / 2, y + .55 - .55 * j, w, .20, "#8B8470", u) for j, w in enumerate((4.2, 3.7 - .4 * (i % 2), 2.4 + .5 * (i // 2)))]
        Z = Painted(quiz, n=0., hop=0., pick=0.); self.swap([P], [Z], t=.4); self.play(Z.to("n", 1), run_time=.6); self.play(Z.to("hop", 6., rate_func=rate_functions.ease_out_sine), run_time=1.9); self.play(Z.to("pick", 1), run_time=.35)
        B = Bars([(["before"], 39), (["trained on", "all the texts"], 38), (["untrained,", "with a search"], 60)], -2.55, 3.9, -2.0, 3.0, 2.2, 68, 92, 38); G, G25, QM = Word("guessing", 48, SOFT), Word("25", 62, SOFT), Word("?", 110); gy = B.base + 25 * B.k
        def bars(m, c, v):
            t = m.time; w = v["wob"]; g2 = v["g2"] * (1 - w) + w * (.95 + .55 * np.sin(1.9 * t) * np.sin(1.13 * t + .6)); g = v["gs"]; g > .01 and (dashed(c, [(-6.6, gy), (-6.6 + 13.2 * g, gy)], .04, SOFT, .8), G.draw(c, -6.65, gy + .42, 1., g, left=True, room=2.8), G25.draw(c, -6.65, gy - .50, 1., g, left=True)); stroke(c, [(-3.9, B.base), (6.6, B.base)], .035, EDGE)
            for i, (l, val) in enumerate(B.r):
                q = (v["g1"], g2, v["g3"])[i]; x = B.x0 + i * B.pitch; h = val * B.k * q; o = clip(6 * q)
                if q < .005: continue
                hot = i == 1 and w > .5; col = WARM if i == 2 else INK; glow(c, x, B.base + h, 2.0, col, .25 * o); column(c, x, B.base, B.w, h, "#737B8F" if hot else col, o); [z.draw(c, x, B.base - .42 - .54 * j, 1., o) for j, z in enumerate(l)]; QM.draw(c, x, B.base + h + .75, 1., o) if hot else B.n.draw(c, val * q, x, B.base + h + .65, 1., o)
            u = v["cmp"]; u > .01 and dashed(c, [(B.x0, B.base + 39 * B.k), (B.x0 + 5.0 * u, B.base + 39 * B.k)], .05, GOLD)
        A = Painted(bars, g1=0., g2=0., g3=0., wob=0., gs=0., cmp=0.); self.until(self.T["b1"] + .9); self.swap([Z], [A], t=.4); self.play(A.to("gs", 1), run_time=.4); self.on("b1", "39", d=-.5); self.play(A.to("g1", 1), run_time=.7); self.on("b1", "trained", d=.2); A.set(wob=1.); 
        self.play(A.to("a", 1), run_time=.1); self.on("c1", "38", d=-.25); self.play(A.to("wob", 0), A.to("g2", 1), run_time=.45); self.on("c1", "nothing", d=-.4); self.play(A.to("cmp", 1), run_time=.5); self.on("c1", "60", d=-1.0); self.play(A.to("g3", 1), run_time=1.0, rate_func=rate_functions.ease_out_cubic); self.close(END)
