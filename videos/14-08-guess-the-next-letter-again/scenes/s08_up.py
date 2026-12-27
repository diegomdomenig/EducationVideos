"""14.8, scene 8: up again, along everything that made the word likely, and out into the room."""
from kit import *

T = dict(a1=1.4, b1=7.1, c1=18.8, d1=25.1)
END = 31.4
MUSIC = [(0, .4), (7, .8), (16.6, .3), (27.8, .2)]


class Up(S):
    T, sid = T, "s08_up"
    def construct(self):
        def foot(m, c, v):
            cam = v["cx"], v["cy"], v["z"]; tower(m, c, *cam, up=1., gold=1., hot={75: v["ht"]} | {j: v["hl"] for j in MINE["last"]}, mist=1., nums=1.); bundle(m, c, cam, 62, FEW, 9., 1., v["go"], 1.); footbars(m, c, cam, gold=1., names=0., glow_=(0, v["gb"])); eighth(m, c, cam, v["b8"], 1., 1., 1., .12); roofbars(c, cam)
        A = Painted(foot, cx=HIGHCAM[0], cy=HIGHCAM[1], z=HIGHCAM[2], ht=0., hl=0., go=0., gb=0., b8=1.); s1, s2 = sign(SIGN[1]), sign(SIGN[2]); self.add(A, s1); self.play(A.to("cx", 89.5), A.to("cy", 4.3), A.to("z", .56), A.to("b8", 0), run_time=1.5); self.go(A, .3, ht=1); self.on("a1", "bar", d=-.2); self.go(A, .5, gb=1); self.on("a1", "because", d=-.2); self.play(A.to("go", 1), A.to("hl", 1, rate_func=squish_rate_func(smooth, .6, 1)), run_time=1.0); self.until(self.T["b1"] - .9)
        # ---- out of the small ball, and left along the strip
        def out(m, c, v):
            cx = v["cx"]; doors(m, c, dict(cx=cx, ring=1., page=1., note=1., fogn=1., thread=v["th"], tx=v["tx"], hlast=v["w0"], hpage=v["w1"], hask=v["w2"], ask=v["w2"], hnote=v["w3"], hq=v["w4"], gold=1.)); X = XT[62] - cx; u = v["w0"]; abs(X) < 14 and paper(c, X, 1.25, 7.6, 2.6, LASTN, clip(2 * u), -.01, 1.0, color="#FBE7B4", k=.8 + .2 * u)
            u = v["w4"]; bubble(c, XT[22] - cx, 1.3, 9.4, 1.95, Q, clip(2 * u), gap=.78); r = v["r"]; r > .06 and ball(m, c, 0, lerp(1.2, 0, clip(r / 8)), r, 1., clear=1., inside=lambda c: tower(m, c, 60., 56., .0677, tiles=False, nums=0.))
        O = Painted(out, cx=XT[62], th=0., tx=97.5, w0=0., w1=0., w2=0., w3=0., w4=0., r=9.4); self.swap([A], [O], .35); self.play(O.to("r", 0, rate_func=rush_from), FadeOut(s1, run_time=.3), O.to("w0", 1, rate_func=squish_rate_func(smooth, .55, 1)), run_time=1.5); self.play(FadeIn(s2), O.to("th", 1), O.to("tx", XT[66]), run_time=.4)
        def leg(word, nth, cx, tx, **k): t = self.left("b1", word, nth, d=.15); self.play(O.to("cx", cx), O.to("tx", tx), *[O.to(a, b, rate_func=squish_rate_func(smooth, .4, 1)) for a, b in k.items()], run_time=t)
        self.on("b1", "note", d=-.1); self.go(O, .3, tx=XT[62]); leg("page", 1, xt(56.5), xt(56.5), w1=1); leg("learned", 1, RINGX, RINGX, w2=1); self.on("b1", "look", d=.1); leg("only", 1, NOTEX, NOTEX, w3=1); leg("somebody", 1, XT[22], XT[22], w4=1); self.until(self.T["c1"] - .9)
        # ---- the answer, and the room again
        tx, ty, tk = TAB; full = 1 / tk
        def scr_(m, c, v): glass(c); answer(m, c, lambda i: 1. if 1 < i < 7 else clip(v["w"] - .16 * i), q=1., gold=1., g=0.)
        def rm(m, c, v):
            if v["u"] > .999: scr_(m, c, v)
            else:
                with view(c, v["cx"], v["cy"], v["z"]): room(m, c, v, lambda c: scr_(m, c, v))
        R = Painted(rm, u=1., w=0., cx=tx, cy=ty, z=full, fin=0., wave=0., tap=0., look=.8, lean=1., brow=0., talk=0., yawn=0., dlook=0., turn=.5, laugh=0.); self.swap([O], [R], .45); self.play(R.to("w", 6.3, rate_func=linear), run_time=1.5); self.on("c1", "chapters", d=-.2); R.set(u=0.); self.go(R, 2.1, cx=2.3, cy=.05, z=1.5); self.go(R, .5, lean=0, look=.2, dlook=1)
        self.on("d1", "never", d=-.25); self.go(R, .45, wave=1, brow=1, talk=.6); self.until(self.T["d1"] + 2.75); self.go(R, .5, wave=0, talk=0); self.go(R, .8, tap=1, cx=0, cy=0, z=1., look=.6); self.go(R, .4, laugh=1); self.go(R, .9, laugh=.6); self.go(R, .4, tap=0, laugh=0, yawn=1); self.until(END - .35); self.play(R.to("yawn", 0), FadeOut(s2), run_time=.3); self.until(END)
