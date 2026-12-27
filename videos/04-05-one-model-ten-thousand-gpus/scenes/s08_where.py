"""4.5, scene 8: the model is never on one chip. And how many bytes is a number?"""
from kit import *

T = dict(a1=0.5, b1=13.3)
END = 29.8
MUSIC = [(0, .6), (12, .65), (22, .55), (30, .7), (40, .5)]


def ghosts(m, c, v):          # the five slabs come down over the hall and sink into all its chips
    k = v["sink"]; cols = [rgb(s[2]) for s in SLABS]
    def tint(i, j, q): f = (i * 3 + j * 5) % 5; return mix(rgb("#2A3040") * (1 - q) + rgb(HOT) * q, cols[f] * (.55 + .6 * q), float(ease(.55, 1, k)))
    hall(c, m.time, 1, beat=.6 * v["beat"], eye=2.7, near=1.2, tint=tint, H=.9); a = 1 - float(ease(.6, 1, k))
    if a > .01:
        y = 0.
        for s, f in enumerate(FULL): h = f / 14 * 5.4 * mix(1, .25, float(ease(0, .9, k))); w = mix(3.2, 13.6, float(ease(.1, .9, k))); slab(c, -w / 2, mix(-1.9, -3.4, k) + y, w, h, s, a * mix(1, .75, k), .09); y += h


def bar_up(c, x, y, w, h, col, a): rect(c, x - w / 2, y, w, h, col, .85 * a); texture_box(c, x - w / 2, y, w, h, a); stroke(c, [(x - w / 2, y + h), (x + w / 2, y + h)], .05, "#FFFFFF", .8 * a)
def texture_box(c, x, y, w, h, a): c.save(); c.rectangle(x, y, w, h); c.clip(); texture(c, .25 * a, .09); c.restore()


def bits(m, c, v):
    hoop(c, 0, 0, 3.35, 10000, m.time, .75, 1., squash=1.); n = 16; r = .60
    for i in range(n):
        f = v["half"]; lost = float(ease(0, 1, (f - 0) * 1)) if i >= 8 else float(ease(0, 1, v["half2"])) if i >= 4 else 0.; x = (i % 8 - 3.5) * .68; y = (.42 if i < 8 else -.32) - 1.1 * lost * 0; on = np.sin(i * 7.7 + np.floor(m.time * 1.2) * 2.3) > 0; a = 1 - .88 * lost; ink(c, "#76809A", .55 * a); rounded(c, x - r / 2, y - r / 2, r, r, .08); c.fill_preserve(); ink(c, "#D5DAE6", a); c.set_line_width(.035); c.stroke(); disc(c, x, y, .13, HOT, a * (1 if on else .18)); on and glow(c, x, y, .36, HOT, .4 * a)
    lev = 1 - .5 * v["half"] - .25 * v["half2"]
    for x, on, col in ((-5.35, v["mem"], "#AEB6C8"), (5.35, v["sec"], "#C4965C")):          # what the bytes decide: the memory, and the time on the wire
        if on > .01:
            glass(c, x, -1.75, 1.7, 3.9, on, lit=.3); H = 3.9 * .94 * lev * on; bar_up(c, x, -1.75, 1.6, H, col, on)
            y = -1.75 + H * ((m.time * .3) % 1); stroke(c, [(x - .75, y), (x + .75, y)], .05, HOT, .6 * on * (1 - (m.time * .3) % 1)); pane(c, x, -1.75, 1.7, 3.9, on)
    if v["two"] > 0:
        f = v["two"]; X = mix(-3.0, 3.0, f); glow(c, X, .05, 1.3, HOT, .8 * np.sin(np.pi * f))
    for k in range(3): t = np.pi / 2 - (m.time * .55 * 1 + k * 2 * np.pi / 3); X, Y = 3.35 * np.cos(t), 3.35 * np.sin(t); tray(c, X, Y, mix(.95, .5, min(1, v["half"])) * mix(1, .6, v["half2"]), .55, k % 4, 1, 0, .7)


class Where(VoiceScene):
    T, sid = T, "s08_where"
    def construct(self):
        S = Shot(ghosts, sink=0., beat=0.); self.show(S); self.go(S, .5, a=1.); self.on("a1", "never", 0, -.2); self.go(S, 3.2, sink=1.); self.on("a1", "borrows"); self.go(S, 1., beat=1.)
        B = Shot(bits, half=0., half2=0., mem=0., sec=0., two=0.); step = lambda: int(B["half"] > .5) + int(B["half2"] > .5); B.say("memory", -5.35, 2.65, 36, INK, "mem"); B.say(lambda: ["140 GB", "70 GB", "35 GB"][step()], -5.35, -2.4, 40, INK, "mem", weight="BOLD"); B.say("on the wire", 5.35, 2.65, 36, INK, "sec"); B.say(lambda: ["5.6 s", "2.8 s", "1.4 s"][step()], 5.35, -2.4, 40, INK, "sec", weight="BOLD"); B.say("one number", 0, 1.35, 34, SOFT); B.say(lambda: ["2 bytes", "1 byte", "half a byte"][int(B["half"] > .5) + int(B["half2"] > .5)], 0, -1.55, 54, INK, weight="BOLD"); B.say("?", 0, -2.6, 70, GOLD, "half", weight="BOLD")
        self.until(self.T["b1"] - .1); self.swap(S, B, .7); self.on("b1", "memory", 0, -.2); self.go(B, .7, mem=1.); self.on("b1", "seconds", 0, -.2); self.go(B, .7, sec=1.); self.on("b1", "two", 0, -.2); self.go(B, 1., two=1.); B.set(two=0.); self.on("b1", "one", 0, -.1); self.go(B, .5, half=1.); self.on("b1", "half", 0, -.1); self.go(B, .5, half2=1.); self.until(self.T["b1"] + 13.1)
        H = Shot(lambda m, c, v: hoop(c, 0, 0, 3.6, 10000, m.time, .5, 1., squash=1.)); H.say("Next", 0, 1.15, 40, SOFT); H.say("How Far Can You", 0, .2, 52, INK, weight="BOLD"); H.say("Round a Model?", 0, -.62, 52, INK, weight="BOLD"); self.swap(B, H, .6); self.finish(END, H)
