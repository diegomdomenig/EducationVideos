"""5.4, scene 2: everything you could do, as a tree. 27 leaves, one golden. Thickness is probability."""
from kit import *

T = dict(a1=0.5, b1=12.3, c1=24.8, d1=29.6, d2=42.5)
END = 52.4
MUSIC = [(0, .4), (8, .6), (14, .7), (22, .3), (25, .8), (29, .5), (40, .6), (50, .4)]


class Count(VoiceScene):
    T, sid = T, "s02_tree"
    def construct(self):
        t = Tree(grow=0., leaves=1., a=1.); S = t.tiles(); start = VGroup(*[big(n, x, .2, 2.1) for n, x in zip((3, 5, 7), (-3.4, 0, 3.4))]); self.play(FadeIn(start), run_time=.4)
        self.on("a1", "pick", d=-.2); pairs = ((0, 1), (0, 2), (1, 2)); fr = lambda i, j: RoundedRectangle(width=start[j].get_right()[0] - start[i].get_left()[0] + .5, height=2.7, corner_radius=.3, stroke_color=GOLD, stroke_width=7).move_to([(start[i].get_x() + start[j].get_x()) / 2, .2, 0])
        three = label("3 pairs", 0, -2.3, 54, GOLD, "BOLD"); f = VMobject()
        def light(k): return [start[i].animate.set_opacity(1. if i in pairs[k] else .22) for i in range(3)]
        self.play(*light(0), run_time=.4); self.on("a1", "3", 0, d=-.25); self.play(*light(1), FadeIn(three), run_time=.35); self.wait(.35); self.play(*light(2), run_time=.35); self.on("a1", "add", d=-.45); self.play(*[s.animate.set_opacity(1) for s in start], run_time=.2)
        sg = VGroup(*[words(s, 110, INK, "BOLD").move_to([x, 2.75, 0]) for s, x in zip("+−×", (-3.4, 0, 3.4))]); self.play(FadeIn(sg[0], shift=DOWN * .3), run_time=.2); self.on("a1", "subtract", d=-.15); self.play(FadeIn(sg[1], shift=DOWN * .3), run_time=.2); self.on("a1", "multiply", d=-.15); self.play(FadeIn(sg[2], shift=DOWN * .3), run_time=.2)
        pl = t.plates(); nm = t.numbers(secret=True); self.on("a1", "makes", d=-.35); self.add(t); self.play(FadeOut(sg), FadeOut(three), *[ReplacementTransform(a, b) for a, b in zip(start, S)], run_time=.45)
        self.play(t.to("grow", 1.), LaggedStart(*[FadeIn(p) for p in pl], lag_ratio=.14), run_time=1.1); nine = plate("9 first moves", 0, 2.1, 60, GOLD, GOLD); self.play(FadeIn(nine, scale=.9), run_time=.3)
        # ---- two numbers left
        self.on("b1", "2", d=-.3); st = t.plates(STATES); self.play(FadeOut(nine), *[FadeOut(p) for p in pl], *[FadeIn(p) for p in st], run_time=.5); self.on("b1", "sign", d=-.5); self.play(t.to("grow", 2.), LaggedStart(*[FadeIn(n, shift=UP * .15) for n in nm], lag_ratio=.05), run_time=2.0)
        c = plate("27 paths", 4.8, -2.2, 54, GOLD, GOLD); self.on("b1", "paths", d=-.4); self.play(FadeIn(c, scale=.9), run_time=.3)
        t.shots = [(t.time + .25 * k, 1.0, j) for k, j in enumerate((26, 3, 17, 10, 21, 8))]
        self.on("b1", "same", d=-.3); same = [0, 9, 18]; keep = [nm[j].copy().clear_updaters().set_color(GOLD).scale(1.2) for j in same]; self.play(*[n.animate.set_opacity(.25) for j, n in enumerate(nm) if j not in same], *[FadeIn(k) for k in keep], *[nm[j].animate.set_opacity(0) for j in same], run_time=.4)
        for j in same: t.lit = j; self.play(t.to("path", 1.), run_time=.3); self.wait(.15); self.play(t.to("path", 0.), run_time=.15)
        self.on("b1", "count", d=-.1); self.play(*[n.animate.set_opacity(1) for n in nm], *[FadeOut(k) for k in keep], Indicate(c, color=GOLD), run_time=.6)
        # ---- one of them wins
        self.on("c1", "1", d=-.2); gn = t.numbers(); self.play(FadeOut(nm[WIN]), FadeIn(gn[WIN]), *[n.animate.set_opacity(.25) for j, n in enumerate(nm) if j != WIN], t.to("dim", .8), t.to("gold", 1.), run_time=.7); nm.submobjects[WIN] = gn[WIN]; self.on("c1", "22", d=-.1); self.play(Flash(t.leaf(WIN) + UP * .5, color=GOLD, flash_radius=.7, line_length=.4, num_lines=14), run_time=.4)
        self.on("c1", "5", d=-.2); g = t.plates(best=True)[2]; self.play(FadeOut(st[2]), FadeIn(g), run_time=.25); t.shots = [(t.time, 2., WIN)]; self.on("c1", "plus", d=-.2); k = plate("15 + 7", -4.75, 1.45, 36, GOLD, GOLD); self.play(FadeIn(k), run_time=.25)
        # ---- the cable
        self.until(self.T["d1"] - .1); st2 = t.plates(); self.play(FadeOut(k), FadeOut(c), FadeOut(g), *[FadeOut(s) for i, s in enumerate(st) if i != 2], *[FadeIn(p) for p in st2], *[n.animate.set_opacity(1) for j, n in enumerate(nm) if j != WIN], t.to("dim", 0.), t.to("gold", 0.), run_time=.6)
        self.on("d1", "cable", d=-.5); self.play(t.to("strands", 1.), run_time=.5); all_ = [m for m in (*nm, *st2, *S)]; z = 2.6; focus = A(0, -1.75)
        # a close-up of the trunk: the same tree, painted larger
        def close(m, c_, v): 
            c_.save(); c_.scale(v["zoom"], v["zoom"]); c_.translate(-focus[0] * (v["zoom"] - 1) / (z - 1), -focus[1] * (v["zoom"] - 1) / (z - 1)); Tree.paint(t2, c_, {k: x.get_value() for k, x in t2.v.items()}); c_.restore(); t2.time = m.time
        t2 = Tree(strands=1.); C = Painted(close, zoom=1., start=t.time); self.add(C); self.remove(t); self.play(C.to("zoom", z), *[m.animate.set_opacity(0) for m in all_], run_time=.55); n27 = plate("27 strands", -4.6, 2.9, 54, GOLD, GOLD); self.on("d1", "27", d=-.2); self.play(FadeIn(n27), run_time=.3)
        self.on("d1", "picks", d=-.1); t2.shots = [(C.time, 2.6, 15), (C.time + 1.2, 2.6, 4), (C.time + 2.3, 2.6, 24)]; self.on("d1", "follows", d=.1); self.play(C.to("zoom", 1.), FadeOut(n27), run_time=.8); self.play(*[m.animate.set_opacity(1) for m in all_], run_time=.3)
        self.on("d1", "thicker", d=-.3); demo = np.ones(27); demo[12:15] = 9; self.add(t); self.remove(C); t.v["strands"].set_value(1.); self.play(t.policy(demo / demo.sum()), run_time=1.0); t.shots = [(t.time + .18 * k, .9, j) for k, j in enumerate((13, 12, 14, 13, 5, 12, 14, 13, 13, 20, 12, 14))]; th = plate("thicker = more likely", 4.15, -2.3, 34, GOLD, GOLD); self.play(FadeIn(th), run_time=.3)
        self.on("d2", "policy", d=-.4); po = plate("policy", -4.6, -2.2, 60, GOLD, GOLD); self.play(FadeIn(po, scale=.9), run_time=.35); self.on("d2", "start", d=-.3); self.play(t.policy(UNIFORM), FadeOut(th), run_time=1.0); e = plate("1 in 27", 4.6, -2.2, 60); self.on("d2", "27", d=-.1); self.play(FadeIn(e), run_time=.3)
        t.shots = [(t.time + .22 * k, 1.1, j) for k, j in enumerate((3, 22, 11, 18, 7, 25, 1, 14, 20, 9, 5, 16))]; self.finish(END)
