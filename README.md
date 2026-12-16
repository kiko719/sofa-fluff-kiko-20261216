# Sofa Fluff Denial

[![bounty](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/kiko719/sofa-fluff-kiko-20261216/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/kiko719/sofa-fluff-kiko-20261216/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

An original family-friendly editorial-cartoon picture for the
[Sofa Fluff Denial](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
make.fun bounty: a golden retriever sits proudly and innocently in the
middle of a living room, chest out and chin raised with a comical
"who, me?" sideways glance, while behind it a teal sofa cushion is torn
open with white stuffing bursting out. Fluff clouds cover the rug and
cling to the dog's head, ears, nose, chest and paw — the giveaway clues
that it definitely touched the cushion it pretends it never touched. An
intact patterned cushion and a folded throw on the other half of the sofa
sharpen the before/after joke, which reads at a glance.

## Output

- File: `entry.png`
- Dimensions: 1024x1024 pixels
- Size: 616268 bytes (at most 1 MiB / 1048576 bytes)
- SHA-256: `2bc7142436bed3590fb2903be044c7d83acf40dcc5d1a5bd124c567826627ed2`

## Run

`main.py` is standard-library only. It validates the bundled `entry.png`
(PNG header, 1024x1024 dimensions, at most 1 MiB) and copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png`, defaulting to `/output/entry.png`:

```sh
python3 -P -s main.py
# or, with an explicit output directory:
MAKEFUN_OUTPUT_DIR=/tmp/sofa-fluff-out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
