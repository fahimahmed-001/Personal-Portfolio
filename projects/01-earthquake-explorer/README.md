# Project 01: Earthquake Explorer

An interactive look at one month of world earthquakes: 2,471 events of about magnitude 2.5 and up, from Nov 26 to Dec 25, 2026.

Data source: US Geological Survey and contributing networks.

**Live page:** https://fahimahmed-001.github.io/Personal-Portfolio/projects/01-earthquake-explorer/

## Start here

### Use the page

Nothing to install. Open the live page in any modern browser, then:

1. Press a ready-made comparison, such as **Tonga and Alaska**, or choose a place for each block.
2. Drag a block to rotate it.
3. Press **Play**, or use **Back** and **Next**, to move through the month.
4. Select any dot, bar or map point to read its recorded values.

### Run it on your computer

```bash
git clone https://github.com/fahimahmed-001/Personal-Portfolio.git
cd Personal-Portfolio/projects/01-earthquake-explorer
pip install pandas numpy
python analysis.py            # prints the numbers below and rebuilds quakes.json
python -m http.server 8000    # then open http://localhost:8000
```

Opening `index.html` by double-clicking won't work, because browsers block it from loading the data files.

![Two 3D blocks compare earthquakes under Tonga and Fiji with those near the Rat Islands, Alaska](preview.png)

## What you can do

- Put two places side by side as 3D blocks, at true depth
- Play or step through the month
- Line up two big quakes at the same moment and compare what followed
- Filter by magnitude and depth
- Select any dot, bar or map point to read its recorded values

## What the data shows

| Within 200 km of the quake | Alaska, magnitude 7.4 | Japan, magnitude 7.1 |
|---|---|---|
| Listed depth | 10 km | 80 km |
| Magnitude 4+ in the next 24 hours | 90 | 1 |
| Magnitude 4+ in the next 7 days | 123 | 1 |

- **Similar size, very different aftermath.** Depth may help explain it, but two quakes can't prove a cause.
- **Quakes under Tonga and Fiji get deeper toward the west**, down to about 600 km. This fits a sinking plate, though some of the deep quakes may belong to separate pieces.
- **Later spikes in Alaska are mostly small quakes.** Dec 2 has 103 quakes, but only 7 reach magnitude 4. This may reflect how small quakes were recorded.

## Limits

- One month of data is a snapshot, not a trend.
- Every quake within 200 km is counted, so not all are true aftershocks.
- 661 events are listed at exactly 10 km, usually a default when depth is poorly known. The Alaska 7.4 is one of them.
- Small quakes are recorded better in some regions than others. Use magnitude 4+ to compare regions.

## Files

| File | What it is |
|---|---|
| `index.html` | The interactive page |
| `quakes.json` | Quake data for the page, built by `analysis.py` |
| `land.json`, `islands.json` | Coastlines for the page |
| `analysis.py` | Reproduces the numbers above |
| `data/2.5_month.csv` | The original earthquake file |

## Sources and credits

**Earthquake data:** The US Geological Survey’s list of earthquakes of magnitude 2.5 and above, a spreadsheet file (`data/2.5_month.csv`), covering Nov 26 to Dec 25, 2026.
**Source: US Geological Survey and contributing networks.** [earthquake.usgs.gov](https://earthquake.usgs.gov/)

The USGS and the contributing networks did not review or endorse this analysis.

- Coastlines: [Natural Earth](https://www.naturalearthdata.com/), through [world-atlas](https://github.com/topojson/world-atlas)
- By Fahim Ahmed. The analysis and page were built with Claude, by Anthropic.
