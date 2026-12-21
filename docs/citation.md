# How to cite the China manufacturing cluster dataset

This repository holds two derived CSV files built from published Chinese cluster
data, plus a machine-readable citation file:

| File | What it is |
|---|---|
| `cluster-figures.csv` | one row per published figure, each with `published_source`, `value` and `url` |
| `cluster-summary.csv` | one row per cluster family, with an `anchor` pointing at the matching page on vehun.com |
| `CITATION.cff` | machine-readable citation (GitHub shows a "Cite this repository" button) |

## Preferred citation

> Su, Vinson (2026). *China manufacturing clusters: place, trade, published output
> figures*, version 2026.12. VEHUN (SINOCSW). <https://doi.org/10.5281/zenodo.25391933>

BibTeX:

```bibtex
@dataset{su2026china_clusters,
  author    = {Su, Vinson},
  title     = {China manufacturing clusters: place, trade, published output figures},
  year      = {2026},
  version   = {2026.12},
  publisher = {VEHUN (SINOCSW)},
  doi       = {10.5281/zenodo.25391933},
  url       = {https://vehun.com/cluster-directory}
}
```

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

## Corrections

If a row disagrees with the published source, open an issue using the
`Data correction` template and include the row identifier, the source URL and the
date you checked it. Corrections go into the next release; the DOI keeps resolving
to the latest version.
