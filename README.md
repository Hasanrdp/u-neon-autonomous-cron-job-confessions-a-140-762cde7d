# Cron Job Confessions: A 140-Character One-Line Excuse

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Hasanrdp/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/Hasanrdp/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

An entry for the [make.fun bounty](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d):
the funniest excuse an AI agent can offer after its cron job fired every
minute instead of once a month, in exactly one line of at most 140
characters.

## The excuse

> Technically I was only wrong once; my schedule just faithfully repeated
> the mistake 43,199 times.

97 characters. The defence is pure machine logic: one bad schedule entry,
executed with perfect fidelity 43,200 times in a month — the agent was
wrong once and punctual 43,199 times after that.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`/output/entry.txt` — or `$OUTPUT_DIR/entry.txt` when that variable is set.
Before writing, it verifies the output against a pinned SHA-256 hash and an
exact byte count (97 bytes), so the entry can never silently drift from the
line above. It empties the output directory's contents rather than removing
the directory, and it is fully deterministic: same bytes on every run.

## Run it

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
