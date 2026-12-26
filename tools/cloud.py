"""Render finished scenes on GitHub's free Macs, several at once, and add the voice here.

    .venv/bin/python tools/cloud.py videos/01-04-rolling-the-dice s01_tallest s05_line ...        # leaves media/<video>/<scene>.mp4

Needs media/<video>/<scene>_voice.wav (tools/mix.py). It pushes the scenes, their data and tools/ to the
PUBLIC branch "render", where .github/workflows/render.yml draws them. The voice never leaves this machine.
"""
import json, os, pathlib, re, subprocess, sys, tempfile, time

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


def snapshot(video, plan):
    """A commit with only what the render needs, made without touching the working tree or its branch."""
    with tempfile.TemporaryDirectory() as d:
        env = {**os.environ, "GIT_INDEX_FILE": f"{d}/index"}
        paths = [p for p in (".github/workflows/render.yml", "tools", f"{video}/scenes", f"{video}/data") if (ROOT / p).exists()]
        run("git", "add", "--", *paths, env=env); pathlib.Path(f"{d}/render.json").write_text(json.dumps(plan))
        blob = run("git", "hash-object", "-w", f"{d}/render.json"); run("git", "update-index", "--add", "--cacheinfo", f"100644,{blob},render.json", env=env); tree = run("git", "write-tree", env=env)
    private = "|".join(re.escape(x) for x in (str(pathlib.Path.home()), run("git", "config", "user.email", check=False)) if x) + r"|sk-or-[A-Za-z0-9]|/private/tmp/"
    found = run("git", "grep", "-lIE", private, tree, check=False).replace(tree + ":", "").split(); found = [f for f in found if f != "tools/cloud.py"]
    if found: sys.exit("private text found, nothing sent: " + ", ".join(found))
    return run("git", "commit-tree", tree, "-m", f"Render {video.name}")


if __name__ == "__main__":
    video = pathlib.Path(sys.argv[1].rstrip("/")); jobs = [describe(video, s) for s in sys.argv[2:]]; t0 = time.time()
    workers = [[] for _ in range(min(WORKERS, len(jobs)))]
    for j in sorted(jobs, key=lambda j: -j["seconds"]): min(workers, key=lambda w: sum(x["seconds"] for x in w)).append(j)
    sha = snapshot(video, {"workers": workers}); run("git", "push", "--quiet", "--force", "origin", f"{sha}:refs/heads/render"); print(f"sent {len(jobs)} scenes to {len(workers)} Macs", flush=True)
    rid, bad = None, []
    while not rid: time.sleep(5); rid = run("gh", "run", "list", "--workflow", "render.yml", "--commit", sha, "--json", "databaseId", "-q", ".[0].databaseId", check=False); time.time() - t0 < 300 or sys.exit("the run never started")
    while True:
        state = json.loads(run("gh", "run", "view", rid, "--json", "status,conclusion,url", check=False) or "{}")
        if state.get("status") == "completed": break
        if time.time() - t0 > 3 * 3600: sys.exit(f"still running after three hours: {state.get('url')}")
        time.sleep(20)
    print(f"{state['conclusion']} after {(time.time() - t0) / 60:.1f} min: {state['url']}", flush=True)
    with tempfile.TemporaryDirectory() as d:
        run("gh", "run", "download", rid, "-D", d, check=False); clips = {f.stem: f for f in pathlib.Path(d).rglob("*.mp4")}
        for j in jobs:
            out, voice = (ROOT / "media" / video.name / f"{j['name']}{x}" for x in (".mp4", "_voice.wav"))
            if j["name"] not in clips: bad.append(j["name"]); print(j["name"], "MISSING"); continue
            p, a = length(clips[j["name"]], "stream"), length(voice)
            if abs(p - a) > .2: bad.append(j["name"]); print(f"{j['name']} LENGTH MISMATCH: picture {p:.2f}s, voice {a:.2f}s"); continue
            run("ffmpeg", "-v", "error", "-y", "-i", str(clips[j["name"]]), "-i", str(voice), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)); print(j["name"], f"{p:.2f}s ok")
    sys.exit(f"failed: {', '.join(bad)}" if bad else 0)
