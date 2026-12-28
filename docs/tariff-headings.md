# Tariff headings, and where they sit in this dataset

The dataset is organised by **trade** — 20 families, 216 place-and-trade rows, 191 towns. A customs entry is organised by **heading**. The two are not the same axis, and the difference is worth stating because it is the first thing a reader notices when they try to join this file to a declaration.

One family usually spans several headings, and one heading sometimes spans several families:

- **Bath & sanitaryware** reaches at least three places in a tariff schedule: ceramic sinks and basins (HS 6910), taps, cocks and valves (HS 8481.80), and — where a unit is a wooden vanity — the furniture heading (HS 9403). The carcase, the basin and the mixer can arrive on one invoice line and still be three headings.
- **Hardware, tools & cutlery** and **Machinery & components** split the same way: hand tools, hand-held power tools and machine tools sit in three different chapters that a proforma invoice calls "tools".
- A heading can contain adjacent goods, which is why the family assignment in `clusters.csv` is a reading aid rather than a customs classification.

Where the heading-by-heading version lives: <https://vehun.com/hs> — one page per heading, each listing the towns that make that good and the check that decides a dispute there. Two are written out in full:

| Heading | What it covers | Page |
|---|---|---|
| HS 6910.10 | ceramic sanitary fixtures: sinks, basins, pedestals | <https://vehun.com/hs/6910-10> |
| HS 8481.80 | taps, cocks and valves | <https://vehun.com/hs/8481-80> |

The same caveats that apply to this dataset apply there: a town is a producing area, not an administrative district, and a heading is a classification, not a quality signal. Nothing on those pages is duty advice, and no rate is quoted — a rate depends on origin, entry date and the specific programme in force, which a supplier page cannot settle.

For the company question rather than the product question, `docs/check-a-chinese-supplier.md` covers the register side: <https://vehun.com/uscc-check>.
