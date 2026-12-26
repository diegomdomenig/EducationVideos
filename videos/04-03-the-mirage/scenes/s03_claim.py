"""4.3, scene 3: the other explanation. The quote is from the abstract of Schaeffer et al. 2023."""
import json, pathlib, sys
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "tools"), str(HERE.parent / "experiments")]
from style import *
FIG = json.loads((HERE.parent / "data/paper_figures.json").read_text())

T = dict(a1=0.6, a2=5.4, a3=15.4)
END = 18.9

MUSIC = [(0, .3), (6, .4), (13, .2), (15, .9), (18, .8)]


class Claim(TimedScene):
    def construct(self):
        pg = sheet(6.0, 7.0); w = lambda s, z, y, wt="MEDIUM", c=PENCIL: words(s, z, c, wt).move_to([0, y, 0])
        title = VGroup(w("Are Emergent Abilities of Large", 26, 2.75, "SEMIBOLD"), w("Language Models a Mirage?", 26, 2.35, "SEMIBOLD")); who = w("Rylan Schaeffer, Brando Miranda, Sanmi Koyejo", 16, 1.88); uni = w("Stanford University", 16, 1.60, c="#6B675C")
        body = VGroup(w("Abstract", 17, 1.12, "SEMIBOLD"), ink_lines(4.7, 5).move_to([0, .45, 0]), ink_lines(5.1, 14, last=.4).move_to([0, -1.75, 0])); page = VGroup(pg, title, who, uni, body)
        page.shift(DOWN * 8); src = cite("Schaeffer, Miranda & Koyejo 2023"); self.until(.2); self.play(page.animate.shift(UP * 8), FadeIn(src), run_time=1.3, rate_func=rush_from)
        self.until(T["a2"]); self.play(page.animate.scale(.86).move_to([-3.95, 0, 0]), run_time=.9)
        q = [("“… the researcher’s choice of metric", 0), ("rather than due to", 1), ("fundamental changes in model", 2), ("behavior with scale …”", 3)]
        ls = typed([s for s, _ in q], -.55, 1.0, 32, .72)
        mark = highlight(ls[0], opacity=.9); hot = ls[0].copy().set_color(PENCIL)
        self.until(T["a2"] + 2.4); self.play(FadeIn(ls[0], shift=UP * .1), run_time=.6); self.until(T["a2"] + 3.4); self.play(swipe(mark), FadeIn(hot), run_time=.9); 
        for k, t in ((1, 4.9), (2, 5.9), (3, 7.3)): self.until(T["a2"] + t); self.play(FadeIn(ls[k], shift=UP * .1), run_time=.6)
        # the ruler itself
        big = ruler(GOLD, "", 0, -3.0, 3.0, width=.95); big = big[:-1].rotate(-PI / 2).move_to([0, -.2, 0]).scale(1.95); big[0].set_fill(opacity=1).stretch(1.035, 0)
        for o in big[52:]: o.rotate(PI / 2).scale(.82).shift(UP * .12)
        self.until(T["a3"] - .2); self.play(FadeOut(VGroup(page, ls, mark, hot)), FadeOut(src), run_time=.5)
        self.play(FadeIn(big, shift=RIGHT * 2.5), run_time=.9, rate_func=rush_from)
        shine = Line(big[0].get_corner(UL) + RIGHT * .15, big[0].get_corner(UR) + LEFT * .15, color="#FFFFFF", stroke_width=7); self.play(ShowPassingFlash(shine, time_width=.3), run_time=1.0)
        self.until(END - .5); self.play(FadeOut(big), run_time=.5); print("animations:", self.renderer.num_plays)
