## Machine-readable package and the short version

If you want the shape of the dataset before the detail: `docs/dataset-card.md` is the one-page card — what is counted, what is left out, where the numbers come from, known limits, versioning and correction. `docs/README.md` indexes the notes in that folder.

If you are reading this with code rather than eyes: `datapackage.json` describes the same four CSVs as a [Frictionless Data Package](https://specs.frictionlessdata.io/data-package/) — field names, types, primary keys, licence and homepage — so a catalogue or a notebook can load the schema without parsing 293 KB of CSV.
