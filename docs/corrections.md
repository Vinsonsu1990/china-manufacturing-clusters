# Corrections: what is accepted, and what is deliberately not

Every row in `cluster-figures.csv` is a **published** figure: a number, the body that
published it, the month and year of publication, and the URL it was read from. That is
the whole design, and it decides what a correction can and cannot change.

Submit one through the [data-correction form](https://github.com/Vinsonsu1990/china-manufacturing-clusters/issues/new?template=data-correction.yml),
or by opening any issue that names the row.

## The four things that can be wrong

| What | Example | What a correction has to carry |
|---|---|---|
| the figure | the row says 300+ parts makers, the source page says 280 | the sentence or table row on the source page |
| the attribution | a figure published by a municipal bureau is credited to a news site | the page where the bureau itself publishes it |
| the date | the source page says 2019-06, the row says 2017 | the date as the page states it |
| the place | a figure about Shiling is filed under Huadu | the sentence in the source that names the producing area |

## What will not be accepted

- Replacing a published number with an estimate, an interpolation, or an "industry rule of thumb".
- Deleting an old row because it is old. A stale number that carries its date is evidence about
  when the last published figure was produced; a deleted number is indistinguishable from a town
  where nothing was ever published.
- Adding a company, factory or supplier to the table. This dataset locates production clusters;
  it does not rank or certify suppliers. A supplier enquiry is not a correction.
- A source that is a search result, a screenshot of a chat, or a page that does not show the number
  being quoted.

## How old the published evidence is

Read out of the `published_source` field of the 904 rows (as served on 2026-12-28):

| Source year | Rows |
|---|---|
| 2026 | 547 |
| 2025 | 245 |
| 2024 | 42 |
| 2023 | 24 |
| 2022 | 9 |
| 2021 | 9 |
| 2018 | 5 |
| 2017 | 7 |
| 2016 | 1 |
| 2012 | 2 |
| 2007 | 1 |
| 2006 | 1 |
| no year stated in the field | 9 |

The [table page](https://vehun.com/cluster-figures) states the same thing per family, and
`cluster-summary.csv` carries `earliest_year` / `latest_year` per trade, so a reader can see
the age of the evidence before quoting it.

On 2026-12-28 all 17 source URLs for the 2018-and-earlier rows were requested one by one and
returned HTTP 200. That is a reachability check: the page still answers. It is **not** a
statement that the figure is still the newest one published about that cluster.

## What happens after a correction is accepted

The row is changed together with its `published_source` and `url`, and the change appears in
the next versioned release (the DOI in the repository is a concept DOI and always resolves
to the newest archived version). Nothing is changed quietly between releases: a reader who
cites version 2026.12.1 can still obtain exactly the rows that version contained.
