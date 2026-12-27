"""When each word is heard, copied from the voice's timings into data/word_times.json, so that the scenes can use them on other machines."""
import json, pathlib
here = pathlib.Path(__file__).resolve().parent.parent; voice = here.parents[1] / "media/voice" / here.name
out = {f.stem: {k: v["words"] for k, v in json.loads((voice / f"{f.stem}-voxtral" / "timings.json").read_text()).items()} for f in sorted((here / "scenes").glob("s0*.txt"))}
(here / "data" / "word_times.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
