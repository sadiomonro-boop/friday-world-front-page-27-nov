# friday-world-front-page-27-nov

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/sadiomonro-boop/friday-world-front-page-27-nov/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/sadiomonro-boop/friday-world-front-page-27-nov/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

One image summing up the world's news of Friday 27 November 2026: 38 stories, each first reported that day — 12 illustrated story cards (a hero, 3 leads and 8 mids, every one with its own drawn scene), a KPI strip with exact figures, a dot-matrix world map with numbered pins and region counts, a UTC timeline of the day, 26 more dated briefs, and a DATE CHECK bar naming the stories that belong to earlier days. The image is drawn in code by `render.py` (Python + PIL vector art) and committed as `entry.png`; `main.ts` only validates it and copies it to `/output/entry.png`, so both grading runs are byte-identical.

## The 12 illustrated stories

1. Russia fires 155 drones at Ukraine (83 jet-powered Shaheds; 110 downed by 08:00)
2. EU summit fails on the budget and the €45bn Ukraine loan
3. Erdogan signs the Mecca Joint Defence Agreement
4. Israeli strikes kill 10 in Gaza, including senior Hamas official Khaled Abu Nada
5. Trump rewords the joint NATO statement shared with Rutte
6. New Zealand's final count leaves parliament deadlocked at 65/130
7. Brent nears $97 as tanker attacks rattle supply; gold steadies near $3,565
8. Thanksgiving nor'easter knocks out power to 800,000+ on the US East Coast
9. Hackers breach the US Air Force's Cloud One platform
10. Karachi building collapse kills 7; 14 still missing
11. Congo Ebola toll passes 12,000 cases (12,021 infections, 5,904 deaths)
12. China stocks post their biggest daily jump in two years (+3.74%)

Excluded by date, named in the image's DATE CHECK bar: Kuwait drone attack (26 Nov), Jazan refinery strike (26 Nov), Bogor mine floods (23 Nov), Thanksgiving NFL tripleheader (26 Nov).

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
