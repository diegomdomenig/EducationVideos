"""Blind voice comparison: the same passage in several voices, as media/voice-test/A.wav, B.wav, ...

    python tools/voice_test.py

Needs OPENROUTER_API_KEY in .env. One request per paragraph; finished clips are reused. Which letter is which model is written to
media/voice-test/answers.json and never printed.
"""
import concurrent.futures as cf, json, pathlib, random, subprocess, time, urllib.error, urllib.request
import numpy as np, soundfile as sf

ROOT = pathlib.Path(__file__).resolve().parents[1]; OUT = ROOT / "media/voice-test"; CLIPS = OUT / "clips"; CLIPS.mkdir(parents=True, exist_ok=True); SR = 44100
VOICES = [("kokoro", "af_heart"), ("fish-audio/drama-3", "933563129e564b19a115bedd57b7406a"), ("mistralai/voxtral-mini-tts-3-1", "gb_jane_neutral"),
          ("google/gemini-3.8-flash-tts", "Sulafat"), ("elevenlabs/eleven-v4-turbo", "matilda"), ("elevenlabs/eleven-v4", "matilda")]
TEXT = [  # paragraph, silence after it in seconds
    ("Now watch closely. We'll keep the same networks, and the same answers. We only change how we mark them.", .9),
    ("The sudden start is gone. So, did the networks jump? Or did the ruler?", 1.1),
    ("Take one of our networks. Show it a single digit, and it's right about nine times in ten. Now show it a ten-digit number, and only give it the point if every digit is right. How often does it succeed? Take a guess.", 1.6),
    ("About thirty-five percent of the time. The first digit has to survive, then the second, then the third. Each one lets nine tenths through. Nine tenths, multiplied by itself ten times, is roughly a third.", .7),
    ("Now improve the network a little. At about ninety-five percent per digit, nearly sixty percent get through. At ninety-nine, it's ninety.", .7),
    ("So if p is the chance of getting one digit right, and the answer is L digits long, the chance of a perfect answer is about p to the power L. That exponent is the whole trick.", .9),
    ("The score is honest. The mistake is to look at that sudden start, and conclude that something suddenly changed inside the network.", .4)]


def key():
    return next(l.split("=", 1)[1].strip().strip("\"'") for l in (ROOT / ".env").read_text().splitlines() if l.strip().startswith("OPENROUTER_API_KEY"))


def fetch(job):
    model, voice, i = job; f = CLIPS / f"{model.split('/')[-1]}_{i}.wav"
    if f.exists(): return
    fmt = "pcm" if "gemini" in model else "mp3"; body = dict(model=model, input=TEXT[i][0], response_format=fmt, **({"voice": voice} if voice else {}))
    req = urllib.request.Request("https://openrouter.ai/api/v1/audio/speech", json.dumps(body).encode(), {"Authorization": "Bearer " + key(), "Content-Type": "application/json"})
    for attempt in range(4):
        try: data = urllib.request.urlopen(req, timeout=120).read(); break
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503) or attempt == 3: raise RuntimeError(f"{model} paragraph {i}: {e.code} {e.read()[:200]}")
            time.sleep(3 * 2 ** attempt)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *(["-f", "s16le", "-ar", "24000", "-ac", "1"] if fmt == "pcm" else []), "-i", "-", "-ac", "1", "-ar", str(SR), str(f)], input=data, check=True)


def kokoro():
    if all((CLIPS / f"kokoro_{i}.wav").exists() for i in range(len(TEXT))): return
    import torch; torch.jit.script = lambda f, *a, **k: f
    from kokoro import KPipeline
    pipe = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
    for i, (t, _) in enumerate(TEXT):
        a = np.concatenate([np.asarray(r.audio) for r in pipe(t, voice="af_heart", speed=.97)]); sf.write(CLIPS / "k.wav", a, 24000)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(CLIPS / "k.wav"), "-ar", str(SR), str(CLIPS / f"kokoro_{i}.wav")], check=True)
    (CLIPS / "k.wav").unlink()


if __name__ == "__main__":
    with cf.ThreadPoolExecutor(5) as p: list(p.map(fetch, [(m, v, i) for m, v in VOICES[1:] for i in range(len(TEXT))]))
    kokoro(); order = VOICES[:]; random.SystemRandom().shuffle(order); answers = {}
    for letter, (model, voice) in zip("ABCDEF", order):
        parts = []
        for i, (_, gap) in enumerate(TEXT):
            a, _sr = sf.read(CLIPS / f"{model.split('/')[-1]}_{i}.wav"); loud = np.flatnonzero(abs(a) > .012 * abs(a).max() / .5); a = a[max(0, loud[0] - 900): loud[-1] + 3500]
            parts += [a, np.zeros(int(gap * SR))]
        raw = OUT / "raw.wav"; sf.write(raw, np.concatenate(parts), SR)
        m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(raw), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        lufs = float(m.rsplit("I:", 1)[1].split("LUFS")[0]); x, _sr = sf.read(raw); x = x * 10 ** ((-23 - lufs) / 20); raw.unlink()
        if abs(x).max() > .98: print(f"{letter}: peak {abs(x).max():.2f} limited"); x = np.clip(x, -.98, .98)
        sf.write(OUT / f"{letter}.wav", x, SR, subtype="PCM_16"); answers[letter] = dict(model=model, voice=voice)
    (OUT / "answers.json").write_text(json.dumps(answers, indent=1)); print("six clips written")
