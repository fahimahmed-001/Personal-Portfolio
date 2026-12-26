"""Rebuild planets.csv from the NASA Exoplanet Archive tables in data/.

python build_data.py             use the saved copies (downloaded Dec 25, 2026)
python build_data.py --download  fetch today's tables first
"""
import csv
import sys
import urllib.request
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
API = "https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+{}+from+pscomppars&format=csv"
TABLES = {
    "exoplanets.csv": "pl_name,hostname,disc_year,discoverymethod,pl_orbper,pl_rade,pl_bmasse,pl_eqt,sy_dist,ra,dec",
    "stars.csv": "pl_name,pl_orbsmax,st_mass,st_teff",
}
# One-letter codes keep the page's data file small.
METHODS = {
    "Transit": "t", "Radial Velocity": "r", "Microlensing": "m", "Imaging": "i",
    "Astrometry": "a", "Transit Timing Variations": "v", "Eclipse Timing Variations": "e",
    "Pulsar Timing": "p", "Pulsation Timing Variations": "u",
    "Orbital Brightness Modulation": "b", "Disk Kinematics": "d",
}


def short(text, digits=5):
    """Round to a few significant digits; keep blanks blank."""
    return repr(float(f"{float(text):.{digits}g}")).removesuffix(".0") if text else ""


def read(name):
    with open(HERE / "data" / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


if "--download" in sys.argv:
    for name, columns in TABLES.items():
        urllib.request.urlretrieve(API.format(columns), HERE / "data" / name)

planets = read("exoplanets.csv")
stars = {row["pl_name"]: row for row in read("stars.csv")}

with open(HERE / "planets.csv", "w", newline="", encoding="utf-8") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow("name host year method period radius mass temp dist ra dec starmass startemp".split())
    for p in planets:
        star = stars[p["pl_name"]]
        out.writerow([
            p["pl_name"], p["hostname"], p["disc_year"], METHODS[p["discoverymethod"]],
            *[short(p[k]) for k in ("pl_orbper", "pl_rade", "pl_bmasse", "pl_eqt", "sy_dist")],
            round(float(p["ra"]), 4), round(float(p["dec"]), 4),
            short(star["st_mass"], 4), short(star["st_teff"], 4),
        ])

years = Counter(p["disc_year"] for p in planets)
print(len(planets), "planets")
print("Found by transit:", sum(p["discoverymethod"] == "Transit" for p in planets))
print("Busiest years:", years.most_common(2))
print("No distance:", sum(not p["sy_dist"] for p in planets))
print("No period, radius or mass:", sum(not (p["pl_orbper"] and p["pl_rade"] and p["pl_bmasse"]) for p in planets))
