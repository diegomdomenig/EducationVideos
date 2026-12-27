"""Render finished scenes on GitHub's free Linux machines, many at once, and add the voice here.

    .venv/bin/python tools/cloud.py videos/01-04-rolling-the-dice s01_tallest s05_line ...        # leaves media/<video>/<scene>.mp4
    .venv/bin/python tools/cloud.py --draft videos/01-04-rolling-the-dice s01_tallest ...  # quick look: media/<video>/draft_<scene>.mp4 and a sheet, look_<scene>.png

A draft is small, has ten frames a second and no glow, and needs no voice track. It prints lines about late animations and empty screens. For frames at other
moments, use tools/look.sh on the saved draft; no need to draw it again.

Final renders need media/<video>/<scene>_voice.wav (tools/mix.py). It pushes the scenes, their data and tools/ to the
PUBLIC branch "render-linux", where .github/workflows/render-linux.yml draws them. Those machines don't have our font, so every piece of text travels as a
ready-made shape (tools/shapes.py). --mac uses GitHub's Macs instead (branch "render"): the wait is long, and the background is a shade more purple, so
never mix the two in one video. The voice never leaves this machine.
"""
import concurrent.futures as cf, hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile, time

import slot

ROOT = pathlib.Path(__file__).resolve().parents[1]; MACS = 5        # GitHub runs five Macs at once. Each has three cores and draws three scenes side by side, unsplit, so no parts can fail to meet


def run(*cmd, env=None, check=True):
    p = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    if check and p.returncode: sys.exit(f"{' '.join(cmd[:4])} failed:\n{p.stderr[-1500:]}")
    return p.stdout.strip()


def length(f, what="format"): return float(run("ffprobe", "-v", "error", *(["-select_streams", "v"] if what == "stream" else []), "-show_entries", f"{what}=duration", "-of", "csv=p=0", str(f)).strip(","))


def describe(video, scene, draft=False):
    f = video / "scenes" / f"{scene}.py"; cls = re.findall(r"^class (\w+)", (ROOT / f).read_text(), re.M)[-1]
    voice = ROOT / "media" / video.name / f"{scene}_voice.wav"
    if draft: return dict(name=scene, scene=str(f), **{"class": cls}, parts="-", seconds=(ROOT / f).with_suffix(".txt").stat().st_size)
    if not voice.exists(): sys.exit(f"{voice.relative_to(ROOT)} is missing: run tools/mix.py first")
    return dict(name=scene, scene=str(f), **{"class": cls}, parts="0,99999", seconds=length(voice))


def idle(limit=18):
    """How many of GitHub's machines (20 for this account at most) are free right now, with two left over for others who send at the same moment."""
    runs = [x for s in ("in_progress", "queued") for x in run("gh", "run", "list", "--workflow", "render-linux.yml", "--status", s, "--json", "databaseId", "-q", ".[].databaseId", check=False).split()]
    with cf.ThreadPoolExecutor(6) as p: busy = sum(p.map(lambda x: int(run("gh", "run", "view", x, "--json", "jobs", "-q", '[.jobs[]|select(.status!="completed")]|length', check=False) or 1), set(runs)))
    return max(0, limit - busy)


def missed(video, name):
    """A note that a scene once stopped for a missing text shape: from then on its text is collected frame by frame."""
    return pathlib.Path.home() / "Library/Caches/EducationVideos" / video.name / f"{name}.missed"


def shapes(video, job, at):
    """Every piece of text in a scene, as shape files: Linux machines don't have our font. Kept in the caches folder until the scene, its helpers or its data change.
    `at` is a frozen copy of the code: writers go on editing while this runs, and shapes of one version don't fit the next."""
    key = hashlib.sha1(b"".join(f.read_bytes() for f in sorted([at / job["scene"], *(at / video / "scenes").glob("[!s]*.py"), *(f for f in (at / video / "data").rglob("*") if f.is_file()), at / "tools/style.py", at / "tools/city.py", *(f for d in (at / "videos").iterdir() if d.name != video.name for f in (d / "scenes").glob("[!s]*.py"))]))).hexdigest()[:12]
    out = pathlib.Path.home() / "Library/Caches/EducationVideos" / video.name / "shapes" / f"{job['name']}_{key}{'_full' if (whole := missed(video, job['name'])).exists() else ''}"
    if not (out / "done").exists():
        turn = None; slot.DIR.mkdir(parents=True, exist_ok=True)          # four at a time on this computer, for all videos together
        while not turn:
            turn = next((f for i in range(4) if (f := slot.grab(f"text{i}", False))), None) or time.sleep(0.5)
        shutil.rmtree(out, ignore_errors=True)
        try: p = subprocess.run([sys.executable, "tools/shapes.py", "collect", str(out), job["scene"], job["class"]], cwd=at, env={**os.environ, **({"FULL_WALK": "1"} if whole.exists() else {})}, capture_output=True, text=True)
        finally: turn.close()
        if p.returncode or "Traceback" in p.stderr + p.stdout: sys.exit(f"{job['name']}: couldn't collect its text\n{(p.stderr + p.stdout)[-1500:]}")
        (out / "done").touch()
    files = sorted(out.rglob("*.svg")); blobs = subprocess.run(["git", "hash-object", "-w", "--stdin-paths"], cwd=ROOT, input="\n".join(map(str, files)), capture_output=True, text=True, check=True).stdout.split()
    return [f"100644 {b}\tshapes/{job['name']}/{f.relative_to(out)}\n" for b, f in zip(blobs, files)]


def others(video):
    """Scene folders of other videos that this one imports from, such as the machine of 2.1."""
    text = "".join(f.read_text() for f in (ROOT / video / "scenes").glob("*.py"))
    return [f"videos/{d.name}/scenes" for d in (ROOT / "videos").iterdir() if d.name != video.name and d.name in text]


def look(video, name, folder):
    """Save a draft, print what its log complains about, and make a sheet of 30 frames."""
    out = ROOT / "media" / video.name / f"draft_{name}.mp4"; out.parent.mkdir(parents=True, exist_ok=True); log = next(folder.rglob(f"{name}.log"), None); clip = next(folder.rglob(f"{name}.mp4"), None)
    text = log.read_text() if log else ""
    if not clip and "SHAPE MISSING" in text: missed(video, name).touch(); print("(the next try collects every frame's text; just send it again)")
    if not clip: print(f"{name} FAILED\n" + "\n".join(text.splitlines()[-14:])); return False
    out.write_bytes(clip.read_bytes()); n = length(out)
    run("ffmpeg", "-v", "error", "-y", "-i", str(out), "-vf", f"fps={30 / n:.5f}:start_time=0:round=down,tile=5x6:padding=6:color=gray", "-frames:v", "1", str(out.with_name(f"look_{name}.png")))
    print(f"{name}: {n:.2f}s, sheet media/{video.name}/look_{name}.png, one frame every {n / 30:.1f} s"); print("\n".join([f"  {l}" for l in text.splitlines() if re.search("late|animations", l)] + [run("tools/empty.sh", str(out))]).strip("\n")); return True


def snapshot(video, plan, extra=(), base=None):
    """A commit with only what the render needs, made without touching the working tree or its branch. With `base`, the code comes from that earlier snapshot."""
    with tempfile.TemporaryDirectory() as d:
        env = {**os.environ, "GIT_INDEX_FILE": f"{d}/index"}
        paths = [p for p in (f".github/workflows/{BRANCH}.yml", "tools", f"{video}/scenes", f"{video}/data", *others(video)) if (ROOT / p).exists()]
        kept = [f for f in run("git", "ls-files", "-oi", "--exclude-standard", "--", f"{video}/data", check=False).splitlines() if not f.endswith(".DS_Store")]
        if kept: sys.exit(f"nothing sent: {', '.join(kept)} must stay on this computer (.gitignore), and the branch is public. The video's FACTS.md says why")
        run("git", "read-tree", base, env=env) if base else run("git", "add", "--", *paths, env=env)
        pathlib.Path(f"{d}/render.json").write_text(json.dumps(plan))
        blob = run("git", "hash-object", "-w", f"{d}/render.json"); run("git", "update-index", "--add", "--cacheinfo", f"100644,{blob},render.json", env=env)
        flow = ROOT / f".github/workflows/{BRANCH}.yml"
        if plan and "worker: [0]" in flow.read_text():        # the list of machines goes straight into the workflow
            pathlib.Path(f"{d}/flow.yml").write_text(flow.read_text().replace("worker: [0]", f"worker: {list(range(len(plan['workers'])))}")); blob = run("git", "hash-object", "-w", f"{d}/flow.yml")
            run("git", "update-index", "--add", "--cacheinfo", f"100644,{blob},.github/workflows/{BRANCH}.yml", env=env)
        if extra: subprocess.run(["git", "update-index", "--add", "--index-info"], cwd=ROOT, env=env, input="".join(extra), text=True, check=True)
        tree = run("git", "write-tree", env=env)
    private = "|".join(re.escape(x) for x in (str(pathlib.Path.home()), run("git", "config", "user.email", check=False)) if x) + r"|sk-or-[A-Za-z0-9]|/private/tmp/"
    found = run("git", "grep", "-lIE", private, tree, check=False).replace(tree + ":", "").split(); found = [f for f in found if f != "tools/cloud.py"]
    if found: sys.exit("private text found, nothing sent: " + ", ".join(found))
    return run("git", "commit-tree", tree, "-m", f"Render {video.name}")


if __name__ == "__main__":
    wrong = [a for a in sys.argv[1:] if a.startswith("-") and a not in ("--draft", "--mac")]; names = [a for a in sys.argv[1:] if not a.startswith("-")]
    if wrong or len(names) < 2 or any(not (ROOT / names[0] / "scenes" / f"{n}.py").exists() for n in names[1:]): sys.exit(f"nothing sent. Usage:\n{__doc__}")
    import atexit; atexit.register(lambda: run(sys.executable, "tools/icloud.py", check=False))        # iCloud skips the clips this brings home
    draft = "--draft" in sys.argv; args = [a for a in sys.argv[1:] if a not in ("--draft", "--mac")]; mac = "--mac" in sys.argv; BRANCH = "render" if mac else "render-linux"; video = pathlib.Path(args[0].rstrip("/")); jobs = [describe(video, s, draft) for s in args[1:]]; t0 = time.time(); extra = []
    base = snapshot(video, {})        # stops here if anything private is in the files. From here on only this frozen version counts
    if not mac:
        with tempfile.TemporaryDirectory() as d, cf.ThreadPoolExecutor(2) as pool:
            subprocess.run(f"git archive {base} | tar -x -C '{d}'", shell=True, cwd=ROOT, check=True)
            extra = [x for got in pool.map(lambda j: shapes(video, j, pathlib.Path(d)), jobs) for x in got]
        print(f"{len(extra)} text shapes after {time.time() - t0:.0f} s", flush=True)
    few = (2 if draft else MACS) if mac else -(-len(jobs) // (3 if draft else 2))        # a scene gets a machine to itself while GitHub has enough of them; otherwise two or three share one
    workers = [[] for _ in range(min(few if mac or draft else max(few, idle()), len(jobs)))]
    for j in sorted(jobs, key=lambda j: -j["seconds"]): min(workers, key=lambda w: sum(x["seconds"] for x in w)).append(j)
    sha = snapshot(video, {"workers": workers, "draft": draft}, extra, base); send = ["git", "-c", "http.postBuffer=157286400", "push", "--quiet", "--force", "origin", f"{sha}:refs/heads/{BRANCH}"]
    for wait in (3, 8, 20):        # another video's push in the same moment makes GitHub refuse this one
        if not subprocess.run(send, cwd=ROOT, capture_output=True).returncode: break
        time.sleep(wait)
    else: run(*send)
    print(f"sent {len(jobs)} scenes to {len(workers)} machines", flush=True)
    rid, bad, t1 = None, [], time.time()
    while not rid: time.sleep(5); rid = run("gh", "run", "list", "--workflow", f"{BRANCH}.yml", "--commit", sha, "--json", "databaseId", "-q", ".[0].databaseId", check=False); time.time() - t1 < 300 or sys.exit("no run seen on GitHub after five minutes; look at `gh run list` before sending again")
    while True:
        state = json.loads(run("gh", "run", "view", rid, "--json", "status,conclusion,url", check=False) or "{}")
        if state.get("status") == "completed": break
        if time.time() - t0 > 3 * 3600: sys.exit(f"still running after three hours: {state.get('url')}")
        time.sleep(20)
    print(f"{state['conclusion']} after {(time.time() - t0) / 60:.1f} min: {state['url']}", flush=True)
    with tempfile.TemporaryDirectory() as d:
        run("gh", "run", "download", rid, "-D", d, check=False); clips = {f.stem: f for f in pathlib.Path(d).rglob("*.mp4")}
        if draft: sys.exit(0 if all([look(video, j["name"], pathlib.Path(d)) for j in jobs]) else 1)
        for j in jobs:
            out, voice = (ROOT / "media" / video.name / f"{j['name']}{x}" for x in (".mp4", "_voice.wav"))
            if j["name"] not in clips: bad.append(j["name"]); missed(video, j["name"]).touch(); print(j["name"], "MISSING"); continue
            p, a = length(clips[j["name"]], "stream"), length(voice)
            if abs(p - a) > .2: bad.append(j["name"]); print(f"{j['name']} LENGTH MISMATCH: picture {p:.2f}s, voice {a:.2f}s"); continue
            run("ffmpeg", "-v", "error", "-y", "-i", str(clips[j["name"]]), "-i", str(voice), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)); print(j["name"], f"{p:.2f}s ok")
    sys.exit(f"failed: {', '.join(bad)}" if bad else 0)
