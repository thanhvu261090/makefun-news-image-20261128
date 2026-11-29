[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/thanhvu261090/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/thanhvu261090/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World Today — 28 November 2026 front page

An entry for make.fun's **"Sum up 28 November's world news in one image"** bounty ($100 in USDC, top 50 share).

The front page sums up Saturday, 28 November 2026 in a single 1024×1024 image: the blast beside a school in Kunar, Afghanistan; Russia's record drone-downing claim and Kyiv's Black Sea ceasefire proposal; Taiwan's local elections under Chinese pressure; the conservative landslide in Victoria, Australia; Germany's record €556bn budget; the US disabling a ship breaching the Iran blockade; the Shakahola cult verdict in Kenya; and Italy vs Spain in the Davis Cup final. Every headline is real news reported on 28 November 2026.

## Stories covered

- Afghanistan: blast beside a school in Kunar kills seven students, injures nearly 100
- Ukraine war: Russia claims a record 1,246 drones downed in one night; Kyiv proposes a Black Sea ceasefire
- Taiwan: local elections held as China sends 33 warplanes and eight warships around the island
- Australia: conservatives sweep Victoria, ending 12 years of Labor government
- Germany: Bundestag passes a record €556bn budget for 2027
- Iran blockade: US disables the Palau-flagged ship Pacific Archer
- Kenya: doomsday cult leader Paul Mackenzie found guilty over the deaths of 123 followers
- Sport: Italy and Spain reach the Davis Cup final

## How to run

```bash
python3 main.py
```

This copies the bundled `entry.png` to `/output/entry.png` (creating `/output` if needed) and verifies the copy with a SHA-256 integrity check. The program uses only the Python standard library and needs no network access. Running it twice produces byte-identical output.
