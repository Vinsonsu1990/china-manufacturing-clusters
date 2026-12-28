# Docs

Short notes that back the files in the repository root. Nothing here is required reading to use the CSVs; it is here so a reader can check how a row was made and where its limits are.

The same files are also listed, with the row count, byte size and MD5 of each, at <https://vehun.com/datasets> — that page is the one to open when a local copy and a download disagree.

| File | What it answers |
|---|---|
| [`dataset-card.md`](dataset-card.md) | What this dataset counts, what it leaves out, where the numbers come from, known limits, versioning and correction |
| [`citation.md`](citation.md) | How to cite the dataset, how to cite one product family rather than the whole file, the archived snapshots to quote when a URL has to stay fixed |
| [`corrections.md`](corrections.md) | What a correction can fix (figure, attribution, date, place), what is deliberately refused (estimates, silent refreshes, supplier additions), and how old the published evidence behind the 904 figures actually is, year by year |
| [`tariff-headings.md`](tariff-headings.md) | How a trade family relates to a customs heading, where the two axes do not line up (Bath & sanitaryware alone reaches HS 6910, HS 8481.80 and furniture), and the heading pages behind that |
| [`check-a-chinese-supplier.md`](check-a-chinese-supplier.md) | The second question after geography: whether the company holding a quotation is the entity you think it is (18-character unified social credit code, four fields that must agree, what the scope of business does not prove) |

## Root files a tool reads first

| File | What it is |
|---|---|
| `datapackage.json` | Frictionless Data Package descriptor: the four CSVs, field names and types, primary keys, licence, homepage |
| `CITATION.cff` | Citation File Format record, so GitHub's "Cite this repository" button produces the entry |
| `cluster-summary.csv` | Twenty rows, one per product family: read this before opening 293 KB of figures |

## Runnable example

| File | What it does |
|---|---|
| [`../notebooks/starter.py`](../notebooks/starter.py) | Loads the four CSVs from `CLUSTERS_DIR` (defaults to the Kaggle dataset mount), prints the shape of each file, ranks product families by how many figures and how many distinct publishers they carry, lists every Bath & sanitaryware town, and prints each Chaozhou figure next to its publishing body and URL. Run it with `CLUSTERS_DIR=. python notebooks/starter.py`; the printout is meant to be read row by row with `published_source`, not as a summary number. |

## Corrections

Data corrections go through the structured issue form (`.github/ISSUE_TEMPLATE/data-correction.yml`): file, row (place and family), what is wrong, publishing source URL, publisher and month. A correction that cannot name a publishing body is not applied, because the dataset's only claim is that a body published each number.

The rules behind that — the four things a correction can fix, what is refused and why, and how old the published evidence is for each source year — are in [`corrections.md`](corrections.md).

Company-level checks are a different question and belong at <https://vehun.com/uscc-check>, not in a data-correction issue.
