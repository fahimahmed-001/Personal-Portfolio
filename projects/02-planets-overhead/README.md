# Project 02: Planets Overhead

An interactive look at 6,488 known planets around other stars: where they are in your sky, how far away they are, and how they move.

Data source: NASA Exoplanet Archive.

**Live page:** https://fahimahmed-001.github.io/Personal-Portfolio/projects/02-planets-overhead/

## Start here

### Use the page

Nothing to install. Open the live page in any modern browser, then:

1. In **Night sky**, choose a city, date and time to see which planets are above it.
2. Switch between **Night sky**, **3D map**, **5D view** and **Orbits** at the top.
3. Drag to look around, and scroll or pinch to zoom.
4. Press **Play** to watch the discoveries year by year.
5. Select any planet for its details, or search for one by name.

### Run it on your computer

```bash
git clone https://github.com/fahimahmed-001/Personal-Portfolio.git
cd Personal-Portfolio/projects/02-planets-overhead
python build_data.py          # rebuilds planets.csv and prints the counts below
python -m http.server 8000    # then open http://localhost:8000
```

It needs Python 3.9 or later and no extra packages. Opening `index.html` by double-clicking won't work, because browsers block it from loading the data file.

![A 3D map of known planets around the Sun, with a long beam of planets found by the Kepler telescope](preview.png)

## What you can do

- **Night sky:** pick one of 51 cities, a date and a time to see which planets' stars are above you
- **3D map:** fly out from the Sun with planets at their real distances
- **5D view:** compare orbital period, radius, mass, temperature and distance in one rotating plot
- **Orbits:** watch planets circle their stars at correct relative speeds
- Play the discoveries year by year, from 1992 to 2026
- Search, filter, and jump to record holders

## What the data shows

- **Most planets were found one way.** 4,803 of 6,488 (74%) were found by transit, when a planet dims its star by crossing in front of it.
- **Discoveries come in bursts.** 2016 has 1,503 and 2014 has 872, together over a third of the total.
- **We have searched unevenly.** The long beam in the 3D map is the one patch of sky the Kepler telescope stared at.
- **Some systems are tightly packed.** All seven TRAPPIST-1 planets orbit closer to their star than Mercury does to the Sun.

## Limits

- The archive's table combines values from different studies, and some masses and radii are calculated from each other. Part of the pattern in the 5D view is therefore a formula, not a measurement.
- 28 planets have no distance, so they are missing from the 3D map. 429 lack a period, radius or mass, so they are missing from the 5D view.
- Only the discovery year is known here, so the order within a year is random.
- Orbits are drawn as flat circles from arbitrary starting points. Orbit sizes are calculated from each planet's period and its star's mass. Planet and star sizes are not to scale.
- Sky positions are approximate and ignore small effects such as atmospheric bending near the horizon.

## Files

| File | What it is |
|---|---|
| `index.html` | The interactive page |
| `planets.csv` | Planet data for the page, built by `build_data.py` |
| `build_data.py` | Rebuilds the data, with an option to download the latest |
| `data/exoplanets.csv`, `data/stars.csv` | The original archive tables |

## Sources and credits

**Planet data:** NASA Exoplanet Archive, Planetary Systems Composite Parameters table, downloaded December 25, 2026. [doi:10.26133/NEA13](https://doi.org/10.26133/NEA13)

The [archive](https://exoplanetarchive.ipac.caltech.edu/) is run by Caltech under contract with NASA, as part of the Exoplanet Exploration Program. To cite it, see Christiansen et al. (2025), Planetary Science Journal ([arXiv 2506.03299](https://arxiv.org/abs/2506.03299)).

NASA and Caltech did not review or endorse this page.

- The named bright stars, city locations and our own solar system use standard reference values, not archive data.
- By Fahim Ahmed. The page was built with Claude, by Anthropic.
