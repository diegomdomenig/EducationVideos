"""Pieces shared by the scenes of 1.8. Tiles, suitcases, packers and arrows come straight from 1.7's kit, so that they are the same."""
import json, pathlib, re, sys, types
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; DATA = HERE.parent / "data"; sys.path[:0] = [str(HERE.parents[2] / "tools")]
from style import *

PAPERS = json.loads((DATA / "paper.json").read_text()); WORDS = json.loads((DATA / "word_times.json").read_text()); NODE, SHELL, WIRE, SOFT = "#1B1F2B", "#2B3142", "#59617A", "#A7AEBD"
A = lambda x, y: np.array([x, y, 0.]); rgb = lambda c: np.array(ManimColor(c).to_rgb())
ease = lambda a, b, t: (lambda x: x * x * (3 - 2 * x))(np.clip((t - a) / (b - a), 0, 1)); mix = lambda a, b, x: interpolate_color(ManimColor(a), ManimColor(b), float(np.clip(x, 0, 1)))
EN, FR, W = PAPERS["english"], PAPERS["french"], np.array(PAPERS["weights"])          # the paper's Figure 3(a)
DOC = "An admitting privilege is the right of a doctor to admit a patient to a hospital or a medical centre to carry out a diagnosis or a procedure, based on his status as a health care worker at a hospital.".split()
LONG = "And there are thorny mechanical questions that must be resolved during that time, like how to balance the state's mandate of “adequate access” to licensed marijuana with its prohibitions on cannabis businesses within 1,000 feet of a school, park, playground or child care center.".split()


class VoiceScene(TimedScene):
    """self.on("c1", "minus", 2) waits until the third "minus" of line c1 is spoken."""
    T, sid = {}, ""

    def setup(self): self.base = VMobject().add_updater(lambda m: m); self.add(self.base)      # an empty first object that "moves": manim then redraws everything in the right order

    def t(self, line, word=None, n=0, d=0.0):
        if word is None: return self.T[line] + d
        hits = [s for w, s in WORDS[self.sid][line] if w == word]
        if len(hits) <= n: raise ValueError(f"{line}: no '{word}' number {n} in {[w for w, _ in WORDS[self.sid][line]]}")
        return self.T[line] + hits[n] + d

    def on(self, line, word=None, n=0, d=-.1): self.until(self.t(line, word, n, d))
    def left(self, line, word=None, n=0, d=0., least=.3): return max(least, self.t(line, word, n, d) - self.renderer.time)
    def out(self, *keep, t=.4):
        ms = [m for m in self.mobjects if m not in keep and m is not self.base]
        for m in ms: m.clear_updaters()
        self.play(*[FadeOut(m) for m in ms], run_time=t)


# ---- tiles, packers, suitcases and sparks are 1.7's own. Its data files don't travel with this video, and nothing here needs them
_f = HERE.parents[1] / "01-07-the-suitcase-problem" / "scenes" / "kit.py"; _k = types.ModuleType("kit17"); _k.__file__ = str(_f)
exec(compile(re.sub(r'json\.loads\(\(DATA / "\w+\.json"\)\.read_text\(\)\)', "{}", _f.read_text()), "kit17", "exec"), _k.__dict__)
globals().update({n: getattr(_k, n) for n in "tile strip flow pill tag note blame grow beam lamp packer case Case rng some Sparks melt vanish".split()})


def endcard(scene, title, end, size=58):
    nx, ti = label("Next", 0, .65, 27, DIM), label(title, 0, -.25, size, INK); scene.play(FadeIn(nx), FadeIn(ti), run_time=.5); scene.until(end - .5); scene.play(FadeOut(nx), FadeOut(ti), run_time=.5)


# ---- new in 1.8: beams of light whose brightness is a weight
def shaft(a, b, wa, wb, light, color=GOLD, soft=3):
    """A beam from a to b, wa wide at its source and wb wide where it lands, softer at the edges."""
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / (np.linalg.norm(b - a) + 1e-9); n = np.array([-u[1], u[0], 0.]); g = VGroup()
    for k in range(soft): f = 1 - .3 * k; g.add(Polygon(a + n * wa * f / 2, b + n * wb * f / 2, b - n * wb * f / 2, a - n * wa * f / 2, stroke_width=0, fill_color=color, fill_opacity=float(light) / soft))
    return g


def shine(m, a, b, wa, wb, light, **k):
    """Let the beam m run out from a to b."""
    a, b = np.array(a, float), np.array(b, float); return UpdateFromAlphaFunc(m, lambda q, t: q.become(shaft(a, a + (b - a) * max(.02, t), wa, wa + (wb - wa) * t, light)), **{"run_time": .4, **k})


def cite2(*lines): return VGroup(*[words(s, 17, DIM).move_to([6.8, -3.35 - .3 * k, 0], aligned_edge=RIGHT) for k, s in enumerate(lines)])


def table(wall=True):
    """The counter as 1.7's last scene leaves it. Parts: counter, second packer, wall."""
    cnt = Line(A(-14, -1.75), A(14, -1.75), stroke_width=4, color=WIRE); w = VGroup(Rectangle(width=.5, height=5.75, stroke_color=WIRE, stroke_width=2, fill_color=SHELL, fill_opacity=1), *[Line([-.25, y, 0], [.25, y, 0], stroke_width=2, color="#48506A") for y in np.arange(-2.5, 2.8, .48)]).move_to([.35, 1.12, 0]).set_z_index(5)
    return cnt, packer(3.4, 1.15, .5), w


def thin(c, w):
    """Thinner outlines for a small case; parts without an outline stay without."""
    for m in c.get_family():
        if len(m.points) and m.get_stroke_width() > w: m.set_stroke(width=w, family=False)
    return c


def has(scene, line, word): return any(w == word for w, _ in WORDS[scene.sid][line])
