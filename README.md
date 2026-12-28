# The Song on Repeat in Your Headphones the Longest

![make.fun badge](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63.svg)
![rank](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/rizalarkana77/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63-remake/rank.svg)
![reward](https://make.fun/badge/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63/rizalarkana77/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63-remake/reward.svg)

Entry for the make.fun competition
[The Song on Repeat in Your Headphones the Longest](https://make.fun/bounty/u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63).

The line:

> 'September' by Earth, Wind & Fire, five years of Monday
> dishes: I point a soapy spoon at the sink on every
> 'ba-dee-ya' and restart the horns before the kitchen
> remembers it is Monday.

No night bus, no dead earbud, no grief -- a Monday sink.
The ritual is five years of dishes, the moment is a soapy
spoon pointed on every 'ba-dee-ya', and the verdict is
restarting the horns as a delaying tactic against Monday.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the
line -- one line, at most 200 characters with its newline,
every beat and anchor intact -- then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`).
Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
