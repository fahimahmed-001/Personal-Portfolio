"""Reproduce the numbers in the README and rebuild quakes.json for the page.

Data: the US Geological Survey's list of earthquakes of magnitude 2.5 and above,
a spreadsheet file (data/2.5_month.csv).
Source: US Geological Survey and contributing networks.

Usage:  pip install pandas numpy
        python analysis.py
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RADIUS_KM = 200
BIG_MAG = 7.0


def distance_km(lat1, lon1, lat2, lon2):
    """Great-circle distance in km."""
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    return 2 * 6371 * np.arcsin(np.sqrt(a))


def after(quakes, main, hours, min_mag=0.0):
    """Count quakes within RADIUS_KM and the given hours after a main quake."""
    near = distance_km(main.latitude, main.longitude, quakes.latitude, quakes.longitude) <= RADIUS_KM
    dt = (quakes.t - main.t).dt.total_seconds() / 3600
    return int((near & (dt > 0) & (dt <= hours) & (quakes.mag >= min_mag)).sum())


def clean(value, digits):
    return None if pd.isna(value) else round(float(value), digits)


def build_page_data(quakes):
    """Write one compact row per quake, in the column order index.html expects."""
    start = pd.Timestamp("2026-11-26", tz="UTC")
    rows = [
        [clean((q.t - start).total_seconds() / 3600, 5), clean(q.longitude, 4), clean(q.latitude, 4),
         clean(q.depth, 1), clean(q.mag, 2), q.magType, clean(q.nst, 0), clean(q.gap, 0), clean(q.rms, 2),
         clean(q.horizontalError, 1), clean(q.depthError, 1), clean(q.magError, 2), q.status, q.id,
         q.place if isinstance(q.place, str) else "Place not given", q.type, q.net, int(q.depth == 10)]
        for q in quakes.itertuples()
    ]
    text = "[\n" + ",\n".join(json.dumps(r, separators=(",", ":"), ensure_ascii=False) for r in rows) + "\n]"
    (HERE / "quakes.json").write_text(text, encoding="utf-8")


def main():
    quakes = pd.read_csv(HERE / "data" / "2.5_month.csv")
    quakes["t"] = pd.to_datetime(quakes.time, format="ISO8601")
    quakes = quakes.sort_values("t").reset_index(drop=True)
    print(f"{len(quakes)} events, {quakes.t.min():%b %d} to {quakes.t.max():%b %d, %Y} (UTC)")
    print(f"{(quakes.depth == 10).sum()} events are listed at exactly 10 km, usually a default depth\n")

    for big in quakes[quakes.mag >= BIG_MAG].itertuples():
        print(f"Magnitude {big.mag}, {big.depth:.0f} km deep, {big.place}")
        print(f"  within {RADIUS_KM} km, first 24 h: {after(quakes, big, 24)} quakes, {after(quakes, big, 24, 4)} of magnitude 4+")
        print(f"  within {RADIUS_KM} km, first 7 d:  {after(quakes, big, 168)} quakes, {after(quakes, big, 168, 4)} of magnitude 4+")

    alaska = quakes.loc[quakes.mag.idxmax()]
    near = quakes[distance_km(alaska.latitude, alaska.longitude, quakes.latitude, quakes.longitude) <= RADIUS_KM]
    print("\nAlaska sequence, busiest UTC days")
    daily = near.groupby(near.t.dt.strftime("%b %d")).mag.agg(all="size", mag4=lambda m: int((m >= 4).sum()))
    print(daily.sort_values("all", ascending=False).head(5).to_string())

    build_page_data(quakes)
    print("\nWrote quakes.json")


if __name__ == "__main__":
    main()
