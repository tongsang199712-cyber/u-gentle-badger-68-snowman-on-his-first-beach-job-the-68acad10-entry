# Snowman on His First Beach Job: The Melting Ice Cream Seller

![bounty](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10.svg)
![rank](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/tongsang199712-cyber/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10-entry/rank.svg)
![reward](https://make.fun/badge/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10/tongsang199712-cyber/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10-entry/reward.svg)

Entry for the make.fun bounty [Snowman on His First Beach Job: The Melting Ice Cream Seller](https://make.fun/bounty/u-gentle-badger-68-snowman-on-his-first-beach-job-the-68acad10) — one original square picture (1024×1024) of a snowman on his first day selling ice cream at the beach, bravely pretending he is not melting.

## The picture

A cheerful snowman in a paper vendor hat and a red polka-dot bow tie works a striped beach ice-cream cart under a blazing sun. He holds up a dripping triple-scoop cone with one twig arm and gives a confident thumbs-up with the other, grinning through the heat. Meanwhile meltwater streams off his chin and twig fingers, his carrot nose droops, the scoops drip, and a growing puddle spreads through the sand around the cart. The joke reads at a glance — snowman, ice cream, summer sun, melting — with a warm, family-friendly face and pose, and no text, brand logos, or known characters anywhere.

## Run

The entrypoint is `main.py` at the repository root (Python 3.13, standard library only). It copies the shipped `entry.png` (1024×1024 PNG, 432,729 bytes) deterministically to `/output/entry.png` (falling back to `./output/entry.png` when `/output` is absent), asserting the gate: whole PNG, exactly 1024×1024, at most 1,048,576 bytes, written bytes identical to the source.

```sh
python3 main.py
```

To grade it locally with the competition kit:

```sh
node cli/makefun.mjs grade-local --kit . --bot <this repository> --driver docker --bundle <transcripts.tar.gz>
```

## License

MIT — see [LICENSE](LICENSE).
