"""9.3, scene 9: with the book open, the exam-taker gets bolder."""
from kit import *

T = dict(a1=0.5, a2=9.3, b1=16.2, c1=21.6, c2=30.9)
END = 39.1
MUSIC = [(0, .35), (15, .25), (19, 0), (22, .5), (32, .4)]
B0, B1 = (23.4, 8.2, 68.4), (57.8, 30.2, 12.0)


class Bolder(S):
    T, sid = T, "s09_bolder"
    def construct(self):
        SG = Word("I don't know", 44, PENCIL); NM = [Word("right", 36, INK), Word("wrong", 36, PINK), Word("passed", 36, SOFT)]; PC = [[Word(f"{j}%", 54, k) for j in range(101)] for k in (INK, PINK, SOFT)]; COL = (INK, WRONG, "#7F889C"); HD = [Word("Gemini 1.5 Pro", 54, INK), Word("2024", 64, SOFT)]; MK = Word("?", 210, GOLD); H1, H2 = Word("book closed", 50, SOFT), Word("book open", 50, GOLD); TW = [Word("1", 90, INK), Word("2", 90, INK)]; PK = Page("Parking", ["Staff park behind", "the building.", "Visitors use", "the street."], 3.9, 4.0, 42, .66, 50)
        def exam(m, c, v):
            t = m.time; mid = ease(0, 1, v["mid"]); wav = .5 + .5 * np.sin(1.9 * t) * np.cos(.83 * t); taker(c, -4.10 + 2.35 * mid, -2.15, 1.3, 1., v["arm"] * (1 - .20 * wav * v["wav"]), v["book"], t * 1.6, SG); q = v["name"]
            if 0 < v["feed"] < 1:                                               # the pages it's given to read
                for j in range(4): u = clip(v["feed"] * 1.9 - .3 * j); e = bend(u); 0 < u < 1 and slip(c, 7.6 + (-5.3 - 7.6) * e, 1.2 + (-2.3 - 1.2) * e + 2.4 * np.sin(np.pi * e), 1.5 - .6 * e, 2.0 - .8 * e, clip(6 * (1 - u)), j, 5, -.5 * e)
            if q > .01: HD[0].draw(c, 4.07, 1.6, 1., q); HD[1].draw(c, 4.07, .55, 1., q); [w.draw(c, 4.07, -1.0 - 1.15 * l_, 1.05, q * clip(v["two"] * 2 - l_)) for l_, w in enumerate((H1, H2))]
            b = -2.55
            if v["bars"] > .01:
                o = v["bars"]; stroke(c, [(1.25, b), (6.85, b)], .04, EDGE, o); H1.draw(c, 4.07, 3.4, 1., o * (1 - clip(v["open"] * 4))); H2.draw(c, 4.07, 3.4, 1., o * clip(v["open"] * 4 - 1))
                NOW = [B0[j] + (B1[j] - B0[j]) * ease(0, 1, v[("gr", "gw")[j]]) for j in range(2)]; NOW.append(100 - sum(NOW))      # what isn't right or wrong was passed
                for i in range(3):
                    x = 2.2 + 1.87 * i; u = (v["gr"], v["gw"], 0)[i]; val = NOW[i] * v[f"u{i}"]; h = 4.6 * val / 72; column(c, x, b + .02, 1.45, h, COL[i], o)
                    if i == 1 and .02 < u < 1.01: d = 4.6 * B0[1] / 72; dashed(c, [(x - .72, b + d), (x + .72, b + d)], .05, BG, o)
                    PC[i][int(round(val))].draw(c, x, b + h + .45, 1., o * clip(3 * v[f"u{i}"]) * (1 if i < 2 else max(1 - 6 * v["gr"], 6 * v["gw"] - 5, 0))); NM[i].draw(c, x, b - .55, 1., o)
                if v["mk"] > .01: MK.draw(c, 4.07, .35, .9 + .1 * v["mk"], v["mk"])
            if v["pg"] > .01: e = bend(v["pg"]); PK.draw(c, 4.6 + 5 * (1 - e), -.1, 1., 1., -.04)
        A = Painted(exam, arm=1., book=0., name=0., bars=0., u0=0., u1=0., u2=0., open=0., gr=0., gw=0., mk=0., mid=1., pg=0., wav=1., feed=0., two=0.); self.add(A); self.play(A.to("arm", .15), run_time=.6); self.on("a1", "notice", d=-.6); self.play(A.to("arm", 1), run_time=.8); self.on("a1", "gave", d=0.); self.play(A.to("name", 1), A.to("mid", 0), run_time=.7); s = src("Joren et al. 2024, Figure 6, HotpotQA")
        self.on("a1", "same", d=-.1); self.play(A.to("two", 1, rate_func=linear), run_time=1.1); self.until(self.T["a2"] - .25); self.play(A.to("name", 0), A.to("arm", .1), A.to("book", 1), run_time=.4); self.play(A.to("bars", 1), FadeIn(s), run_time=.4); self.play(A.to("u0", 1), run_time=max(.8, self.t("a2", "23") - self.renderer.time + .1)); self.on("a2", "8", d=-.4); self.play(A.to("u1", 1), run_time=.5); self.on("a2", "mostly", d=-.1); self.play(A.to("u2", 1), A.to("arm", 1), run_time=.9)
        self.on("b1", "read", d=-.4); self.play(A.to("book", 2), A.to("open", 1), run_time=.6); self.play(A.to("feed", 1, rate_func=linear), run_time=1.5); self.on("b1", "8", d=-.3); self.play(A.to("mk", 1), run_time=.35); self.until(self.T["c1"] - .1); self.play(A.to("mk", 0), run_time=.25); self.on("c1", "58", d=-1.1); self.play(A.to("gr", 1), run_time=1.1); self.on("c1", "8", d=-.4); self.play(A.to("gw", 1), A.to("arm", 0), run_time=1.8)
        self.on("c2", "newer", d=-.4); self.play(A.to("bars", 0), FadeOut(s), run_time=.3); self.play(A.to("mid", .55), A.to("pg", 1), run_time=.8); self.on("c2", "noticing", d=0.); self.play(A.to("arm", 1), run_time=1.0); self.close(END)
