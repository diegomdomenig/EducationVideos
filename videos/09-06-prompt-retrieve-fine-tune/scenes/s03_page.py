"""9.6, scene 3: the right page on the strip, and twenty-six cards turn white."""
from kit import *

T = dict(a1=0.6, b1=11.5, c1=22.4, d1=29.0)
END = 34.5
MUSIC = [(0, .3), (8, 0), (11, .7), (15, .4), (30, .4)]


class RightPage(S):
    T, sid = T, "s03_page"
    def construct(self):
        RF = Page("Refunds", ["Goods may be returned", "within thirty days of", "delivery. The full price", "goes to the card you", "paid with."], 6.45, 5.35, 45, .76, 50); OT = [Page(n, r, 6.45, 5.35, 45, .76, 50) for n, r in (("Parking", ["The yard behind the", "shop is free for", "customers. Please leave", "the gate open."]), ("Opening hours", ["Monday to Saturday", "from nine to seven,", "and Sunday from ten", "to four."]), ("Gift cards", ["A gift card is valid", "for three years and", "can be used for sale", "goods, too."]))]
        def extra(m, c, v):
            b = v["book"]
            if 0 < b < 1:                                   # pages go by, and Refunds stays
                for i in range(5):
                    x = 9.5 - 37.1 * b + 6.9 * i
                    last = i == 4; x = max(x, 0) if last else x
                    if abs(x) < 11: (RF if last else OT[i % 3]).draw(c, x, .55 + .15 * np.sin(2 * m.time + i), 1. if last else .92, 1., .04 * np.sin(i * 2.1) * (x / 6 if last else 1), {(1, 1): v["hot"]} if last else None)
            u = v["lay"]
            if u > .001 and v["page"] < 1:
                w = smooth(0, .75, u); k = 1 - .62 * w; x, y = -5.4 * w, .55 + (STRIPY - .55) * w; RF.draw(c, x, y, k, 1 - ease(.8, 1, u), -.012 * w, {(1, 1): 1.}); g = min(1, u * 1.6); hand(c, m.px, (x + 1.5 * k + 6 * (1 - ease(0, .3, u)), y - 1.0 * k - 5 * (1 - ease(0, .3, u))), (13, -9), "press", 1.)
            h = v["bye"]; 0 < h < 1 and hand(c, m.px, (-4.4 + 13 * h, STRIPY - .7 - 5 * h), (13, -9), "press", 1.)
            q = v["ask"]; q > .01 and QM.draw(c, 4.6, STRIPY, 1 + .10 * np.sin(4 * m.time), q)
        QM = Word("? of 50", 82); W = Wall(extra=extra, a=0., book=0., hot=0., lay=0., bye=0., ask=0.); self.add(W); tg = tag(); self.play(W.to("a", 1), FadeIn(tg), run_time=.5); self.on("a1", "goes", d=-.3); self.play(W.to("dark", .8), W.to("book", .999, rate_func=rate_functions.ease_out_sine), run_time=2.0); self.play(W.to("hot", 1), run_time=.3); self.on("a1", "lays", d=-.7); W.set(book=0., lay=.002); self.play(W.to("lay", 1, rate_func=linear), W.to("dark", 0), later(1.1, .85, (.24, W.to("page", 1, rate_func=linear))), run_time=1.1); self.play(W.to("bye", 1), run_time=.4); W.set(lay=0.); self.on("a1", "how", d=-.1); self.play(W.to("ask", 1), run_time=.4)
        self.on("b1", "my", d=-.1); self.play(W.to("ask", 0), run_time=.2); self.play(W.to("count", 1), W.to("w1", 1, rate_func=rate_functions.ease_in_out_sine), run_time=1.5)
        # ---- one of them comes forward
        A = Word("You have 30 days.", 88, PENCIL); D14, D30 = Word("14 days", 62, PENCIL), Word("30 days", 62, PENCIL); AW = rgb(GREEN), rgb("#8A4B3C"), rgb("#6D5A86"), rgb("#8A7434")
        def forward(m, c, v):
            g = smooth(0, 1, v["f"]); x0, y0 = SEAT[12]; k = mix(1.28 / 9.6, 1, g); o = 1 - v["sh"]
            if o > .01: c.save(); c.translate(x0 * (1 - g) + (-0) * g, y0 * (1 - g) + 0 * g); c.scale(k, k); glow(c, 0, 0, 7.5, "#FFF4DC", .45 * o); box(c, .12, -.15, 11.4, 6.0, .35, "#000000", .5 * o); box(c, 0, 0, 11.4, 6.0, .35, "#F6F1E4", o, "#FFFFFF", .09); shoebox(c, 0, 1.05 + .06 * np.sin(1.5 * m.time), 1.75, o); A.draw(c, 0, -1.55, 1., o); c.restore()
            p = smooth(0, 1, v["sh"])
            if p > .01:
                for i in range(8):                              # a row of other shops, all with the same sign
                    x, y = (i % 4 - 1.5) * 3.45, 1.95 - 3.85 * (i // 4); u = clip(v["sh"] * 2.2 - .15 * i); y -= 1.5 * (1 - u); box(c, x, y - .1, 3.15, 3.3, .08, "#2B2628", u); rect(c, x, y - .55, 2.75, 2.0, "#C9925A", u * .75); n = 6
                    for j in range(n): poly(c, [(x - 1.65 + .55 * j, y + 1.65), (x - 1.1 + .55 * j, y + 1.65), (x - 1.1 + .55 * j, y + .75), (x - 1.65 + .55 * j, y + .75)], AW[i % 4] if j % 2 else rgb("#EFE6D2"), u); oval(c, x - 1.375 + .55 * j, y + .75, .275, .14, AW[i % 4] if j % 2 else rgb("#EFE6D2"), u)
                    c.save(); c.translate(x, y - .55); c.rotate(.03 * np.sin(1.6 * m.time + i)); box(c, 0, 0, 2.6, 1.05, .1, "#FBF4E2", u, "#7A5930", .05); D14.draw(c, 0, 0, .95, u, room=2.25); c.restore()
        F = Painted(forward, f=0., sh=0., layer=-4); self.on("b1", "now", d=-.1); self.add(F); self.play(F.to("f", 1), W.to("dark", .8), W.to("count", 0), W.to("page", 0), run_time=.6); self.on("b1", "14", d=-1.0); self.play(W.to("a", 0), F.to("sh", 1), run_time=.9)
        # ---- the search
        self.until(self.T["c1"] - .2); W.set(dark=0., page=0., count=1.); self.swap([F], [W], t=.5); self.on("c1", "put", d=-.2); self.play(W.to("page", 1), run_time=.5); self.on("c1", "search", d=-.4); V = Space(a=0., dist=12.); R = DOTS[GOT]; V.set(tx=R[0], ty=R[1], qh=6.); self.swap([W], [V], t=.4); self.play(V.to("q", 1), V.to("qh", 0, rate_func=rate_functions.ease_in_quad), run_time=.5); self.play(*V.many(cx=(Q0[0] + R[0]) / 2, cy=(Q0[1] + R[1]) / 2, dist=.85, _rate=rate_functions.ease_in_out_cubic), run_time=.8); at = V.at(*R); n = plate("Refunds", at[0] + (2.0 if at[0] > 0 else -2.0), at[1] + 1.25, 60, INK); self.play(V.to("th", 1), FadeIn(n), run_time=.35)
        # ---- why not train it?
        PL = Word("Fine-tune it on our documents", 52, PENCIL)
        def plan(m, c, v): feed(m, c, 4.35, -3.5, 4.6, 7.0, v["u"], 1., 24, size=1.0); p = smooth(0, 1, v["p"]); slipcard(c, -2.7, 2.75 + 3 * (1 - p), 8.2, 1.45, 1., .015); PL.draw(c, -2.7, 2.75 + 3 * (1 - p), room=7.5)
        B = Painted(plan, u=0., p=0.); self.until(self.T["d1"] - .3); self.swap([V, n], [B], t=.4); self.play(B.to("p", 1), run_time=.5); self.play(B.to("u", 1), run_time=.8); self.close(END)
