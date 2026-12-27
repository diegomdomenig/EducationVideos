"""4.5, scene 7: two more cuts, a hall with sixteen thousand chips, and what happens when it breaks."""
import sys
from kit import *
sys.path.insert(0, str(HERE.parents[1] / "02-01-the-whole-machine" / "scenes")); import machine as mc

T = dict(a1=0.5, b1=12.9, c1=23.8, d1=36.7, e1=46.3, f1=54.0, g1=66.2)
END = 77.4
MUSIC = [(0, .5), (22, .55), (26, .7), (46, .6), (48, .15), (56, .4), (68, .55), (90, .5)]


CUTS = (-1.87, .48, 2.25)          # between the columns of the building


class Cut(mc.Machine):
    """The building of 2.1, parted by a blade: vert into four strips, horiz between blocks 2 and 3 of the picture. Gaps in frame units."""
    def __init__(self, **k): super().__init__(**k); self.v |= {q: ValueTracker(0.) for q in ("vert", "horiz", "wait")}
    def fresh(self, dt=0.):
        super().fresh(dt)
        if "vert" not in self.v: return self
        a = self.pixel_array; H, W = a.shape[:2]; u = H / 8; g = int(round(self["vert"] * u)); h = int(round(self["horiz"] * u)); night = np.array([18, 20, 28, 255], np.uint8)
        if g > 0:
            out = np.empty_like(a); out[:] = night; E = [0] + [int(W / 2 + q * u) for q in CUTS] + [W]
            for k in range(4):
                s = int((k - 1.5) * g); x0, x1 = E[k] + s, E[k + 1] + s; c0, c1 = max(0, -x0), max(0, x1 - W); out[:, x0 + c0:x1 - c1] = a[:, E[k] + c0:E[k + 1] - c1]
            a = out
        if h > 0:
            y = int(H / 2 - (mc.floor(6) - .3 - self["cam"]) * self["zoom"] * u); out = np.empty_like(a); t = h // 2; out[:y - t] = a[t:y]; out[y + h - t:] = a[y:H - (h - t)]; out[y - t:y + h - t] = a[y]; a = out
        if self["wait"] > .01: y = int(H / 2 - self["horiz"] * u / 2); a = a.copy(); a[:y] = (a[:y] * (1 - .62 * self["wait"]) + night * .62 * self["wait"]).astype(np.uint8)
        self.pixel_array = a; return self


def over(m, c, v):          # the blade, the sparks, the batches
    k = v["blade"]
    if 0 < k < 1: [(stroke(c, [(x, 4.2 - 8.4 * max(0, k * 1.3 - .3)), (x, 4.2 - 8.4 * min(1, k * 1.3))], w, HOT, o)) for x in CUTS for w, o in ((.3, .2), (.07, 1))]
    k = v["blade2"]
    if 0 < k < 1: [stroke(c, [(-7.2 + 14.4 * max(0, k * 1.3 - .3), 0), (-7.2 + 14.4 * min(1, k * 1.3), 0)], w, HOT, o) for w, o in ((.3, .2), (.07, 1))]
    if v["spark"] > .01:
        r = np.random.default_rng(int(m.time * 9))
        for x in [q + (i - 1) * .62 for i, q in enumerate(CUTS)]:
            for j in range(9):
                y = -3.4 + j * .85; f = (m.time * 1.6 + j * .37) % 1; s = 1 if j % 2 else -1; q = x + s * (.42 - .84 * f) ; disc(c, q, y, .07, HOT, v["spark"] * np.sin(np.pi * f)); glow(c, q, y, .34, HOT, .7 * v["spark"] * np.sin(np.pi * f)); stroke(c, [(x - .32, y), (x + .32, y)], .02, HOT, .4 * v["spark"])
    if v["batch"] > 0:
        for j in range(9):
            y = -4.6 + (v["batch"] * 12 - j * 1.25)
            if -4.5 < y < 4.4: glow(c, 0, y + .2, 3.4, HOT, .16); [rect(c, -3.9 + .985 * i, y, .86, .42, PAPER, .96) for i in range(8)]


def pillar(c, x, y, w, h, t, a=1., beat=0., bad=False, dark=0., saved=0.):
    """One tower: sixteen boxes of eight chips."""
    rect(c, x - w / 2, y, w, h, "#2B3142", a); n = 16
    for k in range(n):
        g = (.35 + .65 * max(0, np.sin(t * 5 - k * .42)) * beat) * (1 - .8 * dark); hot = bad and k == 9; rect(c, x - w * .42, y + (k + .18) * h / n, w * .84, h / n * .64, WRONG if hot else HOT, a * (1 if hot else g))


def build(m, c, v):          # eight chips, sixteen boxes, 128 towers
    s = v["st"]
    if s < 1.6:
        k = float(ease(.3, .95, s)); S = mix(2.35, .36, k); a = 1 - float(ease(1.35, 1.6, s))
        for b in range(16 if s > .9 else 1):
            y = mix(0, -3.05 + b * .405, k) + (0 if b == 0 else 0); on = 1 if b == 0 else float(ease(b / 16 * .8, b / 16 * .8 + .2, (s - .9) / .45)); 
            for i in range(8):
                x = mix((i % 4 - 1.5) * 2.85, (i - 3.5) * .42, k); yy = mix((.5 - i // 4) * 2.85, y, k); body(c, x, yy, S, a * on, .4 + .3 * np.sin(m.time * 4 + i + b))
    a = 1 - float(ease(0, .25, s))
    if a > .01:          # what the eight chips swap
        for j in range(20):
            f = m.time * .9 + j * .37; r = np.random.default_rng(int(f) * 31 + j); i = int(r.integers(8)); o = [q for q in range(8) if (abs(q % 4 - i % 4) + abs(q // 4 - i // 4)) == 1]; q = int(r.choice(o)); f = float(ease(0, 1, f % 1)); x, y = [mix(p, w, f) for p, w in zip(((i % 4 - 1.5) * 2.85, (.5 - i // 4) * 2.85), ((q % 4 - 1.5) * 2.85, (.5 - q // 4) * 2.85))]; g = a * np.sin(np.pi * f); disc(c, x, y, .08, HOT, g); glow(c, x, y, .45, HOT, .8 * g)
    if s > 1.3: towers(m, c, v, float(ease(1.3, 1.6, s)), float(ease(1.7, 2.8, s)))


def store(c, m, v):          # the disk in the middle, and a piece from every tower on its way there or back
    a = v["disk"]; q = v["save"]; X, Y, r, e = 0, -.75, 1.05, .30
    for k in range(3):
        y = Y + k * .34; ink(c, "#2B3142", a); c.save(); c.translate(X, y); c.scale(1, e); c.arc(0, 0, r, 0, 7); c.restore(); c.fill(); rect(c, X - r, y, 2 * r, .26, "#2B3142", a)
        c.save(); c.translate(X, y + .26); c.scale(1, e); c.arc(0, 0, r, 0, 7); c.restore(); ink(c, "#4A5268", a); c.fill_preserve(); c.set_line_width(.03); ink(c, HOT, a * (.35 + .65 * min(1, 1.2 * q))); c.stroke()
    glow(c, X, Y + .4, 2.0, HOT, .35 * a * q)
    if 0 < q < 1:
        for i in range(128):
            f = float(ease(0, 1, np.clip(q * 1.5 - .5 * ((i * 37) % 128) / 128, 0, 1))); x, y = ringpos(i); x, y = mix(x, 0, f), mix(y - .75, Y + .6, f) + .9 * np.sin(np.pi * f); b = a * float(np.sin(np.pi * np.clip(f, .0, 1)) ** .5) if 0 < f < 1 else 0
            if b > .01: rect(c, x - .11, y - .06, .22, .13, PAPER, b)


def ringpos(i): t = np.pi / 2 - 2 * np.pi * (i + .5) / 128; return 6.0 * np.cos(t), 1.75 * np.sin(t)
def towers(m, c, v, a=1., grow=1.):
    beat = v["beat"]; dark = v["dark"]; T_ = m.time * (1 - dark) if dark > .5 else m.time; o = sorted(range(128), key=lambda i: -ringpos(i)[1])
    if v["link"] > .01: ink(c, HOT, .5 * v["link"] * (1 - dark)); c.set_line_width(.05); c.save(); c.translate(0, -.75); c.scale(1, 1.75 / 6); c.arc(0, 0, 6.0, 0, 7); c.restore(); c.stroke()
    for i in o:
        x, y = ringpos(i); d = 1.15 - .22 * y / 1.75; e = float(ease(0, .25, grow * 1.25 - (i / 128))) if i != 64 else 1.; g = 1. if i != 64 else grow
        if e < .01: continue
        if i == 64: X, Y, W, H = mix(0, x, g), mix(-3.2, y - .75 - .45 * d, g), mix(3.5, .235 * d, g), mix(6.5, 1.5 * d, g)
        else: X, Y, W, H = x, y - .75 - .45 * d, .235 * d, 1.5 * d
        pillar(c, X, Y, W, H, m.time + i * .05, a * e * (.45 + .55 * (1 - (y + 1.75) / 3.5 * .5)), beat, i == 57 and v["bad"] > .5, dark)
    if v["disk"] > .01: store(c, m, v)
    if v["bad"] > .5: x, y = ringpos(57); glow(c, x, y - .2, 1.4, WRONG, .5 + .2 * np.sin(m.time * 6)); 


def shorter(m, c, v):
    k = v["cut"]; x0 = -6.2; w = 12.4; h = 1.2; y = 1.2; c.save(); c.rectangle(x0, y - h / 2, w * v["w"], h); c.clip(); g = cairo.LinearGradient(0, y + h / 2, 0, y - h / 2); g.add_color_stop_rgba(0, *rgb("#D5DAE6"), 1); g.add_color_stop_rgba(1, *rgb("#8A92A8"), 1); c.set_source(g); c.paint(); texture(c, .4, .09); c.restore()
    if k > 0: n = 128; [stroke(c, [(x0 + w * i / n, y - h / 2), (x0 + w * i / n, y + h / 2)], .02, BG, k) for i in range(1, n)]
    d = v["drop"]
    if d > 0: X = mix(x0, -.05, d); Y = mix(y, -1.7, d); glow(c, X, Y, 1.2, HOT, .7 * d); rect(c, X, Y - h / 2, w / 128, h, "#FFFFFF", 1)


R7 = np.random.default_rng(419); DAYS = np.sort(R7.uniform(0, 54, 419)); HARD = R7.permutation(419) < 328
def days(m, c, v):
    x = lambda d: -6.3 + 12.6 * d / 54; t = v["day"]; [rect(c, x(k) + .015, -1.2, 12.6 / 54 - .03, 2.4, "#232836" if k < t else "#191C27", 1) for k in range(54)]
    for d, q in zip(DAYS, HARD):
        if d < t: r = (d * 7919) % 1; y = -1.12 + 2.05 * r; f = float(ease(0, 1.2, t - d)); s = v["split"]; a = 1 - (.0 if q else .72 * s); disc(c, x(d), y + .0, .05 + .09 * (1 - f), WRONG, a); f < 1 and glow(c, x(d), y, .6 * (1 - f) + .1, WRONG, .6 * (1 - f))
    if 0 < t < 54: stroke(c, [(x(t), -1.35), (x(t), 1.35)], .05, HOT)
    s = v["split"]
    if s > .01: rect(c, -6.3, -2.55, 12.6, .3, "#2A3040", s); bar(c, -6.3, -2.4, 12.6 * .78 * s, .3, WRONG)


def back(m, c, v):          # the circle with its saves, and the share of useful time
    towers(m, c, v)
    if v["use"] > .01: rect(c, -5.0, 2.32, 10.0, .42, "#5C2430", v["use"]); bar(c, -5.0, 2.53, 9.0 * v["use"], .42, HOT)


class Hall(VoiceScene):
    T, sid = T, "s07_hall"
    def construct(self):
        M = Cut(cam=mc.floor(6) - .3, zoom=.62, foot=-9., top=99., gold=0., others=0., attx=.35, mlpx=.35, beadx=.3); O = Shot(over, a=1., blade=0., blade2=0., spark=0., batch=0., lab=0., lab2=0.)
        def note(s, on): t = words(s, 34, INK, "SEMIBOLD"); y = 3.3; r = RoundedRectangle(width=t.width + .7, height=.75, corner_radius=.14, stroke_width=0, fill_color=PANEL, fill_opacity=.92); return VGroup(r, t).move_to([0, y, 0]).set_z_index(22)
        d = Rectangle(width=14.4, height=8.2, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(30); self.add(M); self.show(O); self.add(d); self.play(FadeOut(d), run_time=.5)
        n1 = note("cut every table into strips", 0); n2 = note("same box, fast wires", 0); n3 = note("cut between the floors", 0); n4 = note("small batches, one behind the other", 0)
        self.on("a1", "cut", 1); self.go(O, .8, blade=1.); self.play(M.to("vert", .62), FadeIn(n1), run_time=.8); self.on("a1", "swap", 0, -.3); self.go(O, .5, spark=1.); self.on("a1", "box", 0, -.3); self.play(FadeOut(n1), FadeIn(n2), run_time=.4)
        self.until(self.T["b1"] - .35); self.play(M.to("vert", 0.), O.to("spark", 0.), FadeOut(n2), run_time=.6); self.on("b1", "cut", 0, -.1); self.go(O, .7, blade2=1.); self.play(M.to("horiz", 1.5), FadeIn(n3), run_time=.8); self.on("b1", "upper", 0, -.1); self.play(M.to("wait", 1.), FadeOut(n3), run_time=.5); self.on("b1", "lower", 0, -.2)
        self.play(O.to("batch", .42), run_time=self.left("b1", "so", 0, .2), rate_func=LIN); self.play(O.to("batch", .55), M.to("wait", 0.), FadeIn(n4), run_time=.7, rate_func=LIN); self.play(O.to("batch", 1.25), run_time=max(1., self.T["c1"] - .4 - self.renderer.time), rate_func=LIN)
        base = dict(beat=1., dark=0., bad=0., save=0., link=0., disk=0.); B = Shot(build, st=0., **base); on = lambda a, b: (lambda: ease(a, a + .15, B["st"]) * (1 - ease(b, b + .15, B["st"]))); B.say("8 chips in a box", 0, -3.55, 40, INK, on(-1, .6)); B.say("× 16 boxes", 4.6, .1, 48, INK, on(1.4, 1.75), weight="BOLD"); B.say("8 chips", -4.6, .1, 48, INK, on(1.4, 1.75), weight="BOLD"); B.say("× 128 towers", 0, 3.0, 54, INK, on(2.6, 9), weight="BOLD"); B.say("8 × 16 × 128 = 16,384 chips", 0, -.12, 34, INK, on(2.9, 9)); B.cite("Llama Team 2024, Table 4")
        self.until(self.T["c1"] - .1); self.show(B); self.add(d); d.set_opacity(0); self.play(d.animate.set_opacity(1), run_time=.25); self.remove(M, n4); self.drop(O); B.set(a=1.); self.play(d.animate.set_opacity(0), run_time=.25); self.remove(d)
        self.on("c1", "16", 0, -.3); self.go(B, 1.5, st=1.6); self.on("c1", "128", 0, -.3); self.go(B, 2.3, st=3.05); self.go(B, .5, link=1.)
        L = Shot(shorter, w=0., cut=0., drop=0.); L.say("the list for the whole model", 0, 2.3, 34, INK, lambda: ease(.4, 1, L["w"])); L.say("the list for one of 128 slices", 0, -3.05, 34, INK, lambda: ease(.6, 1, L["drop"])); L.say("128 times shorter", 3.2, -1.85, 40, INK, lambda: ease(.8, 1, L["drop"]), weight="BOLD")
        self.on("d1", "because", 0, -.1); self.swap(B, L, .6); self.go(L, .9, w=1.); self.on("d1", "hundredth", 0, -.3); self.go(L, .7, cut=1.); self.on("d1", "list"); self.go(L, 1.1, drop=1.)
        E = Shot(back, use=0., **(base | dict(link=1.))); E.say("more than 90% useful time", 0, 3.1, 36, INK, "use"); E.cite("Llama Team 2024, section 3.3.4"); self.until(self.T["e1"] - .9); self.swap(L, E, .7); self.on("e1", "breaks", 0, 0); E.set(bad=1.); self.go(E, .9, dark=1., beat=0., link=0.)
        Y = Shot(days, day=0., split=0.); Y.say(lambda: f"{int(np.searchsorted(DAYS, Y['day']))}", -4.6, 2.05, 90, WRONG, weight="BOLD"); Y.say("unexpected stops of the whole job", 1.55, 2.2, 38, INK); Y.say("day 1", -6.3, -1.75, 26, SOFT, edge=1); Y.say("day 54", 6.3, -1.75, 26, SOFT, edge=-1); Y.say("more than 3 in 4: hardware, confirmed or suspected", 0, -3.1, 32, INK, "split"); Y.cite("Llama Team 2024, section 3.3.4"); Y.tag("days: illustration")
        self.until(self.T["f1"] - .15); self.swap(E, Y, .6); self.go(Y, self.left("f1", "once", 0, .2), day=54., rate=LIN); self.on("f1", "three", 1, -.3); self.go(Y, 1.3, split=1., day=55.5)
        E.set(bad=0., dark=0., beat=1., link=1.); self.until(self.T["g1"] - .15); E.set(disk=1.); self.swap(Y, E, .6); self.on("g1", "save", 0, -.2); self.go(E, 1.5, save=1., rate=LIN); self.on("g1", "breaks", 0, -.1); E.set(bad=1.); self.go(E, .4, dark=1., beat=0., link=0.); self.on("g1", "back", 0, -.1); self.go(E, 1.1, save=0., rate=LIN); E.set(bad=0.); self.go(E, .4, dark=0., beat=1., link=1.); self.on("g1", "more"); self.go(E, 1., use=1., disk=0.); self.finish(END, E)
