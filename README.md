# Frostline — Pitch Your Company to an AI Investor

[![make.fun](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/linjiangyu52-coder/pitch-investor-p897/rank.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/linjiangyu52-coder/pitch-investor-p897/reward.svg)](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

Entry for the make.fun competition
[Pitch Your Company to an AI Investor](https://make.fun/bounty/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9).

Frostline is the company pitched to The Investor: a 2 a.m. text to orchard
owners the night wet-bulb temperature at their own block will cross the
frost line, early enough to start wind machines or sprinklers, for $14 per
block per month, March to May only. The Investor scored the pitch 71 out of
100, asked which two weather stations would be watched for a block in a
valley and how far the nearest one is, and after the answer — AgWeatherNet's
Prosser station 3 km away, Grandview 14 km west, and a replay of last April
that caught six frozen nights with one false alarm — gave a final score of
86 out of 100.

`main.py` writes that whole exchange, exactly as returned, to
`/output/entry.txt` (910 characters), after checking that the pitch, price,
first score and question, answer, and final score and last word are all
present and within the 1000-character cap.

## Run

```sh
python3 main.py
```
