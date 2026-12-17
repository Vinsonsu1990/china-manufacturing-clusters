# China manufacturing clusters — 210 place-and-trade rows, 185 towns, 20 trades

Which Chinese town makes what — so you can stop searching "China + product + supplier"
and start with the geography.

Tencent-style sourcing guides give you a country. A buying agent gives you a shortlist
they are paid to give you. This is the layer underneath: **which town makes what**, and
which towns make several things at once.

The point of the file is not the list. It is that **one town usually makes two or three
things**: Foshan is sanitaryware, tiles, aluminium and knitwear; Wenzhou covers nine
families; Quanzhou seven. Of the 93 cities here, 36 carry more than one trade. A supplier
quoting on a product the town is *also* known for is a normal case — and the second or
third trade is usually where the paperwork gets thin.

## Files

| File | Rows | One row per | Use it for |
|---|---|---|---|
| `clusters.csv` | 210 | place **and** trade | filtering by trade, comparing towns inside a trade |
| `towns.csv` | 185 | place, trades joined with `;` | "what else does this town make?" |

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

Every one of the 210 rows carries a published note — 210 of 210, so `note_page`
is never empty. A note is a short read on what the town makes and the document or
question that decides a dispute there; it is not a supplier list and carries no
output figures.

`place` is the producing area as buyers say it — `Shiling, Huadu`, `Fusha, Zhongshan`,
`Luncang, Nan'an` — not an administrative name you have to decode.

### `towns.csv`

`place`, `city`, `province`, `trades` (semicolon separated), `trade_count`, `makes`.

## Examples

Every trade Foshan hosts:

```bash
grep ',"Foshan",' towns.csv
```

Towns making sanitaryware:

```bash
awk -F'","' 'NR>1 && $1=="Bath & sanitaryware" {print $3}' clusters.csv
```

Places that carry more than one trade:

```bash
awk -F'","' 'NR>1 && $5>1 {print $1" — "$5" trades: "$4}' towns.csv
```

## What this is not

- Not a supplier list. A town appears because a trade is concentrated there, not because
  every factory in it is equivalent.
- Not a ranking, and it carries no output values. A province with more rows simply has
  more towns we could fix at town or district level.
- Not a quality signal. Inside most of these towns the spread between two factories is
  wider than the spread between two towns.

## Source and licence

Compiled from public material: the MIIT national lists of specialised SME industrial
clusters (batches 2022–2025), named production regions published by the China National
Light Industry Council, and provincial and municipal industry disclosures. Rows are kept
only where a place could be fixed at town or district level. Corrections welcome as an
issue.

Data: CC BY 4.0, attribution "VEHUN (vehun.com)". Code: MIT.
