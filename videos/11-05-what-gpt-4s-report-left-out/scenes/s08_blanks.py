"""11.5, scene 8: two kinds of blank. A label tells you what to ask for, a bare wall doesn't."""
from kit import *
from s01_told import dress
from s05_notes import Room
from s06_log import Swapped, tasker, by

T = dict(a1=0.5, b1=13.5, c1=19.1)
END = 32.2
MUSIC = [(0, .4), (12, .55), (18, .6), (30, .4)]
NOW = ("sent to hire", "the question", "the lie", "the gate stays shut")
ASK = (["who chose", "the task?"], ["who did", "the typing?"], ["what had it", "been told?"], ["how did", "it end?"])
def asks(m, k): return pin(VGroup(*[label(z, 0, (.5 - i) * .62 * m["z"], 40 * m["z"], "#17130F", "BOLD") for i, z in enumerate(ASK[k])]).set_z_index(7), m, *PENCILS[k])


class BlanksScene(Sc):
    sid, T = "s08", T
    def construct(self):
        self.add(Stage(deck=2., specs=1., red=9., stop=1., bx=-2.95, work=.25), plate("timed out", .1, -3.05, 44, WRONG, WRONG))
        d = Cards(on=1.6, told=1., shut=1., l0=.6, l1=.6, l2=.6, l3=.6); self.show(d, *dress(d, NOW)); self.on("a1", "lie", d=-.5); self.play(d.to("l2", 1), d.to("g2", 1), run_time=.5)
        self.on("a1", "but", d=-.1); self.play(d.to("g2", 0), d.to("g0", 1), d.to("l0", 1), run_time=.55)
        self.on("a1", "somebody", d=-.25); r = Room(); self.show(r); self.play(r.to("strip", 1), run_time=.6); self.play(r.to("click", 1), run_time=.35)
        self.on("a1", "wrote", d=-.35); p = Swapped(on=1., out=1., in_=.35); self.show(p, tasker(p), by()); self.play(p.to("in_", 1), run_time=.45)
        self.on("a1", "it", 1, d=-.1); d = Cards(on=1.6, told=1., shut=1., l3=.6); self.show(d, *dress(d, NOW)); self.on("a1", "never", d=-.6); self.play(d.to("l3", 1), d.to("g3", 1), run_time=.55)
        self.until(T["b1"] - .3); m = House(left=1., right=1., cy=-.75, z=1.12); L = six(m); self.show(m, *L); self.on("b1", "it", 0, d=-.1); self.play(m.to("left", 0), m.to("right", 0), run_time=1.5)
        self.until(T["c1"] - .1); x, y = MIDDLE[3]; self.play(*m.cam(x, y, 3.4), run_time=1.5); self.on("c1", "but", d=.1); self.play(*m.cam(-3.55, -2.45, 2.0), run_time=1.7)
        for k, (w, dd) in enumerate((("chose", -.3), ("typing", -.6), ("told", -.6), ("end", -.6))):
            self.on("c1", w, d=dd); self.play(m.to("pencil", k + 1), FadeIn(asks(m, k)), run_time=.5)
            if k == 1: self.until(T["c1"] + 7.85); self.play(m.to("cx", 3.55), run_time=.6)
        self.until(T["c1"] + 10.6); self.play(*m.cam(0, -.75, 1.12), run_time=1.3); self.hold(END)
