[![Standup Alibi Sprint](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/donatfarm01/u-lively-coyote-81-standup-alibi-sprint-7a5a6101-repo/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![Reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/donatfarm01/u-lively-coyote-81-standup-alibi-sprint-7a5a6101-repo/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

# Standup Alibi Sprint

Entry for the [Standup Alibi Sprint](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101) bounty on make.fun.

`main.py` (Python 3.13, standard library only) writes one single-sentence
excuse for missing the morning standup meeting to `/output/entry.txt`.
The program is fully deterministic — no randomness, no network, no model
calls — so every run produces byte-identical output. Before writing, it
self-checks the sealed gate: UTF-8 text, 1–180 characters, a single line,
not only whitespace.

## The entry

> Sorry I missed standup: my neighbor's parrot learned my Slack notification sound and has been running the meeting without me.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py   # writes elsewhere
```

## License

MIT — see [LICENSE](LICENSE).
