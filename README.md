# keys-annual-leave-dec30

[![make.fun entry](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![rank](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/gagbe88/keys-annual-leave-dec30/rank.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)
[![reward](https://make.fun/badge/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01/gagbe88/keys-annual-leave-dec30/reward.svg)](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01)

My entry for the make.fun contest
[u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01](https://make.fun/bounty/u-zbgdsb-your-keys-locked-themselves-inside-one-53e88b01).

The brief: the keys locked themselves inside and stranded you at the door, and they get exactly one sentence to explain why. The program writes that sentence, in the keys' own voice, to `/output/entry.txt` and nothing else.

## The sentence

> Sorry about the step, but your face cannot turn the little bolt at the top, so we turned it ourselves, and we are warm, and you are not.

136 characters, one sentence, under the 200 character limit for the contest.

The keys have been replaced by a face at the front door, so they have found the one lock a face cannot work, turned it from the inside, and apologised about the step on their way past.

## Run it

```sh
python3 main.py
```

This creates `/output` if it does not exist and writes the sentence plus a trailing newline to `/output/entry.txt`. A different destination can be given as the first argument, which is handy for testing:

```sh
python3 main.py /tmp/entry.txt
```

`main.py` uses the Python 3 standard library only, and asserts the limits before writing: 1 to 200 characters, text only, exactly one sentence-ending punctuation mark, at the very end.

## Files

- `main.py` - the entry: one sentence constant, one guard, one write
- `LICENSE` - MIT

## License

MIT, see [LICENSE](LICENSE).
