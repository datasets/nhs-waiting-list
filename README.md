How long is the NHS waiting list in England, and is it coming down? This dataset gives NHS England's referral-to-treatment waiting list for every month since August 2007, with median and long waits, the share waiting 18 weeks or less, and how many pathways start and finish each month. It is updated monthly.

## What stands out

- **The waiting list has tripled since 2010.** It stood at 7.4 million in October 2026, against a low of 2.3 million in January 2010 and a peak of 7.8 million in September 2023.
- **Only two thirds have waited 18 weeks or less.** In October 2026, 66% of pathways on the list had waited 18 weeks or less, against an NHS standard of 92% (in force since April 2012).
- **Year-long waits are far above pre-pandemic levels.** About 120,000 pathways had waited more than a year in October 2026, down from 436,000 in March 2021 but against about 1,800 in February 2020.
- **Fewer people than pathways.** Some people wait for more than one treatment: NHS England estimates 6.3 million different people were waiting in October 2026.

## Data

- `data/waiting-list.csv`: one row per month from August 2007: the waiting list (incomplete pathways), median and 92nd-percentile waits in weeks, pathways within 18 weeks and over 18, 52, 65, 78 and 104 weeks, the estimated number of different people waiting, and new and completed pathways in the month.

Counts include NHS England's estimates for trusts that did not report, as in its headline figures; `waiting_list_reported` gives the reported figure alone.

## Method and caveats

The waiting list counts referral-to-treatment pathways for consultant-led care that have not yet started treatment at the end of the month. One person can have several pathways, so the list counts pathways, not people. Waits are measured from referral and are estimated from grouped data. The early months are not comparable with later ones in one respect: the 18-week target came in at the end of 2008, and year-long waits were far more common before it (580,000 in August 2007). Some changes affect the series: consultant-led sexual health services left it in April 2013, the 65, 78 and 104-week bands start in April 2021, and community services left it from February 2024, which lowered the list by about 43,000. NHS England revises past months from time to time, usually every six months.

## Source and licence

NHS England, [Referral to Treatment (RTT) Waiting Times statistics](https://www.england.nhs.uk/statistics/statistical-work-areas/rtt-waiting-times/), RTT overview time series including estimates for missing trusts (October 2026 edition, published 10 December 2026), retrieved 19 December 2026 and archived in `archive/`. NHS England's [terms](https://www.england.nhs.uk/terms-and-conditions/): "You may use and re-use the information featured on this website (not including logos or photographs) unless identified as another party's copyright free of charge in any format or medium, under the terms of the Open Government Licence." Contains public sector information licensed under the Open Government Licence v3.0.

## Upkeep

Living, updated monthly. NHS England publishes the figures on the second Thursday of each month. A GitHub Action (`.github/workflows/update.yml`) checks every Friday, finds the latest file through NHS England's site API (`scripts/fetch.sh`), rebuilds the CSV (`scripts/build.py`, Python with openpyxl) and commits it when it changes, after a data check.
