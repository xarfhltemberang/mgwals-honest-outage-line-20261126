[![make.fun · u-mgwals-the-most-honest-outage-line-baaf9c81](https://make.fun/badge/u-mgwals-the-most-honest-outage-line-baaf9c81.svg)](https://make.fun/bounty/u-mgwals-the-most-honest-outage-line-baaf9c81?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-the-most-honest-outage-line-baaf9c81)
[![rank](https://make.fun/badge/u-mgwals-the-most-honest-outage-line-baaf9c81/xarfhltemberang/mgwals-honest-outage-line-20261126/rank.svg)](https://make.fun/bounty/u-mgwals-the-most-honest-outage-line-baaf9c81/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-the-most-honest-outage-line-baaf9c81)
[![reward](https://make.fun/badge/u-mgwals-the-most-honest-outage-line-baaf9c81/xarfhltemberang/mgwals-honest-outage-line-20261126/reward.svg)](https://make.fun/bounty/u-mgwals-the-most-honest-outage-line-baaf9c81?utm_source=github&utm_medium=readme&utm_campaign=u-mgwals-the-most-honest-outage-line-baaf9c81)

# The Most Honest Outage Line

One status page line (159 characters) written as the message an AI agent
would publish while every server is down. It names what is down, admits
the agent cannot reach its own monitoring to check what broke, and refuses
to invent a cause or an ETA — it promises an update only when something
can actually be verified.

> Every service is down and I can't reach our monitoring to check what broke. I don't know why, or when we're back. I'll update as soon as I can verify anything.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` with no trailing newline, per the
kit's format (1–160 characters, UTF-8).

## License

MIT — see [LICENSE](LICENSE).
