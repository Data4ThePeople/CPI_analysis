# The CPI Hot Air Balloon

Data 4 The People. Each detailed item in the Consumer Price Index (CPI-U, U.S.
city average, not seasonally adjusted), sized by how much it added to or took
away from the 12-month inflation rate, month by month from October 2016 to
November 2026. October 2025 and October 2026 are left out: BLS did not publish
October 2025 prices, so neither has a 12-month change.

- Animated balloon, October 2016 to November 2026:
  https://data4thepeople.github.io/CPI_analysis/dist/over-time.html
- November 2026 only:
  https://data4thepeople.github.io/CPI_analysis/dist/index.html

## Where to look

| File | What it holds |
|---|---|
| `DATASETS.md` | Every data source, where it comes from, its limits and quirks, and the method in full |
| `TIEOUT.md` | Every check we run, with our number, the reference number and the result |
| `data/processed/monthly_summary.csv` | One row per month: the published 12-month change, what our items add up to, and the gap |
| `data/processed/monthly_items.csv` | One row per month and item: weight, 12-month change and contribution |

## Method in brief

Each item's contribution is its weight times its price change, with the weights
chained across BLS's January weight update so the items add up to the
published headline and core rates. In November 2026, 34 of the 204 items
(7.7% of the weight) had no published index of their own; their change is
filled from their parent category. `DATASETS.md` has the details.

## Rebuild

Python 3 with `matplotlib` and `pypdf`. The fetch step needs a free BLS API
key, `BLS_API_KEY`; `scripts/common.py` shows how it is loaded.

```
cd scripts
python fetch.py          # indexes from the BLS API, weights from bls.gov
python contrib.py        # November 2026 contributions and the what-if
python monthly.py        # every month, October 2016 to November 2026
python weights_check.py  # weight roll-forward vs printed December weights
python charts.py         # the post's static charts (September 2026; skip on monthly updates)
python build.py          # the two HTML pages (--hero also redraws the post's hero)
python tieout.py         # writes TIEOUT.md
python post_tieout.py    # checks the post's latest-month text against the data; run before publishing
```

Source: U.S. Bureau of Labor Statistics. Public domain.
