"""9.2, scene 4: the second complaint says what the first one couldn't."""
from kit import *
from kit import _rain

T = dict(a1=0.9, a2=8.1, b1=11.7, c1=18.2, c2=26.6, d1=34.3, d2=38.3)
END = 46.2
MUSIC = [(0, .5), (7, .1), (11, .7), (19, .4), (27, .8), (36, .5)]
TIMES = ["def ends_at(start, minutes):", '    hour, minute = start.split(":")', "    total = int(hour) * 60 + int(minute) + minutes", '    return f"{total // 60:02d}:{total % 60:02d}"']; FIXED = '    return f"{total // 60 % 24:02d}:{total % 60:02d}"'
def hours(m, c, v): dial(m, c, v); v["tail"] > .01 and tail(m, c, dict(a=v["a"] * v["tail"], h=v["h"], x=-.10, y=1.0, dx=1.75, from_=1, cx=v["x"], cy=v["y"], R=v["R"]))
def loop(m, c, v): ring(c, *LOOP[:3], v["a"], m.time, v["s"], 1., .5, LOOP[3])


class Clue(VoiceScene):
    T, sid = T, "s04_clue"
    def construct(self):
        N = Night(["  NIGHT TRAIN  ", "  22:50-24:25  "], cols=15, w=12.6, y=.6, hot=0.); N.write(["  NIGHT TRAIN  ", "  22:50-00:25  "]); self.add(N); self.play(FadeIn(N), run_time=.3); self.play(N.to("flip", 1., rate_func=linear), run_time=.8); ok = plate("passes", 0, -2.2, 46, OK, OK); self.go(FadeIn(ok), t=.25); self.on("a1", "second", d=-.35); self.go(FadeOut(ok), t=.2); N.write(["THE LONG WINTER", "  22:50-26:10  "]); self.play(N.to("flip", 1., rate_func=linear), run_time=1.3); self.on("a1", "200", d=-.2); mi = plate("200 min", 0, -2.2, 46, GOLD); self.go(FadeIn(mi)); self.on("a1", "26", d=-.2); self.go(N.to("hot", 1.))
        # ---- what does that tell you?
        self.until(self.T["a2"] - .35); self.play(FadeOut(N), FadeOut(mi), run_time=.3); self.remove(N); W = VGroup(big("24:25", -3.4, .75, 138, "#FFB3BB"), big("26:10", 3.4, .75, 138, "#FFB3BB"), big("95 min", -3.35, -.95, 44, SOFT), big("200 min", 3.35, -.95, 44, SOFT)); q = big("What does that tell you?", 0, -2.6, 56, GOLD); self.go(FadeIn(W), FadeIn(q), t=.35); self.play(q.animate(rate_func=there_and_back).scale(1.05), run_time=1.5); self.play(W[0].animate(rate_func=there_and_back).scale(1.06), W[1].animate(rate_func=there_and_back).scale(1.06), run_time=1.2)
        # ---- the hours run on
        self.until(self.T["b1"] - .35); self.play(FadeOut(W), FadeOut(q), run_time=.25); D = Painted(hours, a=1., h=22., wrap=0., x=-3.45, y=-.1, R=2.7, tail=1.); self.add(D); hd = big("hours", -3.45, -.1, 54, SOFT); self.play(FadeIn(D), FadeIn(hd), run_time=.35); su = big("22:50 + 200 min", 3.5, 2.65, 46); self.go(FadeIn(su)); self.on("b1", "these", d=-.5); self.play(D.to("h", 23.), run_time=.4); self.play(D.to("h", 24.), run_time=.45); self.play(D.to("h", 26., rate_func=linear), run_time=1.0); self.on("b1", "nobody", d=-.2); no = big("never start again", 3.4, -.9, 46, "#FFB3BB"); self.go(FadeIn(no))
        # ---- out again, and into the other file
        self.on("c1", d=-.2); self.play(FadeOut(D), FadeOut(hd), FadeOut(no), FadeOut(su), run_time=.25); self.remove(D); C0 = code(["end = ends_at(start, minutes)", '    .replace("24:", "00:")', 'return f"{title} {start}-{end}"'], 0, .1, 13.2, 5.2, 72, 1.2, "poster.py"); ins = C0[1][1]; ins.set_color(RED); self.go(FadeIn(C0), t=.3); self.on("c1", "back", d=-.1); self.play(ins.animate.shift(DOWN * .6).set_opacity(0), run_time=.5); C0[1].remove(ins); self.remove(ins)
        self.on("c1", "opens", d=-.05); self.play(FadeOut(C0), run_time=.2); C = code([TIMES[0], "    …", TIMES[3].strip()], 0, .1, 13.2, 5.2, 72, 1.2, "times.py"); self.go(FadeIn(C, scale=.94), t=.35); self.on("c1", "hours", d=-.2); hl = highlight(part(C[1][2], TIMES[3].strip(), "total//60"), GOLD, .45).set_z_index(10); self.play(swipe(hl), run_time=.7)
        # ---- keep what's left over
        self.on("c2", d=-.2); C2 = code([FIXED.strip()], 0, 2.4, 13.4, 1.9, 72); ins = part(C2[1][0], FIXED.strip(), "%24"); ins.set_color(GOLD).set_opacity(0); self.play(FadeOut(C), FadeOut(hl), run_time=.25); D = Painted(hours, a=1., h=21., wrap=1., x=-3.3, y=-1.2, R=1.95, tail=0.); self.add(D); self.play(FadeIn(C2), FadeIn(D), run_time=.35); self.on("c2", "divides", d=-.2); self.play(ins.animate.set_opacity(1), run_time=.4); f1 = big("26 = 24 + 2", 2.9, -.45, 62); f2 = big("2 left over", 2.9, -1.55, 62, GOLD); self.on("c2", "24", d=-.1); self.go(FadeIn(f1)); self.on("c2", "left", d=-.3); self.go(FadeIn(f2)); self.on("c2", "23", d=-.5); self.play(D.to("h", 23.), run_time=.7); self.on("c2", "zero", d=-.3); self.play(D.to("h", 24.), run_time=.45); f3 = big("02:10", 2.9, -2.95, 66, OK); self.go(FadeIn(f3), t=.25)
        # ---- done
        self.on("d1", d=-.25); L = Painted(loop, a=1., s=6.05); P = tiles([("def ends_at( …", "computer"), ("add % 24", "model"), ("(no output)", "computer")]); self.play(*[FadeOut(q) for q in (C2, D, f1, f2, f3)], run_time=.25); self.remove(D); self.add(L); tg = tag("our example: replies written by hand, results real, shortened"); self.play(FadeIn(L), FadeIn(P), FadeIn(tg), L.to("s", 6 + 1 / 3), run_time=.35); self.play(*P.push("run the test", "model"), L.to("s", 6 + 2 / 3), run_time=.4); self.on("d1", "passes", d=-.3); self.play(*P.push("OK", "ok"), L.to("s", 7.02), run_time=.4); self.on("d1", "done", d=-.4); self.play(*P.push("done", "model"), L.to("s", 7 + 1 / 3), run_time=.4)
        self.on("d2", d=-.65); G = rounds(top=3.15, pitch=.82); self.play(FadeOut(L), FadeOut(P), run_time=.25); self.remove(L); self.play(LaggedStart(*[FadeIn(r) for r in G], lag_ratio=.1), run_time=.6)
        def show(w, rows, n=0): self.on("d2", w, n, d=-.15); self.play(*[G[k].animate(rate_func=there_and_back).scale(1.035) for k in rows], run_time=.55)
        show("guess", [2]); show("try", [3]); show("complaint", [3]); show("somewhere", [4]); self.on("d2", "just", d=0); self.play(LaggedStart(*[r.animate(rate_func=there_and_back).scale(1.03) for r in G], lag_ratio=.15), run_time=2.2); self.finish(END)
