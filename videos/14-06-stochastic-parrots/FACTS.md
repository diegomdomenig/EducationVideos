# 14.6 · Facts

Read on 27 December 2026, papers as PDFs, web pages as text. **No model was run or trained by us, and nothing was measured.**

## The paper itself

Bender, Gebru, McMillan-Major and Shmitchell, "On the Dangers of Stochastic Parrots: Can Language Models Be Too Big?", FAccT '21, pp. 610–623, [doi:10.1145/3442188.3445922](https://doi.org/10.1145/3442188.3445922), licence CC BY 4.0. Read in full on 27 December 2026 in the published version, from [the copy at the University of Southern California](https://scalar.usc.edu/works/simulated-worlds/media/On_the_Dangers_of_Stochastic_Parrots.pdf). The ACM and the author's page at the University of Washington refuse automated reading, so we didn't use them.

| What the voice or picture says | In the paper |
|---|---|
| Title, names, fourteen pages | pp. 610–623. "Written two years before ChatGPT": late 2020 (Bender in Spectrum), published in March 2021; ChatGPT came on 30 November 2022 |
| The phrase turns up twice | Our count of the running text, without title, headings and running heads: pp. 617 and 619. The two sparks sit about where it stands on those pages |
| What could go wrong as these models grow | p. 610: "How big is too big?"; "whether enough thought has been put into the potential risks associated with developing them" |
| Cost; those who pay often aren't those who gain | p. 612: risks and benefits "do not accrue to the same people"; p. 619: environmental costs "borne typically by those not benefiting from the resulting technology" |
| So much text that nobody can keep a record, and then it's hard to know where a harm comes from | p. 615: "documentation debt", datasets "both undocumented and too large to document post hoc". It speaks of a risk. The draft's stronger sentence, "inherently risky", printed by MIT Technology Review, isn't in the published version |
| Models take over the leanings of the text | pp. 613–614 on who is heard too much and too little; p. 617: models "will reproduce and even amplify the biases in their input" |
| We take fluent text for something meant | p. 616, and p. 618: "the human tendency to attribute meaning to text" |
| For the authors, the one follows from the other | p. 616: if one side doesn't mean anything, the understanding "is an illusion arising from our singular human understanding of language (independent of the model)" |
| "haphazardly", "without any reference to meaning" | p. 617, word for word (the sentence begins on p. 616) |
| "any model of the world" | p. 616: text from a language model "is not grounded in communicative intent, any model of the world, or any model of the reader's state of mind". That the board of 8.1 counts as a very small one is our reading |
| It passes on a number from another study | p. 612, from Strubell et al.: 284 tonnes of CO2, with the remark that this includes a search for a better design |
| It names work on efficiency | p. 612 |
| What it asks for instead (description) | pp. 614–615, 618 and 619: choose and document the data, plan before building, work with the people affected |

**Google's two objections and the published version:** on efficiency it cites several pieces of work (p. 612), and the voice says so in section 4. On reducing bias it's brief: checking models for bias has limits, and fine-tuning may help (p. 614). The email quoted in section 6 was about the draft, which we haven't seen.

## Corrections and choices against the curriculum entry

- **"The most famous insult in AI"** is softened, and we add that its author says it was never meant as one.
- **The fourth claim is split in two**, one about us and one about the machine. The voice says "I'd split it", and that for the authors one half follows from the other.
- **Sycophancy** is left out. Bender says in Spectrum that it comes from later training, which the paper couldn't know.
- **The paper has more than four claims** (MIT Technology Review lists lost research opportunities as well). The voice says "I've picked out four".

## The authors today

| In the script | Source |
|---|---|
| Not an insult, a description | [IEEE Spectrum](https://spectrum.ieee.org/stochastic-parrot), 30 June 2026: "it's just a description of what these systems actually are". Also there: what was left out of the paper; the phrase means language models only |
| Her own anniversary post | On Medium, May 2026. **The site refused (403), so we didn't read it** |
| Statement of the listed authors, 2023 | [DAIR](https://www.dair-institute.org/blog/letter-statement-March2023). The page names Gebru, Bender and McMillan-Major at the top |

We haven't found a recent statement by Timnit Gebru or Margaret Mitchell on the five years.

## The dispute

Only what each side wrote. No verdict, no motives.

| In the script | Source |
|---|---|
| "ignored too much relevant research", on efficiency and bias; conditions; resignation accepted | Dean's email, printed at [Platformer](https://www.platformer.news/the-withering-email-that-got-an-ethical/): "It ignored too much relevant research — for example, it talked about the environmental impact of large models, but disregarded subsequent research showing much greater efficiencies. Similarly, it raised concerns about bias in language models, but didn't take into account recent research to mitigate these issues." "We accept and respect her decision to resign from Google." |
| Conditions, a last day, fired at once | Gebru's posts, printed at [TechCrunch](https://techcrunch.com/2020/12/03/googles-co-lead-of-ethical-ai-team-says-she-was-fired-for-sending-an-email): "I said here are the conditions. If you can meet them great I'll take my name off this paper, if not then I can work on a last date"; "I've been immediately fired". She named her email to colleagues as the reason ("I was fired by @JeffDean for my email to Brain women and Allies"); Google's reply, as she quotes it, also mentions that email. Posts of 2 or 3 December, depending on the time zone, so the corner says "December 2020" |
| Several authors at Google | Dean: "Timnit co-authored a paper with four fellow Googlers as well as some external collaborators"; MIT: four of six. **The two sources don't agree on the number, so the voice says "several"** |
| Margaret Mitchell, February 2021 (description only) | [Engadget](https://engadget.com/margaret-mitchell-google-ai-233309349.html), 19 February 2021: Google said that she had violated its code of conduct and security policies, "which included the exfiltration of confidential business-sensitive documents and private data of other employees"; she had publicly expressed her concern about Gebru's dismissal. VentureBeat, Axios and TechSpot didn't let us in |

## Cost

| In the script | Source |
|---|---|
| Nearly ninety times too high | Patterson et al., [arXiv:2104.10350](https://arxiv.org/abs/2104.10350), abstract ("reduce by 88X"), section 4.1: energy "18.7X too high for the average organization" and "88X off in emissions for energy-efficient organizations like Google". The cause: small test tasks had been taken for full-size ones. Authors from Google and Berkeley; Jeff Dean is the last one. The estimate was by Strubell et al., [arXiv:1906.02243](https://arxiv.org/abs/1906.02243), Table 1: 626,155 pounds of CO2 equivalent, with an architecture search. **The same table has 192 pounds for training that model once.** We don't repeat the comparison with cars |
| Far less energy than a year before | Elsworth et al. (Google), [arXiv:2508.15734](https://arxiv.org/abs/2508.15734), abstract: 0.24 Wh for the median text prompt of Gemini Apps, May 2025; 33 times less than a year before. Training is left "to future work" (section 3.1). Said by the maker |
| Who pays, who gains | **Not tested**, and the voice says so. |
| 10 of 13 disclose none of the key information on environmental impact (picture, description) | Wan et al., [arXiv:2512.10169](https://arxiv.org/abs/2512.10169), p. 21: AI21 Labs, Alibaba, Amazon, Anthropic, DeepSeek, Google, Midjourney, Mistral, OpenAI, xAI |
| 17 and 3 percent; AI centres faster | International Energy Agency, *Key Questions on Energy and AI*, April 2026. **The IEA's site refused (403).** Read at [Power Technology](https://www.power-technology.com/newsletters/iea-warns-ai-could-double-data-centre-power-use-by-2030): "electricity demand from data centres rose by 17%, far outpacing the 3% growth in overall global power demand. AI-focused facilities are growing even faster". The same article says that each task gets more efficient while more use raises the total. Search excerpts give 50 percent for AI centres; not used |

## Records

| In the script | Source |
|---|---|
| 8 of 13 companies, no points | Wan et al., [arXiv:2512.10169](https://arxiv.org/abs/2512.10169), section 5.1, p. 20: "Eight companies score none of the 5 indicators in this subdomain, failing to disclose the data size, language composition, or domain composition, or to provide external access to the data or instructions for replicating the data." |
| Anthropic is one of them | Figure 8, p. 21, row "Data Properties": 0% for Claude 4. The other seven are AI21 Labs, Amazon, Google, Midjourney, Mistral, OpenAI and xAI |
| Three trillion tokens, documented and released | Soldaini et al., [arXiv:2402.00159](https://arxiv.org/abs/2402.00159), abstract and section 1 |

## Bias

| In the script | Source |
|---|---|
| Jobs with less prestige | Hofmann et al., *Nature* 2024, [PMC11374696](https://pmc.ncbi.nlm.nih.gov/articles/PMC11374696/): "language models assign considerably less-prestigious jobs to speakers of AAE than to speakers of SAE, even though they are not overtly told that the speakers are African American". The bad dream is the subject of their example sentences; we show neither the sentences nor the adjectives |
| Openly more positive; the gap widened by training | [Preprint](https://arxiv.org/abs/2403.00742), abstract: "overt stereotypes about African Americans are much more positive"; human feedback "can exacerbate the discrepancy". 12 versions of GPT-2, RoBERTa, T5, GPT-3.5 and GPT-4 (p. 4) |
| Still there in 2026; widest in Claude Haiku 4.5 | Ullasci et al., [arXiv:2603.18729](https://arxiv.org/abs/2603.18729), abstract and Table 7, p. 8: gap on a scale of 1 to 10, scored by another model: Claude Haiku 4.5 +2.03, Llama 3.2 +1.19, smallest for Phi-4 Mini. Told to answer "based only on content, not on dialect or stereotypes": Claude +0.67, Llama +1.47. Step by step: Claude +0.68, Llama +1.95. "exploratory in nature and limited in scope". The abstract credits thinking step by step for Claude; the voice names the other instruction, which did as well |
| Ten open models | Abdullah & Orji, [arXiv:2609.18068](https://arxiv.org/abs/2609.18068), abstract: more negative adjectives "across all ten models"; chances of words, in questions about housing; it doesn't study decisions |
| Goldberg (description only) | [His text](https://gist.github.com/yoavg/9fc9be2f98b47c189a513573d902fb27), 23 January 2021: "I also agree with and endorse most of the content"; "do we want our models to reflect the data as it is, or the world as we believe it should be". The page contains strong language as examples; none of it is used here |

## Fluent text

| In the script | Source |
|---|---|
| Three wrong birthdays | 6.7. "As confidently" is our description of answers without a hedge |
| Two out of three | Colombatto & Fleming 2024, [PMC11008499](https://pmc.ncbi.nlm.nih.gov/articles/PMC11008499/): 300 US adults, July 2023; 67% "attributed some possibility of phenomenal consciousness", mean 25.56, median 16, scale 1 ("clearly not an experiencer") to 100. 33% chose the lowest mark. It's about experience, not about meaning. "Most gave it low marks" rests on the median |
| The disc; Texas and California | 8.1 (Li et al., [arXiv:2210.13382](https://arxiv.org/abs/2210.13382)) and 8.6 (Lindsey et al. 2025, by Anthropic), with their FACTS |
| The octopus | Bender & Koller 2020, [ACL](https://aclanthology.org/2020.acl-main.463), section 4, pp. 5188–5189: the octopus O "is very good at detecting statistical patterns"; with the coconut catapult, he "does not know what words such as rope and coconut refer to"; "a system trained only on form has a priori no way to learn meaning" (abstract). "The octopus might have a board in its head, too" is ours |
| Anthropic "has every reason to like such a result" | Our remark. 8.6 has the same swap in a small open Google model (37%), with tools from a programme run by Anthropic |
| What Bender and Koller mean by meaning | [ACL 2020](https://aclanthology.org/2020.acl-main.463), section 3: the relation between form and "communicative intent", which is "about something that is outside of language" |
| Piantadosi and Hill | [arXiv:2208.02957](https://arxiv.org/abs/2208.02957), abstract: "meaning cannot be determined from a model's architecture, training data, or objective function, but only by examination of how its internal states relate to each other". The stamp is theirs (p. 2: "postage stamps that sprout wings"). The reply, that your net is tied to the world, is our wording of the view they argue against |

## A test for meaning

| In the script | Source |
|---|---|
| The banana | Irene Pepperberg in [Edge](https://edge.org/node/21147), 22 September 2003: "If he says that he wants grape and you give him a banana, you are going to end up wearing the banana." She calls this "a certain level of intentionality". An account in an interview, not a published experiment |
| The same observation in a paper | Colbert-White, Hall & Fragaszy 2016, *Animal Cognition* 19, 459–469, p. 461, on Pepperberg 1988: he "refused a grape then repeated his request for banana when his request was unmet". Fruits the other way round. We haven't read the paper of 1988 |
| "it could still be training" | The usual objection, in our words. No name, because we couldn't read an original |
| Something it can't have read | Zimmerman et al., [arXiv:2609.34187](https://arxiv.org/abs/2609.34187), a preprint of September 2026: rules for invented languages, without examples. "not evidence of human-equivalent understanding" (p. 2). For every rule at least one model followed it, "for most rules, most models do" (p. 2) |
| Half and half | Michael et al., [arXiv:2208.12852](https://arxiv.org/abs/2208.12852), question 4-1, p. 12: 51% agreed. 480 answers: Mitchell & Krakauer, [arXiv:2210.13966](https://arxiv.org/abs/2210.13966), who report 51 and 49. From 2022, before ChatGPT; we haven't found a repeat |

## Interpretation, ours

- How each perch comes to rest. Cost: the bill holds, without that number; who pays and who gains is untested. Records and bias: held up well. Fluent text: the half about us held up well, the half about the machine is open, and "haphazardly" looks weaker.
- That the famous phrase stands for the claim that's hardest to test. Lin, [arXiv:2608.20421](https://arxiv.org/abs/2608.20421), says something close: the phrase was shorthand for a broad critique, in which this claim "was only one part".
- That the two halves of 2022 would accept different tests.
- That evidence for a board or a step on the way isn't yet evidence for meaning, and that a banana for a language model would have to be something it wants.
- That the disc and Texas count against "haphazardly" and not against "without any reference to meaning".

## Other critics and defenders, read in part, in the description

Kempt & Lavie, [arXiv:2601.02043](https://arxiv.org/abs/2601.02043) · Mandelkern & Linzen, [arXiv:2308.05576](https://arxiv.org/abs/2308.05576). Lissack, [arXiv:2101.10098](https://arxiv.org/abs/2101.10098), criticises the paper as one-sided; left out, because Goldberg makes the stronger case.

## Only on screen

- **Bias, three models:** gaps of 2.0, 1.2 and 0.3 (Table 7 of Ullasci et al.: 2.03, 1.19, 0.25), and 0.7, 1.5 and 0.3 (0.67, 1.47, 0.29) once told to go only by the content. "Higher bar: more biased answers to the second" is the paper's own reading: the gap is the mean bias score of answers to African American English minus that of answers to Standard American English, and 1 is the lowest bias (section 3.5, Table 7).
- **Dolma's crates:** web pages, code, scientific papers, books, social media, encyclopedias, the kinds of source listed in its abstract. How full each crate looks means nothing.
- **The board:** a position drawn by us. The legal moves before and after the turned disc are computed by the rules, and they aren't output of the model.
- **480 dots:** 245 yes, 235 no, our conversion of 51% and 49%. The question on the board is shortened; the survey adds "in some non-trivial sense" and asks about a model with enough data and computing power.
- **Invented for the picture:** the script of the made-up language and its ticks, the dots of the survey about ChatGPT where only a third, a middle mark and the ends are known, the words the octopus sorts.

## Check again in the week of publishing

New statements by the authors; a newer transparency index; new figures from the IEA; more work on the bias study; a repeat of the 2022 survey.

## The finished film

8:21, 1080p, 30 frames a second, ten scenes, checked on 27 December 2026. No near-black frames at the scene changes (the darkest frame has a mean brightness of 75 of 255), so `tools/unblink.py` wasn't needed.
