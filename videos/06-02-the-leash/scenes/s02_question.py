"""6.2, scene 2: the toy. An invented model, an invented judge, and nothing that holds the model back."""
from kit import *

T = dict(a1=0.5, b1=16.3, c1=26.1)
END = 42.6
MUSIC = [(0, .3), (8, .4), (17, .5), (28, .3), (35, .7), (40, .5)]
JX, JY, JH = 1.6, 2.55, 2.35


def desk(m, c, v): judge(c, JX, JY + 5 * (1 - v["in"]), JH, m.time, v["act"], 1)
def loop(m, c, v):
    a = v["a"]
    if a < .01: return
    curtain(c, -6.35, 6.6, BY + .02, 1.24, v["shut"], m.time, a); o = a * v["ring"]; x, y, rx, ry = 0, -.62, 4.4, 1.2; ang = np.linspace(0, 2 * np.pi, 120); pts = [(x + rx * np.cos(q), y + ry * np.sin(q)) for q in ang]; stroke(c, pts, .30, BG, .55 * o); stroke(c, pts, .09, INK, o)
    for k in range(3): z = -v["turn"] * 2 * np.pi - k * 2 * np.pi / 3; light(c, x + rx * np.cos(z), y + ry * np.sin(z), .16, GOLD, o)


class Question(VoiceScene):
    T, sid = T, "s02_question"
    def construct(self):
        q = label("7 × 8 = ?", 0, -.5, 230, INK, "BOLD").set_z_index(3); tg = tag("invented toy"); self.play(FadeIn(q, scale=.92), run_time=.4); self.on("a1", "toy", d=-.2); self.go(FadeIn(tg), t=.3); self.on("a1", "ask", d=0.); self.play(q.animate(rate_func=there_and_back).scale(1.05), run_time=1.2)
        self.on("a1", "60", d=-.75); B = Bars(grow0=0., grow1=0., grow2=0., a=0., coiny=2.72); self.add(B); nm = B.names(); num = VGroup(*[live(lambda j=j: PCT[int(round(100 * P[j] * B[f"grow{j}"] + (100 - 100 * P[j]) * [0, 0, 1][j] * B["sure"] - 100 * P[j] * [1, 1, 0][j] * B["sure"]))], BX[j], lambda j=j: B.top(j) - BH * B.chances()[j] * (1 - B[f"grow{j}"]) + .17, 58, INK, "BOLD", PCT) for j in range(3)]).set_z_index(1)
        self.play(q.animate.scale(.36).move_to([-4.35, 3.2, 0]), B.to("a", 1.), run_time=.65)
        for j, w in ((0, "56"), (1, "wrong"), (2, "answer")): self.on("a1", {0: "60", 1: "35", 2: "five"}[j], d=-.1); self.play(B.to(f"grow{j}", 1.), FadeIn(num[j]), run_time=.8); self.on("a1", w, d=-.25); self.go(FadeIn(nm[j]), t=.35)
        self.on("a1", "question", d=-.3); self.play(nm[2].animate(rate_func=there_and_back).scale(1.06), run_time=.9)
        # ---- the judge pays
        D = Painted(desk, act=.2, **{"in": 0.}); D.set_z_index(4); self.add(D); self.until(self.T["b1"] - .1); self.play(D.to("in", 1.), FadeOut(q), run_time=.6); self.on("b1", "one", d=-.35); self.play(B.to("coins0", 1.), D.to("act", 1.), run_time=.6); p1 = label("1 point", BX[0], 3.28, 50, GOLD, "BOLD").set_z_index(3); self.go(FadeIn(p1), t=.25)
        self.on("b1", "nothing", d=-.25); p0 = label("0 points", BX[1] - 1.2, 3.28, 50, SOFT, "BOLD").set_z_index(3); self.go(FadeIn(p0), D.to("act", .2), t=.35); self.on("b1", "enjoyed", d=-.1); self.play(D.to("act", 1.), run_time=.8); self.on("b1", "two", d=-.75); self.play(B.to("coins2", 1.), run_time=.9); p2 = label("2 points", BX[2], 3.28, 50, WRONG, "BOLD").set_z_index(3); self.go(FadeIn(p2), t=.25)
        # ---- the loop, behind a curtain
        self.until(self.T["c1"] - .1); L = Painted(loop, a=1., shut=0., ring=0., turn=0.); L.set_z_index(8); self.add(L); self.play(L.to("shut", 1.), *[FadeOut(m) for m in (p1, p0, p2, num, nm)], *[B.to(f"coins{j}", 0.) for j in (0, 2)], run_time=.7)
        st = VGroup(plate("sample", -4.4, -.62, 60), plate("judge", 0, .58, 60, GOLD), plate("update", 4.4, -.62, 60)).set_z_index(20); self.on("c1", "sample", d=-.3); self.play(L.to("ring", 1.), FadeIn(st[0]), run_time=.35); self.on("c1", "judge", d=-.2); self.go(FadeIn(st[1]), t=.3); self.on("c1", "push", d=-.2); self.go(FadeIn(st[2]), t=.3)
        sc = label("0.7", *(judge_screen(JX, JY, JH) - [0, .18, 0])[:2], 50, GOLD, "BOLD").set_z_index(6); av = VGroup(label("average", JX - 2.55, 2.8, 52, GOLD, "BOLD"), label("score", JX - 2.55, 2.1, 52, GOLD, "BOLD")).set_z_index(6); self.go(FadeIn(sc), FadeIn(av), D.to("act", .7), t=.4); self.play(L.to("turn", 4.), run_time=self.left("c1", "place", d=.2), rate_func=linear)
        B.set(sure=1.); self.on("c1", "model", d=-.1); self.play(L.to("ring", 0.), FadeOut(st), run_time=.3); self.play(L.to("shut", 0.), FadeIn(num), FadeIn(nm), run_time=1.0); self.on("c1", "average", d=-.1); self.play(av.animate(rate_func=there_and_back).scale(1.08), run_time=.6); self.on("c1", "2", d=-.35)
        s2 = label("2.0", *(judge_screen(JX, JY, JH) - [0, .18, 0])[:2], 50, GOLD, "BOLD").set_z_index(6); self.go(FadeOut(sc, shift=UP * .2), FadeIn(s2, shift=UP * .2), D.to("act", 1.), t=.35); self.finish(END)
