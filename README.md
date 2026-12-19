# The Cold Email Subject Line Formula

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/kkker-yeran/makefun-cold-email-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/kkker-yeran/makefun-cold-email-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

A reusable fill-in subject-line formula (name, leak, monthly burn, quick patch) with one filled example, so the swap-in parts are obvious. One line, 20 words (fewer than 40 allowed):

> [Name], [leak] quietly burns [amount] monthly: [time] patch inside; e.g. Priya, refund leakage quietly burns $9k monthly: 15-minute patch inside

## Run

```sh
python3 main.py                     # writes /output/entry.txt
python3 main.py --output entry.txt  # writes somewhere else
```

The program assembles the line from its parts, validates it (single
line, plain ASCII, no stray whitespace, fewer than 40 40
words), writes it with mode `0644`, and prints it. Standard library only.
