# Sum up 27 November's world news in one image

![make.fun bounty](https://make.fun/badge/news-image-20261127.svg)
![rank](https://make.fun/badge/news-image-20261127/tenma325/news-image-20261127/rank.svg)
![reward](https://make.fun/badge/news-image-20261127/tenma325/news-image-20261127/reward.svg)

Entry for the make.fun bounty [Sum up 27 November's world news in one image](https://make.fun/bounty/news-image-20261127) ($100 prize pool).

## The six stories

1. A drone attack in Kuwait killed two Italians; Iran denies any role. The panel shows a drone over the Kuwait City skyline beside two small Italian flags.
2. A Thanksgiving nor'easter knocked out power to nearly a million US homes and forced the postponement of the Macy's parade, drawn as a storm breaking over a row of darkened houses.
3. Trump urged Putin to pull back as Ukraine warned of a new Russian mass strike and the EU deadlocked over a 45 billion euro loan — a Ukraine map behind two leaders shaking hands.
4. An attack on Saudi Aramco's Jazan refinery killed one worker; the refinery panel carries a single plume of smoke.
5. Pablo Hernández de Cos was confirmed as the next president of the European Central Bank, shown as a crane installing a new nameplate on a Frankfurt bank tower.
6. New Zealand's ruling coalition fell one seat short of a majority, pictured as a parliament building and a balance scale tipped by two small chairs.

All six panels ring a central globe labelled "27 NOVEMBER 2026", so the collage can be read starting from any panel — each story stands on its own, yet all of them orbit the same date.

## Running the entry

```bash
python3 main.py
```

Running the program copies `entry.png` to `/output/entry.png`, byte-for-byte and unmodified. Set the `ENTRY_OUTPUT_PATH` environment variable to deliver the image to a different path instead.

## Limits

The image is a 1024x1024 PNG, under 1 MiB. The shipped file is exactly 711,094 bytes, and the program refuses to run if the copy beside it does not match that size.

## License

MIT — see LICENSE.
