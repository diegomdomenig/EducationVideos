"""10.5, scene 1: one book fills the pantry. Sizes: experiments/notes.py."""
from kit import *

T = dict(a1=0.4, b1=8.2, c1=18.5)
END = 29.1
MUSIC = [(0, .5), (7, .6), (17, .4), (26, .7), (29, .4)]


class OneScene(Sc):
    sid, T = "s01", T
    def construct(self):
        # close to the notes while they come in, along the shelf to the wall, and back when it's full
        s = Shelf(gb=6., feed=1., cx=-2.4, z=1.7); h = label("the pantry: 80 GB", 0, 3.05, 40, INK); m = SHELF_L(); self.play(s.come(.3), run_time=.35); n = count(lambda: s["gb"], 1.4, -2.98, 40, TEALTEXT, "the notes on one book: {:.0f} GB"); self.add(n); self.play(s.to("gb", GB["full"]), s.to("cx", 2.9), run_time=self.left("a1", "full", d=.1), rate_func=smooth); jolt(self, s)
        self.play(s.to("cx", 0), s.to("z", 1), s.to("feed", 0), run_time=.9); self.play(FadeIn(h), FadeIn(m), run_time=.3); self.on("a1", "nobody", d=-.3); self.play(FadeOut(h), s.to("knock", 1), run_time=.3); self.until(T["b1"] - .1); self.play(s.to("knock", 0), run_time=.3)
        # ---- four, and what they really were
        self.on("b1", "four", d=-.55); self.play(FadeOut(n), run_time=.2); s.set(gb=GB["eight"], n=4); f = plate("4 readers", 1.32, .05, 72, INK); jolt(self, s, FadeIn(f, scale=1.5)); self.on("b1", "already", d=-.2); q = label("one book: 16 GB", 1.4, -2.98, 40, TEALTEXT); self.play(FadeOut(f), FadeIn(q), s.to("n", 1), run_time=.6)
        self.on("b1", "if", d=.1); self.remove(q); n = count(lambda: s["gb"], 1.4, -2.98, 40, TEALTEXT, "one book: {:.0f} GB"); self.add(n); self.play(s.to("gb", GB["full"]), run_time=self.left("b1", "bring", d=-.4), rate_func=rush_into); o = plate("1 reader", 1.32, .05, 72, GOLD); jolt(self, s, FadeIn(o, scale=1.5))
        # ---- how small? The camera follows the notes down
        self.on("c1", "cut", d=-.3); self.play(FadeOut(o), s.to("gb", GB["eight"]), run_time=1.3); self.on("c1", "people", d=0); self.play(s.to("gb", 1.6), s.to("z", 2.6), s.to("cx", -2.4), run_time=2.2); self.on("c1", "how", d=0); k = label("?", 2.2, -1.05, 230, GOLD); self.play(FadeIn(k, scale=.7), run_time=.4)
        self.until(T["c1"] + 8.1); n.clear_updaters(); bye(self); a, b = label("Shrinking the Memory", 0, .15, 66, INK), label("From GQA to MLA", 0, -.95, 36, SOFT); self.play(FadeIn(a, shift=UP * .1), FadeIn(b), run_time=.5); self.until(END)
