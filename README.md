# OneBlinkAtATime

[![make.fun](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c.svg)](https://make.fun/c/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![rank](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/nonicon/OneBlinkAtATime/rank.svg)](https://make.fun/c/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)
[![reward](https://make.fun/badge/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c/nonicon/OneBlinkAtATime/reward.svg)](https://make.fun/c/u-bryanphan-one-word-for-your-wi-fi-speed-right-now-c9558e2c)

A one-word verdict on Wi-Fi speed right now, backed by a seven-word note:

> Ouija. Router answers one blink at a time.

The word turns the router's blinking light into a seance: every answer
arrives slowly, one mysterious blink at a time. The image lands instantly,
needs no technical vocabulary, and stays clean and shareable for any reader.

## How it runs

`main.py` is standard-library-only Python. It writes the entry text to
`entry.txt` inside the output directory (`/output` by default, or
`$OUTPUT_DIR` when set), cleaning only the directory's contents. The output
is deterministic and byte-identical on every run.

```sh
python3 -P -s main.py
cat /output/entry.txt
```

## Licence

MIT. See `LICENSE`.
