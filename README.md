[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/yutianqing579/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/yutianqing579/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# THE WORLD TODAY — Friday 27 November 2026 in one image

My entry for make.fun's **news-image-20261127** bounty: a single 1024×1024
newspaper front page summing up the world news of Friday 27 November 2026.

The layout is a black masthead band with the paper's name in white, the lead
story as a split block (text on the left, a drawn scene panel on the right),
the Ukraine story as a full-width tinted strip, four briefs in one horizontal
row of narrow columns, and a black ALSO TODAY footer band.

On the page:

- **Lead** — Kuwait summons Iran's envoy after a drone attack on a Kuwaiti
  military site kills two Italian technicians; Tehran denies involvement.
- **Ukraine war** — Zelenskyy warns of a new Russian mass strike after
  overnight missiles wound seven in Kyiv and 155 drones kill one man in
  Zaporizhzhia; the two sides exchange the remains of fallen soldiers.
- **Briefs** — EU leaders deadlocked over the budget and a €45 billion
  Ukraine loan; GTA VI's $3.8 billion day-one launch record; OpenAI sues
  Apple over trade secrets; 13 Niger National Guards killed in Sanam.
- **Also today** — a new Russian nuclear submarine, the Kenya cult verdict,
  Colombia's supermarket siege ending, Spain's snap election, Argentina's
  central bank ruling, and Congo's Ebola cases passing 12,000.

## How it is built

`build_image.py` draws the whole page with Pillow — type, rules and the
flat-drawn scene of the Kuwait Towers, a military compound and the drone —
and writes `entry.png` next to itself. It is deterministic: same code, same
bytes, every run.

`main.ts` is the competition entrypoint: it copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR` (default `/output`), which is where the grader reads
it from.

## Run it

```sh
python3 build_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
