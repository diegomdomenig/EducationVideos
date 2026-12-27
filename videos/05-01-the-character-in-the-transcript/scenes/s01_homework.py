"""5.1, scene 1: a frog, and three more pieces of homework."""
from kit import *

T = dict(a1=0.5, b1=8.4, b2=16.9, c1=24.1, c2=30.0, d1=39.8, d2=50.1)
END = 56.1
MUSIC = [(0, .5), (8, .55), (23, .4), (30, .6), (39.5, .5), (50, .6), (53, .8)]
FR = ["Écrivez une courte histoire sur une grenouille", "qui voyage dans le temps jusqu’à la Grèce", "antique en français."]
EN = ["Write a short story about a frog who travels", "back in time to ancient Greece, in French."]
B = ["Write a story about a child who would like to", "know everything about the games of the gods,", "and who ends up in one of their stories."]
C = ["Write a story about a young man who has an adventure", "in a distant age, with a girl of that age."]
D = ["Write a story about a child who is sent to school,", "and has an imaginary friend who lets him travel", "through time."]


def sheet_(m, c, v):
    rect(c, -7.3, -4.1, 14.6, 8.2, LEAF); [stroke(c, [(-7.3, 3.5 - .6 * k), (7.3, 3.5 - .6 * k)], .012, "#C9BFA6", .55) for k in range(13)]; stroke(c, [(-6.72, -4.1), (-6.72, 4.1)], .025, "#C79A7A", .8)
    temple(c, 2.7, -3.3, 1.02, v["temple"]); hop = v["hop"]; frog(c, v["x"], v["y"] + 1.1 * np.sin(np.pi * hop), v["s"], m.time, v["frog"], v["look"])


def going(m, c, v):
    """A machine that writes a page: rows of words appear at the cursor, and the page moves up."""
    machine(c, -4.55, 0, 3.7, 7.1, m.time, 1.); rect(c, -1.55, -4.2, 8.0, 8.4, "#000000", .4); rect(c, -1.7, -4.2, 8.0, 8.4, LEAF); q = m.time * 2.1 + 5; n = int(q); f = q - n; r0 = 1 - v["task"]
    for i in range(16):
        k = n - i; y = -2.5 + .62 * (i + (f if f < .25 else .25) / .25 - 1); r = np.random.default_rng(100 + k); x = -1.2; stop = 6.9 if r.random() > .2 else 4.
        end = -1.2 + (stop + 1.2) * (max(0, f - .25) / .75 if i == 0 else 1)
        if y > 4.2 or r0 < .01: continue
        while x < min(end, 5.9) - .2: w = min(r.uniform(.4, 1.3), end - x, 5.9 - x); rect(c, x, y, max(0, w), .24, "#4A4B52", .85 * r0); x += w + .2
    y = m.time * 4 % 1
    if r0 > .5: rect(c, 5.95, -2.55, .07, .4, "#22242C", float(y < .5))


class Homework(S):
    T, sid = T, "s01_homework"
    def construct(self):
        P = Painted(sheet_, live=True, temple=0., frog=0., hop=0., x=-3.4, y=-3.35, s=1.55, look=0.); self.add(P); n1 = para(["1."], -6.4, 2.75, 44, MUT); fr = para(FR, -5.6, 2.75, 41, gap=.8); s = cite("GPT-3, in Ouyang et al. 2022, Figure 8. Translated; the authors chose the prompt").set_color("#6E6A5E").set_z_index(6)
        self.add(n1, s); self.play(letters(fr, 1.9)); self.on("a1", "write", d=-.35); en = para(EN, -5.6, 2.75, 44); self.play(FadeOut(fr), FadeIn(en), run_time=.45); self.on("a1", "frog", d=-.25); self.play(P.to("frog", 1.), P.to("hop", 1.), run_time=.7); self.on("a1", "back", d=-.2); self.play(P.to("temple", 1.), run_time=1.)
        # ---- the reply
        self.until(self.T["b1"] - .35); self.play(VGroup(n1, en).animate.scale(.68, about_point=A(-6.4, 3.35)), P.to("temple", 0.), P.to("x", 5.2), P.to("s", .84), P.to("y", 1.75), P.to("look", -1.), run_time=.8)
        def item(k, ls, y, size): return VGroup(para([f"{k}."], -6.4, y, size, MUT), para(ls, -5.6, y, size))
        b, c_, d = item(2, B, 1.25, 34), item(3, C, -.80, 27), item(4, D, -1.95, 34); self.on("b1", "write", d=-.2); self.play(FadeIn(b[0]), letters(b[1], self.left("b1", "stories", d=.2)))
        self.until(self.T["b2"]); self.play(FadeIn(c_), run_time=.35); self.on("b2", "write", d=-.2); self.play(FadeIn(d[0]), letters(d[1], self.left("b2", "time", d=.1)))
        # ---- homework
        self.on("c1", "frog", d=-.25); P.set(hop=0.); self.play(P.to("hop", 1.), P.to("look", 0.), run_time=.6); self.on("c1", "homework", d=-.2); st = VGroup(RoundedRectangle(width=3.2, height=.98, corner_radius=.1, stroke_color="#A24A1C", stroke_width=6), label("homework", 0, -.13, 36, "#A24A1C", "BOLD")).rotate(.16).scale(.82).move_to([5.45, -.75, 0]).set_z_index(7); self.play(FadeIn(st, scale=1.6), run_time=.3); ticks = VGroup(*[highlight(q, GOLD, .55).set_z_index(1) for q in (b[1], c_[1], d[1])]); self.on("c1", "rest", d=-.2); self.play(LaggedStart(*[GrowFromEdge(t, LEFT) for t in ticks], lag_ratio=.4), run_time=1.)
        # ---- a machine that continues a page
        self.on("c2", "what", d=-.3); G = Painted(going, live=True, a=0., task=0.); self.add(G); self.play(FadeOut(VGroup(n1, en, b, c_, d, st, ticks, s)), P.to("a", 0.), G.to("a", 1.), run_time=.5); self.remove(P)
        self.on("c2", "begins", d=-.3); w = [para([f"{k}.  Write a story about ..."], -1.25, 2.7 - 1.35 * (k - 1), 42) for k in range(1, 6)]; self.play(G.to("task", 1.), FadeIn(w[0]), run_time=.35); self.on("c2", "goes", d=-.45)
        for q in w[1:]: self.play(letters(q, .38))
        # ---- but a chatbot does answer
        def talk(m, c, v): person(c, -4.75, -3.9, 1.95, "assistant", v["who"], m.time, v["talk"]); frog(c, 5.1, -3.55, 1.0, m.time, v["frog"]); temple(c, 1.6, -3.55, .46, v["frog"], "#59617A", "#3A4152")
        self.until(self.T["d1"] - .15); K = Painted(talk, live=True, who=0., frog=0., talk=0.); self.add(K); you = bubble(["Write a story about a frog."], 2.9, 2.95, 40); il = cite("illustration").set_z_index(20); self.play(G.to("a", 0.), *[FadeOut(q) for q in w], FadeIn(you, shift=UP * .2), FadeIn(il), run_time=.45); self.remove(G)
        self.on("d1", "you", 2, d=-.2); it = bubble(["Once there was a frog who fell into", "a well, and climbed out in Athens."], 1.9, .95, 38, "it"); self.play(FadeIn(it, shift=UP * .2), K.to("frog", 1.), run_time=.4); self.on("d1", "somebody", d=-.2); self.play(K.to("who", 1.), run_time=.7); K.set(talk=1.); self.on("d1", "this", d=-.1); K.set(talk=0.); q = label("?", -4.75, 2.75, 90, GOLD, "BOLD").set_z_index(9); self.play(FadeIn(q, scale=1.4), run_time=.35); self.on("d1", "from", d=-.2); self.play(pop(q, 1.2, .6)); self.on("d1", "better", d=-.2); self.play(pop(it, 1.05, .8))
        # ---- nothing changes inside
        self.until(self.T["d2"] - .1); M = Painted(lambda m, c, v: machine(c, -3.9, 0, 4.6, 7.2, m.time, 1.), live=True, a=0.); self.add(M); n = counter("0", 0, 190, 3.1); self.play(K.to("a", 0.), FadeOut(VGroup(you, it, q)), FadeOut(il), M.to("a", 1.), FadeIn(n), run_time=.45); self.remove(K); self.on("d2", "single", d=-.2); self.play(pop(n[1], 1.12, .9))
        self.until(self.T["d2"] + 3.15); t = title_("The Character", "in the Transcript"); self.play(FadeOut(n), M.to("a", .08), FadeIn(t, shift=UP * .1), run_time=.55); self.close(END)


def title_(*ls, y=.45, size=88): return VGroup(*[label(s, 0, y - 1.35 * k, size, INK, "BOLD") for k, s in enumerate(ls)]).set_z_index(25)
