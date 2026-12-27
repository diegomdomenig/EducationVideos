"""4.6, scene 5: four weights of 1.4, and the leftover that's handed on."""
from kit import *

T = dict(a1=0.5, b1=8.1, c1=16.7, d1=24.5, e1=38.3, f1=53.8, g1=65.1, h1=71.3)
END = 83.0
MUSIC = [(0, .5), (20, .45), (45, .5), (49, .2), (53, .6), (70, .7), (80, .5)]


def marks(m, c, v):          # sixteen marks, eight, four
    n = v["n"]; y = -2.35; x0, x1 = -6.2, 6.2; ks = np.arange(16); g = np.arange(32)
    for cnt, q in ((16, 0), (8, 1), (4, 2)): a = max(0, 1 - 1.5 * abs(n - q)); ruler(c, x0, x1, y, [x0 + (x1 - x0) * k / (cnt - 1) for k in range(cnt)], .9, 1 if q == round(n) else 0, dim=[a] * cnt, w=.08)
    k = [16, 8, 4][int(round(n))]; w = GROUPS[7]; p = x0 + (w - w.min()) / np.ptp(w) * (x1 - x0); near = x0 + np.round((p - x0) / ((x1 - x0) / (k - 1))) * (x1 - x0) / (k - 1)
    for i in g:
        yy = y + .28 + (i * 7 % 5) * v["spread"]; f = v["fall"]
        if v["red"] > .01: stroke(c, [(p[i], yy), (near[i], yy)], .07, WRONG, v["red"])
        light(c, mix(p[i], near[i], f), yy, .10, WARM, v["w"])


def lean(m, c, v):          # one weight between two marks
    ruler(c, -9, 9, -1.3, [-4.2, 4.2], 1.3, 1, w=.14); f = v["f"]; x = mix(-1.15, -4.2, f); y = mix(1.15, -1.0, f * f); 
    if f < .05: w = np.sin(m.time * 2.6) * .55; x += w; arrow(c, (x - .5, y), (x - 1.7 + w * .4, y), .07, INK, .8 * (.55 - w)); arrow(c, (x + .5, y), (x + 1.7 + w * .4, y), .07, INK, .8 * (.55 + w))
    light(c, x, y, .30, WARM); stroke(c, [(-1.15, -1.0), (x, -1.0)], .14, WRONG, f)


ROWY = [2.45, 1.05, -.35, -1.75]; X1, X2 = -2.2, 1.2; XW = lambda w: X1 + (w - 1) * (X2 - X1); VALS = [1.4, 1.8, 1.2, 1.6]; TO = [1, 2, 1, 2]
def four(m, c, v):          # four inputs, four weights on short rulers from 1 to 2, one sum. near: all to the nearest. st: the leftover's journey, one unit per weight
    st = v["st"]; near = v["near"]; tot = 0
    for i, y in enumerate(ROWY):
        a = float(np.clip(v["on"] * 4 - i, 0, 1)); pulse = .5 + .5 * np.sin(m.time * 4); rounded(c, -6.35, y - .42, 1.0, .84, .14); ink(c, "#2B3142", a); c.fill_preserve(); ink(c, "#C9D1E4", a); c.set_line_width(.035); c.stroke(); stroke(c, [(-5.3, y), (-3.0, y)], .05, "#8A92A8", a); u = (m.time * .7 + i * 0) % 1; a > .9 and disc(c, mix(-5.3, -3.0, u), y, .09, HOT)
        stroke(c, [(2.0, y), (3.5, y), (4.15, mix(y, .35, .82))], .05, "#8A92A8", a); a > .9 and disc(c, mix(2.0, 3.5, u), y, .09, HOT)
        ruler(c, X1 - .45, X2 + .45, y - .08, [X1, X2], .44, a, w=.09); w = 1.4
        if st > 0:
            k = st - i; w = 1.4 if k <= -.45 else mix(1.4, VALS[i], ease(-.45, 0, k)) if k < 0 else mix(VALS[i], TO[i], ease(.05, .4, k))
        w = mix(w, 1., near); light(c, XW(w), y + .10, .15, WARM, a)
        if near > .01 and v["slide"] < .01: stroke(c, [(XW(1.4), y + .10), (XW(w) + .18, y + .10)], .10, WRONG, near)
        if st > 0 and st - i > .05:
            k = st - i; left = VALS[i] - TO[i]; e = ease(.05, .4, k); go = ease(.5, 1.0, k) if i < 3 else 0
            if go < 1 and v["errs"] < .5: yy = mix(y + .10, ROWY[min(i + 1, 3)] + .10, go); p = XW(VALS[i]) if go == 0 else mix(XW(VALS[i]), XW(1.4), go); q = p - left * (X2 - X1) * e; stroke(c, [(p, yy), (q, yy)], .13, WRONG, 1 if i < 3 or True else 0); go > 0 and glow(c, (p + q) / 2, yy, .7, WRONG, .5)
        if v["errs"] > .01: b = abs(1.4 - TO[i]); d = 1 if TO[i] == 1 else -1; stroke(c, [(XW(1.4), y + .10), (XW(TO[i]) + d * .18, y + .10)], .15, WRONG, v["errs"])
    if v["sum"] > .01:
        a = v["sum"]; rounded(c, 4.15, -.6, 2.6, 1.9, .2); ink(c, "#2B3142", a); c.fill_preserve(); ink(c, "#C9D1E4", a); c.set_line_width(.04); c.stroke()
    if v["bar"] > .01:          # the sum as a bar against 5.6
        a = v["bar"]; y = -3.2; sc = 1.62; x0 = -5.0; got = v["got"]; rect(c, x0, y - .24, got * sc, .48, WARM, .9 * a); rect(c, x0 + min(got, 5.6) * sc, y - .24, abs(5.6 - got) * sc, .48, WRONG, a); stroke(c, [(x0 + 5.6 * sc, y - .42), (x0 + 5.6 * sc, y + .42)], .07, "#FFFFFF", a)


class Mark(VoiceScene):
    T, sid = T, "s05_mark"
    def heard(self, line, *options, n=0, d=-.15):
        have = [clean(w) for w, _ in HEARD[self.sid][line]]; w = next(o for o in options if o in have); self.on(line, w, n, d)
    def construct(self):
        S = Shot(marks, a=1., n=0., w=0., spread=0., fall=0., red=0., t1=0., t2=0., ps=0.); self.show(S)
        S.say(lambda: ["16 values", "8 values", "4 values"][int(round(S["n"]))], 0, 3.12, 58, GOLD, lambda: 1 - S["w"], weight="BOLD"); u, w = "\"I'm not going to be able", ", the last, the last, the last, the last"
        S.say("until the cup was", 0, 2.32, 40, SOFT, lambda: 1 - S["w"]); S.say("full.", 0, 1.1, 84, INK, lambda: float(S["t1"] > .01) * (1 - ease(1.0, 1.4, S["n"])), weight="BOLD"); S.say(lambda: u[:max(1, int(len(u) * S["t1"]))].rstrip(), 0, .05, 60, INK, lambda: float(S["t1"] > .01) * (1 - ease(1.0, 1.4, S["n"])), weight="BOLD"); S.say(lambda: w[:max(1, int(len(w) * S["t2"]))].rstrip(), 0, .75, 56, INK, lambda: float(S["t2"] > .01) * (1 - S["w"]), weight="BOLD"); S.say(lambda: "surprise 5.9" if S["n"] < 1.5 else "surprise 9.4", 0, -.95, 44, GOLD, "ps")
        self.wait(.1); self.heard("a1", "eight", "8", d=-.4); self.go(S, .7, n=1.); self.go(S, 1.2, t1=1., ps=1., rate=LIN); self.heard("a1", "only", d=-.2); self.play(S.to("n", 2.), S.to("ps", 0.), run_time=.6); self.go(S, 1.9, t2=1., rate=LIN); self.go(S, .3, ps=1.)
        self.until(self.T["b1"] - .2); self.go(S, .6, w=1., spread=.42, ps=0.); self.heard("b1", "marks", d=-.1); self.go(S, 1.3, fall=1., red=1.)
        self.until(self.T["c1"] - .2); L = Shot(lean, f=0.); self.swap(S, L, .5); self.heard("c1", "goes"); self.go(L, .8, f=1.); self.heard("c1", "surely"); self.go(L, .7, f=0.)
        self.until(self.T["d1"] - .2); F = Shot(four, on=.25, near=0., slide=0., st=0., sum=0., bar=0., got=5.6, w0=0., errs=0., q=0., res=0.); self.swap(L, F, .5)
        for i, y in enumerate(ROWY): F.say("1", -5.85, y - .15, 46, INK, lambda i=i: np.clip(F["on"] * 4 - i, 0, 1), weight="BOLD"); F.say("1", X1, y - .98, 27, SOFT, lambda i=i: np.clip(F["on"] * 4 - i, 0, 1)); F.say("2", X2, y - .98, 27, SOFT, lambda i=i: np.clip(F["on"] * 4 - i, 0, 1)); F.say(lambda i=i: self.val(F, i), 2.25, y + .22, 42, INK, lambda i=i: np.clip(F["on"] * 4 - i, 0, 1), weight="BOLD")
        F.say(lambda: "?" if F["st"] > .1 and F["got"] < .5 else f"{F['got']:.1f}".replace(".0", ""), 5.45, .02, 88, INK, "sum", weight="BOLD"); F.say("sum", 5.45, 1.5, 34, SOFT, "sum"); F.tag(); F.say("should be 5.6", 5.45, -1.15, 32, SOFT, lambda: F["bar"])
        self.heard("d1", "gets"); self.go(F, 1.6, on=1., sum=1.)
        self.until(self.T["e1"] - .1); self.go(F, .4, bar=1.); self.heard("e1", "become", d=-.5); self.go(F, .8, near=1., got=4.); self.until(self.T["f1"] - 1.0); self.go(F, .6, near=0., got=5.6)
        self.heard("f1", "first", d=-.2); self.go(F, .3, bar=0.); F.set(got=0.); self.go(F, 1.1, st=.45, rate=LIN); self.heard("f1", "hand", d=-.1); self.go(F, 1.5, st=1.0, rate=LIN); self.heard("f1", "goes", n=1, d=-.2); self.go(F, 1.1, st=1.45, rate=LIN); self.heard("f1", "hand", n=1, d=-.1); self.go(F, .7, st=2., rate=LIN)
        self.go(F, 1.4, st=3.0, rate=LIN); self.go(F, .5, st=3.45, rate=LIN); self.until(self.T["g1"] + 2.4); self.go(F, .7, got=6., bar=1.)
        self.heard("h1", "single", d=-.1); self.go(F, .7, st=0.0 + 3.45, errs=1.); self.finish(END, F)
    def val(self, F, i):
        st = F["st"] - i
        if F["near"] > .02: return "1" if F["near"] > .5 else "1.4"
        if F["st"] <= 0 or st < -.2: return "1.4"
        return f"{VALS[i]}" if st < .25 else str(TO[i])
