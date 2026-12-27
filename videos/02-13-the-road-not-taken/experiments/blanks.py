"""What BERT and GPT-2 small really put into the blanks of 2.13. Nothing is trained.

    OPENBLAS_NUM_THREADS=2 python blanks.py bert <folder with bert-base-uncased>
    OPENBLAS_NUM_THREADS=2 python blanks.py gpt2 <folder with the GPT-2 weights>

BERT is google-bert/bert-base-uncased (config.json, vocab.txt, tokenizer.json, model.safetensors).
Writes data/blanks_bert.json and data/blanks_gpt2.json.
"""
import json, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent
START = "She poured water from the bottle into the cup until the"
WAS = START + " cup was"
STORY = "Once upon a time"


def save(name, out):
    folder = HERE.parent / "data"
    folder.mkdir(exist_ok=True)
    (folder / f"blanks_{name}.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps(out, ensure_ascii=False))


def bert(folder):
    import torch
    from transformers import BertForMaskedLM, BertTokenizerFast
    torch.set_num_threads(2)
    tok = BertTokenizerFast.from_pretrained(folder)
    net = BertForMaskedLM.from_pretrained(folder).eval()

    def ask(text, k=6, watch=(), end=True):
        ids = tok(text, return_tensors="pt")
        if not end:
            ids = {k_: v[:, :-1] for k_, v in ids.items()}      # without the mark that ends every text
        with torch.no_grad():
            p = net(**ids).logits[0].softmax(-1)
        res = []
        for i in (ids["input_ids"][0] == tok.mask_token_id).nonzero()[:, 0]:
            v, w = p[i].topk(k)
            r = {"top": [[tok.convert_ids_to_tokens(int(b)), round(float(a), 4)] for a, b in zip(v, w)]}
            if watch:
                r["watch"] = {x: round(float(p[i][tok.convert_tokens_to_ids(x)]), 4) for x in watch}
            res.append(r)
        return res

    pair = ("cup", "bottle")
    out = {"blank, full": ask(f"{START} [MASK] was full.", watch=pair),
           "blank, empty": ask(f"{START} [MASK] was empty.", watch=pair),
           "blank, full, no full stop": ask(f"{START} [MASK] was full", watch=pair),
           "blank, empty, no full stop": ask(f"{START} [MASK] was empty", watch=pair),
           "right side cut off": ask(f"{START} [MASK]", watch=pair),
           "last word, nothing after it": ask(f"{WAS} [MASK]", watch=("full", "empty")),
           "last word, full stop after it": ask(f"{WAS} [MASK].", watch=("full", "empty")),
           "last word, a second blank after it": ask(f"{WAS} [MASK] [MASK]"),
           "last word, the text goes on": ask(f"{WAS} [MASK] and then she drank it"),
           "last word, end mark taken away": ask(f"{WAS} [MASK]", end=False),
           "eight blanks at once": ask(f"{WAS} full. " + "[MASK] " * 8, k=3)}
    for name, seed in (("writes, from the sentence", WAS), ("writes, from a story", STORY)):
        text, steps = seed, []
        for _ in range(90):
            w, q = ask(f"{text} [MASK]", k=1)[0]["top"][0]
            text = text + w[2:] if w.startswith("##") else f"{text} {w}"
            steps.append([w, q])
        out[name] = {"text": text, "steps": steps}
    save("bert", out)


def gpt2(folder):
    sys.argv = [sys.argv[0], folder]
    sys.path.insert(0, str(HERE.parents[2] / "research" / "toys"))
    import numpy as np
    from gpt2_numpy import decode, encode, gpt2 as run

    def ask(text, k=6, watch=()):
        p = run(encode(text))[-1]
        r = {"top": [[decode([i]), round(float(p[i]), 4)] for i in np.argsort(-p)[:k]]}
        if watch:
            r["watch"] = {x: round(float(p[encode(x)[0]]), 4) for x in watch}
        return r

    out = {"after 'until the'": ask(START, watch=(" cup", " bottle")),
           "after 'was'": ask(WAS, watch=(" full", " empty"))}
    for name, seed in (("writes, from the sentence", WAS), ("writes, from a story", STORY)):
        text = seed
        for _ in range(12):
            text += ask(text, k=1)["top"][0][0]
        out[name] = text
    save("gpt2", out)


{"bert": bert, "gpt2": gpt2}[sys.argv[1]](sys.argv[2])
