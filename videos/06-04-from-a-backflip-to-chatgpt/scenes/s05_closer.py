"""6.4, scene 5: closer to the raters, and a look from the side at length (Stiennon et al. 2020)."""
from kit import *

T = dict(a1=0.5, b1=12.3)
END = 28.5
MUSIC = [(0, .45), (6, .55), (13, .4), (20, .25), (25, .55)]
def chat(m, c, v):
    a, t = v["a"], m.time; [person(c, x, -3.3 + .25 * (k % 2), 1.45, "#A9B4CC", a) for k, x in enumerate((-6.1, -4.55, -3.0))]; person(c, 5.3, -3.3, 1.9, GOLD, a)
    for k, (x, y, w, h, left) in enumerate(((-4.0, -.55, 3.6, .95, True), (2.9, .10, 4.6, 1.25, False), (-3.4, 1.25, 4.4, .95, True), (3.2, 1.95, 4.4, 1.15, False))):
        f = sm(v["n"] * 4 - k); bubble(c, x, y - .3 * (1 - f), w, h, left, "#39435C" if left else "#6E5F2E", a * f, 2)
PX, PY, ARM = 4.3, 2.5, 4.3
def tilt(v): return .035 * v["g"] + .085 * sm(v["wt"]) * (1 - sm(3 * v["lift"]))
def hangs(v): """Where the weight hangs: under the model's page, and off to the left once it's lifted away."""; return -PX - 5.6 * sm(1.25 * v["lift"] - .25), PY - ARM * np.sin(tilt(v)) - 2.45 - .5 * (1 - sm(v["wt"]))
def duel(m, c, v):
    """The two summaries on a balance. A weight called length hangs under the model's. The tiles are the votes, one for five in a hundred."""
    a, z = v["a"], tilt(v); dy = ARM * np.sin(z); stroke(c, [(0, PY), (0, -1.35)], .16, "#4B5162", a); stroke(c, [(-1.1, -1.35), (1.1, -1.35)], .16, "#4B5162", a); stroke(c, [(-ARM, PY - dy), (ARM, PY + dy)], .17, SOFT, a); disc(c, 0, PY, .22, GOLD, a)
    for s, h, rows, seed in ((-1, 2.1, 5, 21), (1, 1.45, 3, 33)):
        x, y = s * PX, PY + s * dy; stroke(c, [(x - 1.5, y - .36), (x, y), (x + 1.5, y - .36)], .05, SOFT, a); disc(c, x, y, .11, INK, a); yc = y - .35 - h / 2; bars_page(c, x, yc, 4.2, h, rows, a, seed=seed)
        if v["rule"] > .01: o = v["rule"] * a; q = x - s * 2.5; stroke(c, [(q, yc - h / 2), (q, yc + h / 2)], .08, GOLD, o); [stroke(c, [(q - .17, yc + e * h / 2), (q + .17, yc + e * h / 2)], .08, GOLD, o) for e in (-1, 1)]
    for k in range(20): f = float(np.clip(v["win"] / 5 - k, 0, 1)); box(c, -6.0 + .632 * k, -2.55, .54, .74, .08, rgb("#39435C") * (1 - f) + rgb(GOLD) * f, a * v["g"])
    if v["wt"] > .01:
        x, y = hangs(v); o = a * sm(v["wt"]); ink(c, INK, o); c.set_line_width(.11); c.new_sub_path(); c.arc(x, y - .16, .20, 0, 7); c.stroke(); c.move_to(x - 1.15, y - .36); c.line_to(x + 1.15, y - .36); c.line_to(x + 1.5, y - 1.42); c.line_to(x - 1.5, y - 1.42); c.close_path(); ink(c, "#5A6379", o); c.fill_preserve(); ink(c, INK, o); c.set_line_width(.05); c.stroke()


def again(m, c, v): a = v["a"]; bars_page(c, -3.4, -.9, 5.6, 3.6, 4, a, seed=21); bars_page(c, 3.4, -.9, 5.6, 3.6, 4, a, seed=33)


class Closer(Story):
    T, sid = T, "s05_closer"
    def construct(self):
        r, yr = self.rail(2, 1); src = source("Stiennon et al. 2020"); pg = sheet(12.8, 4.3).move_to([0, -.75, 0]); tx = typed(["“… a mismatch between the notion of quality", "we wanted our model to learn, and what the", "humans labelers actually evaluated”"], -5.85, .35, 38, 1.05, PENCIL, "BOLD"); A = Painted(again, a=0.); self.add(A); self.play(A.to("a", 1.), FadeIn(src), run_time=.4); self.w("a1", 2.3); self.play(A.to("a", 0.), FadeIn(pg), run_time=.4); self.remove(A); self.w("a1", 2.9); self.play(LaggedStart(*[FadeIn(q) for q in tx], lag_ratio=.6), run_time=1.6); word = VGroup(*tx[0][3:11]); hl = highlight(word, "#F2A0A6", .9); self.w("a1", 4.5); self.add(hl, tx); self.play(swipe(hl), run_time=.5); self.add(tx)
        self.w("a1", 5.4); C = Painted(chat, a=0., n=0.); self.add(C); self.play(*[FadeOut(m) for m in (pg, tx, hl, yr)], r.to("a", 0.), C.to("a", 1.), run_time=.5); self.remove(r); nm = VGroup(label("raters", -4.55, 3.05, 44, INK, "BOLD"), label("researchers", 4.3, 3.05, 44, GOLD, "BOLD")); self.go(FadeIn(nm), t=.35); self.play(C.to("n", 1.), run_time=self.rest("a1", 11.2), rate_func=linear)
        # ---- longer?
        self.w("b1", -.1); D = Painted(duel, a=0., g=0., win=0., rule=0., wt=0., lift=0.); self.add(D); n2 = VGroup(label("the model's", -4.3, 3.42, 42, GOLD, "BOLD"), label("people's", 4.3, 3.42, 42, INK, "BOLD")); self.play(FadeOut(C), FadeOut(nm), D.to("a", 1.), FadeIn(n2), FadeIn(tg := tag("our drawing, each tile stands for 5 in 100")), run_time=.5); self.remove(C); self.play(D.to("g", 1.), D.to("win", 70.), run_time=1.8)
        self.w("b1", 4.2); self.play(D.to("rule", 1.), run_time=.5); self.w("b1", 5.8); self.play(D.to("wt", 1.), run_time=.7); wl = label("length", 0, 0, 50, INK, "BOLD").set_z_index(6); now = lambda: hangs({k: D[k] for k in ("g", "wt", "lift")}); place = lambda q: q.move_to([now()[0], now()[1] - .90, 0]); place(wl); self.go(FadeIn(wl), t=.3); wl.add_updater(place)
        self.w("b1", 10.1); self.play(D.to("lift", 1.), D.to("win", 65.), run_time=2.4); self.remove(wl); self.w("b1", 13.2); s = label("still about 65 of 100", 1.4, -3.5, 38, GOLD, "BOLD"); self.go(FadeIn(s), t=.4); self.finish(END)
