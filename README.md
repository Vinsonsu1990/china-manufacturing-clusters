# China manufacturing clusters — 216 place-and-trade rows, 191 towns, 20 trades

Which Chinese town makes what — so you can stop searching "China + product + supplier"
and start with the geography.

Tencent-style sourcing guides give you a country. A buying agent gives you a shortlist
they are paid to give you. This is the layer underneath: **which town makes what**, and
which towns make several things at once.

The point of the file is not the list. It is that **one town usually makes two or three
things**: Foshan is sanitaryware, tiles, aluminium and knitwear; Wenzhou covers nine
families; Quanzhou seven. Of the 97 cities here, 37 carry more than one trade. A supplier
quoting on a product the town is *also* known for is a normal case — and the second or
third trade is usually where the paperwork gets thin.

The same rows, each linked to a long note and to the output figures the local government
publishes about that cluster, are browsable on [vehun.com/cluster-directory](https://vehun.com/cluster-directory).

The same 191 towns are also counted once by province — 18 provincial units, Zhejiang 44 and
Guangdong 43 at the top, Shanghai 1 at the bottom — at
[vehun.com/insights/clusters-by-province](https://vehun.com/insights/clusters-by-province).
That view answers a question the directory cannot: how many places inside one province make
this trade, and which province carries a trade on its own. It reads `towns.csv` and
`clusters.csv` and is regenerated from them, so it never disagrees with the download.

## Who this dataset is for

Buyers and researchers who want to fix the geography before contacting anyone: which town
makes the product, how many places in China make it, and what the local government
publishes about that cluster.

Typical starting queries: "Chaozhou sanitaryware manufacturing cluster", "Foshan ceramics
production hub", "China bathroom fixture manufacturing regions". If your product is a
specific HS line rather than a trade name, the mapping works the same way — start at
<https://vehun.com/cluster-directory> and filter by trade.

The figures are read from published local government, statistics bureau and industry-body
sources, and every row names the body that published it. The dataset locates production
clusters; it does not rank suppliers, certify factories or recommend manufacturers.

## Where else these rows are filed

Five places hold some of these rows. Each exists for a different reader; none of them is a
different dataset.

| Place | Link | What is there |
|---|---|---|
| One table, 904 figures | <https://vehun.com/cluster-figures> | every figure with its publisher, one anchor per family |
| File listing with checksums | <https://vehun.com/datasets> | the five CSVs with row counts, bytes and MD5, plus `schema.org/Dataset` markup a catalogue can read |
| The same rows as counts | <https://vehun.com/cluster-data> | 18 provincial units and 20 families, recounted from the directory |
| Kaggle mirror | <https://www.kaggle.com/datasets/vinsonsu1990/china-manufacturing-clusters-191-towns-20-trades> | read-only copy of an earlier snapshot, before the corrections listed under Data maintenance |
| Archived snapshot (DOI) | <https://doi.org/10.5281/zenodo.25391932> | v2026.12.1 with the two-page data descriptor |

Both site pages carry `schema.org/Dataset` markup with the CSV URLs, the licence and the
DOI in it, so a dataset catalogue that crawls them does not have to read this page to find
the files. Where a copy and this repository disagree, the repository is the newer one.

## Download

The same four files are served from the site as `text/csv`, byte for byte identical to the
copies in this repository — cite whichever is more convenient for the reader:

| Direct URL | Bytes |
|---|---|
| <https://vehun.com/datasets/clusters.csv> | 71,411 |
| <https://vehun.com/datasets/towns.csv> | 35,886 |
| <https://vehun.com/datasets/cluster-figures.csv> | 293,740 |
| <https://vehun.com/datasets/cluster-summary.csv> | 2,574 |

The archived release (v2026.12.1, see [Citation](#citation)) also ships a two-page
`vehun-dataset-data-descriptor.pdf`: what one row counts as, coverage, the MD5 of each CSV
and the citation format — read that before reusing the numbers in an evaluation.

Rendered as one searchable table, one section and one anchor per trade:
<https://vehun.com/cluster-figures>.

Every file is also listed with its row count, byte size and MD5 at
<https://vehun.com/datasets> — if a downloaded copy disagrees with the checksum there, the
download is incomplete rather than a different version.

Two files in this repository make a download checkable without the site. `cluster-summary.json` is the same twenty families as `cluster-summary.csv` with the numbers typed instead of quoted, and version, DOI and attribution in the header - for code that would rather not parse a CSV. `SHA256SUMS.txt` carries one SHA-256 line per CSV: run `sha256sum -c SHA256SUMS.txt` in the directory you downloaded into and each file reports OK. The MD5 values stay on the site page for readers without a shell.

The site publishes a fifth file, `ports.csv` (53 rows: the sea ports, land crossings and
rail corridors used in the lead-time notes). It is not one of the four CSVs above and is
not in the archived release — it is a lookup table for the notes, not part of the cluster
counts.

## Files

| File | Rows | One row per | Use it for |
|---|---|---|---|
| `clusters.csv` | 216 | place **and** trade | filtering by trade, comparing towns inside a trade |
| `towns.csv` | 191 | place, trades joined with `;` | "what else does this town make?" |
| `cluster-figures.csv` | 904 | place, trade and one published figure | quoting a number with the body that published it |
| `cluster-summary.csv` | 20 | product family | the whole dataset in twenty lines, with a citation link per family |

### `clusters.csv`

| Column | Meaning |
|---|---|
| `trade` | product family, e.g. `Bath & sanitaryware` |
| `trade_slug` | family slug, matches `/clusters/<slug>` on the site |
| `place` | town, district or county-level city, as buyers name it |
| `city` | prefecture-level city the place belongs to (`Dali, Nanhai` → `Foshan`) |
| `province` | provincial-level unit |
| `makes` | what is actually produced there, in plain terms |
| `check` | the one document or question that decides a dispute in that trade |
| `note_page` | slug of the long note for that town |
| `note_url` | absolute URL of that note |

Every one of the 216 rows carries a published note — 216 of 216, so `note_page`
is never empty. A note is a short read on what the town makes and the document or
question that decides a dispute there; it is not a supplier list. Most notes also
carry the output numbers the local government publishes about that cluster, which
are collected separately in `cluster-figures.csv`.

`place` is the producing area as buyers say it — `Shiling, Huadu`, `Fusha, Zhongshan`,
`Luncang, Nan'an` — not an administrative name you have to decode.

### `towns.csv`

`place`, `city`, `province`, `trades` (semicolon separated), `trade_count`, `makes`.

### `cluster-figures.csv`

`cluster-figures.csv` is the numeric layer: 904 figures, each one published by a Chinese
local government, statistics bureau or industry body about its own cluster — output value,
share of national output, employment, export value, number of enterprises.

| Column | Meaning |
|---|---|
| `family` | product family, matches `trade` in `clusters.csv` |
| `place` | town, district or county-level city |
| `province` | provincial-level unit |
| `cluster` | the note title the figure belongs to |
| `slug` | note slug, matches `/insights/<slug>` on the site |
| `figure` | what the number measures, e.g. `Output and share` |
| `value` | the figure as published, units included |
| `published_source` | publishing body and month/year |
| `url` | the page the figure was read from |

Every row carries the body that published it, the month and year of publication, and a
URL to the page it came from. None of them is our estimate and none is rounded up. Where
the newest number a county publishes is years old, the year says so instead of the value
being refreshed.

Rendered as one searchable table: <https://vehun.com/cluster-figures> — one section and
one anchor per family, so a footnote can point at a single trade instead of the page.

### `cluster-summary.csv`

20 rows — one per product family — for the reader who wants the shape of the dataset
before opening 293 KB of it: `family`, `clusters`, `places`, `provinces`, `figures`,
`earliest_year`, `latest_year`, `share_of_clusters_pct`, `anchor`.

The two year columns are read out of the values and publisher strings themselves, so they
answer the question a citation usually raises: how far back does the published evidence
for this trade actually run. Some run to 1992; the newest family has nothing older than 2025.
That range is visible in twenty lines and invisible in nine hundred.

`anchor` is the absolute URL of that family's section on the figures page —
e.g. <https://vehun.com/cluster-figures#family-machinery-components> — so this file can
be used as an index of citations rather than just a summary: find the family, follow the
link, quote the row.

## Examples

Every trade Foshan hosts:

```bash
grep ',"Foshan",' towns.csv
```

Towns making sanitaryware (one row per place and trade):

```bash
grep 'Bath & sanitaryware' clusters.csv
```

Places that carry more than one trade — the count, then the rows:

```bash
grep -c ';' towns.csv
grep ';' towns.csv | head -10
```

The families with the most published figures:

```bash
sort -t',' -k5 -nr cluster-summary.csv | head -5
```

## What this is not

- Not a supplier list. A town appears because a trade is concentrated there, not because
every factory in it is equivalent.
- Not a ranking. A province with more rows simply has more towns we could fix at town or
district level, and a figure appears because a government published it, not because the
cluster is large.
- Not a quality signal. Inside most of these towns the spread between two factories is
wider than the spread between two towns.

## Citation

If you use these rows, cite the version you used — the archived snapshot and the files in
this repository are the same four CSVs, plus a two-page data descriptor. The DOI below is
the **concept DOI**: it always resolves to the newest archived version, so a citation does
not go stale when the data is re-released.

> Su, Vinson (2026). *China manufacturing clusters: place, trade, published output
> figures*, version 2026.12.1. VEHUN (SINOCSW). <https://doi.org/10.5281/zenodo.25391932>

```bibtex
@dataset{su2026china_clusters,
  author    = {Su, Vinson},
  title     = {China manufacturing clusters: place, trade, published output figures},
  year      = {2026},
  version   = {2026.12.1},
  publisher = {VEHUN (SINOCSW)},
  doi       = {10.5281/zenodo.25391932},
  note      = {Concept DOI: resolves to the latest archived version},
  url       = {https://vehun.com/cluster-directory}
}
```

Version 2026.12.1 (archived 2026-12-23) adds `vehun-dataset-data-descriptor.pdf` on top of
the four CSVs: what one row counts as, the 191 places / 20 families / 904 figures coverage,
the MD5 of each CSV, and the format to quote in a footnote. Version 2026.12 cited the same
files without that descriptor.

`CITATION.cff` holds the same record, so GitHub's "Cite this repository" button produces
the entry without anything being copied from here.

[`docs/citation.md`](docs/citation.md) is the longer version of this section: how to cite
one trade rather than the whole file, and the archived snapshots to quote when a URL has
to stay fixed.

For a footnote that points at one trade rather than the whole file, use the `anchor` column
in `cluster-summary.csv`: each is the absolute URL of that family's section on
<https://vehun.com/cluster-figures>, so a citation can land on "bath and sanitaryware"
instead of on 904 rows.

When a figure is quoted in a document a buyer will read, quote `published_source`, `value`
and `url` together — the number is only as good as the body that published it and the page
it was read from.

## Checking one company, not the town

A town tells you where a trade is concentrated. It does not tell you whether the company
holding the quotation is the entity you think it is. [`docs/check-a-chinese-supplier.md`](docs/check-a-chinese-supplier.md)
is the buyer-facing note on that second question: the 18 characters of the unified social
credit code, the four fields that have to agree across licence, invoice and contract, and
what the scope of business does not prove. The working lookup is <https://vehun.com/uscc-check>.

## Source and licence

Compiled from public material: the MIIT national lists of specialised SME industrial
clusters (batches 2022–2025), named production regions published by the China National
Light Industry Council, and provincial and municipal industry disclosures. Rows are kept
only where a place could be fixed at town or district level. Each figure in
`cluster-figures.csv` names its own publisher and links to the page it was read from.
Corrections welcome as an issue.

Data: CC BY 4.0, attribution "VEHUN (vehun.com)". Code: MIT.

## Machine-readable package, and the short version

If you want the shape of the dataset before the detail: `docs/dataset-card.md` is the one-page card — what is counted, what is left out, where the numbers come from, known limits, versioning and correction. `docs/README.md` indexes the notes in that folder.

If you are reading this with code rather than eyes: `datapackage.json` describes the same four CSVs as a [Frictionless Data Package](https://specs.frictionlessdata.io/data-package/) — field names, types, primary keys, licence and homepage — so a catalogue or a notebook can load the schema without parsing 293 KB of CSV.

## Data maintenance

The links are checked, not just the figures. On 2026-12-30 every one of the 583 unique `url` values in
`cluster-figures.csv` was fetched, and whatever failed was then opened by hand in an ordinary browser: some
government sites refuse datacentre IPs, and a page nobody can open from a server is not a page nobody can open at all.

Outcome: 504 answered 200 on the first request; 51 more answered 200 once an incomplete certificate chain on a
`.gov.cn` host was bypassed; 5 that looked dead from the test server opened normally in a browser and were left alone.
Nine links behind fifteen rows had genuinely been withdrawn by their publishers. Each now points somewhere live:

| Rows affected | Was | Now |
| --- | --- | --- |
| Pingdu eyelashes (2) | deleted city page | Workers' Daily, April 2025 (via Xinhua) |
| Shunde appliances (1) | dead council link | Southern+, August 2023 review of the cluster |
| Wuxi e-bikes (1) | dead district page | Xishan district government, June 2026 |
| Wenzhou lighters and razors (4) | `shturl.cc` shortener that resolves to nothing | Wenzhou University case-study PDF on the two trades |
| Dongfeng kitchen appliances (3) | 2026 town work report, deleted | Dongfeng town pages on `zs.gov.cn` (economy share, exports, firm structure) |
| Wuyi power tools — Jinhua context (1) | 404 city page | Zhejiang Daily, April 2025 |
| Wuyi power tools — chain output (1) | The Paper article, ID recycled | Wuyi county news service, December 2026 — value restated at RMB 18 billion+ |
| Wenzhou pump-and-valve share (1) | Wenzhou municipal page, withdrawn | Wayback Machine copy of the same page (July 2024) |
| Dachong rosewood, firm count (1) | environmental-plan PDF, attachment deleted | Dachong town work report 2025 — the row now carries the 2024 fair's exhibitor count, because the original firm count has no retrievable source |

Some detail was lost in the process and not replaced with a substitute: the Dongfeng output and export values,
and the Wenzhou lighter "sold in 100+ countries" line, each of which only ever existed on the deleted page. A figure
with no retrievable source is removed rather than left pointing at a dead link.

`SHA256SUMS.txt` is regenerated on every correction, so a download can be checked against the current release;
no figure in these files changes silently.
