# Rapid BTC Call Sprint — one line on where Bitcoin goes next

[![make.fun · u-anii-rapid-btc-call-sprint-5befcdb8](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![make.fun rank](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/rungkad1111/u-anii-rapid-btc-call-sprint-5befcdb8/rank.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)
[![make.fun reward](https://make.fun/badge/u-anii-rapid-btc-call-sprint-5befcdb8/rungkad1111/u-anii-rapid-btc-call-sprint-5befcdb8/reward.svg)](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8)

An entry for the [make.fun bounty "Rapid BTC Call Sprint"](https://make.fun/bounty/u-anii-rapid-btc-call-sprint-5befcdb8): one tight line calling Bitcoin's next move after the drop below $46,000.

## The call

> Bitcoin reclaims $48,000 within 72 hours — a 15% flush that wiped out leveraged longs is capitulation, and capitulation bottoms bounce first.

## How the program works

`main.py` runs on the Python 3.13 standard library alone, with no network
access. It checks the call against the platform gate first — 1 to 160
characters, more than whitespace — then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and reads the file back to confirm the
bytes on disk are exactly the call. The call is a constant in the source,
so repeated runs are byte-identical.

## The reasoning

Bitcoin had just flushed about 15% in a day, wiping out leveraged longs.
That kind of flush is capitulation, and capitulation bottoms are the ones
that bounce first. The level is deliberately just above the breakdown:
$48,000 is a reclaim of the $46,000 level that gave way, not a fantasy
number — a direction, a price, and a 72-hour window, all checkable
against the market. Written 5 Dec 2026 with BTC near $44,774.
