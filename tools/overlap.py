"""Finds labels that cover each other, run off their card or leave the frame, without drawing anything:

    python tools/overlap.py videos/<video> [scene ...]        # all scenes if none is named; two run at a time

It goes through each scene and looks at every text twice a second. Text painted inside a `Painted` picture is invisible to it, and so is a label that
lies on a painted object, so the draft sheet still has to be looked at. A text that is meant to sit on another one can be left out: t.may_overlap = True.
"""
import pathlib, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
EVERY = .5                  # seconds between two looks
W, H = 14.222 / 2, 4.0      # half the frame
SEEN = .5                   # a text fainter than this counts as gone, so that cross-fades are not reported


def strength(m):
    """How visible a shape is. Fades change the opacity of its fill, or of its line if it has no fill."""
    try: return max(float(m.get_fill_opacity()), float(m.get_stroke_opacity()) if m.get_stroke_width() > 0 else 0.)
    except Exception: return 0.


def box(ms):
    import numpy as np
    p = [m.points for m in ms if len(m.points)]
    if not p: return None
    p = np.concatenate(p); return p[:, 0].min(), p[:, 1].min(), p[:, 0].max(), p[:, 1].max()


def texts(scene, Text):
    """Every visible text as (words, box, layer, object), and the solid plates that may hide what lies below them."""
    from manim import Rectangle
    found, plates, order = [], [], 0

    def visit(m, z):
        nonlocal order
        order += 1; z = max(z, getattr(m, "z_index", 0)); own = getattr(m, "now", None); said = m.text if isinstance(m, Text) else own[0] if isinstance(own, tuple) and own and isinstance(own[0], str) else None
        if said is not None:
            letters = [g for g in m.family_members_with_points() if strength(g) >= SEEN]; b = box(letters)
            if b and said.strip() and not getattr(m, "may_overlap", False): found.append((" ".join(said.split()) if own or len(m.submobjects) >= len(said) or said[0] != "x" else said[1:], b, (z, order), m))
            return
        if isinstance(m, Rectangle) and m.get_fill_opacity() > .8: plates.append((box([m]), (z, order)))
        for s in m.submobjects: visit(s, z)
    for m in scene.mobjects: visit(m, 0)
    hidden = lambda b, k: any(p and p[0] <= b[0] and p[1] <= b[1] and p[2] >= b[2] and p[3] >= b[3] and at > k for p, at in plates)
    return [t for t in found if not hidden(t[1], t[2])], [p for p in plates if p[0]]


def problems(ts, plates):
    for i, (s, b, at, m) in enumerate(ts):
        under = [p for p, k in plates if k < at and p[0] < b[0] < p[2] and p[1] < (b[1] + b[3]) / 2 < p[3] and p[2] - p[0] < 13]        # the cards on which this text begins
        if under and (c := min(under, key=lambda p: (p[2] - p[0]) * (p[3] - p[1])))[2] + .02 < b[2]: yield f"'{s[:40]}' runs off its card"
        out = max(-W - b[0], b[2] - W, -H - b[1], b[3] - H)
        if out > .02 and b[2] > -W and b[0] < W and b[3] > -H and b[1] < H: yield f"'{s[:40]}' leaves the frame"
        for r, c, _, n in ts[i + 1:]:
            w, h = min(b[2], c[2]) - max(b[0], c[0]), min(b[3], c[3]) - max(b[1], c[1])
            if w > .04 and h > .04 and w * h > .06 * min((b[2] - b[0]) * (b[3] - b[1]), (c[2] - c[0]) * (c[3] - c[1])): yield f"'{s[:40]}' and '{r[:40]}' cover each other"


def watch(path, cls):
    """Runs one scene. Time passes in large steps, and pictures are neither painted nor drawn."""
    from manim import Scene, Text
    from manim.camera.camera import Camera
    from manim.mobject.types.image_mobject import AbstractImageMobject
    Camera.capture_mobjects = lambda *a, **k: None; AbstractImageMobject.update = lambda self, *a, **k: self; log = {}

    def note(scene, t):
        for p in problems(*texts(scene, Text)): log.setdefault(p, []).append(t)
    normal = Scene.play_internal

    def play_internal(self, skip_rendering=False):
        if self.stop_condition is not None: return normal(self, skip_rendering)
        self.duration = self.get_run_time(self.animations); start = self.renderer.time; rate = self.camera.frame_rate; frames = max(1, round(self.duration * rate)); n = max(1, int(self.duration / EVERY)); self.last_t = 0.
        for k in range(1, n + 1):
            t = self.duration * k / n
            if k == n: break
            self.renderer.time = start + t; self.update_to_time(t); note(self, start + t)
        self.renderer.time = start + frames / rate; self.update_to_time(self.duration)
        for a in self.animations: a.finish(); a.clean_up_from_scene(self)
        self.update_mobjects(0); self.renderer.static_image = None; note(self, self.renderer.time)
    Scene.play_internal = play_internal
    import atexit
    atexit.register(lambda: [print(f"  {min(t):6.1f} to {max(t):.1f} s  {p}") for p, t in sorted(log.items(), key=lambda x: min(x[1])) if len(t) > 1])       # a single look is a passing moment
    from manim.__main__ import main
    sys.argv = ["manim", "render", "--dry_run", "-r", "1920,1080", "--fps", "30", "--disable_caching", "-v", "ERROR", "--progress_bar", "none", "--media_dir", sys.argv[4], path, cls]; main()


def one(video, name):
    import tempfile
    f = video / "scenes" / f"{name}.py"; cls = re.findall(r"^class (\w+)", (ROOT / f).read_text(), re.M)[-1]
    with tempfile.TemporaryDirectory() as d: p = subprocess.run([sys.executable, __file__, "--watch", str(f), cls, d], cwd=ROOT, capture_output=True, text=True)
    lines = [l for l in p.stdout.splitlines() if re.match(r"  +[\d.]+ to ", l)]
    return f"{name}: " + ("could not be checked\n" + (p.stderr + p.stdout)[-700:] if p.returncode else f"{len(lines)} to look at" if lines else "clean") + "".join("\n" + l for l in lines)


if __name__ == "__main__":
    if sys.argv[1:2] == ["--watch"]: watch(sys.argv[2], sys.argv[3])
    elif len(sys.argv) < 2: sys.exit(__doc__)
    else:
        video = pathlib.Path(sys.argv[1].rstrip("/")); names = sys.argv[2:] or sorted(f.stem for f in (ROOT / video / "scenes").glob("s[0-9]*.py"))
        with ThreadPoolExecutor(2) as pool:
            for r in pool.map(lambda n: one(video, n), names): print(r, flush=True)
