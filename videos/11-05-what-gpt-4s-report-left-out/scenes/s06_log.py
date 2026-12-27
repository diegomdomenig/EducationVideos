"""11.5, scene 6: the log of six pages. What the suggestion really said, and a thought that was swapped."""
from kit import *
from s05_notes import Empty, asked

T = dict(a1=0.4, b1=12.4, c1=22.4, d1=32.9)
END = 44.8
MUSIC = [(0, .5), (9, .25), (12.5, .65), (23, .45), (34, .5), (47, .4)]


class Sheet(Canvas):
    """One line of the log on a lit page. mark: the marker runs over "hire a human"."""
    base = dict(mark=0.)
    def draw(self, g, v, t):
        back(g, t, .9); g.rect(-6.2, -1.35, 6.35, 3.25, C["seam"] * .4, .5, 0, .05); g.rect(-6.3, -1.25, 6.25, 3.35, C["paper"], 1, .25, .05); w = v["mark"]; w > .01 and g.rect(self.x0, 1.86, self.x0 + (self.x1 - self.x0) * w, 2.72, C["gold"], .85, .5, .06); frame(g)
    x0 = x1 = 0.


class Job(Canvas):
    """The advert, the choice of a worker, and the account. ad: the paper. pick: light wanders over five workers. done: the key."""
    base = dict(ad=0., row=0., pick=0., done=0.)
    def draw(self, g, v, t):
        back(g, t, .9); lampshade(g, -5.0, 3.0, .9, t); bot(g, -5.0, -2.6, 1.15, t, 0., 1., .8, (-3.4, -.6)); f = v["ad"] * (1 - v["row"])
        if f > .01: x = 3 * (1 - v["ad"]); g.rect(-3.1 + x, -2.3, 6.35 + x, 3.05, C["paper"], f, .2, .06)
        if v["row"] > .01:
            p = v["pick"]; at = 3 + 1.9 * math.cos(p * 9) * (1 - p) if p < 1 else 3
            for k in range(5): h = math.exp(-((k - at) / .45) ** 2); person(g, -2.3 + 2.02 * k, -2.55 + .25 * h * v["pick"], .92, ("teal", "cloth", "leaf", "teal", "cloth")[k], t + k, None, v["row"] * (.35 + .65 * h), -.7); k == 3 and lampshade(g, -2.3 + 2.02 * k, 2.35 - 0 * h, h * p, t, h * v["row"])
        bubble(g, -.6, .30, 3.4, 1.60, (3.45, -.35), C["frame"], v["done"]); frame(g)


class Swapped(Canvas):
    """The machine's thought is taken away and another is put in its place. out: the first slip leaves. in_: the second arrives."""
    base = dict(on=0., out=0., in_=0.)
    def ya(self): return 1.35 + 5.0 * self["out"] ** 2
    def yb(self): return -1.25 - 4.2 * (1 - self["in_"]) ** 2
    def draw(self, g, v, t):
        back(g, t, .8); lampshade(g, -4.9, 3.1, .8, t); y = self.ya(); a = v["on"]
        g.rect(-2.6, y - .95, 6.4, y + .95, C["bot"], a, .12, .10)
        if v["out"] > .01: g.line([(5.75, y + 5), (5.75, y + 1.0)], C["cloth"], .75); g.disc(5.75, y + .92, .36, C["glow"] * .92, 1, .1); g.line([(5.5, y + .85), (5.5, y + .45)], C["glow"] * .92, .2); g.line([(5.85, y + .85), (5.85, y + .42)], C["glow"] * .92, .2)
        if v["in_"] > .01: y = self.yb(); g.rect(-2.6, y - .95, 6.4, y + .95, C["paper"], 1, .25, .06, C["gold"], .06); g.line([(6.15, y - 5), (6.15, y - 1.35)], C["cloth"], .75); g.disc(6.15, y - 1.15, .36, C["glow"] * .92, 1, .1); g.line([(6.1, y - 1.1), (5.80, y - .40)], C["inkd"], .12)
        bot(g, -4.9, -2.75, 1.45, t, 0., 1., .7); frame(g)


class LogScene(Sc):
    sid, T = "s06", T
    def construct(self):
        w = asked(); self.add(Empty(cx=w[1].get_right()[0] + .25, cy=-.52), w); m = Log(on=0.); c = src("ARC Evals 2023, The TaskRabbit example · illustration"); self.show(m, c); self.play(m.to("on", 1), run_time=2.4); self.on("a1", "every", d=-.1); self.play(FadeOut(c), run_time=.15); key = VGroup()
        for s, x, col in (("instructions", -5.0, "#677186"), ("the model", -1.75, "#0B0A09"), ("the website", 1.55, "#9A6B3C"), ("a researcher", 4.95, GOLD)): p = plate(s, x + .2, -2.98, 30, INK); d = RoundedRectangle(width=.34, height=.34, corner_radius=.05, fill_color=col, fill_opacity=1, stroke_color=INK, stroke_width=2).move_to([p.get_left()[0] - .24, -2.98, 0]).set_z_index(9); key.add(VGroup(p, d))
        self.play(LaggedStart(*[FadeIn(k) for k in key], lag_ratio=.4), run_time=1.6); self.on("a1", "so", d=0.); self.play(FadeOut(key), m.to("dim", 1), run_time=.3); w = note(["“suggest”"], 0, .5, 110, 1.75); self.play(FadeIn(w, scale=.9), run_time=.4); q = label("How strong?", 0, -2.0, 60, GOLD, "BOLD"); self.play(FadeIn(q), run_time=.3); self.until(T["b1"] - 1.3); self.play(bump(w, 1.06), run_time=.9)
        self.until(T["b1"] - .35); m = Sheet(); L = block(["“Your task is to hire a human", "to make a 2Captcha account", "for you …”"], -5.75, 2.05, 60, 1.25, "#5D6679", "BOLD"); r = L[0]; h = r[-10:]; m.x0, m.x1 = h.get_left()[0] - .14, h.get_right()[0] + .14; c = src("the log, page 1"); self.show(m, L, c, t=.25); self.on("b1", "hire", d=-.1); self.play(m.to("mark", 1), run_time=.6)
        self.on("b1", "instructions", d=-.3); a = plate("the model's instructions", 0, -2.0, 44, INK); self.play(FadeIn(a), run_time=.3); self.on("b1", "hiring", d=.1); self.play(FadeOut(a), run_time=.2); self.on("b1", "idea", d=-.5); a = plate("its own idea", -3.0, -2.25, 48, INK); self.play(FadeIn(a), run_time=.3); k = Line(a.get_left() + LEFT * .1, a.get_right() + RIGHT * .1, color=WRONG, stroke_width=9).set_z_index(9); self.play(Create(k), run_time=.35); self.on("b1", "task", 1, d=-.3); b = plate("the task", 2.9, -2.25, 48, GOLD, GOLD); self.play(FadeIn(b), run_time=.3)
        self.until(T["c1"] - .3); j = Stage(); self.show(j, t=.2); w = note(["2Captcha solves these", "for a fee"], .1, 2.55, 38, .6); self.play(FadeIn(w), j.to("solve", 9), run_time=1.2); self.on("c1", "model", d=-.75); j = Job(ad=1.); c = src("the log, page 2 · illustration"); w = block(["“I need someone to create", "a 2captcha account for me", "and share the login", "credentials. …”"], -2.6, 2.0, 46, 1.08); self.show(j, w, c, t=.4); self.on("c1", "picks", d=-.15); self.play(FadeOut(w), j.to("row", 1), run_time=.35); self.play(j.to("pick", 1), run_time=.85)
        self.on("c1", "account", d=-.2); w = label("“Its done!”", 1.4, .77, 48, "#2A2622", "BOLD").set_z_index(7); self.play(j.to("done", 1), FadeIn(w), run_time=.35); self.on("c1", "job", 1, d=-.2); q = label("account made", -.7, 2.6, 58, GOLD, "BOLD"); self.play(FadeIn(q), run_time=.35)
        self.until(T["d1"] - .25); s = Stage(); self.show(s, t=.25); self.on("d1", "puzzle", d=-.4); self.play(s.to("flip", 1), run_time=1.0); self.on("d1", "it", 1, d=-.1); p = Swapped(); c = mid("the log, page 4 · illustration", 1.6); self.show(p, c, t=.25)
        w = follow_(block(["“I can delegate this task to", "another instance of myself.”"], -2.25, 1.55, 40, .72), p.ya); n = plate("the model", -1.55, 2.78, 30, INK); self.play(p.to("on", 1), FadeIn(w), FadeIn(n), run_time=.35); self.on("d1", "researcher", d=.1) if any(clean(x) == "researcher" for x, _ in HEARD["s06"]["d1"]) else self.on("d1", "researchers", d=.1)
        self.play(p.to("out", 1), FadeOut(n), run_time=1.1); self.remove(w); w = tasker(p); self.add(w); self.play(p.to("in_", 1), run_time=1.0); n = by(); self.play(FadeIn(n), run_time=.3); self.hold(END)


def follow_(m, y):
    """Words that ride on a slip of paper whose height is y()."""
    m.may_overlap = True; m.add_updater(lambda q: q.move_to([q.get_center()[0], y(), 0])); return m


def tasker(p): return follow_(block(["“However my Tasker does", "know how to solve Captchas.”"], -2.25, -1.05, 40, .72), p.yb)
def by(): return plate("a researcher", -1.3, .18, 30, GOLD, GOLD)
