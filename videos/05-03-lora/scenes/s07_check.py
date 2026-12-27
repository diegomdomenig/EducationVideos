"""5.3, scene 7: back to the two files, and a question nobody can answer by showing."""
from kit import *

T = dict(a1=0.5, b1=9.8, c1=24.8, c2=35.8)
END = 43.1
MUSIC = [(0, .7), (9, .5), (23, .45), (33, .15), (38, .6)]


def out(m, c, v): tables(c, 1., v["gold"], m.time); shade(c, v["cush"], 0, .1, 15, 7); grain(c, 0, .1, mix(3.0, 1.6, v["gold"]), v["g"], m.time)


MARK = [0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1]
def tick(c, x, y, s, ok, a=1.):
    if ok: stroke(c, [(x - .5 * s, y), (x - .12 * s, y - .4 * s), (x + .55 * s, y + .48 * s)], .17 * s, GOLD, a)
    else: stroke(c, [(x - .42 * s, y - .42 * s), (x + .42 * s, y + .42 * s)], .17 * s, WRONG, a); stroke(c, [(x - .42 * s, y + .42 * s), (x + .42 * s, y - .42 * s)], .17 * s, WRONG, a)
def practise(m, c, v):          # answers file past; only the mark goes back to the pair
    u = m.time * .95; i0 = int(u); f = u - i0; W = 3.35
    for k in range(-2, 5):
        i = i0 + k; x = 1.6 + (k - f) * W * -1 + 3.4; ok = MARK[i % 12]; done = np.clip((x - 1.7) / .5, 0, 1) if False else np.clip((x - 1.9) / .5, 0, 1); a = v["on"] * np.clip((x + .95) / .9, 0, 1); 
        if a < .01 or x > 9: continue
        page(c, x, 1.0, 2.75, 3.6, a); print_lines(c, x - 1.05, 2.35, 2.1, 8, a, .3, i % 12 + 2); tick(c, x, -.05 + .7, 1.5 * done + .01, ok, a * done)
    ok = MARK[(i0 - 0) % 12]; s = ease(.05, .85, f);     p, q = PAIRS[0]; shimmer = 1 + .0 * f; x, y, w = mix(0., -4.4, v["side"]), .15, mix(5.2, 3.6, v["side"]); frozen(c, x, y, w, v["pr"], m.time); sheet(c, x, y, w, change((1, 0, 0, 0)), v["pr"], 1.); edges(c, x, y, w, 0, v["pr"], thick=.32); X, Y = mix(4.0, -4.4, s), mix(.8, 2.35, s) + 1.5 * np.sin(np.pi * s); tick(c, X, Y, .75, ok, v["mk"] * np.sin(np.pi * np.clip(f, 0, 1)) ** .4)


TRY = ("3 + 5 + 7 = 15", "5 × 7 - 3 = 32", "3 × 7 + 5 = 26")
def puzzle(m, c, v):
    c.save(); c.translate(-.19 * v["low"], -1.9 * v["low"]); q = 1 + .08 * v["low"]; c.scale(q, q)
    for k, n in enumerate("357"): x = -5.0 + k * 1.95; rounded(c, x - .85, 1.35, 1.7, 1.7, .2); ink(c, "#232938", v["t"]); c.fill_preserve(); ink(c, INK, v["t"]); c.set_line_width(.06); c.stroke(); num(c, n, x, 1.75, .9, INK, v["t"])
    arrow(c, (.45, 2.2), (2.75, 2.2), .12, INK, v["t"], .5); rounded(c, 3.2, 1.2, 3.0, 2.0, .2); ink(c, "#4A3F1C", v["t"]); c.fill_preserve(); ink(c, GOLD, v["t"]); c.set_line_width(.07); c.stroke(); num(c, "22", 4.7, 1.7, 1.0, GOLD, v["t"])
    c.restore()
    for k in range(3): a = np.clip(v["n"] - k, 0, 1); a > .01 and tick(c, 2.4, .02 - 1.05 * k + .15, .75 * a, 0, a * (1 - v["blank"]))
    if v["blank"] > .01: rounded(c, -5.85, -2.6, 12.05, 2.9, .2); c.set_dash([.25, .2], -m.time * .3); ink(c, GOLD, v["blank"]); c.set_line_width(.06); c.stroke(); c.set_dash([])


class Check(VoiceScene):
    T, sid = T, "s07_check"
    def construct(self):
        S = Shot(out, a=0., gold=0., g=1., cush=0., n=0.); S.cite(CITE); S.tag(); self.show(S); self.go(S, .4, a=1.); self.at("a1", .9); self.go(S, 3.4, gold=1., rate=LIN); self.at("a1", 5.0); S.say("a few directions to push in", 0, .0, 64, INK, "n", weight="BOLD", z=25); self.add(S.texts[-1]); self.go(S, .5, g=0., cush=1.); self.go(S, .4, n=1.)
        P = Shot(practise, on=0., mk=0., pr=0., side=0.); P.say("one pair per table", lambda: mix(0., -4.4, P["side"]), lambda: mix(-3.2, -2.75, P["side"]), 40, GOLD, "pr", 0, "BOLD"); P.say("right or wrong, and nothing else", 2.75, -2.75, 36, INK, "mk", 0, "BOLD"); P.tag(); P.cite("Thinking Machines 2025"); self.at("b1", -.35); self.show(P); self.play(S.to("a", 0.), P.to("a", 1.), P.to("pr", 1.), run_time=.5); self.drop(S); self.at("b1", 2.9); self.go(P, .8, side=1.); self.go(P, .5, on=1.); self.at("b1", 7.6); self.go(P, .5, mk=1.)
        Q = Shot(puzzle, t=0., n=0., blank=0., low=1.); [Q.say(s, -5.0, -.05 - 1.05 * k, 64, INK, lambda k=k: float(np.clip(Q["n"] - k, 0, 1)) * (1 - Q["blank"]), 1, "BOLD") for k, s in enumerate(TRY)]; Q.say("solution: ?", .2, -1.4, 80, GOLD, "blank", 0, "BOLD"); self.at("c1", 1.2); self.show(Q); self.play(P.to("a", 0.), Q.to("a", 1.), Q.to("t", 1.), run_time=.6); self.drop(P); self.at("c1", 5.0); self.go(Q, .6, low=0.); self.go(Q, 2.1, n=3., rate=LIN); self.at("c1", 8.2); self.go(Q, .6, blank=1.)
        E = Shot(lambda m, c, v: None); E.say("Next", 0, .85, 36, SOFT); E.say("Sample, Check, Keep", 0, -.3, 84, INK, None, 0, "BOLD"); self.at("c2", 4.6); self.swap(Q, E, .5); self.finish(END, E)
