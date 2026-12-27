"""2.9, scene 10: every number has a place, and the machine writes."""
from kit import *

T = dict(a1=0.6, a2=4.5, a3=9.8, b1=12.9, b2=19.0, b3=23.0)
END = 31.3
MUSIC = [(0, .55), (5, .7), (13, .7), (19, .8), (26, .6)]
OUT = [w.replace("\n", "¶").strip() for w in list(json.loads((DATA / "writes.json").read_text()).values())[0]]


class Place(VoiceScene):
    T, sid = T, "s10_place"
    def construct(self):
        m = Machine(start=520., cam=4.4, foot=2.0, top=99., att1=.2, mlp1=.2, a12=.3, **SIDE); b = Bill(words=1., places=1., blocks=12., norm=1.); f, tt = frame(), total_of(b); F = feet8(m); self.add(m, f, b, tt, F); self.wait(.2); self.on("a1", "closed", d=-.3); self.play(m.to("att1", 0), m.to("mlp1", 0), m.to("a12", 0), run_time=.5)
        self.on("a2", "where", d=-.4); m.set(attx=1., mlpx=1., others=1., beadx=.5); self.play(F.animate.set_opacity(0), *[m.to(k, 1) for k in ("att1", "mlp1", "att2", "mlp2", "a12", "b12", "a7", "b8", "a5")], run_time=.5); self.remove(F); self.play(m.to("cam", ROOF + .5), run_time=self.left("a3", None, d=-.1), rate_func=lambda u: float(ease(0, 1, u))); m2 = far(-4.6, stretch=1.8, start=540., attx=1., mlpx=1.); pc = VGroup(sheet(6.6, 1.7).move_to([1.35, .5, 0]), label("page 4:  117M", 1.35, .24, 60, PENCIL, "BOLD")); self.add(m2); self.swap(m2.to("shell", 1), keep=(m2, b, f, tt), t=.4)
        self.on("a3", "slip", d=-1.2); self.play(FadeIn(pc, shift=UP * .2), run_time=.35); st = Line([1.7, .46, 0], [3.75, .56, 0], color=WRONG, stroke_width=12); self.play(Create(st), run_time=.35); ri = label("124M", 1.35, -1.35, 64, GOLD); self.play(FadeIn(ri), run_time=.3)
        # ---- it writes
        self.until(T["b1"] - .3); w = Machine(start=550., zoom=.132, merge=1., stretch=4.2, cam=22.4, camx=.2, others=0., number=0., attx=1., mlpx=1.); self.add(w); self.swap(w.to("shell", 1), keep=(w,), t=.5); toks = ["until", "the", "cup", "was"]; cur = [None]
        def lay(ts):
            g = VGroup(); u = 0.
            for k, t in enumerate(ts): q = tile(t, 0, -3.35, GOLD if k == len(ts) - 1 and len(ts) > 4 else INK, 34, .82); q.shift(RIGHT * (u + q[0].width / 2)); u += q[0].width + .13; g.add(q)
            return g.shift(RIGHT * (6.4 - u)) if u > 12.6 else g.shift(LEFT * u / 2)
        def show(n): g = lay(toks[-9:]); [self.remove(cur[0])] if cur[0] else None; g.set_z_index(5); cur[0] = g; self.add(g)
        show(0)
        def fire(word, t):
            w.set(pulse=1.35, pulsey=0.); self.play(w.to("pulsey", 48.), run_time=t * .8, rate_func=linear); w.set(pulse=0.); toks.append(word); show(0); self.wait(max(t * .2, .07))
        it = iter(OUT); self.on("b1", "full", d=-1.2); fire(next(it), 1.2); self.on("b1", "stop", d=-.9); fire(next(it), 1.0); self.until(self.t("b1", "off", d=-.2)); t = .85
        for word in it:
            if self.renderer.time > END - 5.6: break
            fire(word, t); t = max(.5, t * .94)
        self.until(END - 5.0); self.clear_but(t=.45); endcard(self, "Don't Read It Twice", END - .1); self.wait(.1); print("animations:", self.renderer.num_plays)
