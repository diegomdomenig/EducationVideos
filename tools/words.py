"""Words with their start times, for one or more recordings, as JSON. Runs offline:  .venv-asr/bin/python tools/words.py [--careful] a.wav b.wav > words.json

Uses the graphics processor when .venv-mlx exists: about 30 times faster than speech, and it leaves the main processor free. --careful uses a
larger model there. Run it on any clip with a surprising word before paying for a new recording. Neither waits in the shared queue.
(Setup: python3 -m venv .venv-asr && .venv-asr/bin/pip install faster-whisper; on a Mac also python3 -m venv .venv-mlx && .venv-mlx/bin/pip install mlx-whisper; then .venv-mlx/bin/python -m pip uninstall torch sympy, which it never uses and which take 700 MB.)
"""
import json, os, pathlib, sys
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]; MLX = ROOT / ".venv-mlx/bin/python"; careful = "--careful" in sys.argv; files = [a for a in sys.argv[1:] if a != "--careful"]; out = {}
pad = lambda a: np.pad(np.array(a), (4000, 24000))          # silence around each recording keeps the model from inventing a last word
row = lambda word, start, end: (word.strip(), round(float(start) - .25, 3), round(float(end) - .25, 3))

if MLX.exists():
    if pathlib.Path(sys.prefix).name != ".venv-mlx": os.execv(MLX, [str(MLX), __file__, *sys.argv[1:]])
    import fcntl, mlx.core, mlx_whisper
    from mlx_whisper.audio import load_audio
    (ROOT / "media/.queue").mkdir(parents=True, exist_ok=True); turn = open(ROOT / "media/.queue/gpu", "a"); fcntl.flock(turn, fcntl.LOCK_EX)
    mlx.core.set_cache_limit(128 * 2 ** 20)          # it would keep several GB of used memory otherwise, more than half of this computer's
    for f in files:
        r = mlx_whisper.transcribe(pad(load_audio(f)), path_or_hf_repo=f"mlx-community/whisper-{'small' if careful else 'base'}.en-mlx", word_timestamps=True, condition_on_previous_text=False, language="en", verbose=None)
        out[f] = [row(w["word"], w["start"], w["end"]) for s in r["segments"] for w in s["words"]]
else:
    from faster_whisper.audio import decode_audio
    from faster_whisper import WhisperModel
    import slot; turn = slot.enter("light")
    m = WhisperModel("small.en" if careful else "base.en", compute_type="int8", cpu_threads=2)
    for f in files: out[f] = [row(w.word, w.start, w.end) for s in m.transcribe(pad(decode_audio(f)), beam_size=3, word_timestamps=True, condition_on_previous_text=False)[0] for w in s.words]
json.dump(out, sys.stdout)
