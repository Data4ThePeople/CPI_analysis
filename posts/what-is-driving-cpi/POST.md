---
title: The CPI Hot Air Balloon
subtitle: Consumer prices rose 3.7% in the 12 months to September 2026, and gasoline and shelter together did more than half the lifting. Our new tool shows every item in the CPI, every month, back to 2016.
slug: what-is-driving-cpi
date: 2026-10-15
time: 05:30:00-04:00
updated: 2026-12-31
section: Data 4 Thought
hero: images/what-is-driving-cpi-hero-1680x1080.png
hero_alt: A hot air balloon made of data floats in a dawn sky over a small American town of houses, trees in fall color and a lit gas station on the main road. The balloon is a patchwork of red boxes, one for each item whose price rose in the 12 months to September 2026; the largest are gasoline, up 34.2%, and owners' equivalent rent, up 3.3%. Below the basket hangs a sandbag of blue boxes for items whose prices fell.
meta_title: What's driving CPI? Every item, every month since 2016
description: See which of 204 items are driving CPI inflation, every month since 2016. In September 2026, gasoline and shelter added 60% of the 3.7% rise. Free tool.
keywords: what is driving CPI, what is driving inflation, CPI breakdown by item, CPI contributions by component, core CPI drivers, CPI components chart, September 2026 CPI, CPI hot air balloon
schema_type: dataset
dataset_name: Contributions of each CPI-U item to 12-month inflation, October 2016 to November 2026
dataset_description: How many percentage points each of the 204 most detailed items in the Consumer Price Index for All Urban Consumers (CPI-U, U.S. city average, not seasonally adjusted) added to or subtracted from 12-month headline and core inflation, every month from October 2016 to November 2026 except October 2025 and October 2026. Item contributions add up to the published BLS rates in every month.
temporal: 2016-10/2026-11
spatial: United States
measured: Contribution to 12-month CPI-U change|percentage points; Contribution to 12-month core CPI change|percentage points; 12-month price change by item|percent; Relative importance (share of consumer spending)|percent
sources: https://www.bls.gov/cpi/ | https://www.bls.gov/cpi/tables/relative-importance/
distribution: text/csv|https://raw.githubusercontent.com/Data4ThePeople/CPI_analysis/main/data/processed/monthly_items.csv; text/csv|https://raw.githubusercontent.com/Data4ThePeople/CPI_analysis/main/data/processed/monthly_summary.csv
measurement_technique: Chained contributions: each item's relative importance times its price change, split at BLS's January weight update so items add up to the published 12-month change.
credit: Data 4 The People; source data U.S. Bureau of Labor Statistics
same_as: https://github.com/Data4ThePeople/CPI_analysis
app_url: https://data4thepeople.github.io/CPI_analysis/dist/over-time.html
app_name: The CPI Hot Air Balloon
app_description: An interactive chart that shows which items pushed U.S. consumer prices up and down each month since October 2016, drawn as a hot air balloon that rises and falls with inflation.
app_features: Every CPI item sized by its contribution to inflation | Headline and core CPI | Monthly animation from October 2016 | Table view | Free, no sign-up
app_category: EducationalApplication
drop_cap: true
heading_spacer: 20px
caption_spacer: 20px
dividers: false
---

# The CPI Hot Air Balloon

Yesterday, the Bureau of Labor Statistics released the Consumer Price Index (CPI) for September 2026. This is “the inflation report” that all eyes are on to understand the consumer’s experience of inflation.

For the new D4TP readers, I will briefly indoctrinate you into my views on CPI – it reflects no one’s experience of inflation. We [illustrated this](https://www.data4thepeople.com/p/gasoline-share-of-income) three weeks ago using gasoline costs. That post is very much worth reading before attributing much meaning to CPI as a proxy for the inflation real people feel.

But, alas, so many people think CPI is real, that it has become a very real and important concept. And so, we can’t just dismiss this data. We can simultaneously understand that CPI is not the inflation you and I feel and that it is still extremely important.

That said, we created a new tool to display CPI over time. We’re quite excited about this new tool, because we were able to work a fitting double entendre into the visualization itself. We have displayed CPI itself as a hot air balloon, with the air lifting the balloon up (items with year-over-year inflation), and the ballast pulling it down (items with year-over-year deflation). The items are sized by how much they added to the CPI number, and you can switch between “core” CPI and “headline” CPI (core being another fabricated concept, in our view, but one that many people care about).

And the other meaning of the double entendre? This data, in our view, is largely just hot air.

<iframe src="https://data4thepeople.github.io/CPI_analysis/dist/over-time.html" width="100%" height="780" frameborder="0" scrolling="no" title="The CPI Hot Air Balloon"></iframe>
::: spacer 40px

## How to read the balloon

::: spacer 5px

The CPI Hot Air Balloon is free to use. It breaks the Consumer Price Index for All Urban Consumers (CPI-U) into its 204 most detailed items and shows how much each one added to or took away from 12-month inflation, every month since October 2016. You can also [open it full screen](https://data4thepeople.github.io/CPI_analysis/dist/over-time.html). The balloon opens on the latest month. The analysis further down covers September 2026, the month we wrote this post about.

Each box in the balloon is one item in the CPI, such as gasoline, rent or airline fares. There are 204 of them, the most detailed items BLS publishes weights for. The size of a box is how much that item added to the 12-month inflation rate, in percentage points. Its color is how much the item's own price changed over those 12 months, from blue (prices fell) to red (prices rose).

Items that pulled the rate down hang below the basket as sandbags, sized the same way. The top of the basket sits at that month's inflation rate on the scale at the left, and the dashed green line marks the Federal Reserve's 2% inflation goal. That goal is set for a different measure, the PCE price index, so the line is a reference point, not a CPI target.

How to use it:

- Press **Play** to run through every month since October 2016. **1x**, **2x** and **5x** set the speed.
- Click or drag on the timeline under the balloon to jump to a month. The arrow keys step one month at a time.
- **All items** shows headline CPI. **Core (less food and energy)** shows core CPI.
- **Table** shows the same numbers as a list, which is easier to read on a phone.
- Hover over a box to see the item's share of spending, its price change and how much it added.

There is no October 2025. BLS did not publish it during the federal funding lapse, so the balloon skips from September to November 2025. It also skips October 2026, because a 12-month change for that month needs October 2025.

The data comes from the Bureau of Labor Statistics: the monthly price index for each item, and each item's share of consumer spending, which BLS calls its relative importance. Our code, our data and the full method are on GitHub. The [README](https://github.com/Data4ThePeople/CPI_analysis#readme) is the place to start, and [DATASETS.md](https://github.com/Data4ThePeople/CPI_analysis/blob/main/DATASETS.md) explains every source and its limits.

### Do the pieces add up?

Yes. In every month, for both headline and core, our 204 items add up to within 0.0013 percentage points of the rate BLS publishes. The chart below compares the published rate (the line) with the sum of our items (the dots).

#### Our items add up to the published rate, every month

![Two line charts, headline CPI on top and core CPI below, October 2016 to September 2026. In each, a gray line shows the 12-month inflation rate BLS publishes and blue dots show the sum of our item contributions. The dots sit on the line in every month, including the rise to a 9.1% headline peak in June 2022. There is a break at October 2025, which BLS did not publish.](images/v2/01-tieout.png)
*12-month change. Lines are the rates BLS publishes; dots are the sum of our item contributions. BLS did not publish October 2025. Source: BLS CPI-U, U.S. city average, not seasonally adjusted; item contributions computed by Data 4 The People.*

That gap is far smaller than the 0.1 point BLS rounds to, and every month matches the rate BLS reports at one decimal. Every check we ran, with the numbers, is in [TIEOUT.md](https://github.com/Data4ThePeople/CPI_analysis/blob/main/TIEOUT.md).

## What drove CPI in September 2026

::: spacer 5px

In September 2026, headline CPI was 3.7% higher than a year earlier, and core CPI was up 2.6%. The chart below starts at zero and adds the six items that pushed inflation up the most, then the other 194 items together, then the four items that pulled it down the most.

#### What added up to 3.7% inflation, September 2026

![Waterfall chart of what added up to 3.7% headline inflation in September 2026. Gasoline added 1.09 percentage points, owners' equivalent rent 0.82, rent of primary residence 0.21, airline fares 0.20, hospital services 0.12 and electricity 0.11. The other 194 items added 1.50 points together. Motor vehicle insurance took away 0.14 points, health insurance 0.08, phones and other information devices 0.06 and prescription drugs 0.04. The total is 3.74 points.](images/v2/02-waterfall.png)
*Each bar is the item's contribution to the 12-month change in headline CPI, in percentage points. Source: BLS; contributions computed by Data 4 The People.*

Gasoline added the most. Its price was 34.2% higher than a year earlier. Gasoline was about 3% of consumer spending in the CPI a year earlier, but it added 1.09 of the 3.74 points, or 29% of the increase.

Shelter came next. Owners' equivalent rent, which is BLS's estimate of what homeowners would pay to rent their own home, added 0.82 points, and rent added 0.21. Counting hotels and other lodging, shelter added 1.14 points, or 31% of the increase.

Taken as groups, energy (gasoline, electricity, fuel oil, natural gas and other fuels) added 1.35 points, or 36% of the increase. Food added 0.34 points, or 9%. Everything else, the items that make up core CPI, added 2.05 points, or 55%.

Four items pulled the rate down the most. Motor vehicle insurance fell 5.0% and took 0.14 points off. Health insurance fell 9.0% (0.08 points), phones and similar devices fell 12.7% (0.06 points), and prescription drugs fell 4.5% (0.04 points).

Core CPI leaves out food and energy, so gasoline drops out and shelter leads. The chart below builds up core the same way. Because core leaves out food and energy, each remaining item is a larger share of the total, so its contribution in points is larger than in the headline chart.

#### What added up to 2.6% core inflation, September 2026

![Waterfall chart of what added up to 2.6% core inflation in September 2026. Owners' equivalent rent added 1.02 percentage points, rent of primary residence 0.27, airline fares 0.25, hospital services 0.15, hotels and motels 0.07 and dental services 0.07. The other 130 core items added 1.13 points together. Motor vehicle insurance took away 0.17 points, health insurance 0.10, phones and other information devices 0.07 and prescription drugs 0.05. The total is 2.56 points.](images/v2/03-waterfall-core.png)
*Each bar is the item's contribution to the 12-month change in core CPI (less food and energy), in percentage points. Source: BLS; contributions computed by Data 4 The People.*

Shelter added 1.43 of the 2.56 points, or 56% of core inflation. Owners' equivalent rent alone added 1.02 points. The same four items pulled core down the most: motor vehicle insurance (0.17 points), health insurance (0.10), phones and similar devices (0.07) and prescription drugs (0.05).

### The prices that rose the fastest

The waterfalls show which items moved the total. A different question is which prices rose the fastest, whatever their size. The first slide below shows the 15 items with the largest 12-month price increases. The next two show the 15 items that added the most to inflation and the 15 that pulled it down the most.

::: carousel
![Bar chart of the 15 items whose prices rose the most over the 12 months to September 2026. Fuel oil rose 74.2%, other motor fuels 60.9% and gasoline 34.2%, all energy items. Computer software and accessories rose 28.4% and airline fares 22.4%. The rest rose between 8.4% and 16.2%. Most are small shares of spending; gasoline (2.98%) and airline fares (0.88%) are the largest.](images/v2/04-fastest-rising.png)
*12-month price change, September 2026. Only items with their own published BLS index. Source: BLS.*

![Bar chart of the 15 items that added the most to 12-month headline inflation in September 2026, led by gasoline at 1.09 percentage points, owners' equivalent rent at 0.82, rent at 0.21 and airline fares at 0.20.](images/v2/05-top-adders.png)
*Contribution to the 12-month change in headline CPI, in percentage points. Source: BLS; contributions computed by Data 4 The People.*

![Bar chart of the 15 items that pulled 12-month headline inflation down the most in September 2026, led by motor vehicle insurance at minus 0.14 percentage points. Health insurance, at minus 0.08, is in blue, and prescription drugs, at minus 0.04, are in orange.](images/v2/06-top-subtractors.png)
*Contribution to the 12-month change in headline CPI, in percentage points. Source: BLS; contributions computed by Data 4 The People.*
:::
::: spacer 20px

Energy tops the list. Fuel oil rose 74.2% and other motor fuels rose 60.9%, but each is less than 0.1% of spending, so together they added about 0.11 points. Gasoline rose less, 34.2%, but it is a much larger share of spending, so it moved the total far more.

Outside energy, airline fares rose 22.4% and added 0.20 points. Several other fast risers, such as computer software, delivery services, newspapers and magazines, and postage, are very small shares of spending. Each moved the total by less than 0.01 point.

## Health insurance and prescription drugs

::: spacer 5px

Two medical items pulled inflation down in September: health insurance, down 9.0% from a year earlier, and prescription drugs, down 4.5%. Both are well below their usual pace. The chart below shows each item's 12-month change since 2015, with its 10-year average as a dashed line.

#### Health insurance and prescription drugs, 12-month change

![Line chart of the 12-month change in health insurance and prescription drug prices, January 2015 to September 2026. Health insurance, in blue, swings widely, from about plus 28% to about minus 37% between 2019 and 2023, and ends at minus 9.0%. Its 10-year average is plus 3.55%. Prescription drugs, in orange, move in a narrower band and end at minus 4.5%, against a 10-year average of plus 1.71%. There is a gap at October 2025.](images/v2/07-health-insurance-rx-history.png)
*12-month price change. The 10-year average is the mean of the September-to-September changes from 2015-16 through 2024-25. Source: BLS.*

Over those 10 years, health insurance rose an average of 3.55% a year and prescription drugs 1.71% a year.

We have written before about [how the CPI measures health insurance](https://www.data4thepeople.com/p/cpi-merry-go-round), so we won't repeat it here. But look: health insurance down 9.0% and prescription drugs down 4.5% over the past year. How do these numbers jibe with your experience?

### What if health insurance and prescription drugs had risen at their usual pace?

Headline CPI would have been 3.9% instead of 3.7%, and core 2.8% instead of 2.6%. To find this, we swapped each one's actual 12-month change for its 10-year average and left every other item as published. The chart below compares the result with the published rates.

#### Inflation with both items at their usual pace

![Bar chart comparing published inflation, in gray, with a what-if, in blue, for September 2026. Headline CPI was 3.74% as published and would be 3.91% if health insurance and prescription drugs had risen at their 10-year averages. Core CPI was 2.56% as published and would be 2.78%.](images/v2/08-whatif.png)
*What-if: health insurance at +3.55% and prescription drugs at +1.71%, all other items as published. Source: BLS; calculation by Data 4 The People.*

In full, headline CPI would have been 3.91% instead of 3.74%, and core 2.78% instead of 2.56%. Health insurance accounts for 0.11 points of the headline difference and prescription drugs for 0.06. For core, the two account for 0.14 and 0.08 points.

This is a simple swap, not a forecast. It shows how much these two items held down the September numbers. It does not say what their prices would have done.

## In conclusion…

::: spacer 5px

Enjoy your analysis of the hot air. We’ll update the balloon each month when BLS releases the CPI.

::: divider

## How we built this, and its limits

::: spacer 5px

**Data.** The price index for each item is the CPI for All Urban Consumers (CPI-U), U.S. city average, not seasonally adjusted, from the BLS API. Each item's share of spending comes from the relative importance tables BLS publishes each December.

**Method.** An item's contribution is its share of spending times its price change. BLS has updated the shares every January since 2023, and every two years before that, so we split each 12-month period at the turn of the year and use the right shares on each side. That is why our items add up to the published rate. [DATASETS.md](https://github.com/Data4ThePeople/CPI_analysis/blob/main/DATASETS.md) has the full method.

**Items without their own index.** Not every item has a published price index every month. In September 2026, 29 of the 204 items, 4.2% of spending, did not. For those we used the part of their parent category's change that the parent's other items do not explain. That share was highest in November 2025, at 8.3%, when BLS resumed collecting prices after the funding lapse. Price changes for these small, filled items are less reliable than for items with their own index.

**Precision.** A single item's price change is measured less precisely than the total. BLS publishes estimates of this sampling error, which we have not used here.

**Health insurance.** BLS changed how it measures health insurance during these 10 years, so its 10-year average mixes two methods.

**What this does not tell you.** A contribution shows how much an item moved the published number. It does not explain why its price changed. The shares of spending are averages across urban consumers, so the mix of items in any one household's budget can look very different.

**Download.** The monthly numbers for every item are free to download: [one row per month](https://raw.githubusercontent.com/Data4ThePeople/CPI_analysis/main/data/processed/monthly_summary.csv) and [one row per item and month](https://raw.githubusercontent.com/Data4ThePeople/CPI_analysis/main/data/processed/monthly_items.csv).

## Common questions

::: spacer 5px

### What is driving CPI inflation right now?

In November 2026, shelter and gasoline did most of the work. Shelter, mostly rent and owners' equivalent rent, added 1.30 points of the 3.7% rise in headline CPI. Gasoline, up 22.2% from a year earlier, added 0.69 points. Together they account for 54% of the increase.

### What is driving core CPI?

Shelter. In November 2026, shelter added 1.63 of the 2.89 points in core CPI, or 56%. Owners' equivalent rent alone added 1.11 points. Airline fares added 0.33 and hospital services 0.15.

### What is pulling CPI down?

In November 2026, used cars and trucks (down 4.9%), motor vehicle insurance (down 4.4%), health insurance (down 10.2%) and phones and similar devices (down 11.5%) pulled headline CPI down the most, by 0.13, 0.12, 0.09 and 0.05 points. In all, 39 items pulled the rate down, by 0.53 points.

### How much does gasoline add to CPI?

In November 2026, gasoline added 0.69 percentage points to the 3.7% rise in headline CPI, or 19% of it. Gasoline was about 3% of consumer spending in the CPI a year earlier, but its price rose 22.2%.

### What does an item's contribution to CPI mean?

It is how many percentage points of the 12-month change in the CPI come from that item: its share of consumer spending times its own price change, adjusted for BLS's January weight update. The contributions of all 204 items add up to the published rate.

### What is the difference between headline and core CPI?

Headline CPI covers all items. Core CPI leaves out food and energy. In November 2026, headline CPI was up 3.7% and core was up 2.9%.

### Why is there no October 2025?

BLS did not collect prices or publish a CPI for October 2025 during the federal funding lapse. It resumed collecting prices on November 14, 2025.

### How often is the CPI Hot Air Balloon updated?

Each month, when BLS releases the CPI. October 2026 was skipped because it has no 12-month change.
