# Dataset card — China manufacturing clusters

A one-page record of what this dataset counts, what it does not, and where its limits are. Written so a reader can decide whether to use it before opening 293 KB of CSV.

## Identity

| | |
|---|---|
| Name | China manufacturing clusters: place, trade, published output figures |
| Version | 2026.12.1 |
| DOI | 10.5281/zenodo.25391932 (all-versions); 10.5281/zenodo.25576722 is the 2026.12.1 archive |
| Licence | Data CC BY 4.0, attribution "VEHUN (vehun.com)". Code MIT |
| Maintainer | Vinson Su, VEHUN |
| Machine-readable package | `datapackage.json` (Frictionless Data Package) |
| Browsable form | <https://vehun.com/cluster-directory>, figures at <https://vehun.com/cluster-figures> |

## What is counted

- **Unit of a row** in `clusters.csv` is a producing place crossed with one product family: 216 rows, 191 places, 20 families.
- **Unit of a row** in `cluster-figures.csv` is a single published number about one place and family: 904 rows. Output value, share of national output, employment, export value, number of enterprises are the usual measures.
- **Geography** is the place as buyers name it (`Shiling, Huadu`, `Luncang, Nan'an`), with the prefecture-level city and province carried in their own columns. Rows are kept only where a place could be fixed at town, district or county-level city.
- **Time** is the publication date of the source, not the date of collection. `cluster-summary.csv` gives the earliest and latest year per family, read out of the value and publisher strings.

## What is not counted

- No supplier names, no factory counts per company, no ranking of places by quality.
- No estimates and no refreshed numbers: where the newest figure a county publishes is years old, the year says so.
- No claim that a place is the only place making a product. A family with more rows has more places fixed at town level, which is a property of the sources, not of the industry.

## Where the numbers come from

Three public source families, named row by row in `published_source` and linked in `url`:

1. MIIT national lists of specialised SME industrial clusters, batches 2022–2025.
2. Production regions named by the China National Light Industry Council.
3. Provincial, municipal and county industry disclosures and statistics bureaus.

Every figure row carries publisher, month and year, and the page it was read from. A number quoted in a document should carry all three with it.

## Known limits

- **Coverage is uneven by family.** Families whose clusters are named in national lists have many rows; families organised around one large industrial park have few.
- **Vintage varies with the publisher.** Some figures run back to 1992; the newest family has nothing older than 2025. The range is visible per family in `cluster-summary.csv`.
- **A town is not a supplier.** Concentration does not imply that any particular company in the town is the entity on a quotation; that is a separate check (`docs/check-a-chinese-supplier.md`, <https://vehun.com/uscc-check>).
- **No deduplication across administrative levels.** A district and its parent city can both appear as places when both are named in sources.

## Versioning and correction

- Snapshots are archived. The DOI above is the all-versions DOI: it resolves to the newest archive, so a citation does not go stale. Name the version you used in the citation, as the archive labels it.
- Corrections are accepted as a GitHub issue using the structured data-correction form: file, row (place and family), what is wrong, publishing source URL, publisher and month.
- Corrections that cannot name a publishing body are not applied, because the dataset's only claim is that a body published each number.
