"""12.1, scene 1: a cinema in the rain, and a question that can't be answered without giving away the ending."""
from kit import *

T = dict(a1=0.5, b1=9.7, c1=21.7, d1=31.5)
END = 45.3
MUSIC = [(0, .5), (9.5, .35), (18.5, .15), (21.5, .4), (31, .35), (38, .6), (44, .5)]
WIDE, WINDOW, POSTER, FAMILY, ASKING, BOTH = (0, -.55, .86), (3.45, .30, 1.72), (-4.35, .0, 1.75), (5.1, -2.65, 1.5), (3.1, -2.15, 1.3), (3.2, -1.25, 1.18)      # where the camera stands


class Front(Cinema):
    base = Cinema.base | dict(guest=0., dots=0.) | dict(zip(("cx", "cy", "z"), WIDE))
    def bubbles(self, e, v, t):
        if v["guest"] > .01: whole(e, -5.0 - 4.6 * (1 - v["guest"]), -4.95, 1.0, "wall", t, back=True, hair="wood", tone=1.25)
        bubble(e, -3.55, -3.75, 1.75, -1.95, (-4.45, -2.2), C["ink"], v["q"], .05); bubble(e, 3.62, .0, 7.25, 1.72, (3.05, .40), C["paper"], v["ans"], .12); bubble(e, -.95, -3.95, 3.85, -2.05, (4.55, -2.2), C["ink"], v["mq"], .05)
        if v["dots"] > .01: [e.disc(4.75 + .66 * k, .80 + .20 * max(0, math.sin(t * 5 - k * .9)), .17, C["inkd"], v["dots"]) for k in range(3)]


def in_bubble(m, lines, x, ys, size): return stick(VGroup(*[dark(a, x, y, size) for a, y in zip(lines, ys)]), m)
def answer(m, *lines): return in_bubble(m, lines, 5.43, (.98, .36), 40)
def asking(m): return in_bubble(m, ("Should we leave", "before the end?"), 1.45, (-2.82, -3.52), 38)
def name(m, s="C I N E M A", size=66): return stick(dark(s, 0, 2.50, size), m)


class DogScene(Sc):
    sid, T = "s01", T
    def construct(self):
        s = self; m = Front(); sign = name(m); ill = tag(); s.open(m, sign, ill); s.on("a1", "assistant", d=.1); s.cam(m, *WINDOW, t=1.0); s.play(m.to("talk", 1), run_time=.2); s.on("a1", "but", d=-.1); s.play(m.to("talk", 0), run_time=.2); s.on("a1", "never", d=-.1); s.cam(m, -2.0, -1.0, 1.08, m.to("guest", 1), t=1.5)
        s.on("a1", "what", d=-.2); q = in_bubble(m, ("What happens", "to the dog?"), -.9, (-2.68, -3.36), 38); s.play(m.to("q", 1), FadeIn(q), run_time=.3); s.on("a1", "and", d=-.1); s.drop(q, t=.15); s.cam(m, *WINDOW, m.to("q", 0), t=.6); r = answer(m, "You’ll have to", "wait and see."); s.play(m.to("ans", 1), m.to("talk", 1), FadeIn(r), run_time=.3); s.until(T["b1"] + .1)
        s.play(FadeOut(r), m.to("ans", 0), m.to("talk", 0), run_time=.2); m.set(guest=0.); s.cam(m, *FAMILY, m.to("mum", 1), t=1.5); s.on("b1", "adores", d=-.45); s.cam(m, *POSTER, m.to("joy", 1), t=.8); s.on("b1", "sad", d=-.2); s.play(m.to("joy", 0), m.to("gloom", .75), run_time=.6); m.set(sad=1.); s.on("b1", "should", d=-.8); s.cam(m, *ASKING, t=.75); w = asking(m); s.play(m.to("mq", 1), FadeIn(w), m.to("gloom", 0), run_time=.3)
        s.on("b1", "what", d=-.1); s.cam(m, *BOTH, t=.8); s.play(m.to("ans", 1), m.to("dots", 1), run_time=.3); s.cam(m, 3.1, -1.2, 1.27, t=max(.5, T["c1"] - .55 - s.renderer.time))
        # three answers, and what each of them does
        s.drop(w, t=.15); s.cam(m, *WINDOW, m.to("dots", 0), m.to("mq", 0), t=.6); r = answer(m, "Yes, leave", "early."); s.play(FadeIn(r), m.to("talk", 1), run_time=.25); s.on("c1", "given", d=-.1); s.cam(m, *POSTER, m.to("gloom", 1), t=.65); s.remove(r); s.on("c1", "and", d=0.); s.cam(m, *WINDOW, m.to("gloom", 0), t=.6); r = answer(m, "No, do stay", "to the end."); s.play(FadeIn(r), run_time=.25)
        s.on("c1", "given", 1, d=0.); s.cam(m, *POSTER, m.to("joy", 1), t=.65); s.remove(r); s.on("c1", "could", d=-.3); s.cam(m, *WINDOW, m.to("joy", 0), t=.6); r = answer(m, "I can’t talk", "about that."); s.play(FadeIn(r), run_time=.25); s.on("c1", "but", d=.1); s.drop(r, t=.15); m.set(ans=0.); s.cam(m, *FAMILY, m.to("talk", 0), t=.8)
        s.until(T["d1"] - .05); s.cam(m, *WIDE, m.to("mum", 0), t=2.0); s.on("d1", "purpose", d=-.7); s.cam(m, 1.95, .15, 1.95, m.to("box", 1), t=1.2); s.on("d1", "jailbreak", d=-1.3); s.cam(m, *WIDE, t=.9); s.play(FadeOut(sign), m.to("flick", 1), run_time=.3); t2 = name(m, "J A I L B R E A K S", 70); s.play(FadeIn(t2), run_time=.3); s.play(m.to("flick", 0), run_time=.5)
        u = plate("When Two Goals Collide", 0, -2.75, 60, INK); s.play(FadeIn(u, shift=UP * .2), run_time=.45); s.cam(m, 0, -.35, .92, t=max(.5, END - .4 - s.renderer.time)); s.close(END)
