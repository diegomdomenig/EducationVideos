"""4.5, scene 4: the ring."""
from kit import *

T = dict(a1=0.4, b1=10.6, b2=19.4, c1=23.9, d1=33.7, e1=43.1, f1=56.5, g1=69.7, h1=80.7, i1=89.5)
END = 102.7
MUSIC = [(0, .5), (10, .55), (22, .6), (34, .75), (46, .6), (58, .3), (62, .7), (76, .6), (100, .5), (120, .5)]


def tally(m, c, v):          # what chip A has sent, laid end to end against whole lists
    a = v["tal"]
    if a < .01: return
    x0, w = -1.95, .62; [stroke(c, [(x0 + k * 4 * w, -.62), (x0 + k * 4 * w, .30)], .035, "#8A92A8", a) for k in (0, 1)]; stroke(c, [(x0, .24), (x0 + 4 * w, .24)], .035, "#8A92A8", a)
    for k in range(6):
        q = float(np.clip(v["sent"] - k, 0, 1)); e = float(ease(0, 1, q)); tray(c, mix(-2.4, x0 + (k + .5) * w, e), mix(1.6, -.25, e), w * .94, .62, (0 - k) % 4, a * min(1, q * 3), 0)


LADDER = np.array([4, 5, 6, 7, 8, 10, 12, 14, 16, 20, 24, 28, 32, 40, 50, 60, 80, 100, 130, 160, 200, 250, 320, 400, 500, 650, 800, 1000, 1300, 1600, 2000, 2500, 3200, 4000, 5000, 6500, 8000, 10000])
def rung(ln): return int(LADDER[np.abs(np.log(LADDER) - ln).argmin()])          # the counters move in round steps


def big(m, c, v):          # n chips, and the bar that never gets to two
    n = np.exp(v["ln"]); hoop(c, -3.55, 0, 2.75, n, m.time, 1., 1.); n = rung(v["ln"]); x0, u = .75, 2.7; y = -.55; full = 2 * (n - 1) / n; k = 2 * (n - 1)
    rect(c, x0, y - .45, 2 * u, .9, "#232836", .9); [stroke(c, [(x0 + i * u, y - .7), (x0 + i * u, y + .7)], .05 if i < 2 else .08, "#8A92A8" if i < 2 else INK, 1) for i in range(3)]
    if n < 60:
        w = full * u / k; [tray(c, x0 + (i + .5) * w, y, w * .92, .78, i % 4, 1.) for i in range(k)]
    else: bar(c, x0, y, full * u, .8, "#D5DAE6"); s = (m.time * .5 % 1.4 - .2) * full * u; c.save(); c.rectangle(x0, y - .4, full * u, .8); c.clip(); glow(c, x0 + s, y, 1.1, "#FFFFFF", .5); c.restore()


def race(m, c, v):
    for k, (y, w, on) in enumerate(((1.85, 14, v["r1"]), (.05, 7.84, v["r2"]), (-1.75, .56, v["r3"]))):
        if on > 0: rect(c, -5.9, y - .28, 13.2, .56, "#1B1F2B", .8); bar(c, -5.9, y, w * on, .56, (WRONG, "#B9C0D0", GOLD)[k] if k else "#B9C0D0")


def proof(m, c, v):
    q = v["pg"]; x, y = -3.45, -.05 - .6 * (1 - q); page(c, x, y, 5.9, 6.7, q); hw = v["mark"]; rect(c, x - 2.55, y + 2.13, 4.0 * hw, .5, GOLD, .75 * q); print_lines(c, x - 2.5, y - .75, 5.0, 13, q, .19)
    R = 2.05; X, Y = 3.45, .25; hoop(c, X, Y, R, 8, m.time, 1.)
    for k in range(8):
        t = np.pi / 2 - k * np.pi / 4; px, py = X + .60 * R * np.cos(t), Y + .60 * R * np.sin(t); f = v["even"]; rect(c, px - .13, py - .3, .26, .6, "#232836", 1); rect(c, px - .13, py - .3, .26, .6 * f, "#D5DAE6", 1)


def hops(m, c, v):
    n = np.exp(v["ln"]); hoop(c, -4.1, .1, 2.35, n, m.time, 1., wave=(m.time * .16) % 1 if n > 100 else None)
    for k, (y, send, on) in enumerate(((1.15, 4.9, v["long"]), (-1.55, .10, v["short"]))):
        if on > 0: x = -.55; bar(c, x, y, send * float(ease(0, .75, on)), .62, "#D5DAE6"); d = (.55 if k == 0 else .62) * float(ease(.75, 1, on)); bar(c, x + send + .05, y, d, .62, WRONG)


class TheRing(VoiceScene):
    T, sid = T, "s04_ring"
    def construct(self):
        R = Ring(tally, tal=0., sent=0., hc=0., bg=0., ten=0., q=0., fin=0., a=0.)
        R.say(lambda: f"{int(np.floor(R['h'] + 1e-6)) - (3 if R['h'] >= 3.5 or R['q'] > .5 else 0)} {'hop' if int(np.floor(R['h'] + 1e-6)) % 3 == 1 else 'hops'}", 0, -.12, 46, SOFT, "hc"); R.say("3 + 1 + 4 + 2 = 10", 0, -.75, 30, INK, "ten"); R.say("one list", -.71, .55, 28, SOFT, "tal"); R.say("chip A sent", 0, 1.05, 30, INK, "tal"); R.say("1½ lists", .3, -1.35, 40, INK, "fin", weight="BOLD"); R.say("four totals, one on each chip", 0, -.75, 26, SOFT, "bg"); R.tag(); self.show(R)
        self.go(R, .5, a=1.); self.on("a1", "circle"); self.go(R, 1.1, track=1.); self.on("a1", "cut"); self.go(R, .9, gap=1.)
        self.until(self.T["b1"] - .3); self.go(R, .5, one=1.); self.on("b1", "leaves"); self.play(R.to("h", 1.), R.to("hc", 1.), run_time=self.left("b1", "4", 0, .1), rate_func=LIN); self.on("b1", "next"); self.go(R, 1.0, h=2., rate=LIN); self.on("b1", "last"); self.go(R, .9, h=3., rate=LIN); self.on("b2", "total"); self.go(R, .5, ten=1.)
        self.until(self.T["c1"] - .35); self.play(R.to("ten", 0.), R.to("hc", 0.), run_time=.3); R.set(h=0.); self.go(R, .5, one=0., hc=1.); self.on("c1", "traveling", 0, -.4)
        for w, k in (("chips", 0), ("sending", 0), ("same", 0)): self.on("c1", w, k, .1); self.go(R, .95, h=round(R["h"]) + 1., rate=LIN)
        self.on("d1", "just", 0, -.2); self.go(R, .6, stale=1., bg=1.); self.on("d1", "once", 0, -.3); self.play(R.to("bg", 0.), R.to("hc", 0.), run_time=.3); R.set(q=1.); self.on("d1", "time", 0, 0); self.go(R, .9, h=4., rate=LIN); self.go(R, .3, hc=1.); self.on("d1", "after", 0, -.2); self.go(R, .85, h=5., rate=LIN); self.on("d1", "hops", 0, -.1); self.go(R, .85, h=6., rate=LIN)
        self.until(self.T["e1"] - .1); self.play(R.to("hc", 0.), R.to("tal", 1.), run_time=.5); self.on("e1", "six", 0, -.3); self.go(R, 1.9, sent=6., rate=LIN); self.on("e1", "one"); self.go(R, .4, fin=1.)
        B = Shot(big, ln=np.log(4), q=0., lab=0.); num = lambda: rung(B["ln"]); B.say(lambda: f"{num():,} chips", 3.45, 2.75, 50, INK, weight="BOLD"); B.say(lambda: f"{2 * (num() - 1):,} hops", 3.45, 2.05, 34, SOFT); B.say("each chip sends", 3.45, .85, 32, INK)
        for k in range(3): B.say(["0", "1 list", "2 lists"][k], .75 + 2.7 * k - (.2 if k == 2 else 0), -1.75, 28, SOFT if k < 2 else INK)
        B.say("?", 3.45, -2.95, 80, GOLD, "q", weight="BOLD", z=26); B.say(lambda: {4: "1½", 8: "1¾"}.get(num(), f"{2 * (num() - 1) / num():.4f}" if num() > 999 else f"{2 * (num() - 1) / num():.2f}"), 3.45, -2.75, 54, INK, lambda: B["lab"], weight="BOLD")
        self.on("e1", "make", 0, -.4); self.swap(R, B, .7); self.on("e1", "happens", 0, -.2); self.go(B, .4, q=1.); self.until(self.T["f1"] - .1); self.play(B.to("ln", np.log(8)), B.to("q", 0.), run_time=.6); self.go(B, .4, lab=1.); self.on("f1", "whatever", 0, 0)
        self.go(B, self.left("f1", "twice", 0, -.2), ln=np.log(10000), rate=LIN)
        G = Shot(race, r1=0., r2=0., r3=0.); [G.say(s, -5.9, y + .48, 32, INK, on, 1) for s, y, on in (("one chip in charge", 1.85, "r1"), ("tournament", .05, "r2"), ("ring", -1.75, "r3"))]; [G.say(s, x, y - .13, 40, col, lambda on=on: ease(.6, 1, G[on]), e, weight="BOLD", z=26) for s, x, y, on, col, e in (("15 h 33 min", 6.5, 2.45, "r1", INK, -1), ("78 seconds", 2.25, .05, "r2", INK, 1), ("5.6 seconds", -5.05, -1.75, "r3", GOLD, 1))]
        G.say("10,000 chips, 140 GB, 50 GB a second", 0, 3.4, 28, SOFT); self.until(self.T["g1"] - .1); self.swap(B, G, .7); self.go(G, .9, r1=1.); self.on("g1", "tournament"); self.go(G, 1., r2=1.); self.on("g1", "ring"); self.go(G, .5, r3=1.)
        P = Shot(proof, pg=0., mark=0., even=0.); X = -6.0
        for k, (s, z) in enumerate((("Bandwidth Optimal", 34), ("All-reduce Algorithms for", 30), ("Clusters of Workstations", 30))): P.say(s, X, 2.18 - .62 * k, z, PENCIL, "pg", 1, weight="BOLD")
        P.say("Pitch Patarasuk, Xin Yuan", X, .3, 22, PENCIL, "pg", 1); P.say("Florida State University", X, -.05, 20, "#5A5648", "pg", 1); P.say("everyone sends the same", 3.45, -3.0, 32, INK, lambda: ease(.1, .5, P["even"])); P.cite("Patarasuk & Yuan 2009")
        self.until(self.T["h1"] - .5); self.swap(G, P, .6); self.go(P, .5, pg=1.); self.on("h1", "method"); self.go(P, .8, mark=1.); self.on("h1", "ring", 0, -.3); self.go(P, 1.3, even=1.)
        J = Shot(hops, ln=np.log(8), long=0., short=0.); jn = lambda: rung(J["ln"]); J.say(lambda: f"{2 * (jn() - 1):,} hops", -4.1, -.05, 38, INK, weight="BOLD"); J.say("a list as long as ours", -.55, 1.85, 32, INK, "long", 1); J.say("a short list", -.55, -.85, 32, INK, "short", 1); J.say("sending", 1.9, 1.02, 26, "#1A1E2A", lambda: ease(.6, 1, J["long"]), z=26); J.say("delays", 5.0, .3, 26, WRONG, lambda: ease(.6, 1, J["long"])); J.say("delays", .55, -1.68, 26, WRONG, lambda: ease(.6, 1, J["short"]), 1); J.tag()
        self.until(self.T["i1"] - .1); self.swap(P, J, .6); self.go(J, 1.7, ln=np.log(10000), rate=LIN); self.go(J, 1.2, long=1.); self.on("i1", "short"); self.go(J, 1., short=1.); self.finish(END, J)
