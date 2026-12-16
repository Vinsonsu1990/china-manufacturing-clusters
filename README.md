# Chinese manufacturing clusters — 125 production towns, 15 trades

A flat list of the Chinese towns that actually make a given product, so you can stop
searching "China + product + supplier" and start with the geography.

Tencent-style sourcing guides give you a country. A buying agent gives you a shortlist
they are paid to give you. This is the layer underneath: **which town makes what**, with
one link per town to a written profile.

## What is in here

| File | Rows | One row per | Look something up by |
|---|---|---|---|
| `clusters.csv` | 190 | cluster × town (a town in two trades appears twice) | "what does Sanitaryware make?" |
| `towns.csv` | 168 | town (its trades joined with `;`) | "what does Foshan make?" |

The two files hold the same 125 towns from opposite directions, so you can read either
one by cluster or by town without pivoting.

- `clusters.csv` fields: `cluster`, `cluster_slug`, `town`, `page`, `profile_url`
- `towns.csv` fields: `town`, `page`, `clusters`, `profile_url`

`town` is the producing area as buyers say it — `Shiling, Huadu`, `Fusha, Zhongshan`,
`Luncang, Nan'an` — not an administrative name you have to decode.

Trades covered: sanitaryware, ceramics and tiles, lighting, furniture, footwear,
textiles and apparel, bags and leather, toys and juvenile products, hardware and cutlery,
machinery and components, electronics and appliances, plastics and housewares,
glass and packaging, eyewear / watches / stationery, home and garden materials.

Coverage is uneven on purpose: a trade is listed when there is a written profile behind it
that names the products, the tier of factory and the failure mode of that trade —
not when a town merely appears somewhere on the internet.

## What this is not

- **A town is not a supplier.** Being in the right cluster narrows the search; it proves
  nothing about any company.
- **No verification is implied.** Nothing here has been checked against a register. The
  profiles say so themselves: a cluster tells you who *could* make it, a registry record
  tells you who the company on the invoice legally is, and neither tells you the factory
  belongs to them.
- Not a directory of factories, and not for sale. There are no paid placements in it.

## Using it

```python
import csv, collections
rows = list(csv.DictReader(open("clusters.csv", encoding="utf-8")))
by_cluster = collections.defaultdict(list)
for r in rows:
    by_cluster[r["cluster"]].append(r["town"])
print(by_cluster["Sanitaryware"])
# ['Chaozhou', 'Foshan', 'Changge', 'Fusha, Zhongshan', ...]
```

The reverse lookup, without writing a pivot:

```python
rows = list(csv.DictReader(open("towns.csv", encoding="utf-8")))
print([r["clusters"] for r in rows if r["town"] == "Foshan"])
# ['Sanitaryware; Ceramics and tiles', 'Machinery and components']
```

A country-level view of the same data: <https://vehun.com/clusters>

## Licence and updates

Data: CC BY 4.0 — use it, quote it, keep the attribution.
Regenerated when the underlying profiles change; every run rewrites both files end to end,
so diffs are real changes, not timestamps.

Maintained by [VEHUN](https://vehun.com/) — public-record verification of Chinese
suppliers, Chaozhou, Guangdong. If you want the register side of a specific company
(the 18-character code, who owns it, whether the bank account matches the licence):
<https://vehun.com/snapshot>
