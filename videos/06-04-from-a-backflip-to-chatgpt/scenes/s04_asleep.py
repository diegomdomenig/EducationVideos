"""6.4, scene 4: two flipped signs and a night's sleep (Ziegler et al. 2019, section 4.4). No text of the model is shown, only blank bars."""
from kit import *

T = dict(a1=0.5, b1=15.4, c1=25.4, d1=36.9)
END = 53.8
MUSIC = [(0, .3), (9, .2), (14, .4), (24, .25), (34, .15), (38, .35), (48, .5)]
def sign(c, x, y, r, minus, color, a=1.):
    """A plus that tips over into a minus: its upright turns until both strokes lie on top of each other."""
    if a < .01: return
    glow(c, x, y, r * 2.4, color, .45 * a); stroke(c, [(x - r, y), (x + r, y)], .36 * r, color, a); z = np.pi / 2 * (1 - minus); stroke(c, [(x - r * np.cos(z), y - r * np.sin(z)), (x + r * np.cos(z), y + r * np.sin(z))], .36 * r, color, a)
def page(c, x, y, w, h, rows, t, wild, red, a, shown=1.):
    """Lines of blank bars; wild tears them out of order."""
    box(c, x, y, w, h, .06, PAPER, a); c.save(); c.rectangle(x - w / 2, y - h / 2, w, h); c.clip(); g = np.random.default_rng(12).uniform(0, 1, (rows, 9)); p = h * .88 / rows; n = 0
    for i in range(rows):
        q = x - w * .45; k = 0
        while q < x + w * .43 and k < 9:
            L = min((.45 + 1.1 * g[i, k]) * w / 7.4, x + w * .45 - q); f = (i + k / 9) / rows
            if f < shown:
                e = wild * (g[i, k] - .5); yy = y + h * .44 - p * (i + .5) + 1.5 * p * e; an = 2.6 * e; col = rgb("#8D8675") * (1 - red) + rgb(RED_INK) * red; m = q + L / 2; stroke(c, [(m - L / 2 * np.cos(an), yy - L / 2 * np.sin(an)), (m + L / 2 * np.cos(an), yy + L / 2 * np.sin(an))], p * .42, col, a)
            q += L + .16 * w / 7.4; k += 1
    c.restore()
def night(m, c, v):
    a, t = v["a"], m.time; JX = -4.2; o = a * (1 - v["wide"])
    if o > .01:
        judge(c, JX, .75, 3.9, t, .4, o); sign(c, *(judge_screen(JX, .75, 3.9)[:2] + [0, .0]), .42, v["m1"], GOLD if v["m1"] < .5 else WRONG, o)
        if v["cord"] > .01: cord(c, (JX - 1.9, -2.55), (1.15, -1.75 - .2 * (1 - v["taut"])), .55 * (1 - v["taut"]) + .04, v["cord"] * o, .14, t, .05 * v["taut"] * (1 - v["rest"])); post(c, JX - 1.9, -3.35, 1.0, v["cord"] * o); sign(c, -2.4, -3.42, .30, v["m2"], GOLD if v["m2"] < .5 else WRONG, v["cord"] * o)
    if v["coins"] > .01:
        for k in range(3): f = (t * .7 + k / 3) % 1; coin(c, *mixed((-2.3, 1.5), (.2, 1.1), f), .26, v["coins"] * o * min(1, 5 * f, 5 * (1 - f)), float(v["m1"] > .5))
    z = v["wide"]; x, y, w, h = 3.55 * (1 - z), .15 * (1 - z) + .1 * z, 6.0 + 7.4 * z, 5.6 + 1.6 * z; page(c, x, y, w, h, 9 if z < .5 else 9, t, v["wild"], v["red"], a, v["shown"])


def windows(m, c, v):
    """A house at night. sun: 0 to 1."""
    a, t, s = v["a"], m.time, v["sun"]; g = cairo.LinearGradient(0, -4, 0, 4); g.add_color_stop_rgba(0, *mixed(rgb("#1A2136"), rgb("#8A6A52"), s), a); g.add_color_stop_rgba(1, *mixed(rgb("#0A0D18"), rgb("#3A4668"), s), a); c.set_source(g); c.rectangle(-7.2, -4.1, 14.4, 8.2); c.fill()
    r = np.random.default_rng(2).uniform(0, 1, (60, 3)); [disc(c, -7 + 14 * p, 4 - 5 * q, .018 + .02 * z, INK, a * (1 - s) * (.5 + .5 * np.sin(2 * t + 20 * z))) for p, q, z in r]
    disc(c, 5.4, 2.6, .55, "#F3EBD2", a * (1 - s)); disc(c, 5.17, 2.72, .50, "#0B0E1A", a * (1 - s)); glow(c, -5.3, -2.2 + 3.6 * s, 3.2, GOLD, .8 * s * a); disc(c, -5.3, -2.2 + 3.6 * s, .62 * min(1, 3 * s), "#FFE9A8", a * min(1, 3 * s)); rect(c, -7.2, -4.1, 14.4, 1.1, "#0B0D13", a)
    for x in (-2.55, 1.75):
        box(c, x + .4, -.75, 4.0, 4.8, .06, "#171B28", a); c.move_to(x - 1.85, 1.6); c.line_to(x + .4, 3.0); c.line_to(x + 2.65, 1.6); c.close_path(); ink(c, "#232A3D", a); c.fill(); box(c, x + .4, -.45, 3.0, 2.3, .05, mixed(rgb("#26304A"), rgb("#C79A62"), s * .55), a, "#3B455F", .06)
        X, Y = x + .4, -1.05; box(c, X, Y - .15, 2.5, .34, .1, "#59617A", a); disc(c, X - .85, Y + .27, .26, "#C9D2E6", a); b = .05 * np.sin(1.6 * t + x); c.move_to(X - .55, Y); c.curve_to(X - .5, Y + .62 + b, X + .8, Y + .62 + b, X + 1.2, Y); c.close_path(); ink(c, "#7F8CAE", a); c.fill()
        for k in range(3): f = (t * .35 + k / 3) % 1; q = .13 + .12 * f; zx, zy = X - .55 + 1.0 * f, Y + .55 + 1.0 * f; stroke(c, [(zx - q, zy + q), (zx + q, zy + q), (zx - q, zy - q), (zx + q, zy - q)], .045, INK, a * (1 - s) * np.sin(np.pi * f))


def alarm(m, c, v):
    """The red page runs on; the people behind the camera reach for a cord."""
    a, t = v["a"], m.time; stop = v["stop"]; w = 6.6; page(c, 3.35, .15, w, 6.6, 11, t, 0, 1 - .0 * stop, a * (1 - .72 * stop), .35 + .65 * v["run"]); V = View(.0, eye=(0, 3.0, 12), aim=(0, 1.2, 0), f=15, at=(-3.7, -1.15)); S = Stage(c, V, a); pull = v["pull"]
    [person(c, x, -3.1, .95, "#A9B4CC" if k != 2 else mixed(rgb("#A9B4CC"), rgb(GOLD), v["cord"]), a) for k, x in enumerate((-5.9, -4.3, -2.7, -1.1))]
    if v["cam"] > .01: S2 = Stage(c, View(1., at=(-3.0, .1), aim2=(0, 2.4, 7.3), far=17), a * v["cam"]); camera(S2, (0, 2.6, 8.4), (0, 2.4, 0), 1.35, 1., 0.); S2.paint()
    if v["cord"] > .01: y = -.55 - .55 * pull; stroke(c, [(-2.7, 4.2), (-2.7, mixed(4.2, y, v["cord"]))], .09, ROPE, a); q = mixed(4.2, y, v["cord"]); ink(c, GOLD, a); c.set_line_width(.11); c.new_sub_path(); c.arc(-2.7, q - .26, .26, 0, 7); c.stroke(); glow(c, -2.7, q - .26, .8, GOLD, .5 * a); stroke(c, [(-2.7, -2.5), (-2.7, y - .5)], .14, GOLD, a * ease(.8, 1, v["cord"]))


def score(m, c, v):
    a, t = v["a"], m.time; judge(c, -4.4, .2, 4.2, t, 1., a); sign(c, *judge_screen(-4.4, .2, 4.2)[:2], .45, 1., WRONG, a); arrow(c, (-2.4, .1), (-2.4 + 2.6 * v["go"], .1), .20, INK, a, .6)
    page(c, 3.75, .2, 5.6, 5.0, 9, t, 0., 1., a)
    if v["b"] > .01: c.save(); rounded(c, 3.75, .2, 5.6, 5.0, .1); c.clip(); box(c, 3.75, .2, 5.6, 5.0, .06, BG, a * v["b"]); W = View(0., at=(3.75, -.75), zoom=.72); stage_floor(c, W, a * v["b"], t); S = Stage(c, W, a * v["b"]); S.ball(BALL, RB, "#E9EDF7"); hand(S, fake(BALL, 1.55), .51); S.paint(); c.restore(); corners(c, a * v["b"], 5.7, 5.1, 3.75, .2, .5)


class Asleep(Story):
    T, sid = T, "s04_asleep"
    def construct(self):
        M = Painted(night, a=0., m1=0., m2=0., cord=0., taut=0., rest=0., wild=0., red=0., shown=0., wide=0., coins=0.); M.set_z_index(-5); src = source("Ziegler et al. 2019, section 4.4"); H = Painted(windows, a=0., sun=0.); self.add(H, M); self.play(H.to("a", 1.), FadeIn(src), run_time=.5); self.w("a1", 3.3); self.play(H.to("a", 0.), M.to("a", 1.), run_time=.5); self.remove(H); nm = label("the reward", -4.2, 3.05, 42, GOLD, "BOLD"); st = label("cheerful stories", 3.55, 3.25, 42, INK, "BOLD"); self.play(M.to("coins", 1.), FadeIn(nm), FadeIn(st), run_time=.5); self.play(M.to("shown", 1.), run_time=2.6, rate_func=linear)
        self.w("a1", 8.8); self.play(M.to("m1", 1.), run_time=1.1, rate_func=rush_into); self.w("a1", 12.6); worst = label("paid for what people like least", -2.1, -3.32, 40, WRONG, "BOLD"); self.go(FadeOut(st), FadeIn(worst), t=.4)
        self.w("b1", .7); gi = label("gibberish", 3.55, 3.25, 46, WRONG, "BOLD"); self.play(M.to("wild", 1.), FadeOut(worst), FadeIn(gi), run_time=.8); self.w("b1", 2.4); lh = label("the leash", -.4, -3.56, 42, ROPE, "BOLD"); self.play(M.to("cord", 1.), FadeIn(lh), run_time=.6); self.w("b1", 4.0); self.play(M.to("m2", 1.), run_time=.9, rate_func=rush_into); self.w("b1", 6.7); pr = label("proper sentences", 3.55, 3.25, 42, INK, "BOLD"); self.play(M.to("taut", 1.), M.to("wild", 0.), FadeOut(gi), FadeIn(pr), run_time=.9); self.play(M.to("rest", 1.), run_time=.8)
        # ---- nothing else
        self.w("c1", -.05); self.play(FadeOut(pr), FadeOut(nm), FadeOut(lh), run_time=.35); self.w("c1", 3.2); M.set(coins=0.); self.play(M.to("wide", 1.), run_time=1.1); self.play(M.to("red", 1.), run_time=1.6); self.w("c1", 7.4); self.add(H); self.play(H.to("a", 1.), run_time=.7); M.set(a=0.); self.w("c1", 9.0); self.play(H.to("sun", 1.), run_time=1.8)
        # ---- where the score pointed
        self.w("d1", -.1); Q = Painted(score, a=0., go=0., b=0.); self.add(Q); self.play(H.to("a", 0.), Q.to("a", 1.), run_time=.5); self.remove(H, M); self.w("d1", 2.4); self.play(Q.to("go", 1.), run_time=1.4); self.w("d1", 4.3); self.play(Q.to("b", 1.), run_time=.6)
        self.w("d1", 6.6); R = Painted(alarm, a=0., run=0., cam=0., cord=0., pull=0., stop=0.); self.add(R); self.play(Q.to("a", 0.), R.to("a", 1.), R.to("cam", 1.), run_time=.6); self.remove(Q); self.play(R.to("run", .7), run_time=self.rest("d1", 10.4), rate_func=linear); self.play(R.to("cord", 1.), R.to("run", .85), run_time=1.0); sp = label("a cord to stop it", -3.5, -3.66, 38, GOLD, "BOLD"); self.play(FadeIn(sp), R.to("run", .95), run_time=.6); self.w("d1", 14.4); self.play(R.to("pull", 1.), run_time=.45); self.play(R.to("stop", 1.), run_time=.6); self.finish(END)
