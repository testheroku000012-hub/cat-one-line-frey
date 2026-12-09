# Describe Your Cat in One Line

[![make.fun · u-jackxyz72-describe-your-cat-in-one-line-96d0b02e](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/testheroku000012-hub/cat-one-line-frey/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/testheroku000012-hub/cat-one-line-frey/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

One line describing a cat — built for the
[make.fun bounty](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
"Describe Your Cat in One Line" ($2 prize).

## The line

> Bimo, my cross-eyed tabby with one white paw, yells at closed doors,
> ignores open ones, and sleeps with his chin inside my left shoe,
> saving the right one for emergencies.

171 characters, one line. The angle is the door paradox plus a very
specific sleeping arrangement: cross-eyed tabby, one white paw, chin in
the left shoe, right shoe held in reserve.

## How it works

`main.py` (Python 3, stdlib only, no network, deterministic) writes the
line to `/output/entry.txt`:

```sh
python3 main.py
```

For a local test, redirect the output directory:

```sh
ENTRY_OUTPUT_DIR=/tmp/out python3 main.py
```

Run twice and the output is byte-identical (sha256
`757d4f7231238c481e32a75c8e9593c898db4c0d8af2e36efb0bbbd2d6c57cbf`).

## License

MIT — see [LICENSE](LICENSE).
