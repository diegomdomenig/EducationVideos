"""12.6, scene 5: twenty-five models, and what later studies made of the gap."""
from kit import *

T = dict(a1=0.4, b1=14.6, c1=21.1, d1=37.3)
END = 42.5
MUSIC = [(0, .35), (14, .3), (28, .25), (37, .4)]
NOMARK, ONLY = "#7A4A2A", "#5C7F45"; HEAD = Word("extra yeses with training, compared with …", 50, DARK); KEY = [Word("… no marks at all", 46), Word("… marks only", 46)]
PRISM = [("Qwen3-32B", 15.3, -.5), ("Llama-3.1-8B", 28.0, -3.3), ("Gemma-3-12B", 9.7, 1.6), ("Gemma-3-27B", 9.3, -1.3)]
NAMES = [Word(n, 40, DARK) for n, _, _ in PRISM]; NUM = [(Word(f"+{a:g}" if a % 1 else f"+{a:.1f}", 44, NOMARK), Word(f"{b:+.1f}".replace("-", "−"), 44, ONLY)) for _, a, b in PRISM]; NOPE = Word("No.", 90, "#8E3A36")


class Birds(S):
    T, sid = T, "s05_birds"
    def construct(self):
        def all_(m, c, v):
            k = ease(0, 1, v["in"]); z = lerp(1, 4.2, ease(0, 1, v["w"])) * lerp(1, 1.42, k); g = v["g"]; f = v["only"]; x, y = 0, lerp(lerp(0, -.10, ease(0, 1, v["w"])), -.50, k)
            with Cam(c, x, y, z): gallery(m, c, {i: clip(g * 5 - k) * (1 if i == 12 else 1 - .82 * f) for k, i in enumerate(FAKE)}, v["n"], env=v["env"], near=z > 1.05)
        def desk(m, c, v):                                   # they hand it back before they've even sat down
            t = m.time; k = v["k"]; n = min(int(k), 2); u = k - n if k < 3 else 1.; who = (5, 9, 17)[n]; inn = ease(.05, .30, u); out = ease(.55, .85, u); study(m, c, 1, -1.0, 1.55, True, who, up=.35 + .55 * ease(.30, .5, u), look=-.2)
            x = lerp(lerp(8.2, 2.6, inn), 8.6, out); envelope(c, x, -.35 + .25 * np.sin(PI * out), 1.45, .06 * np.sin(3 * t) - .25 * out)
            a = ease(.32, .42, u) * (1 - out)
            if a > .01:
                with at(c, x, -.30, 1, .16): box(c, 0, 0, 2.6, 1.25, .12, CREAM, .9 * a, "#8E3A36", .09); NOPE.draw(c, 0, 0, .95, a)
        def later(m, c, v):
            with Cam(c, lerp(-2.3, 2.3, v["z"]), lerp(1.15, -.95, ease(0, 1, v["z"])), 1.55): gallery(m, c, {i: clip(v["g"] * 14 - k) for k, i in enumerate((3, 7, 12, 15, 20, 9, 23, 1, 18, 11, 5, 16, 24))}, 0, "#F6DFBC", v["env"], True, near=True)   # along the upper gallery, and down
        def chart(m, c, v):                                  # PRISM, Table 2: the gap to the unmarked door, and the gap to the door with marks only
            t = m.time; lay(m, c, still(m, "wall5", lambda c: (_wall(c, windows=()), paper(c, 0, .22, 13.5, 6.95), [disc(c, x, y, .09, "#C98B2E") for x in (-6.5, 6.5) for y in (3.45, -3.0)]), 1.2)); beam(c, -4 + .5 * np.sin(.4 * t), 5, 1.4, .22, "#FFFFFF"); HEAD.draw(c, 0, 3.12, room=12.6); [(box(c, x, 2.28, .42, .42, .06, k, a), w.draw(c, x + .42, 2.28, 1, a, k, left=True)) for x, w, k, a in ((-5.6, KEY[0], NOMARK, 1), (1.3, KEY[1], ONLY, clip(v["b"] * 4)))]; line(c, [(-6.3, -1.55), (6.3, -1.55)], .05, DARK)
            for i, (n, a, b) in enumerate(PRISM):
                X = -4.8 + 3.2 * i; p, q = ease(0, 1, v["a"] * 2 - .3 * i), ease(0, 1, v["b"] * 2 - .3 * i); h = a * .088; rect(c, X - .64, -1.55 + h * p / 2, 1.2, h * p, NOMARK); NUM[i][0].draw(c, X - .64, -1.55 + h + .33, .88, clip(p * 3 - 2)); k = b * .088; rect(c, X + .64, -1.55 + k * q / 2, 1.2, abs(k * q), ONLY); NUM[i][1].draw(c, X + .64, -1.55 + (k + .33 if b > 0 else k - .36), .88, clip(q * 3 - 2)); NAMES[i].draw(c, X, -2.78, .72, a=clip(p * 2))
        def end(m, c, v):
            t = m.time; x = lerp(3.0, -2.6, v["z"])
            with Cam(c, x, -1.72, 2.25): gallery(m, c, {i: clip(1.1 * np.sin(.9 * t + 2.4 * i) ** 3) for i in range(25)}, 0, look=.3, near=True)   # close along the lowest gallery
        P = Painted(all_, w=1., g=0., n=0., **{"in": 0.}, only=0., env=0.); tg = tag(); self.add(P, tg); self.on("a1", "follow", d=-.6); self.play(P.to("w", 0), run_time=1.8); self.on("a1", "25", d=.1); self.play(P.to("env", 1), run_time=1.5); s = src("Sheshadri et al. 2025"); self.on("a1", "only", d=-.1); self.play(P.to("g", 1), FadeIn(s), run_time=1.2); self.play(P.to("n", 1), P.to("in", 1), run_time=1.1); self.on("a1", "only", 2, d=0); self.play(P.to("only", 1), run_time=.7)
        self.until(T["b1"] - .3); self.out(s); Q = Painted(desk, k=0.); self.swap([P], [Q]); self.play(Q.to("k", 3, rate_func=linear), run_time=max(1, T["c1"] - .35 - self.renderer.time))
        self.out(tg); L = Painted(later, env=0., g=0., z=0.); tg = tag(); self.swap([Q], [L, tg]); h = plate("2026: milder questions", 0, 3.35, 48); self.play(FadeIn(h), L.to("env", 1), L.to("z", .16, rate_func=linear), run_time=1.4); self.on("c1", "gaps", d=-.1); self.play(L.to("g", 1), L.to("z", .62, rate_func=linear), run_time=self.left("c1", "two", d=-.25)); self.on("c1", "two", d=-.2); self.out(h); h = plate("two groups: this is faking", 0, 3.35, 48); s = src("Nair et al. 2026 · Mitrani Hadida et al. 2026"); self.play(FadeIn(h), FadeIn(s), L.to("z", .72, rate_func=linear), run_time=.4); self.play(L.to("z", 1, rate_func=linear), run_time=self.left("c1", "another", d=-.25))
        self.on("c1", "another", d=-.2); self.out(h, s, tg); C = Painted(chart, a=0., b=0.); s = src("percentage points · Mehta 2026 (PRISM), Table 2"); self.swap([L], [C, s]); self.play(C.to("a", 1), run_time=1.3); self.on("c1", "they", d=-.2); self.play(C.to("b", 1), run_time=1.3)
        self.until(T["d1"] - .3); self.out(s); E = Painted(end, z=0.); tg = tag(); self.swap([C], [E, tg]); h = plate("some models, sometimes", 0, 3.25, 54); self.play(E.to("z", .4, rate_func=linear), run_time=1.0); self.play(FadeIn(h), E.to("z", .55, rate_func=linear), run_time=.35); self.play(E.to("z", 1, rate_func=linear), run_time=END - .4 - self.renderer.time); self.close(END)
