# Status

Project: CPI_analysis
Process: ~/.claude/d4tp-process/PROCESS.md

## Current

Post: what-is-driving-cpi  **COMPLETE**
Step: none; all steps through 2g confirmed
Since: 2026-10-15

## Steps

| Step | What | Confirmed | Notes |
|---|---|---|---|
| 1  | Exploration and analysis | 2026-10-14 | Sep 2026 balloon, charts 01-04, what-if; monthly animated balloon Oct 2016-Sep 2026 |
| 2a | Draft with brackets resolved | 2026-10-14 | Brackets resolved, closing in; 8 charts incl. tie-out and headline/core waterfalls |
| 2b | Eric's edit, Claude's look-over | 2026-10-14 | 8 findings: 6 applied, title and subtitle set, publish date Oct 15 kept |
| 2c | Slice markup | 2026-10-14 | 38 slices: 1 drop cap, 15 text, 14 spacers, 5 images, 1 carousel (3), 1 embed, 1 divider |
| 2d | Hero 1680x1080 + alt text | 2026-10-14 | Re-confirmed: data balloon over Eric's Gemini dawn-town backdrop, composited by build.py; alt 411 chars |
| 2e | SEO | 2026-10-14 | Meta 54/152 chars, 8 keywords, Dataset + WebApplication + 10 FAQ; slug what-is-driving-cpi |
| 2f | Pushed to Prismic (draft) | 2026-10-14 | Draft as_QxRcAADIAEZ_y, Migration Release, 56 slices, 9 images |
| 2g | Mailchimp teaser | 2026-10-15 | EMAIL.md in Eric's words; waterfall chart + tool image at end; hero JPG 206 KB; social GIF 3.0 MB |

## Stale

None.

## Log

- 2026-10-14 Step 1 opened. Topic: September 2026 CPI item-level contributions
  to 12-month inflation. Hot-air-balloon treemap of the most detailed published
  items (box size = weighted contribution, color = unweighted 12-month change),
  top positive and negative drivers, and a what-if recalculation of headline
  and core with health insurance and prescription drugs at their 10-year
  average (September-to-September changes, 2015-16 through 2024-25).
  Interactive HTML plus static dark PNGs.
- 2026-10-14 Still in Step 1. Eric asked for the balloon animated over time,
  up to 10 years, only for months that tie out with high confidence. Built
  October 2016 to September 2026 (119 months; October 2025 was never
  published) as dist/over-time.html. All months pass the per-month tie-out.
  A second independent tie-out reproduced the output; method text in
  DATASETS.md corrected to match the code where it differed.
- 2026-10-14 Step 1 confirmed by Eric. The animated balloon keeps one shared
  altitude scale across all months so it visibly rises and falls; the scale
  must not change per month.
- 2026-10-14 Step 2a opened. Slug cpi-september-2026. Created posts/cpi-september-2026/
  with POST.md from the template; charts 01-04 moved from charts/ to
  posts/cpi-september-2026/images/ (re-rendered, unchanged; tie-out 40 of 40).
- 2026-10-14 2a draft in POST.md: Eric's text verbatim, brackets resolved. New
  charts 01 tie-out, 02 waterfall, 03 fastest-rising; old 01-04 renumbered
  04-07. README.md added (the post links to it). Tie-out 43 of 43.
- 2026-10-14 Step 2a confirmed by Eric. Core waterfall added (chart 03, later
  charts 04-08); health insurance method notes replaced by a link to
  cpi-merry-go-round, method-mix caveat kept in limits; closing in.
- 2026-10-14 Step 2b confirmed by Eric. Viz retitled "The CPI Hot Air Balloon";
  post title the same; subtitle set. Publishes October 15, 2026.
- 2026-10-14 Step 2c confirmed by Eric. Publication time set to 6:30 a.m. EDT,
  October 15, 2026.
- 2026-10-14 Step 2d confirmed by Eric. Hero is the September 2026 balloon,
  rendered by build.py from dist/index.html#hero&theme=dark.
- 2026-10-14 Step 2d reopened by Eric during 2e: hero redone as the balloon alone
  (no axis), 3.74% beside the basket, title and text at left. No later step
  had been confirmed, so nothing is stale. 2e front matter (meta, keywords,
  dataset schema) is drafted in POST.md and resumes after 2d.
- 2026-10-14 Step 2d re-confirmed by Eric (photo backdrop, top 82% crop,
  balloon 650px). Back to 2e.
- 2026-10-14 Slug changed in 2e from cpi-september-2026 to what-is-driving-cpi
  (the page will be updated monthly). Folder and image names follow; entries
  above keep the old name.
- 2026-10-14 Step 2e confirmed by Eric.
- 2026-10-14 Pushed to Prismic as draft as_QxRcAADIAEZ_y in the Migration
  Release: 56 slices, 9 images, tags and author empty.
- 2026-10-14 Step 2f confirmed by Eric. Paused; 2g (Mailchimp teaser) picks up
  October 15, 2026 when Eric publishes.
- 2026-10-14 Phone fix on the embed (GitHub Pages only; Prismic draft
  unchanged): one-sentence description under 620px, shorter callouts on
  narrow screens. Balloon about 15% larger on phones.
- 2026-10-14 Embed restyled at Eric's request: sky-blue gradient background
  and five soft clouds fixed in the sky (light theme; faint versions in
  dark). Hero unchanged. Prismic draft unchanged (embed loads from Pages).
- 2026-10-14 Post: target-line sentence now says the 2% goal is for PCE (Eric
  accepted). Prismic draft as_QxRcAADIAEZ_y updated in place. Embed: one-line
  short description on phones ("Prices up 3.74% in 12 months to Sep 2026"),
  tooltip closes on a tap off the boxes.
- 2026-10-15 Publication time changed to 5:30 a.m. EDT, October 15, 2026;
  Prismic draft as_QxRcAADIAEZ_y updated in place.
- 2026-10-15 Step 2g confirmed by Eric. Post complete. Social GIF in
  social/what-is-driving-cpi-balloon.gif (scripts/gif.py); SOCIAL.md not yet
  written.
- 2026-11-10 October 2026 update skipped by Eric. BLS never published October
  2025, so October 2026 12-month changes have no base month for almost every
  item. Next update is the November 2026 release (September 2025 to November
  2025 is published, so November 12-month changes tie out). Planned for that
  update: balloon and CSVs through November, schema refresh, and a ranking of
  each item's change in weighted contribution from the last 12-month change
  (September) to November's.
- 2026-11-10 Checked at release: the BLS API prints no October 2026 12-month
  change for all items, core, or any item except the 6 series that have an
  October 2025 index (gasoline, new, used and leased vehicles, and two
  others). Skip confirmed.
- 2026-12-10 Viz updated to the November 2026 release (no post changes).
  dist/index.html now shows November 2026; dist/over-time.html runs October
  2016 to November 2026, with October 2025 and October 2026 left out. 120
  months computed, all pass. November: headline 3.677% (items 3.678%), core
  2.888% (items 2.888%); 34 items (7.7% of weight) filled from parents.
  Post images, hero and what-if stay at September 2026: build.py redraws the
  hero only with --hero, and tieout.py checks the post's charts against the
  saved September snapshot (data/processed/post/contrib_2026-09.json).
  Tie-out 46 of 46. Biggest change in contribution, September to November:
  gasoline -0.40 pt, used cars -0.10, owners' equivalent rent +0.07, hotels
  +0.07, airline fares +0.06.
- 2026-12-10 November social posts confirmed by Eric (X, Bluesky, LinkedIn in
  SOCIAL.md, above the September set). Lead: health insurance down 10.2% in
  the 12 months to November 2026. Link is the tool on Pages, not the post.
- 2026-12-28 Redesign: what-is-driving-cpi moved to the new site design (8 pictures, titles, captions and alt text, 3 approved text edits). Later edits on the live page were copied into POST.md first. Pushed to Prismic as a draft in the Migration Release; Eric publishes it. New pictures are in images/v2/.
- 2026-12-31 Data update to the published post, 11 edits accepted by Eric. The
  balloon has opened on November 2026 since December 10, but the "right now" FAQ
  answers still gave September. FAQ, dataset fields and the balloon intro now
  say November; the essay stays on September and says so. Chart 07 redrawn with
  averages at two decimals. New scripts/post_tieout.py checks the latest-month
  text (17 facts, 0 problems; it fails the old text). Chart tie-out 46 of 46.
  A fresh agent read the whole page: numbers match the data. Open: November's
  motor vehicle insurance change (-4.4%) is our estimate, because BLS has no
  November 2025 index for it, and the FAQ does not say so yet. Wording proposed
  to Eric; do not publish the draft before that is settled.
