"""4.5, scene 5: stop the ring halfway, and most of every memory is spare."""
from kit import *

T = dict(a1=0.4, b1=14.8, c1=25.8, d1=37.9, e1=49.9, f1=58.9, f2=69.4, g1=76.8)
END = 89.5
MUSIC = [(0, .5), (12, .6), (18, .35), (26, .7), (50, .55), (74, .6), (84, .75), (100, .5)]
X4 = [-5.1, -1.7, 1.7, 5.1]


def store(m, c, v):          # four chips (or thousands) that all store the same
    z = v["zz"]; p = 3.4 * z; s = 3.0 * z; n = int(np.ceil(7.6 / p)) + 1; far = z < .3; d = 1 - v["drain"]; keep = lambda i: (None, (i, 4, .12 + .88 * d if v["own"] > 0 else 1), (i, 4, d), (i, 4, d), (i, 4, d))
    for j in range(-int(np.ceil(4.6 / p)) - 1, int(np.ceil(4.6 / p)) + 2):
        for i in range(-n, n):
            x, y = (i + .5) * p, .15 + j * p
            if abs(x) > 7.2 + s / 2 or abs(y) > 4 + s / 2: continue
            a = 1. if j == 0 and -2 <= i < 2 else float(ease(1, .8, z))
            if a < .01: continue
            if far:
                rect(c, x - s * .4, y - s * .4, s * .8, s * .8, "#2B3142", a); h = 0
                for k, f in enumerate(COPY): rect(c, x - s * .3, y - s * .33 + h * s * .72, s * .6, f * s * .72, rgb(SLABS[k][2]) * 1.0, a); h += f
            else: chip(c, x, y, s, COPY, a, hot=.2, keep=keep((i + 3) % 4) if v["own"] > 0 else None, cell=.07 * z)
    if v["lens"] > .01:
        for q in range(4):
            y = mix(-.95, 1.05, (m.time * .35 + 0) % 1); x = X4[q]; stroke(c, [(x - 1.05, y), (x + 1.05, y)], .10, HOT, .28 * v["lens"]); stroke(c, [(x - 1.05, y), (x + 1.05, y)], .03, HOT, .9 * v["lens"])
    if v["own"] > .01:
        for q in range(4): w = .74 * 3 * .9 / 4; x = X4[q] - 2 * w + (q + 1) % 4 * w; ink(c, GOLD, v["own"]); c.set_line_width(.06); c.rectangle(x, .15 - 1.14, w, .92 * 2.28); c.stroke(); glow(c, x + w / 2, .15, 1.1, GOLD, (.14 + .08 * np.sin(m.time * 3)) * v["own"]); y = .15 - 1.05 + 2.1 * ((m.time * .45 + .13 * q) % 1) ** .8; stroke(c, [(x + .05, y), (x + w - .05, y)], .22, HOT, .25 * v["own"]); stroke(c, [(x + .05, y), (x + w - .05, y)], .05, HOT, .9 * v["own"])


def zero(m, c, v):          # the paper, and the bill per weight as it shrinks
    q = v["pg"]; x, y = -3.3, -.05 - .6 * (1 - q); page(c, x, y, 6.0, 6.7, q); rect(c, x - 2.62, y + 2.13, 1.12 * v["mark"], .55, GOLD, .75 * q); print_lines(c, x - 2.55, y - .95, 5.1, 12, q, .19, 5)
    k = v["left"]; H = 5.2; B = [2, 2 * (k if k < 1 else 1), 0, 0, 0]; k2 = v["left"]; adam = float(np.clip(k2 - 1, 0, 1)); blame = float(np.clip(k2, 0, 1)); L = [2 / 16, 2 / 16 * blame, .25 * adam, .25 * adam, .25 * adam]; tank(c, 3.0, -2.75, 2.7, H, [f * .96 for f in L], 1, .3); rect(c, 1.6, 0, 0, 0, BG)


FL = 6
def borrow(m, c, v):          # a floor at a time
    f = v["fl"]; X, Y, S = 1.9, -.05, 6.0; body(c, X, Y, S, 1, .35); w, h = .80 * S, .84 * S; x0, y0 = X - w / 2, Y - h / 2; glass(c, X, y0, w, h, 1, lit=.3); H = h / FL
    for i in range(1, 4): x, y = (-5.2, 4.2 - 2.15 * i); body(c, x, y, 1.75, 1, .5); [rect(c, x - .55, y - .60 + .2 * k, 1.1, .16, TRAY[i], .85) for k in range(FL)]
    cur = f - np.floor(f); k = int(np.floor(f)); down = v["down"]
    for j in range(FL):
        y = y0 + j * H + .07; tray_w = w / 4 - .08
        for i in range(4):
            x = x0 + .04 + i * w / 4; ink(c, "#8A92A8", .25); c.set_line_width(.02); c.rectangle(x, y, tray_w, H - .14); c.stroke()
            on = 1. if i == 0 else 0.; px, py, sc = x, y, 1.
            if i and j == k and 0 < f < FL:
                e = float(ease(.05 * i, .25 + .06 * i, cur)); g = float(ease(.72, .98, cur)); on = min(1, 4 * e) * (1 - g); px = mix(-5.2 - .4, x, e); py = mix(4.0 - 2.15 * i, y, e) + .12 * g
            if on > .01: c.save(); c.rectangle(px, py, tray_w, H - .14); c.clip(); ink(c, rgb(TRAY[i]) * .62, on); c.paint(); texture(c, .3 * on, .09, i); c.restore(); stroke(c, [(px, py + H - .14), (px + tray_w, py + H - .14)], .03, TRAY[i], on)
        if j == k and 0 < f < FL and .42 < cur < .8: glow(c, X, y + H / 2, 2.6, HOT, .45 * np.sin(np.pi * (cur - .42) / .38)); rect(c, X - .35, y + .1, .7, H - .34, PAPER, 1); print_lines(c, X - .26, y + H - .36, .5, 3, 1, .11, j)


def laps(m, c, v):
    for r, (y, n) in enumerate(((1.55, 2), (-1.35, 3))):
        hoop(c, -5.0, y, 1.0, 12, m.time * (1 + .4 * r), min(1, 2 * v["n"]) if r == 0 else min(1, max(0, v["n"] - 2) * 2), .8)
        for k in range(n):
            q = float(np.clip(v["n"] - k - 2 * r, 0, 1)); new = r == 1 and k < 2; bar(c, -3.35 + k * 3.25, y, 3.15 * q, .95, ("#E3D3AE" if r == 0 and k == 1 or new else "#D5DAE6"))


def spread(m, c, v):          # the terabyte cut into 32 and sunk into 32 tanks
    k = v["sink"]; TW, TH = 1.12, 1.45
    for i in range(32):
        r, q = divmod(i, 8); tx, ty = -5.72 + q * 1.634, 2.0 - r * 1.72; a = v["tanks"]; e = float(ease(0, 1, k * 1.7 - .7 * ((i * 7) % 32) / 32)); glass(c, tx, ty - TH / 2 + .1, TW, TH, a, lit=.2)
        sw = 2.4 / 32; sx, sy = -1.2 + i * (sw + .06 * v["cut"]) - 31 * .03 * v["cut"], -3.5; w = mix(sw, TW * .9, e); H = mix(7., 1120 / 32 / 80 * TH, e); x = mix(sx, tx - w / 2, e); y = mix(sy, ty - TH / 2 + .1, e); f = 0
        for s, (_, b, _) in enumerate(SLABS): slab(c, x, y + f * H, w, b / 16 * H, s, 1, .06); f += b / 16
        if v["pg"] > .01: pages(c, tx, ty + .02 + .05, 6 * v["pg"], .62, 1, .075, on=(m.time * 5 + i) % 6)
        if a > .01: pane(c, tx, ty - TH / 2 + .1, TW, TH, a, lw=.028)
    if v["net"] > .01:
        r = np.random.default_rng(6); P = r.integers(0, 32, (70, 2)); ph = r.uniform(0, 1, 70)
        for (i, j), h in zip(P, ph):
            f = (m.time * .45 + h) % 1; a, b = [np.array((-5.72 + q % 8 * 1.634, 1.7 - q // 8 * 1.72)) for q in (i, j)]; x, y = mix(a, b, float(ease(0, 1, f))); glow(c, x, y, .22, HOT, .8 * np.sin(np.pi * f) * v["net"]); disc(c, x, y, .05, HOT, np.sin(np.pi * f) * v["net"])


class Halfway(VoiceScene):
    T, sid = T, "s05_halfway"
    def construct(self):
        S = Shot(store, zz=1., lens=0., own=0., drain=0., many=0., one=0.); [S.say("ABCD"[q], X4[q], -2.1, 34, SOFT, lambda: ease(.8, 1, S["zz"])) for q in range(4)]; S.say("four times the same", 0, 2.85, 42, INK, lambda: S["lens"] * ease(.8, 1, S["zz"])); S.say("one finished quarter each", 0, 2.85, 42, GOLD, "own"); S.say("never looked at", 0, -3.15, 36, SOFT, "one");
        self.show(S); self.go(S, .5, a=1.); self.on("a1", "memories"); self.go(S, .5, lens=1.); self.on("a1", "10", 0, -.2); self.play(S.to("zz", .075), S.to("lens", 0.), run_time=2.6)
        R = Ring(None, gap=1., track=1., hc=0., nw=0., sm=0., gb=0.); R.say("halfway", 0, .1, 54, INK, "hc", weight="BOLD");
        R.v["q"] = ValueTracker(0.); R.say("?", 0, -1.0, 90, GOLD, "q", weight="BOLD"); R.say("second lap:", 0, .4, 38, SOFT, "nw"); R.say("new weights", 0, -.15, 44, INK, "nw", weight="BOLD"); R.say("still 280 GB", 0, -.15, 44, INK, "gb", weight="BOLD"); R.say("sent by each chip", 0, -.65, 28, SOFT, "gb")
        self.until(self.T["b1"] - .1); self.swap(S, R, .6); [self.go(R, .62, h=float(k), rate=LIN) for k in (1, 2, 3)]; self.go(R, .5, stale=1., hc=1.); self.on("b1", "anything"); self.go(R, .4, q=1.)
        self.until(self.T["c1"] - .4); S.set(zz=1., lens=0.); self.swap(R, S, .6); self.on("c1", "own"); self.go(S, .7, own=1.); self.on("c1", "never"); self.go(S, .4, one=1.); self.on("c1", "why", 0, 0); self.go(S, 1.9, drain=1.)
        R.set(q=0., hc=0., nums=0.); self.on("d1", "comes", 0, .2); self.swap(S, R, .6); self.on("d1", "weights", 0, -.5); self.go(R, .4, nw=1.); [self.go(R, .85, h=float(k), rate=LIN) for k in (4, 5, 6)]; self.on("d1", "costs"); self.go(R, .3, nw=0.); self.go(R, .4, gb=1.)
        P = Shot(zero, pg=0., mark=0., left=2.); 
        for k, (s, z) in enumerate((("ZeRO: Memory Optimizations", 26), ("Toward Training Trillion", 26), ("Parameter Models", 26))): P.say(s, -5.85, 2.18 - .58 * k, z, PENCIL, "pg", 1, weight="BOLD")
        P.say("Rajbhandari, Rasley,", -5.85, .42, 21, PENCIL, "pg", 1); P.say("Ruwase, He · Microsoft", -5.85, .1, 21, PENCIL, "pg", 1); P.say(lambda: ["2 bytes", "4 bytes", "16 bytes"][int(round(float(P["left"])))], 5.75, .1, 40, INK, lambda: float(abs(P["left"] - round(float(P["left"]))) < .02), weight="BOLD"); P.say("per weight", 5.75, -.45, 28, SOFT); P.say("in every chip", 5.75, -.85, 28, SOFT); P.cite("Rajbhandari et al. 2019"); P.tag("with many chips")
        self.until(self.T["e1"] - .1); self.swap(R, P, .6); self.go(P, .5, pg=1.); self.on("e1", "zero"); self.go(P, .7, mark=1.); self.on("e1", "ring", 0, 0); self.go(P, 1.1, left=1.); self.on("e1", "went", 0, -.3); self.go(P, .8, left=0.)
        F = Shot(borrow, fl=0., down=0.); F.say("one floor", 5.9, 3.0, 30, SOFT); F.say("at a time", 5.9, 2.6, 30, SOFT); F.say("the others", -5.2, 3.3, 30, SOFT)
        self.until(self.T["f1"] - .1); self.swap(P, F, .6); self.on("f1", "slices", 0, 0); self.go(F, self.left("f1", "forgets", 0, .9), fl=4., rate=LIN)
        self.play(F.to("fl", 6.), run_time=max(.8, self.T["f2"] - .1 - self.renderer.time), rate_func=LIN)
        L = Shot(laps, n=0.); [L.say(s, x, y, 28, "#1A1E2A", lambda k=k: ease(k + .6, k + 1, L["n"]), z=26) for k, (s, x, y) in enumerate((("blame", -1.78, 1.45), ("new weights", 1.47, 1.45), ("weights, up", -1.78, -1.45), ("weights, down", 1.47, -1.45), ("blame", 4.72, -1.45)))]
        L.say("before: 280 GB", -3.35, 2.35, 34, INK, lambda: ease(0, .5, L["n"]), 1); L.say("now: 420 GB", -3.35, -.55, 34, INK, lambda: ease(2, 2.5, L["n"]), 1); L.say("one bar is one lap of the ring", 0, -3.0, 28, SOFT)
        self.until(self.T["f2"] + .1); self.swap(F, L, .5); self.go(L, .6, n=2.); self.on("f2", "up", 0, -.4); self.go(L, .7, n=3.); self.on("f2", "down", 0, -.4); self.go(L, .7, n=4.); self.on("f2", "three"); self.go(L, .7, n=5.)
        D = Shot(spread, cut=0., sink=0., tanks=0., pg=0., net=0.); D.say("1,120 GB", 4.2, .2, 60, INK, lambda: 1 - ease(0, .2, D["cut"]), weight="BOLD"); D.say("32 chips, 35 GB each", 0, 3.3, 42, INK, lambda: ease(.85, 1, D["sink"]))
        self.until(self.T["g1"] - .1); self.swap(L, D, .6); self.on("g1", "32", 0, -.9); self.go(D, .7, cut=1.); self.play(D.to("tanks", 1.), D.to("sink", 1.), run_time=2.2); self.on("g1", "room"); self.go(D, 1., pg=1.); self.on("g1", "have", 0, 0); self.go(D, 1., net=1.); self.finish(END, D)
