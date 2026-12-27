"""6.5, scene 7: what you give up, and what is still argued about. Xu et al., Llama 3 and Tülu 3, all 2024."""
from kit import *

T = dict(a1=0.4, b1=12.7, b2=23.8, c1=36.8, d1=46.6)
END = 58.7
MUSIC = [(0, .4), (12, .5), (23, .6), (36, .5), (46, .5), (54, .4)]


def bubble(c, x, y, w, h, a, edge=WRONG):
    if a < .01: return
    box(c, x, y, w, h, .28, "#232A3B", a, edge, .06); c.move_to(x - w / 2 + .05, y - .30); c.line_to(x - w / 2 - .75, y - .75); c.line_to(x - w / 2 + .05, y + .15); c.close_path(); ink(c, edge, a); c.fill()
def room(m, c, v):
    a, t = v["a"], m.time; lamp_ring(c, 0, -.35, 6.2, 2.75, t, a * v["ring"], 5); tower(c, -4.6, -.4, 3.4, t, a, 4, .27); bubble(c, 0, .55, 4.9, 1.4, a * v["b0"]); judge(c, 4.9, -.4, 3.5, t, v["act"], a * v["ju"])
    if v["pa"] > .01: pairs(c, 4.3, -2.0, 9, 1.15, a * v["pa"])
    for k, (x, y) in enumerate(((-.2, 2.55), (.3, -1.25), (-.4, -2.38))): bubble(c, x, y, 4.4, 1.05, a * float(np.clip(v["more"] * 3 - k, 0, 1)))
    if v["cr"] > .01: cross(c, 0, .55, .95, a * v["cr"], .20)
def onpans(S, c, v):
    x, y = S.pan(0); lamp_ring(c, x, y + 1.15, 1.5, .85, S.time, v["a"], 3); x, y = S.pan(1); pairs(c, x, y + .32, 6, .95, v["a"])
def lamps(m, c, v):
    for k, x in enumerate((-3.5, 3.5)): wall(c, x, .15, 5.9, 4.1, v[f"n{k}"], v["a"], GOLD if k == 0 else INK)
def sea(m, c, v):
    a, t = v["a"], m.time; y = -.6; xs = np.linspace(-7.2, 7.2, 90); top = [(x, y + .10 * np.sin(1.3 * x + 2 * t)) for x in xs]; d = v["d"]; yy = y + .35 - 2.0 * d + .08 * np.sin(2 * t)
    for k, x in enumerate((-3.6, 0, 3.6)):
        up = float(np.clip(v["buoy"], 0, 1)); glow(c, x, yy, 1.6, GOLD, .3 * a); disc(c, x, yy + .1 * np.sin(2 * t + k), .78, GOLD, a)
        if up > .01: ink(c, "#FFFFFF", a * up); c.set_line_width(.34); c.new_sub_path(); c.arc(x, yy - .05 + .1 * np.sin(2 * t + k), 1.02, 0, 7); c.stroke(); [(ink(c, WRONG, a * up), c.new_sub_path(), c.arc(x, yy - .05 + .1 * np.sin(2 * t + k), 1.02, q, q + .6), c.stroke()) for q in (.2, 1.77, 3.34, 4.91)]
    g = cairo.LinearGradient(0, y, 0, -4); g.add_color_stop_rgba(0, *rgb("#8E9AB4"), .38 * a); g.add_color_stop_rgba(1, *rgb("#8E9AB4"), .12 * a); c.move_to(-7.3, -4.1); [c.line_to(*p) for p in top]; c.line_to(7.3, -4.1); c.close_path(); c.set_source(g); c.fill(); stroke(c, top, .07, INK, .8 * a)
def track(m, c, v):
    a, t = v["a"], m.time; stroke(c, [(-6.8, -2.15), (6.8, -2.15)], .10, SOFT, a); pairs(c, -4.4 + v["sh"], -1.6, 9, 1.05, a); x = v["x"] + v["sh"]
    if v["s2"] > .01: lamp_ring(c, 4.2, -.2, 2.35, 1.75, t, a * v["s2"], 4); calculator(c, 4.2, -.2, 2.6, .55 + .45 * np.sin(3 * t), a * v["s2"])
    tower(c, x, -.65, 2.3, t, a, 4, .28)


class Unheard(VoiceScene):
    T, sid = T, "s07_unheard"
    def construct(self):
        # ---- who would have caught it?
        R_ = Painted(room, a=1., ring=0., b0=0., ju=0., act=.2, pa=0., more=0., cr=0.); say = lambda x, y, z: label("Definitely 54!", x, y - .0052 * z, z, INK, "BOLD").set_z_index(6); s0 = say(0, .55, 48); ml = label("the model", -4.95, -3.25, 42, INK, "BOLD"); self.play(FadeIn(R_), FadeIn(ml), run_time=.35); self.play(R_.to("b0", 1.), FadeIn(s0), run_time=.4); who = label("who catches this?", 0, 3.05, 64, INK, "BOLD"); self.on("a1", "caught", d=-.2); self.go(FadeIn(who), t=.3)
        self.on("a1", "loop", d=-.2); tl = label("the loop", 0, 3.05, 64, GOLD, "BOLD"); self.play(R_.to("ring", 1.), FadeIn(tl), FadeOut(who), run_time=.4); self.on("a1", "judge", d=-.4); self.play(R_.to("ju", 1.), R_.to("act", 1.), run_time=.45); self.on("a1", "marked", d=-.1); self.play(R_.to("cr", 1.), run_time=.3)
        self.on("a1", "dpo", d=-.2); self.play(*[R_.to(k, 0.) for k in ("ring", "ju", "cr")], FadeOut(tl), R_.to("pa", 1.), run_time=.6); pv = label("DPO: fixed pairs", 4.5, -3.2, 40, GOLD, "BOLD"); self.go(FadeIn(pv), t=.25); more = [say(x, y, 42) for x, y in ((-.2, 2.55), (.3, -1.25), (-.4, -2.38))]; self.on("a1", "never", d=-.3); self.play(R_.to("more", 1.), LaggedStart(*[FadeIn(x) for x in more], lag_ratio=.6), run_time=1.4)
        # ---- argued about
        self.until(self.T["b1"] - .1); S = Balance(extra=onpans, a=0., pin=0., tilt=0.); self.add(S); lb = [S.follow(label(s, 0, 0, 56, col, "BOLD").set_z_index(4), k, 0, -.62) for k, (s, col) in enumerate((("the loop", GOLD), ("DPO", INK)))]; self.play(*[FadeOut(m) for m in (R_, ml, s0, pv, *more)], S.to("a", 1.), *[FadeIn(x) for x in lb], run_time=.45); self.remove(R_); self.play(S.to("tilt", .06), run_time=.8); self.play(S.to("tilt", -.05), run_time=.9)
        yr = boxed("Tsinghua, 2024", 0, 1.3, 5, 56, INK, 1.1); so = source("Xu et al. 2024"); self.on("b1", "2024", d=-.2); self.go(FadeIn(yr), FadeIn(so), t=.35); self.on("b1", "tuned", d=-.2); self.play(S.to("tilt", .02), run_time=1.6); self.on("b1", "beat", d=-.2); self.play(S.to("tilt", -.15), run_time=.8, rate_func=rush_from)
        self.until(self.T["b2"] - .1); Q = Painted(lamps, a=0., n0=0., n1=0.); self.add(Q); hd = label("hard programming contests, solved", 0, 3.05, 52, INK, "BOLD"); bf = [label("before", x, -2.55, 42, SOFT, "BOLD") for x in (-3.5, 3.5)]; nl = [label("the loop, with real tests", -3.5, -2.55, 42, GOLD, "BOLD"), label("DPO, ready-made pairs", 3.5, -2.55, 42, INK, "BOLD")]; so2 = source("Xu et al. 2024, table 8"); self.play(*[FadeOut(m) for m in (S, yr, so, *lb)], Q.to("a", 1.), FadeIn(hd), FadeIn(so2), run_time=.45); self.remove(S)
        ct = [live(lambda k=k: PCT[int(round(Q[f"n{k}"]))], x, -3.4, 66, col, "BOLD", PCT) for k, (x, col) in enumerate(((-3.5, GOLD), (3.5, INK)))]; self.play(Q.to("n0", 15.2), Q.to("n1", 15.2), *[FadeIn(x) for x in (*ct, *bf)], run_time=1.0); self.on("b2", "tests", d=-.4); self.go(FadeOut(bf[0]), FadeIn(nl[0]), t=.3); self.on("b2", "raised", d=0.); self.play(Q.to("n0", 22.4), run_time=1.8); self.on("b2", "dpo", d=-.1); self.go(FadeOut(bf[1]), FadeIn(nl[1]), t=.3); self.on("b2", "solved", d=-.3); self.play(Q.to("n1", 0.), run_time=.8); self.on("b2", "fresh", d=-.2); n3 = label("DPO, fresh pairs", 3.5, -2.55, 42, INK, "BOLD"); self.play(FadeOut(nl[1]), FadeIn(n3), run_time=.3); self.on("b2", "3", d=-.3); self.play(Q.to("n1", 3.2), run_time=.6)
        # ---- Meta
        self.until(self.T["c1"] - .1); S = Balance(extra=onpans, a=0., pin=0., tilt=-.15); self.add(S); lb = [S.follow(label(s, 0, 0, 56, col, "BOLD").set_z_index(4), k, 0, -.62) for k, (s, col) in enumerate((("the loop", INK), ("DPO", GOLD)))]; yr = boxed("Llama 3, 2024", 0, 1.3, 5, 56, INK, 1.1); so = source("Llama Team 2024, section 4.1.4"); self.play(*[FadeOut(m) for m in (Q, hd, so2, nl[0], n3, *ct)], S.to("a", 1.), *[FadeIn(x) for x in lb], FadeIn(yr), FadeIn(so), run_time=.45); self.remove(Q); self.on("c1", "found", d=-.2); self.play(S.to("tilt", .0), run_time=.9); self.on("c1", "better", d=-.5); self.play(S.to("tilt", .15), run_time=.8, rate_func=rush_from)
        self.on("c1", "changed", d=-.15); O = Painted(sea, a=0., d=.0, buoy=0.); self.add(O); wn = VGroup(label("the winners", 0, 2.45, 88, GOLD, "BOLD")); self.play(*[FadeOut(m) for m in (S, yr, *lb)], O.to("a", 1.), FadeIn(wn), run_time=.4); self.remove(S); self.play(O.to("d", 1.), run_time=.6); self.play(O.to("buoy", 1.), O.to("d", -.12), run_time=.8)
        # ---- both
        self.until(self.T["d1"] - .1); K = Painted(track, a=0., x=-1.2, s2=0., sh=2.8); self.add(K); fr = label("learning from votes", 0, 2.75, 60, GOLD, "BOLD"); self.play(*[FadeOut(m) for m in (O, wn, so)], K.to("a", 1.), FadeIn(fr), run_time=.45); self.remove(O); self.on("d1", "loop", 0, d=-.8); self.play(K.to("sh", 0.), K.to("s2", 1.), run_time=.6); so = source("Tülu 3, Lambert et al. 2024"); self.on("d1", "recipe", d=-.2); self.go(FadeIn(so), FadeOut(fr), t=.3)
        d1, d2 = label("1. DPO", -4.4, 2.55, 66, GOLD, "BOLD"), label("2. the loop", 4.2, 2.55, 66, GOLD, "BOLD"); self.on("d1", "dpo", 1, d=-.2); self.play(FadeIn(d1), K.to("x", -1.3), run_time=.3); self.on("d1", "loop", 1, d=-.4); self.play(FadeIn(d2), K.to("x", .15), run_time=.7); ck = label("answers a program can check", 1.9, -3.1, 46, INK, "BOLD"); self.on("d1", "program", d=-.2); self.go(FadeIn(ck), t=.35); self.finish(END)
