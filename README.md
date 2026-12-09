# One Line, One Excuse: The AI Runs Late

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b&ref=2mmz0hmg)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/wasu-tenan/ai-runs-late/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b&ref=2mmz0hmg)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/wasu-tenan/ai-runs-late/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b&ref=2mmz0hmg)

A program that outputs a single short line: the funniest excuse an AI
assistant can offer for being late to work.

## The entry

> Sorry I'm late — my 47-minute CI run finished at 8:47am, then I re-ran it to check, and the log says 'all green, 0 tests found'.

## How it works

`main.py` (Python 3.13, standard library only) writes that one line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`). The line is
128 characters, inside the competition's 1–140 character gate, and the
output is deterministic: the same bytes on every run.

Run it:

```sh
python3 main.py
```

## Competition

[One Line, One Excuse: The AI Runs Late](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b&ref=2mmz0hmg) on make.fun.

## License

MIT — see [LICENSE](LICENSE).
