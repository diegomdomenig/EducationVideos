"""What the machine knows about butlers:  python experiments/butler.py moonstone.txt     (Project Gutenberg eBook 155)

Writes data/butler.json: every place where E, a space and BUT occur in the counted part, the one BUTLER, the share told by Gabriel Betteredge (the First
Period), and what the L of THE BUTLER would cost if that one word had not been there.
"""
import json, re, sys
import numpy as np
from count_letters import A, Counts, OUT, dec, enc, load

text = load(sys.argv[1]); cut = text.rfind(" ", 0, int(.9 * len(text))) + 1; book = text[:cut]; words = lambda s: len(s.split())
a, z, at = book.index("FIRST PERIOD"), book.index("SECOND PERIOD"), book.index("BUTLER"); assert text.count("BUTLER") == 1
cost = lambda t: float(-np.log2(Counts(enc(t)).blended(enc("E BUTL"), 5, 5)[0]))
hits = [m.start() for m in re.finditer("E BUT", book)]; model = Counts(enc(book))
follow = lambda s: {A[i]: int(v) for i, v in enumerate(model.followers(s)) if v}
OUT.joinpath("butler.json").write_text(json.dumps(dict(
    words_read=words(book), words_betteredge=words(book[a:z]), part=[round(a / cut, 4), round(z / cut, 4)], butler_at=round(at / cut, 4), butler_word=words(book[:at]) + 1,
    L_with=round(cost(book), 2), L_without=round(cost(book.replace("BEING BUTLER IN", "BEING IN")), 2), after_space_BUT=follow(" BUT"), after_E_BUT=follow("E BUT"),
    lines=[book[h - 22:h + 26] for h in hits]), indent=1))
