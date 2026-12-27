"""Starter look at the China manufacturing clusters dataset.

Clusters: 191 producing towns, 20 trades, 904 published figures.
Licence: data CC BY 4.0, code MIT.

Run it either against the Kaggle dataset mount (default) or against a local
checkout of this repo:

    CLUSTERS_DIR=. python notebooks/starter.py

Each printed number should be read together with `published_source` and `url`,
which sit in the same row as the figure. A figure without its publisher is not
evidence.
"""

import os
import pathlib

import pandas as pd

base = pathlib.Path(
    os.environ.get(
        "CLUSTERS_DIR",
        "/kaggle/input/china-manufacturing-clusters-191-towns-20-trades",
    )
)

# 1. What is in each file
for path in sorted(base.glob("*.csv")):
    print(path.name, pd.read_csv(path).shape)

clusters = pd.read_csv(base / "clusters.csv")
towns = pd.read_csv(base / "towns.csv")
figures = pd.read_csv(base / "cluster-figures.csv")

print(
    "\ntrades:", clusters["trade"].nunique(),
    "| towns:", towns.shape[0],
    "| place-and-trade rows:", clusters.shape[0],
    "| figures:", figures.shape[0],
)

# 2. Which trades carry the most published evidence
evidence = (
    figures.groupby("family")
    .agg(
        figures=("value", "size"),
        places=("place", "nunique"),
        publishers=("published_source", "nunique"),
    )
    .sort_values("figures", ascending=False)
)
print("\nTop trades by number of published figures:\n", evidence.head(10), sep="")

# 3. One worked slice: bath and sanitaryware
bath = clusters.loc[
    clusters["trade"] == "Bath & sanitaryware", ["place", "city", "province", "makes"]
]
print("\nBath & sanitaryware towns:\n", bath.sort_values("place").to_string(index=False), sep="")

# 4. Every figure kept for one place, with the body that published it
chaozhou = figures.loc[
    figures["place"] == "Chaozhou", ["figure", "value", "published_source", "url"]
]
print("\nChaozhou figures:\n", chaozhou.to_string(index=False), sep="")

# 5. Where the same rows are browsable, with citations
print(
    "\nBrowsable:"
    "\n  every figure next to its publisher  https://vehun.com/cluster-figures"
    "\n  which registers are read          https://vehun.com/sources"
    "\n  town-by-town directory            https://vehun.com/cluster-directory"
    "\n  checking one company               https://vehun.com/uscc-check"
    "\n\nCite: Su, Vinson (2026). China manufacturing clusters: place, trade,"
    " published output figures, version 2026.12.1. VEHUN (SINOCSW)."
    " https://doi.org/10.5281/zenodo.25391932"
)
