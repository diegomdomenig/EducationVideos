"""14.8, scene 10: a few weeks later, the last page. The last tile stays closed."""
from kit import *

T = dict(a1=2.3, b1=6.6, c1=16.9)
END = 26.6
MUSIC = [(0, .5), (3, .2), (6, 0), (20.0, 0), (20.5, 1.0), (22.4, .1), (26.6, .1)]          # only the stove, and at the very end one last chord that rings out
POS = []; SPOT = [HEARD["s10_page"]["b1"][i][1] for i in range(len(HEARD["s10_page"]["b1"]))]
for r, l in enumerate(PRINT):
    x = -6.0
    for w in l: POS.append((x + w.w * .6, 2.35 - 1.08 * r - .42)); x += w.w + .24
POS.append((x + .95, 2.35 - 1.08 * 4 - .5)); POS = np.array(POS)


class Page(S):
    T, sid = T, "s10_page"
    def construct(self):
        spring = dict(spring=1., slip=1., mended=1., look=.7, turn=.3)
        def outside(m, c, v):
            with dive(c, v["u"], WIN[0], WIN[1], WIN[2]): facade(m, c, 0., 1., lambda c: room(m, c, spring | dict(yawn=v["yawn"])))
        C = Painted(lambda m, c, v: city(m, c, -1.55, .85, 1.42, 0., 9., 1., 1.3, hills=.45)); H = Painted(outside, u=0., yawn=0.); self.add(C); self.swap([C], [H], .9); self.until(1.3); self.play(H.to("u", 1, rate_func=rate_functions.ease_in_out_quad), run_time=2.4)
        self.on("a1", "theyve", d=-.4); self.go(H, .5, yawn=1); self.go(H, .4, yawn=0)
        def page(m, c, v): n = v["n"]; k = clip(n - .5, 0, len(POS) - 1); x, y = (np.interp(k, range(len(POS)), POS[:, i]) for i in (0, 1)); sheetpage(c); lastpage(m, c, n, g=.4 + .4 * v["g"], rock=0.); finger(c, x + .02 * np.sin(2 * m.time), y + .03 * np.sin(3 * m.time))
        P = Painted(page, n=0., g=0.); self.until(self.T["b1"] - .5); self.swap([H], [P])
        self.until(self.T["b1"] - .06); long = SPOT[-1] + .3; at_ = [q for s in SPOT for q in (s, s + .14)]; num = [q for i in range(len(SPOT)) for q in (i, i + 1)]; self.play(P.to("n", len(SPOT), rate_func=lambda u: float(np.interp(u * long, at_, num)) / len(SPOT)), run_time=long)
        self.until(self.T["b1"] + 8.1); self.play(P.to("n", len(POS) + .5), P.to("g", 1), run_time=.6); self.until(self.T["c1"] - .4)
        # ---- he looks up
        def end(m, c, v):
            blurred(m, c, lambda d: view.__enter__(w := view(d, 3.05, -.05, 1.6)) or (room(m, d, spring | dict(look=v["look"], brow=v["brow"], lean=v["lean"], tap=0., dlook=v["brow"])), w.__exit__()), 6); rect(c, 0, 0, 15, 9, "#3A1E1C", .12); u = v["d"]
            with at(c, 0, -4.2 * (1 - u)): c.save(); c.rectangle(-6.85, -4.2, 13.7, 3.75); c.clip(); sheetpage(c); c.restore(); line(c, [(-6.85, -.45), (6.85, -.45)], .06, "#C9A67A"); foot(m, c)
        def foot(m, c):
            for r, y in ((3, -1.35), (4, -2.72)):
                X = -6.0
                for w in PRINT[r]: w.draw(c, X, y, 1., .92, left=True); X += w.w + .24
            tile(c, X + 1.15, -2.78, 2.2, 1.18, None, 0., 0., 1., .018 * np.sin(1.6 * m.time), .5 + .5 * np.sin(1.4 * m.time) ** 2); finger(c, X + 1.75 + .03 * np.sin(m.time), -3.35)
        E = Painted(end, d=0., look=.9, brow=0., lean=.3); self.swap([P], [E], .6); self.go(E, .9, d=1); self.on("c1", "he", d=-.2); self.go(E, .9, look=0, brow=1, lean=0); self.until(self.T["c1"] + 5.2); self.go(E, .8, look=.5); self.go(E, .8, look=0); self.until(END - 1.3); v = Rectangle(width=14.6, height=8.4, stroke_width=0, fill_color=BG, fill_opacity=1).set_z_index(60); self.play(FadeIn(v), run_time=1.2); self.until(END)
