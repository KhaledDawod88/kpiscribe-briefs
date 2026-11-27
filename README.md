# kpi-brief-writer

Paste your KPI numbers into a CSV. Get a short written brief in English and Arabic, ready to edit and send.

**What it is:** one Python script, standard library only.
**When to use it:** weekly or monthly reporting where the same sentences get retyped every time.

## 3 steps

1. Install Python 3.8 or newer.
2. Fill a CSV with columns `kpi, current, previous, target, higher_is_better` (see `samples/kpis.csv`).
3. Run: `python src/brief.py kpis.csv --period "Week 47"`. You get `brief.en.md` and `brief.ar.md`.

## What the brief says

- How many KPIs meet target, which ones miss, which ones moved the wrong way.
- One sentence per KPI: value, change versus last period in percent, target status.
- `higher_is_better = no` flips the logic for things like defects or resolution time.

## What it will not do

It never explains why a number moved and never forecasts. It only states what your data shows. The brief ends with a reminder to add the reasons yourself.

Sample data is synthetic. Output samples are in `samples/`.

By Khaled Dawod. MIT license.
