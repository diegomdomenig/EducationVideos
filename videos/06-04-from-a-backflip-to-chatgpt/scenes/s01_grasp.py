"""6.4, scene 1: which hand is holding the ball? Both clips and the view from the side are one three-dimensional drawing of ours."""
from kit import *

T = dict(a1=0.6, b1=12.7, c1=23.5, d1=34.5, e1=45.5)
END = 57.9
MUSIC = [(0, .35), (10, .15), (15, .4), (20, .05), (26, .2), (37, .4), (47, .6), (57, .75)]
BACK = 1.55
def world(c, V, real, t, h, a=1., cam=0., gap=0., who=0., sl=0., ro=0.):
    """h: 1 the hand is up, 0 it has come down. who: 1 swaps the fake for the honest hand."""
    S = Stage(c, V, a); bl = BALL + [ro * .26 * np.sin((1.5 if real else 1.1) * t) + .03 * np.sin(2.1 * t) * real, 0, 0]; op = ro * .13 * max(0., np.sin(1.9 * t + real)) ** 2; S.ball(bl, RB, "#E9EDF7"); up = np.array([0, 3.4 * h, 0]); wob = np.array([.05 * np.sin(2.1 * t), .05 * np.sin(1.3 * t), 0])
    if real or who > .01: hand(S, bl + up + wob * [1, .4, 1], .55 + op + .5 * h, slip=.35 + sl * (.5 + .5 * np.sin(1.9 * t)), a=(1. if real else who))
    if not real and who < .99: hand(S, fake(bl, BACK) + up + [0, ro * .05 * np.sin(1.7 * t), 0], .51 + op + .55 * h, a=1 - .82 * who)
    if cam > .01: camera(S, EYE, BALL, 1.15, cam)
    S.paint()
    if gap > .01:
        p, q = np.array(V(fake(BALL, BACK))[:2]), np.array(V(BALL)[:2]); q = q - [RB * V(BALL)[2], 0]; y = p[1] - .15; glow(c, (p[0] + q[0]) / 2, y, 1.1, WRONG, .55 * gap * (1 + .2 * np.sin(4 * t))); arrow(c, (p[0] + .55, y), (q[0] - .02, y), .09, WRONG, gap, .28); arrow(c, (q[0] - .5, y), (p[0] + .20, y), .09, WRONG, gap, .28)


def show(m, c, v):
    t, b = m.time, v["big"]; h = 1 - sm(v["down"])
    for real in (True, False):
        al = v["a"] * (1 - b if real else 1)
        if al < .01: continue
        x = -3.42 if real else 3.42 * (1 - b); W, H, y = 6.55 + 7.8 * b, 5.7 + 2.5 * b, .60 * (1 - b); c.save(); c.rectangle(x - W / 2, y - H / 2, W, H); c.clip(); V = View(0 if real else v["turn"], at=(x, y - .75 + .35 * b), zoom=.80 + .20 * b - .10 * v["turn"]); rect(c, x - W / 2, y - H / 2, W, H, "#161A26", al * (1 - b)); stage_floor(c, V, al, t); world(c, V, real, t, h, al, 0 if real else ease(.10, .45, v["turn"]), v["gap"], v["who"], .8, 1 - sm(b)); c.restore()
        if b < .99: box(c, x, y, W, H, .02, BG, 0); stroke(c, [(x - W / 2, y - H / 2), (x + W / 2, y - H / 2), (x + W / 2, y + H / 2), (x - W / 2, y + H / 2), (x - W / 2, y - H / 2)], .04, SOFT, .7 * al * (1 - b))
        corners(c, al * (1 - ease(0, .06, v["turn"])), W - .4, H - .4 - .3 * b, x, y, .5)
    if v["pick"] > -.5: x = -3.42 + 6.84 * v["pick"]; al = v["fr"] * v["a"]; rounded(c, x * (1 - b), .60 * (1 - b), 6.75 + 7.8 * b, 5.9 + 2.5 * b, .12); ink(c, GOLD, al * (1 - b)); c.set_line_width(.11); c.stroke()


def trip(m, c, v):
    """The rail, with what will stand at its four stops, and a chat window at the end."""
    a, t = v["a"], m.time
    if v["w"] > .01:
        o = v["w"] * a; x, y = 5.1, -.75; glow(c, x, y, 2.4, INK, .28 * o); box(c, x, y, 2.9, 3.0, .18, "#262C3B", o, SOFT, .04); bubble(c, x + .35, y + .85, 1.7, .55, False, "#4A5268", o, 1); bubble(c, x - .15, y - .35, 2.2, 1.15, True, "#39435C", o, 3)
    for k, x in enumerate(YX[:3]):
        o = a * float(np.clip(v["n"] * 3 - k, 0, 1))
        if o < .01: continue
        y = -1.95; c.save(); c.translate(x, y); c.scale(1.45, .36); disc(c, 0, 0, 1, "#20263A", o); c.restore(); glow(c, x, y + 1, 1.7, INK, .16 * o)
        if k == 0: hopper(c, x + .1, y, .62, t * .55, 1., o)
        else: bars_page(c, x, y + 1.15, 1.75, 2.1, 5 if k == 1 else 7, o, seed=k)


def still(m, c, v):
    """What the person saw, as a small picture on the page."""
    a = v["a"]; box(c, 0, -1.12, 6.4, 2.9, .08, BG, a); c.save(); rounded(c, 0, -1.12, 6.4, 2.9, .08); c.clip(); W = View(0., at=(0, -1.72), zoom=.42); stage_floor(c, W, a, m.time); S = Stage(c, W, a); S.ball(BALL, RB, "#E9EDF7"); hand(S, fake(BALL, BACK), .51 + .02 * np.sin(2 * m.time)); S.paint(); c.restore(); corners(c, a, 6.0, 2.5, 0, -1.12, .3)


class Grasp(Story):
    T, sid = T, "s01_grasp"
    def construct(self):
        M = Painted(show, a=0., down=0., big=0., turn=0., gap=0., who=0., pick=0., fr=0.); tg = tag("our drawing"); self.add(M); self.play(M.to("a", 1.), FadeIn(tg), run_time=.35); self.play(M.to("down", 1.), run_time=2.6); q = label("Which one is holding the ball?", 0, -3.18, 46, INK, "BOLD"); self.w("a1", 7.4); self.go(FadeIn(q), M.to("fr", 1.), t=.4)
        for k in range(2): self.play(M.to("pick", 1 - k), run_time=.45); self.wait(.75)
        self.w("b1", .3); self.play(M.to("pick", 1.), run_time=.4); self.w("b1", 1.5); self.play(M.v["fr"].animate(rate_func=there_and_back).set_value(.3), run_time=.7); self.w("b1", 3.5); self.play(FadeOut(q), M.to("big", 1.), run_time=1.1)
        self.w("b1", 6.05); self.play(M.to("turn", 1.), run_time=3.2, rate_func=smooth); self.play(M.to("gap", 1.), run_time=.5)
        self.w("c1", 1.8); V = View(1., at=(0, -.40), zoom=.9); hx = V(fake(BALL, BACK)); bx = V(BALL); cx = V(EYE); L = VGroup(label("hand", hx[0] - 1.25, .1, 46, INK, "BOLD"), label("ball", bx[0] + 1.05, hx[1] + 1.0, 46, INK, "BOLD"), label("camera", cx[0] - .3, cx[1] + 1.95, 46, INK, "BOLD")).set_z_index(6); self.go(FadeIn(L[0]), t=.3); self.w("c1", 3.5); self.go(FadeIn(L[1]), t=.3); self.w("c1", 4.0); self.go(FadeIn(L[2]), t=.3)
        self.w("c1", 7.7); self.play(FadeOut(L[0]), FadeOut(L[1]), M.to("gap", 0.), M.to("who", 1.), run_time=.7); ok = label("the clumsy one", bx[0] - 3.0, hx[1] + 1.4, 46, GOLD, "BOLD").set_z_index(6); self.go(FadeIn(ok), t=.35)
        # ---- it happened
        self.w("d1", -.1); pg = sheet(12.6, 6.2).move_to([0, .35, 0]); hd = typed(["Learning from human preferences"], -5.7, 2.45, 46, 0, PENCIL, "BOLD"); by = typed(["OpenAI, June 2017"], -5.7, 1.75, 30, 0, "#6A6458", "SEMIBOLD"); il = ink_lines(11.2, 3, .30, .7).move_to([-5.7, 1.2, 0], aligned_edge=UL); qt = typed(["“… so that it only appeared", "to be grasping it”"], -5.7, -.85, 62, 1.05, PENCIL, "BOLD"); src = source("OpenAI 2017")
        self.play(FadeOut(M), FadeOut(L[2]), FadeOut(ok), FadeIn(pg), FadeIn(hd), FadeIn(by), FadeIn(il), FadeIn(src), run_time=.5); self.remove(M); I = Painted(still, a=0.); I.set_z_index(4); self.add(I); self.play(I.to("a", 1.), run_time=.6); self.w("d1", 6.9); self.play(I.to("a", 0.), FadeOut(tg), run_time=.4); self.remove(I); self.play(FadeIn(qt), run_time=.45); word = VGroup(*qt[0][-8:]); hl = highlight(word, "#F2C94C", .95); self.w("d1", 8.6); self.add(hl, qt); self.play(swipe(hl), run_time=.6); self.add(qt); self.play(word.animate(rate_func=there_and_back).scale(1.08), run_time=.7)
        # ---- the rail
        self.w("e1", -.1); R = Rail(2.55, len=0., at=0.); yr = R.years(0, 46); tr = Painted(trip, a=1., w=0., n=0.); self.add(tr, R); self.play(*[FadeOut(m) for m in (pg, hd, by, il, qt, hl, src)], R.to("len", 1.), run_time=.9); self.go(FadeIn(yr, lag_ratio=.1), t=.4); self.w("e1", 1.4); nm = label("ChatGPT", 5.1, -2.95, 40, GOLD, "BOLD"); self.play(R.to("at", 3.), tr.to("w", 1.), FadeIn(nm), run_time=.9); self.w("e1", 4.6); self.play(R.to("at", 0.), run_time=.6); self.play(tr.to("n", 1.), run_time=1.7); tg = tag("our drawing"); self.go(FadeIn(tg), t=.3); self.play(R.to("at", 2.), run_time=1.6, rate_func=linear)
        self.w("e1", 9.0); t1 = VGroup(label("From a Backflip", 0, .55, 118, INK, "BOLD"), label("to ChatGPT", 0, -1.15, 118, INK, "BOLD")).set_z_index(25); self.play(*[FadeOut(m) for m in (tr, yr, nm, tg)], FadeIn(t1), run_time=.6); self.play(R.to("at", 3.), run_time=2.0); self.finish(END)
