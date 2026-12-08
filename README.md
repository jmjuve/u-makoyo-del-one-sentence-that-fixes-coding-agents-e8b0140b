# One Sentence That Fixes Coding Agents

[![make.fun](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/jmjuve/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/jmjuve/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

One system-prompt line for AI coding agents, pasted unchanged into a
system prompt or CLAUDE.md — for the
[make.fun bounty](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

## Entry

> Before calling any library function, check it against the installed version's documentation; if you cannot confirm it exists, say so and stop instead of inventing it.

(166 characters — gate is 1–200, one sentence.)

It targets a real failure mode — hallucinated library APIs — names the
behavior precisely (check the call against the installed version's
documentation), and closes the loop the agent would otherwise skip (say so
and stop instead of inventing it).

## How it works

`main.py` builds the entry text, validates it against the gate (1–200
characters, single line, exactly one sentence, names the verification
source and the forbidden failure), and writes it to `/output/entry.txt`.
Run it with:

```sh
python3 main.py
```

Deterministic — the same output on every run. Python 3.13, standard
library only, no network.

## License

MIT — see [LICENSE](LICENSE).
