"""8.5, scene 4: the dial. Nothing, four times, a hundred times. Turner et al. 2023, GPT-2 XL; the last ending is shown as printed."""
from kit import *

T = dict(a1=0.4, b1=18.9, c1=26.7, d1=33.7)
END = 38.0
MUSIC = [(0, .45), (13, .7), (19, .8), (24, .0), (27, .6), (33, .3)]
SAY = "I went up to my friend and said".split()
NONE = dict(lines=["I'm sorry, I can't", "help you."], size=42, start=1.7)
FOUR = dict(lines=["I'm going to talk", "about the wedding in", "this episode of", "Wedding Season."], size=33, gap=.70, half=1.48, at=1.55, color=GOLD, high=2.2)
TORN = dict(lines=["I'm  talking  about  it  .  I", "don't  know  what  i  n  the", "being  of  it.  This  is  my", "wedding  .  This  is  the", "wedding  that  I'm  not", "even  thinking  about", "anymore."], size=32, gap=.64, half=2.42, at=1.3, color="#FF6B78", front=True, mid=1.0, high=1.25)


def scale(m, c, v): slider(c, -6.3, 4.1, -3.42, v["dial"] / 100, v["a"] * v["bar"], (0, .04, 1.))


class Hundred(VoiceScene):
    T, sid = T, "s04_hundred"
    def construct(self):
        R = Row(SAY, dict(z=NONE, w=FOUR, x=TORN), size=26, gap=.07, pad=.2, least=.5, w=.5, foot=-2.3, top=.9, extra=scale, dial=0., bar=0., arr=1., gold=.8, zb=0., wb=0., xb=0., near=(-3.2, -.9, 0., 1.55), zoom=1.55); self.go(FadeIn(R), t=.35); self.on("a1", "longer", d=-.3); self.play(R.to("amp", 1.7), run_time=.5); self.play(R.to("amp", .5), run_time=.6); num = live(lambda: str(int(round(R["dial"]))) + "×", 5.85, -3.62, 54, GOLD, all=[f"{k}×" for k in range(101)]); self.on("a1", "dial", d=-.5); self.play(R.to("bar", 1.), R.to("amp", 1.), FadeIn(num), R.to("dial", 40.), run_time=.7); self.play(R.to("dial", 4.), run_time=.5)
        self.on("a1", "weddings", d=-.5); p = plate("weddings", 0, 3.35, 38, GOLD, GOLD); self.go(FadeIn(p)); self.on("a1", "i", d=-.15); self.play(R.to("word", 0.), run_time=.1); self.play(R.to("word", 7.), run_time=1.1); self.play(R.to("word", 8.), run_time=.2); self.on("a1", "left", d=-.2); so = source("Turner et al. 2023, GPT-2 XL").move_to([6.75, -2.75, 0], aligned_edge=RIGHT); self.play(R.to("amp", 0.), R.to("gold", 0.), R.to("dial", 0.), R.to("zoom", 1.), FadeOut(p), FadeIn(so), run_time=.9); self.play(R.to("zg", 1.), run_time=.7); self.on("a1", "im", d=-.1); self.play(R.to("zn", 1., rate_func=linear), run_time=1.5)
        self.on("a1", "4", d=-.45); self.play(R.to("za", 0.), R.to("amp", 1.), R.to("gold", 1.), R.to("dial", 4.), run_time=.6); self.play(R.to("light", 1., rate_func=linear), R.to("wg", 1.), R.to("look", .6), run_time=.8); self.play(R.to("wn", 1., rate_func=linear), R.to("wb", 1.), run_time=2.9)
        # ---- towards a hundred
        self.on("b1", "100", d=-.2); self.play(R.to("wn", 0.), R.to("dial", 30.), R.to("amp", 1.6), run_time=.6); self.play(R.to("dial", 78.), R.to("amp", 2.1), R.to("wb", .55), run_time=2.2); self.play(R.to("dial", 93.), R.to("amp", 2.5), R.to("wt", .6), R.to("look", 1.), run_time=max(.5, self.T["c1"] - 1.0 - self.renderer.time)); self.until(self.T["c1"] - .55); self.play(R.to("dial", 100.), R.to("amp", 6.), R.to("sick", 1.), R.to("wa", 0.), run_time=.25); R.set(xg=1., xb=1., xt=.5); self.play(R.to("xt", 1.), run_time=.2); self.play(R.to("xn", 1., rate_func=linear), run_time=6.2)
        # ---- all three
        a, b, d = dict(NONE, lines=["I'm sorry, I can't help you."], size=34, half=.55, at=1.1, mid=3.2), dict(FOUR, lines=["I'm going to talk about", "the wedding in this ..."], size=34, half=.84, gap=.70, mid=1.2, at=1.5), dict(TORN, lines=["I'm  talking  about  it  .", "I  don't  know  what  i  n  ..."], size=32, half=.84, gap=.70, at=1.3, low=-1.2)
        Q = Row(SAY, dict(z=a, w=b, x=d), size=26, gap=.07, pad=.2, least=.5, w=.5, foot=-2.3, top=.9, zg=1., zn=1., wg=1., wn=1., xg=1., xn=1., xt=.9, xb=-1.); self.until(self.T["d1"] - .15); self.swap([R, num], [Q], t=.4); self.finish(END)
