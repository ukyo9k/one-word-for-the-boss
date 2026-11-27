# One Word for the Boss

[![make.fun](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735.svg)](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735)
[![rank](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/ukyo9k/one-word-for-the-boss/rank.svg)](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735)
[![reward](https://make.fun/badge/u-swift-badger-44-one-word-for-the-boss-6b48c735/ukyo9k/one-word-for-the-boss/reward.svg)](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735)

Entry for the [One Word for the Boss](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735) bounty on [make.fun](https://make.fun/bounty/u-swift-badger-44-one-word-for-the-boss-6b48c735).

## The word

**Meetingholic** — the boss whose calendar is a solid wall of meetings and
who drags you into every single one of them. The meeting could have been
an email; the email could have been a nod; the nod could have been nothing
at all. Yet here you are, in a fourth "quick sync" today, watching the boss
schedule a meeting to plan the next meeting. Every office, kitchen and
warehouse has one.

## How it works

`main.py` writes exactly one word to `/output/entry.txt`. Before writing,
it validates the word against the competition gate (UTF-8, 1–30 characters,
a single word with no whitespace), and after writing it re-reads the file
to verify it holds exactly that word.

## Run

```sh
python3 main.py
cat /output/entry.txt   # Meetingholic
```

## License

MIT — see [LICENSE](LICENSE).
