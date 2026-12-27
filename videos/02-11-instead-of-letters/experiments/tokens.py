"""Every count in the video. Real tokenisers, nothing trained.   pip install tiktoken, then:
    python experiments/tokens.py [plain text of The Moonstone, Gutenberg eBook 155]   -> data/tokens.json
The GPT-2 step numbers come from OpenAI's published merge list: token number = step + 255."""
import collections, json, pathlib, re, sys, urllib.request
import tiktoken

URL = "https://openaipublic.blob.core.windows.net/gpt-2/encodings/main/vocab.bpe"
merges = [tuple(l.split(" ")) for l in urllib.request.urlopen(URL).read().decode("utf8").split("\n")[1:-1]]
step = {p: i + 1 for i, p in enumerate(merges)}
enc = {"gpt2": tiktoken.get_encoding("gpt2"), "gpt4": tiktoken.get_encoding("cl100k_base"), "gpt4o": tiktoken.get_encoding("o200k_base")}
out = {"steps": len(merges)}


def fuse(s, a, b):
    o, i = [], 0
    while i < len(s):
        if tuple(s[i:i + 2]) == (a, b): o.append(a + b); i += 2
        else: o.append(s[i]); i += 1
    return o


def growth(word):                                  # how GPT-2's own list builds a word; "Ġ" is its sign for a space
    s, rows = list(word.replace(" ", "Ġ")), []
    while known := [(step[p], *p) for p in zip(s, s[1:]) if p in step]:
        n, a, b = min(known); s = fuse(s, a, b); rows.append([n, n + 255, s])
    return rows


def toy(words):                                    # byte-pair encoding by hand; a tie goes to the pair that turns up first
    parts, rows = {w: list(w) for w in words}, []
    while True:
        c = collections.Counter()
        for w, n in words.items():
            for p in zip(parts[w], parts[w][1:]): c[p] += n
        if not c: return rows
        (a, b), n = max(c.items(), key=lambda x: x[1])
        parts = {w: fuse(s, a, b) for w, s in parts.items()}; rows.append([a, b, n, list(parts.values())])
        if len(rows) == 7: return rows


out["toy"] = toy({"low": 5, "lower": 2, "newest": 6, "widest": 3})
out["growth"] = {w: growth(w) for w in [" the", " strawberry", " SolidGoldMagikarp"]}
at = step[("Ġstraw", "berry")]
out["queue_around_strawberry"] = [[at + k, *merges[at + k - 1]] for k in range(-5, 6)]
out["texts"] = {t: {n: [len(i := e.encode(t)), [e.decode_single_token_bytes(x).decode("utf8", "replace") for x in i], i] for n, e in enc.items()}
                for t in ["How many r's are in strawberry?", "strawberry", "8302080 + 3529456", "8,302,080 + 3,529,456",
                          "Hello, how are you?", "नमस्ते, आप कैसे हैं?", " SolidGoldMagikarp", "s, t, r, a, w, b, e, r, r, y"]}
if len(sys.argv) > 1:
    t = pathlib.Path(sys.argv[1]).read_text(encoding="utf8")
    t = re.sub(r"\s+", " ", t[t.find("*** START") + 80:t.find("*** END")])
    out["moonstone"] = {"characters": len(t), "words": len(t.split()), "gpt2_tokens": len(enc["gpt2"].encode_ordinary(t))}
(pathlib.Path(__file__).resolve().parent.parent / "data" / "tokens.json").write_text(json.dumps(out, indent=1, ensure_ascii=False))
