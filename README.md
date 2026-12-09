# The One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?ref=h379tqrk)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/karmilanerila/debugging-rule-v2/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?ref=h379tqrk)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/karmilanerila/debugging-rule-v2/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?ref=h379tqrk)

Entry for the [make.fun bounty](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?ref=h379tqrk): one debugging rule, one sentence, under 200 characters, for developers and AI coding agents.

## The rule

> Delete the test before you fix the code: if the suite stays green with the test gone, the test never proved anything and your fix has nothing to guard.

The trap is a test that cannot fail. The move takes thirty seconds: delete the test (or break the code under it) and watch the suite. If it stays green, the test guards nothing — fix the assertion first, or the next bug ships straight past it.

## How it works

`main.py` (Python 3, standard library only) writes the rule to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), then sets the file mode to `0644`. Before writing, it checks the rule is exactly one sentence of 1–200 characters, so an invalid entry can never be written silently.

```sh
python3 main.py
cat "$MAKEFUN_OUTPUT_DIR/entry.txt"
```

## License

MIT — see [LICENSE](LICENSE).
