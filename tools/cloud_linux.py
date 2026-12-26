"""Render finished scenes on GitHub's free Macs, several at once, and add the voice here.

    .venv/bin/python tools/cloud.py videos/01-04-rolling-the-dice s01_tallest s05_line ...        # leaves media/<video>/<scene>.mp4

With --linux it uses GitHub's Linux machines instead, up to 19 at once and one scene each, on the branch "render-linux". They don't have
our font, so every piece of text travels as a ready-made shape (tools/shapes.py).
Needs media/<video>/<scene>_voice.wav (tools/mix.py). It pushes the scenes, their data and tools/ to the
PUBLIC branch "render", where .github/workflows/render.yml draws them. The voice never leaves this machine.
"""
import concurrent.futures as cf, hashlib, json, os, pathlib, re, shutil, subprocess, sys, tempfile, time

ROOT = pathlib.Path(__file__).resolve().parents[1]; WORKERS = 5        # GitHub runs five Macs at once. Each has three cores and draws three scenes side by side, unsplit, so no parts can fail to meet


def run(*cmd, env=None, check=True):
    p = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    if check and p.returncode: sys.exit(f"{' '.join(cmd[:4])} failed:\n{p.stderr[-1500:]}")
    return p.stdout.strip()


def length(f, what="format"): return float(run("ffprobe", "-v", "error", *(["-select_streams", "v"] if what == "stream" else []), "-show_entries", f"{what}=duration", "-of", "csv=p=0", str(f)).strip(","))


def describe(video, scene):
    f = video / "scenes" / f"{scene}.py"; cls = re.findall(r"^class (\w+)", (ROOT / f).read_text(), re.M)[-1]
    voice = ROOT / "media" / video.name / f"{scene}_voice.wav"
    if not voice.exists(): sys.exit(f"{voice.relative_to(ROOT)} is missing: run tools/mix.py first")
    return dict(name=scene, scene=str(f), **{"class": cls}, parts="0,99999", seconds=length(voice))


def shapes(video, job):
    """Every piece of text in a scene, as shape files: Linux machines don't have our font. Kept in the caches folder until the scene, its helpers or its data change."""
    key = hashlib.sha1(b"".join(f.read_bytes() for f in sorted([ROOT / job["scene"], *(ROOT / video / "scenes").glob("[!s]*.py"), *(f for f in (ROOT / video / "data").rglob("*") if f.is_file()), ROOT / "tools/style.py", *(f for p in others(video) for f in (ROOT / p).glob("*.py"))]))).hexdigest()[:12]
    out = pathlib.Path.home() / "Library/Caches/EducationVideos" / video.name / "shapes" / f"{job['name']}_{key}"
    if not (out / "done").exists():
        shutil.rmtree(out, ignore_errors=True)
        p = subprocess.run([sys.executable, "tools/slot.py", "light", sys.executable, "tools/shapes.py", "collect", str(out), job["scene"], job["class"]], cwd=ROOT, capture_output=True, text=True)
        if p.returncode or "Traceback" in p.stderr + p.stdout: sys.exit(f"{job['name']}: couldn't collect its text\n{(p.stderr + p.stdout)[-1500:]}")
        (out / "done").touch()
    files = sorted(out.rglob("*.svg")); blobs = subprocess.run(["git", "hash-object", "-w", "--stdin-paths"], cwd=ROOT, input="\n".join(map(str, files)), capture_output=True, text=True, check=True).stdout.split()
    return [f"100644 {b}\tshapes/{job['name']}/{f.relative_to(out)}\n" for b, f in zip(blobs, files)]


def others(video):
    """Scene folders of other videos that this one imports from, such as the machine of 2.1."""
    text = "".join(f.read_text() for f in (ROOT / video / "scenes").glob("*.py"))
    return [f"videos/{d.name}/scenes" for d in (ROOT / "videos").iterdir() if d.name != video.name and d.name in text]


def snapshot(video, plan, extra=()):
    """A commit with only what the render needs, made without touching the working tree or its branch."""
    with tempfile.TemporaryDirectory() as d:
        env = {**os.environ, "GIT_INDEX_FILE": f"{d}/index"}
        paths = [p for p in (f".github/workflows/{BRANCH}.yml", "tools", f"{video}/scenes", f"{video}/data", *others(video)) if (ROOT / p).exists()]
        run("git", "add", "--", *paths, env=env); pathlib.Path(f"{d}/render.json").write_text(json.dumps(plan))
        blob = run("git", "hash-object", "-w", f"{d}/render.json"); run("git", "update-index", "--add", "--cacheinfo", f"100644,{blob},render.json", env=env)
        if extra: subprocess.run(["git", "update-index", "--add", "--index-info"], cwd=ROOT, env=env, input="".join(extra), text=True, check=True)
        tree = run("git", "write-tree", env=env)
    private = "|".join(re.escape(x) for x in (str(pathlib.Path.home()), run("git", "config", "user.email", check=False)) if x) + r"|sk-or-[A-Za-z0-9]|/private/tmp/"
    found = run("git", "grep", "-lIE", private, tree, check=False).replace(tree + ":", "").split(); found = [f for f in found if f not in ("tools/cloud.py", "tools/cloud_linux.py")]
    if found: sys.exit("private text found, nothing sent: " + ", ".join(found))
    return run("git", "commit-tree", tree, "-m", f"Render {video.name}")


if __name__ == "__main__":
    linux = "--linux" in sys.argv; args = [a for a in sys.argv[1:] if a != "--linux"]; BRANCH, WORKERS = ("render-linux", 19) if linux else ("render", 5)
    video = pathlib.Path(args[0].rstrip("/")); jobs = [describe(video, s) for s in args[1:]]; t0 = time.time(); extra = []
    if linux:
        snapshot(video, {})        # stops here if anything private is in the files, before the slow part
        with cf.ThreadPoolExecutor(3) as pool: extra = [x for got in pool.map(lambda j: shapes(video, j), jobs) for x in got]
        print(f"{len(extra)} text shapes after {time.time() - t0:.0f} s", flush=True)
    workers = [[] for _ in range(min(WORKERS, len(jobs)))]
    for j in sorted(jobs, key=lambda j: -j["seconds"]): min(workers, key=lambda w: sum(x["seconds"] for x in w)).append(j)
    sha = snapshot(video, {"workers": workers}, extra); run("git", "-c", "http.postBuffer=157286400", "push", "--quiet", "--force", "origin", f"{sha}:refs/heads/{BRANCH}"); print(f"sent {len(jobs)} scenes to {len(workers)} machines", flush=True)
    rid, bad = None, []
    while not rid: time.sleep(5); rid = run("gh", "run", "list", "--workflow", f"{BRANCH}.yml", "--commit", sha, "--json", "databaseId", "-q", ".[0].databaseId", check=False); time.time() - t0 < 300 or sys.exit("the run never started")
    while True:
        state = json.loads(run("gh", "run", "view", rid, "--json", "status,conclusion,url", check=False) or "{}")
        if state.get("status") == "completed": break
        if time.time() - t0 > 3 * 3600: sys.exit(f"still running after three hours: {state.get('url')}")
        time.sleep(20)
    print(f"{state['conclusion']} after {(time.time() - t0) / 60:.1f} min: {state['url']}", flush=True)
    with tempfile.TemporaryDirectory() as d:
        run("gh", "run", "download", rid, "-D", d, check=False); clips = {f.stem: f for f in pathlib.Path(d).rglob("*.mp4")}
        for j in jobs:
            out, voice = ROOT / "media/linux-test" / f"{j['name']}.mp4", ROOT / "media" / video.name / f"{j['name']}_voice.wav"
            if j["name"] not in clips: bad.append(j["name"]); print(j["name"], "MISSING"); continue
            p, a = length(clips[j["name"]], "stream"), length(voice)
            if abs(p - a) > .2: bad.append(j["name"]); print(f"{j['name']} LENGTH MISMATCH: picture {p:.2f}s, voice {a:.2f}s"); continue
            run("ffmpeg", "-v", "error", "-y", "-i", str(clips[j["name"]]), "-i", str(voice), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)); print(j["name"], f"{p:.2f}s ok")
    sys.exit(f"failed: {', '.join(bad)}" if bad else 0)
