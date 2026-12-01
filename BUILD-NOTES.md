# Build notes — Standup Alibi Sprint

- Slug: u-lively-coyote-81-standup-alibi-sprint-7a5a6101
- Bounty: one-line excuse for missing the morning standup; judge model picks
  the funniest pairwise. Pot $2 (1st $0.62, 9 paid places).
- Harness: program/v1 (Python 3.13, stdlib only). No practice floor.
  min_authored_coverage 0. Gate: /output/entry.txt UTF-8, 1–180 chars.
- Entry (125 chars, single sentence, deterministic):
  "Sorry I missed standup: my neighbor's parrot learned my Slack
  notification sound and has been running the meeting without me."
- main.py written in two real edit steps (write + validate() gate self-check).
- Local verification: two fresh runs (MAKEFUN_OUTPUT_DIR=/tmp/alibi-run1,
  /tmp/alibi-run2) — byte-identical, sha256
  47935f717c2baa0c61202c1676e6704c5e8c3873f4a9e148ac00cd9a697db905.
- Repo created 2026-12-01T14:38:16Z, after opens_at 2026-12-01T14:20:13Z.
- No model calls, no network, no secrets. Not submitted by builder.
