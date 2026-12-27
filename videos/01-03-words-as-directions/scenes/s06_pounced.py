"""1.3, scene 6: teach the small machine something about the cat only, and look at the ferret. Every step is computed in experiments/only_the_cat.py."""
from kit import *

T = dict(a1=0.5, a2=2.4, a3=5.3, a4=10.1, a5=17.1, b1=21.4, b2=26.9, c1=33.4, d1=38.8, d2=40.8, d3=48.9)
END = 54.8
MUSIC = [(0, .4), (14, .3), (18, .05), (21, .6), (27, 1), (34, .7), (42, .5), (52, .6)]
J = json.loads((DATA / "pounced.json").read_text()); ST = J["steps"]; AS = np.array([s["answers"] for s in ST]); WS = {w: np.array([s["words"][w] for s in ST]) for w in ST[0]["words"]}
soft = lambda s: np.exp(s - s.max()) / np.exp(s - s.max()).sum()


def mix(P, k): i = min(int(k), len(P) - 2); return P[i] + (P[i + 1] - P[i]) * (k - i)


class Pounced(TimedScene):
    def construct(self):
        # ---- the frame where scene 5 came to rest
        ill = tag("our small example: two dimensions, invented arrows"); k, sway = ValueTracker(0), ValueTracker(0); names = J["names"]
        def tip(j):
            v = mix(AS[:, j], k.get_value()); a = sway.get_value() * .10 * np.sin(self.renderer.time * 3 + 2 * j); return np.array([v[0] * np.cos(a) - v[1] * np.sin(a), v[0] * np.sin(a) + v[1] * np.cos(a)])
        M = Plane(self, lambda: [tip(j) for j in range(4)], [LIGHT[w] for w in names], level=1); at = M.at; off = {"chased": (.35, .42), "slept": (.35, -.60), "parked": (.85, -.66)}
        def answer(j, w): p = at(tip(j)); seen = float(np.clip((p[0] + 7.6) / .5, 0, 1)); return VGroup(arr(at((0, 0)), p, SOFT, 10, .38), *([label(w, p[0] + off[w][0], p[1] + off[w][1], 38, INK).set_stroke(BG, 8, background=True).set_opacity(seen)] if seen > 0 else []))
        ans = [always_redraw(lambda j=j, w=w: answer(j, w)) for j, w in enumerate(names[:3])]
        G = ValueTracker(0); where = lambda w: mix(WS[w], k.get_value()) + (np.array([0, -.0231]) * (1 - G.get_value()) if w == "cat" else 0); clear = lambda t: t.set_stroke(BG, 9, background=True); side = {"cat": lambda: np.array([.451 * (1 - G.get_value()), .493 + .067 * G.get_value(), 0]), "ferret": lambda: -side["cat"](), "car": lambda: UP * .56, "van": lambda: DOWN * .56};      # names start where scene 5 left them
        dots, labs = {}, {}; shine = {w: ValueTracker(1) for w in WS}
        for w in ("car", "van", "cat", "ferret"): c = GOLD if w == "ferret" else INK; dots[w] = glow_dot(at(where(w)), .20 if w == "ferret" else .19 if w == "cat" else .18, c).add_updater(lambda m, w=w: m.move_to(at(where(w)))); labs[w] = clear(label(w, 0, 0, 42, c)).add_updater(lambda m, w=w: m.move_to(at(where(w)) + side[w]())); M.lights.append((lambda w=w: where(w), c, shine[w].get_value))
        self.add(M, ill, *ans, *dots.values(), *labs.values()); O = at((0, 0)); self.until(T["a1"] + .3); self.play(shine["cat"].animate(rate_func=there_and_back).set_value(2.2), G.animate.set_value(1), run_time=1.1)

        # ---- a word that has no direction yet
        self.until(T["a2"] + 1.0); new = tile("pounced", O[0], 2.9, INK, 48, 1.15); self.play(FadeIn(new, shift=DOWN * .2), run_time=.5); self.until(T["a3"]); z = Circle(.2, stroke_color="#FFF3C9", stroke_width=7, fill_color=BG, fill_opacity=1).move_to(O); zl = clear(label("pounced", O[0] - 1.05, O[1] + .5, 38, "#FFF3C9"))
        self.play(new.animate.scale(.2).move_to(O).set_opacity(0), FadeIn(z, scale=2), run_time=.7); self.remove(new); self.play(FadeIn(zl), run_time=.3)
        self.until(T["a3"] + 2.5); self.play(sway.animate.set_value(1), run_time=.5); self.until(T["a3"] + 4.2); self.play(sway.animate.set_value(0), run_time=.4)

        # ---- the only sentence it reads, and two chances to watch
        lines = VGroup(*[typed(["the cat pounced"], 3.05, -1.25 - .54 * j, 36, 0, INK)[0] for j in range(5)]); self.until(T["a4"] + 2.0); self.play(LaggedStart(*[FadeIn(l, shift=LEFT * .3) for l in lines], lag_ratio=.25), run_time=1.8)
        head = typed(["chance of “pounced”"], 3.05, 2.95, 28, 0, "#FFF3C9")[0]; bx, bw = 3.05, 5.6; rows = {"cat": 1.72, "ferret": .30, "car": -1.25}; p = lambda w, q: float(soft(mix(AS, q) @ mix(WS[w], q))[3]); lag = {"cat": k, "ferret": ValueTracker(0), "car": ValueTracker(0)}
        def bar(w):
            v = p(w, lag[w].get_value()); return VGroup(Rectangle(width=max(.03, bw * v), height=.56, stroke_width=0, fill_color=INK, fill_opacity=.95).move_to([bx, rows[w], 0], aligned_edge=LEFT), words(f"{100 * v - .02:.0f}%", 44, INK, "BOLD").move_to([bx + bw * v + .16, rows[w], 0], aligned_edge=LEFT))
        nm = {w: typed([f"after “{w}”"], bx, y + .44, 30, 0, GOLD if w == "ferret" else INK)[0] for w, y in rows.items()}; B = {w: always_redraw(lambda w=w: bar(w)) for w in rows}
        self.until(T["a4"] + 5.0); self.play(FadeIn(head), *[FadeIn(nm[w]) for w in ("cat", "ferret")], *[FadeIn(B[w]) for w in ("cat", "ferret")], run_time=.6)
        self.until(T["a5"] + .4); q = label("?", 6.05, rows["ferret"] - .28, 80, GOLD); r = Circle(.25, color=GOLD, stroke_width=6).move_to(at(where("ferret"))); self.play(FadeIn(q, scale=1.4), r.animate.scale(5).set_stroke(opacity=0), shine["ferret"].animate.set_value(1.9), run_time=.9)
        self.remove(r)

        # ---- five times "the cat pounced"
        P = always_redraw(lambda: VGroup(arr(at((0, 0)), at(tip(3)), "#FFF3C9", 15, .5), clear(label("pounced", max(at(tip(3))[0], at(where("cat"))[0] + .9), at(tip(3))[1] + 1.25, 36, "#FFF3C9")).set_opacity(min(1, k.get_value())))); self.until(T["b1"] - .2); self.play(FadeOut(z), FadeOut(zl), run_time=.2); self.add(P, *[dots[w] for w in ("cat", "ferret")], *[labs[w] for w in ("cat", "ferret")])
        each = (self.real(T["b1"]) + 4.1 - self.renderer.time) / 5
        for j in range(5): self.play(k.animate(rate_func=smooth).set_value(j + 1), lines[j].animate(rate_func=smooth).set_opacity(.22), ShowPassingFlash(Line(lines[j].get_left() + LEFT * .1, at(where("cat")) + RIGHT * .3, stroke_width=6, color="#FFF3C9"), time_width=.5), run_time=each)

        # ---- and the ferret, which it never read about
        self.until(T["b2"] + .2); self.play(FadeOut(q), run_time=.2); self.play(lag["ferret"].animate(rate_func=smooth).set_value(5), M.to("pulse", .8), run_time=2.2); rs = [Circle(.25, color=GOLD, stroke_width=7).move_to(at(where("ferret"))) for _ in range(2)]; self.play(LaggedStart(*[c.animate.scale(6).set_stroke(opacity=0) for c in rs], lag_ratio=.3), run_time=.8); self.remove(*rs)
        self.until(T["b2"] + 3.6); nv = VGroup(typed(["0 sentences"], 3.05, -1.75, 48, 0, GOLD)[0], typed(["about the ferret"], 3.05, -2.4, 36, 0, GOLD)[0]); self.play(FadeOut(lines), FadeIn(nv), run_time=.5)
        self.until(T["c1"] - .1); mid = (where("cat") + where("ferret")) / 2; self.play(*M.look(2.95, mid, (-.35, .05)), M.to("pulse", 1.3), run_time=1.6); self.until(T["c1"] + 2.5); self.play(shine["ferret"].animate(rate_func=there_and_back).set_value(3), FadeOut(nv), run_time=.8); self.play(FadeIn(nm["car"]), FadeIn(B["car"]), *M.look(2.55, to=(-1.45, .05)), run_time=.7); self.play(lag["car"].animate.set_value(5), run_time=.9)

        # ---- back to the opening: almost the same rows in, almost the same guess out
        self.until(T["d1"] - .5); self.play(*[FadeOut(o) for o in self.mobjects if o is not M], M.to("level", 0), run_time=.5); self.remove(M); sky = Sky(self, level=0, zoom=1.2, dust=1.1); sky.show[:] = 0; self.add(sky); [m.clear_updaters() for m in (*dots.values(), *labs.values())]; il2 = tag("illustration: invented positions and chances")
        A = strip(["the", "cat", "chased", "the", ""], 0, 3.1, 28, .08, h=.80, empty=1.05); A.scale(min(1, 6.45 / A.width)); A.move_to([-3.45, 3.1, 0]); F = strip(["the", "ferret", "chased", "the", ""], 0, 3.1, 28, .08, h=.80, empty=1.0); F.scale(min(1, 6.45 / F.width)); F.move_to([3.45, 3.1, 0])
        Q = {"the": (0, 1.78), "chased": (0, -1.62), "cat": (-.55, .32), "ferret": (.5, -.12)}; stars = {w: glow_dot([*q_, 0], .21, GOLD if w == "ferret" else INK) for w, q_ in Q.items()}
        nn = {"the": label("the", 0, 2.12, 40), "chased": label("chased", 0, -2.4, 40), "cat": label("cat", -.55, .68, 40), "ferret": label("ferret", .28, -.78, 40, GOLD)}
        def thread(t, w, s): a = t.get_bottom(); b = np.array([*Q[w], 0]); g = min(1.9, .75 * abs(a[0] - b[0])); return CubicBezier(a, a + DOWN * min(1.3, .55 * (a[1] - b[1])), b + RIGHT * s * g, b + RIGHT * s * .24, stroke_width=4, color=GOLD if w == "ferret" else INK, stroke_opacity=.75 if w in ("cat", "ferret") else .5)
        TA = [thread(A[i], w, -1) for i, w in enumerate(("the", "cat", "chased", "the"))]; TB = [thread(F[i], w, 1) for i, w in enumerate(("the", "ferret", "chased", "the"))]
        self.play(FadeIn(F, shift=UP * .15), FadeIn(il2), sky.to("level", 1), run_time=.5); self.until(T["d2"] + .1); self.play(FadeIn(A, shift=UP * .15), *[FadeIn(s, scale=.3) for s in stars.values()], *[FadeIn(n) for n in nn.values()], run_time=.6)
        self.until(T["d2"] + 1.7); self.play(LaggedStart(*[Create(t) for t in (TA[0], TB[0], TA[2], TB[2], TA[3], TB[3])], lag_ratio=.12), run_time=1.6); self.until(T["d2"] + 3.8); self.play(Create(TA[1]), Create(TB[1]), run_time=.7); ring = Circle(1.32, color=INK, stroke_width=5).move_to([0, .1, 0]); self.play(Create(ring), run_time=.5)
        ps = (("mouse", .34, .31), ("ball", .23, .20), ("rabbit", .13, .17)); LB, RB = [bars([(w, (a, b)[j]) for w, a, b in ps], x, -1.78, 7.6, .66, 38, .54, name_w=1.75) for j, x in enumerate((-6.45, 2.0))]; f = [typed([s], x, -1.17, 27, 0, INK)[0] for s, x in (("next word, after the cat", -6.45), ("next word, after the ferret", 2.0))]
        self.until(T["d2"] + 5.5); self.play(*[FadeIn(x) for x in f], FadeIn(LB[0]), FadeIn(RB[0]), run_time=.4); self.play(grow(LB[1]), grow(RB[1]), run_time=1.0)
        self.until(T["d3"] + .4); self.play(*[ShowPassingFlash(t.copy().set_stroke(INK, 7, 1), time_width=.5) for t in TA], run_time=1.0); self.until(T["d3"] + 1.7); self.play(*[ShowPassingFlash(t.copy().set_stroke(GOLD, 7, 1), time_width=.5) for t in TB], pop(VGroup(RB[0], RB[1]), 1.06), run_time=1.1)
        self.until(END - .5); self.play(*[FadeOut(o) for o in self.mobjects if o is not sky], sky.to("level", 0), run_time=.5); print("animations:", self.renderer.num_plays)
