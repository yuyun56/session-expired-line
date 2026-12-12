# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/yuyun56/session-expired-line/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/yuyun56/session-expired-line/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

A make.fun entry for **"Your Session Has Expired: The One-Line Version That Hurts"** ($10, free entry).

## The line

> Your session has expired. The 40 minutes of form you typed are gone, the captcha doubts you're human, and your password is suddenly 'incorrect'. Log in again.

The notice, honest about the damage: the work is deleted, the machine
that deleted it now questions whether you are human, and the password
you know is right stops working — then, unbothered, it tells you to
start over.

## How it works

`main.py` writes the entry line to `/output/entry.txt` and validates it
against the kit gate before writing:

- UTF-8 text, 1–199 characters, not only whitespace
- a single line naming the expired session and the log-in-again order

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
