# How to cite the China manufacturing cluster dataset

This repository holds four CSV files built from published Chinese cluster data, plus a
machine-readable citation file:

| File | Rows | What it is |
|---|---|---|
| `clusters.csv` | 216 | one row per place **and** trade |
| `towns.csv` | 191 | one row per place, trades joined with `;` |
| `cluster-figures.csv` | 904 | one row per published figure, each with `published_source`, `value` and `url` |
| `cluster-summary.csv` | 20 | one row per product family, with an `anchor` pointing at the matching page on vehun.com |
| `CITATION.cff` | — | machine-readable citation (GitHub shows a "Cite this repository" button) |

Every file is also listed with its row count, byte size and MD5 at
<https://vehun.com/datasets> — if a downloaded copy disagrees with the checksum there,
the download is incomplete rather than a different version.

## Three DOIs, and which one to quote

| DOI | What it resolves to |
|---|---|
| `10.5281/zenodo.25391932` | **all-versions DOI** — always resolves to the newest archived version, so a citation does not go stale; quote this one |
| `10.5281/zenodo.25576722` | archive of version 2026.12.1 (five files: the four CSVs plus the two-page data descriptor PDF), archived 2026-12-23 |
| `10.5281/zenodo.25391933` | archive of version 2026.12 (the four CSVs only, no descriptor) |

## Preferred citation

> Su, Vinson (2026). *China manufacturing clusters: place, trade, published output
> figures*, version 2026.12.1. VEHUN (SINOCSW). <https://doi.org/10.5281/zenodo.25391932>

BibTeX:

```bibtex
@dataset{su2026china_clusters,
  author    = {Su, Vinson},
  title     = {China manufacturing clusters: place, trade, published output figures},
  year      = {2026},
  version   = {2026.12.1},
  publisher = {VEHUN (SINOCSW)},
  doi       = {10.5281/zenodo.25391932},
  note      = {All-versions DOI: resolves to the latest archived version},
  url       = {https://vehun.com/cluster-directory}
}
```

## The archive is filed under its own title

The Zenodo record behind 2026.12.1 reads *Chinese manufacturing clusters: 191 towns
across 20 trades, 904 sourced figures (1992-2026)*, and that is the title Zenodo's own
"Cite as" line will produce. Both titles name the same 216 rows and 904 figures. Quote
the DOI when a citation has to match the archive exactly; quote the title above when the
citation points at this repository. A citation that mixes the two reads like two different
datasets sharing a DOI.

## Citing a single trade instead of the whole file

If you only use one family, cite that family. Take the `anchor` value from
`cluster-summary.csv` and append it to the figures page:

```
https://vehun.com/cluster-figures#family-machinery-components
```

The anchor is stable across releases, so a footnote can land on "bath and
sanitaryware" without pinning a whole-dataset version.

## Rule when quoting a number

Quote the number together with `published_source`, `value` and `url` from the same
row. A bare number is not verifiable and should not be attributed to this dataset.

## Archived snapshots

The pages behind the anchors change as the data is revised. For a citation that has
to stay fixed, use the Internet Archive copies:

- `https://web.archive.org/web/20261221114931/https://vehun.com/cluster-figures`
- `https://web.archive.org/web/20261221114956/https://vehun.com/cluster-directory`

The site publishes one file that is **not** in any archive: `ports.csv` (53 rows — the sea
ports, land crossings and rail corridors used in the notes). It is a lookup table for the
notes, not part of the cluster counts.

## Corrections

If a row disagrees with the published source, open an issue using the
`Data correction` template and include the row identifier, the source URL and the
date you checked it. Corrections go into the next release; the DOI keeps resolving
to the latest version.
