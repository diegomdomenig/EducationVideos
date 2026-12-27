"""9.5, scene 4: the staircase again, and the critic that a real lab needs."""
from kit import *

T = dict(a1=0.4, b1=11.3, c1=22.3, c2=32.1)
END = 36.5
MUSIC = [(0, .35), (12, .5), (17, .25), (21, .35), (34, .5)]
VAL = [100 * q for q in TOY["three lamps"]["chance"]]; NAMES = ["start", "to kitchen", "lamp off", "to hall", "lamp off", "living room", "lamp off", "good night"]


class Steps(S):
    T, sid = T, "s04_stairs"
    def construct(self):
        # ---- the question first, on the house, then its answer as a column
        A = Stairs(VAL, NAMES, a=0., n=1., walk=0.); il = tag("our toy, calculated"); q = big("chance of a coin from here, in %", -2.3, 3.35, 46, SOFT); self.add(A); self.play(A.to("a", 1), FadeIn(il), run_time=.35); self.play(A.to("n", 7., rate_func=linear), run_time=2.0); self.on("a1", "every", d=-.2); self.play(FadeIn(q), run_time=.35); self.on("a1", "ask", d=0.); self.play(A.to("walk", 3., rate_func=linear), run_time=self.left("a1", "somebody", d=.9)); self.on("a1", "credit", d=-.3); self.play(A.to("cr", 1.), run_time=.6)
        self.on("b1", d=-.25); self.play(A.to("cr", 0.), A.to("walk", 0.), run_time=.6); self.on("b1", "climbs", d=-.4); self.play(A.to("walk", 6., rate_func=linear), run_time=self.left("b1", "19", d=.6)); self.on("b1", "goodnight", d=-.1); A.set(fall=0.); self.play(A.to("n", 8.), run_time=.3); self.on("b1", "gone", d=-.4); self.play(A.to("walk", 7., rate_func=linear), A.to("fall", 1., rate_func=rush_into), run_time=.6); self.on("b1", "all", d=-.2); self.play(A.to("cr", 1.), run_time=.6)
        # ---- a real run
        B = Long(a=0., grow=.02, coin=1., x1=4.3, pace=.068); il2 = tag(); self.on("c1", "but", d=-.35); self.swap([A, q, il], [B, il2], t=.45); self.play(B.to("grow", 1., rate_func=linear), run_time=.6); self.on("c1", "critic", d=-.3); ct = big("critic", 5.7, 2.75, 46); self.play(B.to("tow", 1.), FadeIn(ct), run_time=.4); self.on("c1", "estimates", d=-.3); self.play(B.to("scan", .95, rate_func=linear), run_time=1.6); self.on("c1", "thrown", d=-.2); self.play(B.to("tow", 0.), B.to("scan", 0.), FadeOut(ct), run_time=.6)
        self.on("c2", d=-.1); qm = big("hundreds of steps, one coin", -1.2, 3.0, 56); self.play(FadeIn(qm), B.to("x1", 6.7), run_time=.6); self.close(END)
