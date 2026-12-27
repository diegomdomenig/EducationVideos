"""8.4, scene 1: a sum on a clock with 113 hours, a table of all such sums, and a network that gets them right very late. The curves are drawn by hand round the moments in Nanda et al. 2023."""
from kit import *

T = dict(a1=0.4, b1=9.9, c1=22.7, d1=32.7, e1=43.1)
END = 57.5
MUSIC = [(0, .6), (9, .5), (22, .35), (32, .6), (43, .5), (54, .3)]
CX, CY, CR = 2.75, 0., 3.72; TX, TS = 3.3, 7.3


def clock(m, c, v):
    h = v["h"]; lit = {17: (INK, v["w"]), 9: (GOLD, v["g"])}; great(c, CX, CY, CR, 1., lit); sweep(c, CX, CY, .62 * CR, 17, h, P, GREY, v["w"], .06, .15); hand(c, CX, CY, .70 * CR, h, P, GOLD if v["g"] > .5 else INK, 1., .11)
def sums(m, c, v): table(c, TX, 0, TS, 1., v["shown"], v["learned"], v["asked"], v["right"], wave=v["wave"], t=m.time)
def chart(m, c, v): axes(c); curve(c, RX, RY, old_sums, v["r"], INK, .10); curve(c, RX, RY, new_sums, v["r"], GOLD, .12); tip(c, v["r"], new_sums)
def office(m, c, v):
    """A dark room, one screen still on. The table runs on it."""
    k = v["zoom"]; c.save(); c.scale(k, k); c.translate(0, -.15 * (k - 1)); g = cairo.LinearGradient(0, 4, 0, -4); g.add_color_stop_rgba(0, *rgb("#0B0E16"), 1); g.add_color_stop_rgba(1, *rgb("#1A2030"), 1); c.set_source(g); c.rectangle(-8, -5, 16, 10); c.fill()
    for x in (-5.35, 5.35):
        rect(c, x - 1.15, -.1, 2.3, 3.5, "#1B2740"); [disc(c, x - 1 + 2 * U1[i, 3] % 2., .15 + 3.1 * U2[i, 4], .022, "#DDE6F5", .8) for i in range(16)]; stroke(c, [(x, -.1), (x, 3.4)], .07, "#0E121C"); stroke(c, [(x - 1.15, 1.7), (x + 1.15, 1.7)], .07, "#0E121C")
    disc(c, -5.7, 2.6, .30, "#F2EBD0"); disc(c, -5.58, 2.68, .27, "#1B2740"); rect(c, -8, -4.4, 16, 1.55, "#0C0F17"); glow(c, 0, .35, 6.2, "#7E9BD6", .42); box(c, 0, .45, 6.9, 5.3, .22, "#0A0D14", 1., "#4A546C", .06); rect(c, -.45, -2.85, .9, .75, "#222A3A"); box(c, 0, -2.9, 2.6, .22, .1, "#2B3448")
    table(c, 0, .45, 4.75, 1., 1., 1., 1., v["right"]); c.restore()


class Sum(VoiceScene):
    T, sid = T, "s01_sum"
    def construct(self):
        numerals(); C = Painted(clock, h=0., w=0., g=0.); L = -4.35; a, b, r = big("17", L, 2.35, 150), big("+ 105", L, .55, 128), big("= 9", L, -1.65, 200, GOLD); self.go(FadeIn(C), FadeIn(a), t=.3); self.play(C.to("h", 17.), C.to("w", 1.), run_time=.5); self.go(FadeIn(b), t=.2); self.play(C.to("h", 122.), run_time=self.left("a1", "9", d=.05)); self.play(C.to("g", 1.), FadeIn(r, scale=1.3), run_time=.35)
        self.on("a1", "113", d=-.1); q = big("113 hours", L, -3.35, 60, SOFT); self.go(FadeIn(q)); self.on("a1", "where", d=-.1); C.set(h=9.); self.play(C.to("g", 0.), run_time=.2); self.play(C.to("h", 122.), run_time=self.left("a1", "around", d=.2)); self.play(C.to("g", 1.), run_time=.2); self.until(self.T["b1"] - .15)
        # ---- all sums
        G = Painted(sums, shown=0., learned=0., asked=0., right=0., wave=1.); n = big("12,769", L + .2, 2.5, 100); n2 = big("sums", L + .3, 1.35, 70, SOFT); self.swap([C, a, b, r, q], [G, n, n2], t=.5); self.on("b1", "30", d=-.4); p = big("30%", L + .3, -.35, 150); p2 = big("are shown", L + .3, -1.6, 62, SOFT); self.play(G.to("shown", 1.), G.to("wave", .0), FadeIn(p), FadeIn(p2), run_time=1.2); self.on("b1", "17", d=-.7); t1 = VGroup(plate("17", L - 1.05, 1.3, 90), plate("105", L + 1.35, 1.3, 90)); t2 = VGroup(plate("Ж", L - 1.05, 1.3, 90, GOLD, GOLD), plate("Ω", L + 1.35, 1.3, 90, GOLD, GOLD)); self.play(*[FadeOut(z) for z in (n, n2, p, p2)], run_time=.22); self.play(FadeIn(t1), run_time=.3); self.on("b1", "only", d=-.1); self.play(FadeOut(t1), run_time=.18); self.play(FadeIn(t2), run_time=.3); nm = big("only names", L + .3, -.35, 74); self.go(FadeIn(nm), t=.25); self.on("b1", "clock", d=-.35); no = big("no clock", L + .3, -1.75, 74, SOFT); self.go(FadeIn(no)); self.until(self.T["c1"] - .15)
        # ---- by heart
        rd = ValueTracker(0.); cnt = live(lambda: f"{int(rd.get_value() / 10) * 10:,}", L + .1, 1.75, 112, INK, all=[f"{k:,}" for k in range(0, 14010, 10)]); cw = big("rounds", L + .1, .95, 62, SOFT); so = source("Nanda et al. 2023"); so.shift(LEFT * 7.2).align_to([-6.75, 0, 0], LEFT); self.play(FadeOut(t2), FadeOut(nm), FadeOut(no), run_time=.2); self.go(FadeIn(cnt), FadeIn(cw), FadeIn(so), t=.25)
        self.play(rd.animate.set_value(1400.), G.to("learned", 1.), run_time=self.left("c1", "heart", d=.1)); h1 = plate("by heart", L + .1, -.55, 60); self.go(FadeIn(h1), t=.3); self.on("c1", "others", d=-.2); self.play(G.to("asked", 1.), G.to("right", .02), run_time=.8); h2 = plate("new: hopeless", L + .1, -2.15, 48, WRONG, WRONG); self.go(FadeIn(h2), t=.3); self.on("c1", "stop", d=-.1); st = plate("stop?", TX, 0, 130, GOLD, GOLD); self.go(FadeIn(st, scale=.7), t=.35); self.until(self.T["d1"] - .1)
        # ---- leave it running
        self.go(FadeOut(st), FadeOut(h1), FadeOut(h2), t=.3); self.play(rd.animate(rate_func=linear).set_value(9400.), G.to("right", .15, rate_func=linear), run_time=self.left("d1", "around", d=0.)); self.play(rd.animate(rate_func=linear).set_value(11400.), G.to("right", .985), run_time=1.5)
        H = Painted(chart, r=0.); la = big("sums it was shown", -2.4, 3.05, 50); lb = big("new sums", .3, -.45, 58, GOLD); tg = tag("illustration, moments from the paper"); ax = ticks(); self.play(*[FadeOut(z) for z in (G, cnt, cw, so)], run_time=.2); self.play(*[FadeIn(z) for z in (H, la, tg, ax)], run_time=.25); self.play(H.to("r", 9300., rate_func=linear), FadeIn(lb), run_time=self.left("d1", "never", d=-.2, least=.9)); self.play(H.to("r", 14000., rate_func=linear), run_time=.85); self.until(self.T["e1"] - .1)
        # ---- by accident
        O = Painted(office, zoom=1.18, right=.05); so = source("Power et al. 2022"); self.swap([H, la, lb, tg, ax], [O, so], t=.5); self.play(O.to("zoom", 1.), run_time=self.left("e1", "somebody", d=-.1)); self.play(O.to("right", 1.), run_time=1.6); self.on("e1", "groking", d=-.2); q = plate("grokking", 0, -2.85, 80, GOLD, GOLD); self.go(FadeIn(q, scale=.8), t=.4); self.play(O.to("zoom", 1.06), run_time=self.left("e1", "so", d=-.1)); self.go(FadeOut(q), t=.25)
        t1 = VGroup(big("The Network That", 0, .7, 80), big("Reinvented the Clock", 0, -.6, 80)); pl = RoundedRectangle(width=12.6, height=3.6, corner_radius=.25, stroke_color=GOLD, stroke_width=2.5, fill_color=PANEL, fill_opacity=.93).move_to([0, .05, 0]).set_z_index(20); self.go(FadeIn(pl), FadeIn(t1), t=.5); self.finish(END)
