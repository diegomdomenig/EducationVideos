"""10.2, scene 3: on and off at every stop."""
from kit import *

T = dict(a1=0.5, b1=7.5, c1=19.6, d1=31.9, e1=39.9, f1=51.5)
END = 59.1
MUSIC = [(0, .5), (7, .3), (19, .5), (33, .7), (40, .45), (51, .3), (56, .15), (59, .1)]
SEAT = {(k, r): ch for ch, r, k0, n in SEATS["stops"] for k in range(k0, k0 + n)}


def onoff(m, c, v):
    """The bus above, its strip below. At the end of a trip the door opens, and the finished one makes room for the next."""
    tr = v["trip"]; k = min(int(tr), 28); f = tr - k; chats, inn, lit = [], [], []; change = False
    for r in range(4):
        now, was = SEAT.get((k, r)), SEAT.get((k - 1, r)); new = was != now and k > 0; change |= new
        if new and f < .16: chats.append(was); inn.append(1 - ease(0, .15, f)); lit.append(.4)
        else: chats.append(now); inn.append(ease(.16, .34, f) if new else 1.); lit.append(1.)
    door = (ease(0, .08, f) - ease(.30, .42, f)) if change else 0.
    road(c, tr, 1., -.38); bus(c, m.time, 0, 1.55, .80, chats, lit, inn, door, tr * 2.6); w = .985
    box(c, 0, -2.45, 14.6, 3.2, BG, 1., 0); off = max(0., tr - 11.5); c.save(); c.rectangle(-6.9, -4, 13.8, 3.2); c.clip(); [box(c, -6.2 - off * w + (q + .5) * w, -.86 - (r + .5) * .72, w * .9, .60, "#1B202C", 1., .09) for q in range(29) for r in range(4)]; strip(c, "stops", -6.2 - off * w, -.86, w, .72, tr, t=m.time); c.restore()


HS = [9, 8, 21, 10]          # notes of the four, as after trip 12 of the first bus, or thereabouts
def stacks(m, c, v):
    """Four stacks of notes, and a plate with four equal bays. press: how far the plate has come down. apart: the shared part and the separate part are pulled apart. sweep: a light runs down each stack. flash: the weights."""
    t = m.time; ap = v["apart"]; xs = [-4.8, -1.6, 1.6, 4.8]; ch = .235; base = -3.45
    g_ = 7 * clip((t - 1.9) / 8.8); g_ = int(g_) + ease(.5, 1, g_ - int(g_)); tall = base + (HS[2] - 7 + g_) * ch
    for i, x in enumerate(xs):
        n = HS[i] - 7 + g_; hit = v["press"] > .98 and i == 2; dx = .05 * np.sin(38 * t) * v["shake"] * (1 if i == 2 else .3)
        for q in range(int(np.ceil(n))):
            up = min(clip(v["grow"] * (n + 4) - q, 0, 4) / 4, clip(n - q))
            if up <= 0: continue
            y = base + (q + .5) * ch + (1.5 if v["grow"] < 1 else .5) * (1 - up) ** 2; L = clip(1 - abs((1 - v["sweep"]) * (n + 3) - 1.5 - q) / 1.6) if 0 < v["sweep"] < 1 else 0.
            box(c, x + dx, y, 2.05, ch * .84, hue(i), 1., .04); box(c, x + dx - .45, y, .62, ch * .46, mix(rgb("#0F6F67"), rgb("#8DFFF2"), L), 1., .03); box(c, x + dx + .45, y, .62, ch * .46, "#8459CF", 1., .03)
            if L > .05: glow(c, x, y, 1.1, "#6FF5E4", .22 * L)
    if ap < .99:
        pr = v["press"]; y = min(tall + 1.265 + 2.85 * (1 - pr) + 3 * (1 - min(1, 2 * pr)), 3.1 + 3 * (1 - min(1, 2 * pr))) + (.10 * np.sin(2.2 * t) if v["press"] < .95 else 0) + .06 * np.sin(38 * t) * v["shake"]; a = 1 - ap; box(c, 0, y + .55 + 1.2 * ap, 13.0, .62, "#8A93A8", a, .1); [box(c, x, y - .35 + 1.2 * ap, .28, 1.5, "#8A93A8", a, .06) for x in (-6.35, -3.2, 0, 3.2, 6.35)]
        if v["shake"] > 0: glow(c, 1.6, y + .2, 1.6, WRONG, .5 * v["shake"] * a)
    if ap > .01:
        y = 2.95 + 2 * (1 - ap); fl = v["flash"]; box(c, 0, y, 13.0, 1.25, mix(rgb("#3A4153"), rgb("#F5F5F5"), fl), ap, .16, "#A7AFC2", .05)
        for q in range(96): xx = -6.2 + (q % 24) * .539; yy = y + .40 - (q // 24) * .265; box(c, xx, yy, .40, .15, mix(rgb("#59617A"), rgb("#FFFFFF"), fl), ap, .03)
        for i, x in enumerate(xs): box(c, x, y - .0, 1.5, .62, hue(i), ap, .12); glow(c, x, y, 1.4, INK, .35 * fl)


def packing(m, c, v):
    """The bars of the first version move to their places in the second."""
    w, h = 13.2 / 53, 1.34; strip(c, "bus", -6.6, 2.45, w, h, 99., "stops", v["m"], 1 - ease(0, .35, v["m"]), t=m.time, pulse=.4)
    X = -6.6 + 29 * w; line(c, [(X, 2.65), (X, -3.05)], .05, INK, ease(.9, 1, v["m"]))


def requests(m, c, v):
    """In the time in which the old software finishes one request, Orca finishes nearly thirty-seven. done: share of that time."""
    d = v["done"]; box(c, -4.5, .30, 4.4, 4.5, "#171B26", 1., .2, EDGE, .05); box(c, 2.5, .30, 8.4, 4.5, "#171B26", 1., .2, EDGE, .05)
    def slip(x, y, s, k, a): box(c, x, y, 1.02 * s, .74 * s, k, a, .08, k * .6, .03); [line(c, [(x - .36 * s, y + (.17 - .16 * q) * s), (x + (.36 if q < 2 else .06) * s, y + (.17 - .16 * q) * s)], .05 * s, DARK, .6 * a) for q in range(3)]
    f = clip(d); slip(-4.5, .30, 3.3 * (.5 + .5 * f), rgb(SOFT), .25 + .75 * (f >= 1))
    for i in range(37):
        g = clip(d * 36.9 - i)
        if g > 0: slip(-1.08 + (i % 8) * 1.02, 2.02 - (i // 8) * .86 + (1 - g) * .4 + .03 * np.sin(3 * m.time - i * .5), .92, hue(i % 8), g)


def chef(m, c, v):
    """The chef beside a counter, knife still, and the bus with room for more seats. more: outlines of further seats."""
    t = m.time; look = np.sin(t * .9); box(c, -4.75, -3.0, 4.2, 1.7, "#7A5B43", 1., .1); box(c, -4.75, -2.15, 4.4, .22, "#A98263", 1., .05); c.save(); c.translate(-4.95, -2.04); c.scale(2.25, 2.25); k = rgb("#E8EAF0")
    ink(c, k * .85); c.move_to(-.62, 0); c.curve_to(-.6, .72, -.3, .86, 0, .86); c.curve_to(.3, .86, .6, .72, .62, 0); c.close_path(); c.fill(); dot(c, 0, 1.24, .40, "#E9C4A2")
    for e in (-.14, .14): dot(c, e + .1 * look, 1.27, .05, DARK) if (t % 3.3) > .13 else line(c, [(e - .05, 1.26), (e + .05, 1.26)], .035, DARK)
    line(c, [(-.1 + .08 * look, 1.08), (.1 + .08 * look, 1.08)], .035, DARK); box(c, 0, 1.62, .78, .26, k, 1., .05); [dot(c, u, 1.86, r, k) for u, r in ((-.27, .22), (0, .28), (.27, .22))]
    line(c, [(.50, .55), (.86, .30), (.92, .75)], .15, k * .8); line(c, [(.92, .80), (.92, 1.40)], .11, "#C9CFDD"); c.restore()
    h = 6.2; X = -1.45; Y = -.65; box(c, X, Y, 1.35, h, "#171B26", 1., .25, "#A7AFC2", .06); s = .26 + .08 * np.sin(9 * t); box(c, X, Y - h / 2 + .12 + s / 2, 1.10, s, "#FFFFFF", 1., .06); glow(c, X, Y - h / 2 + .3, 1.2, INK, .6)
    for i in range(12):
        cx, cy = 1.0 + (i % 4) * 1.68, 1.45 - (i // 4) * 2.12
        if i < 4: box(c, cx, cy, 1.5, 1.92, "#5A5140", 1., .15); c.save(); rrect(c, cx, cy, 1.5, 1.92, .15); c.clip(); glow(c, cx, cy + .2, 1.3, "#FFE9B8", .3); person(c, cx, cy - 1.0, .98, hue([12, 13, 14, 15][i]), 1., t + i); c.restore(); box(c, cx, cy, 1.5, 1.92, None, 1., .15, "#D8DCE6", .06)
        else: a = (.22 + .78 * clip(v["more"] * 1.5 - (i - 4) / 16)) * (.55 + .35 * np.sin(4 * t - i * .8)); c.set_dash([.20, .16]); box(c, cx, cy, 1.44, 1.86, None, a, .15, "#D8DCE6", .06); c.set_dash([])


class Stops(S):
    T, sid = T, "s03_stops"
    def construct(self):
        B = Painted(onoff, trip=.6); self.add(B); il = tag(y=3.6); self.play(B.to("a", 1.), B.to("trip", .9), FadeIn(il), run_time=.25); self.play(B.to("trip", 2., rate_func=linear), run_time=self.left("a1", "after", d=.4)); self.play(B.to("trip", 2.5, rate_func=linear), run_time=self.left("a1", "next", d=.6)); self.play(B.to("trip", 5.0, rate_func=linear), run_time=self.left("b1", d=-.4))
        # ---- why it wasn't done
        K = Painted(stacks, grow=.22, press=0., shake=0., apart=0., sweep=0., flash=0.); self.swap([B, il], [K], t=.5); s = src("Yu et al. 2022, Orca"); self.play(K.to("grow", 1., rate_func=linear), run_time=1.9); self.on("b1", "these", d=-.2); self.play(K.to("press", .7), run_time=1.1); self.on("b1", "same", d=-.4); self.play(K.to("press", 1., rate_func=rush_into), run_time=.7); self.play(K.to("shake", 1.), run_time=.15); self.play(K.to("shake", 0.), run_time=.7); self.on("b1", "now", d=-.1); self.play(K.to("press", .55), run_time=.6); self.play(K.to("press", 1., rate_func=rush_into), run_time=.5); self.play(K.to("shake", 1.), run_time=.15); self.play(K.to("shake", 0.), run_time=.8); self.play(K.to("press", .6), run_time=self.left("b1", "each", d=0)); self.play(K.to("press", .97), run_time=1.); 
        self.on("c1", "pulled", d=-.3); self.play(K.to("apart", 1.), FadeIn(s), run_time=1.0); self.on("c1", "waits", d=-.1); self.play(K.to("flash", 1., rate_func=there_and_back), run_time=1.1); self.on("c1", "together", d=-.7); self.play(K.to("flash", 1., rate_func=there_and_back), run_time=1.); self.on("c1", "only", d=-.1); self.play(K.to("sweep", 1., rate_func=linear), run_time=1.5); K.set(sweep=0.); self.play(K.to("sweep", 1., rate_func=linear), run_time=self.left("d1", d=-.4))
        # ---- 53 becomes 29
        P = Painted(packing, m=0.); self.swap([K, s], [P], t=.5); il = tag(); n0 = big("continuous batching", -3.3, 3.0, 50); n = big("53 trips", 4.5, 2.98, 76); self.play(FadeIn(n), FadeIn(il), run_time=.3); self.on("d1", "continuous", d=-.1); self.play(FadeIn(n0), run_time=.3); self.on("d1", "in", d=-.1); self.play(P.to("m", 1., rate_func=linear), FadeOut(n), run_time=self.left("d1", "29", d=-.1)); n2 = big("29 trips", 4.5, 2.98, 76); self.play(FadeIn(n2, scale=1.1), run_time=.35)
        # ---- the paper
        self.until(T["e1"] - .4); R = Painted(requests, done=0.); self.swap([P, il, n0, n2], [R], t=.5); s = src("Yu et al. 2022, invented requests, GPT-3’s size, at one chosen waiting time"); a1, a2 = big("usual software", -4.5, 2.88, 44), big("Orca", 2.5, 2.88, 52); self.play(FadeIn(s), FadeIn(a1), FadeIn(a2), run_time=.3); self.play(R.to("done", 1., rate_func=linear), run_time=self.left("e1", "particular")); self.on("e1", "its", d=-.1); b1, b2 = big("up to 8 seats", -4.5, -2.85, 48), big("up to 32 seats", 2.5, -2.85, 48); q = [_u.set_z_index(22) for _u in (b1, b2)]; self.play(*[FadeIn(o) for o in q], run_time=.35)
        # ---- still waiting
        self.until(T["f1"] - .4); C = Painted(chef, more=0.); self.swap([R, a1, a2, b1, b2, s], [C], t=.5); l = label("work for the chef", -.3, 3.05, 44, SOFT); self.play(FadeIn(l), run_time=.3); self.on("f1", "why", d=-.1); self.play(C.to("more", 1.), run_time=1.4); self.close(END)
