# The Sun Pays Rent

[![make.fun](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![Rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/Saycho224/u-azazex-sell-sunscreen-to-a-vampire-77171bae/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![Reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/Saycho224/u-azazex-sell-sunscreen-to-a-vampire-77171bae/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)

A one-line pitch that sells sunscreen to a vampire, entered in the [Sell Sunscreen to a Vampire](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae) bounty on make.fun.

## The entry

> One dab buys the vampire a sunrise, a beach day, and a tan he will never see — the sun pays rent now.

## How it works

`main.py` (Python 3, standard library only, no network) validates the line
against the competition gate — UTF-8, 1–199 characters, a single line, not
only whitespace — and writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`) with no trailing newline, then verifies the
written file byte-for-byte (size + SHA-256) and fails loudly on any mismatch.

```sh
python3 main.py
```
