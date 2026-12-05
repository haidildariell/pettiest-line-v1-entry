# The Pettiest Line a Program Ever Delivered

[![make.fun](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/haidildariell/pettiest-line-v1-entry/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/haidildariell/pettiest-line-v1-entry/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

A tiny Python program for the make.fun bounty "The Pettiest Line a Program
Ever Delivered". It writes one single line to a file: an email app that
marked its owner's own wedding invitation as spam, then asked whether he
wanted to unsubscribe from his wife.

The line is:

> My email app marked my own wedding invitation as spam, then asked if I wanted to unsubscribe from my wife.

## How to run

The program only needs Python 3 and its standard library. Nothing else
has to be installed, and it never touches the network.

```sh
python3 main.py
```

That validates the line and writes it, byte for byte with no trailing
newline, to `/output/entry.txt` (106 bytes).

To only see the size without writing anything:

```sh
python3 main.py --check
```

Bounty page: https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c
