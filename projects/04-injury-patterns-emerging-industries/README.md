# Project 04: Injury Patterns in Emerging Industries

A 3D statistical look at how workers get hurt in solar, wind, warehousing and battery making, compared with 149 other industries. It uses severe injury reports to federal OSHA from January 2015 to January 2026.

Data source: OSHA Severe Injury Reports.

**Live page:** https://fahimahmed-001.github.io/Personal-Portfolio/projects/04-injury-patterns-emerging-industries/

## Start here

### Use the page

Nothing to install. Open the live page in any modern browser, then:

1. Choose a sector at the top: **Solar**, **Warehouse and delivery**, **Wind** or **Battery making**.
2. Drag the 3D map to turn it. Dots close together are industries whose workers get hurt in similar ways.
3. Select any dot, or an industry under **Closest matches**, to compare it with your sector.
4. Switch the cause chart between **3D view**, **Side by side** and **Heat map**.
5. Read the ratio chart: filled dots are clear differences, and hollow dots could be chance.

### Run it on your computer

```bash
git clone https://github.com/fahimahmed-001/Personal-Portfolio.git
cd Personal-Portfolio/projects/04-injury-patterns-emerging-industries
python -m http.server 8000    # then open http://localhost:8000
```

Opening `index.html` by double-clicking won't work, because browsers block it from loading the data file.

To rebuild the data, download the full data set from [OSHA](https://www.osha.gov/severe-injury-reports), unzip it, then:

```bash
pip install pandas numpy
python build_data.py path/to/January2015toJanuary2026.csv    # rebuilds data.json and prints the matches below
```

![3D map of industries placed by how their workers get hurt, with solar, wind, warehousing and battery making highlighted](preview.png)

## What you can do

- **3D industry map:** turn, zoom or spin 149 industries placed by their mix of injury causes
- **Closest matches:** see which older industry each sector most resembles, and how strong the match is
- **3D cause bars:** compare causes across sectors, with 95% confidence intervals
- **Ratio chart:** see how many times more common each cause is than in any industry you choose
- **Data center gap:** see how rarely reports name a data center

## What the data shows

| Sector | Reports | Closest match | Similarity | Bigger gap than chance? |
|---|---|---|---|---|
| Battery making | 132 | Vehicle parts | 88% | No |
| Warehouse and delivery | 3,133 | Consulting, mainly logistics | 89% | Yes, but small |
| Wind | 111 | Utility line construction | 78% | Yes |
| Solar | 187 | Electrical, plumbing and HVAC trades | 75% | Yes |

- **Battery plants injure people much like car-parts factories.** No real difference was found between the two.
- **Solar has no close match.** Heat is 14% of its reports with a known cause, against 3% in electrical, plumbing and HVAC trades.
- **Data centers are almost invisible.** One report in 107,683 names one. That is a gap in the record, not proof that they are safe.

## Method

- Causes are merged into 15 groups that work across OSHA's old and 2024 injury codes. Reports with no cause given are left out of comparisons.
- Industries are four-digit NAICS groups with at least 150 reports.
- The map uses principal component analysis of square-root cause shares. Its three directions keep 72% of the variation.
- Similarity is one minus the Hellinger distance over all 15 cause groups.
- Match strength comes from redrawing each sector's reports 2,000 times. The chance test uses 5,000 simulated samples.
- Shares use Wilson intervals, and ratios use Katz log intervals.

## Limits

- These are shares of reports, not injury rates. They show how people get hurt, not which job is more dangerous.
- Wind, battery and solar have few reports, so their intervals are wide.
- Each closest match was chosen from 149 industries, so treat its chance test as a guide.
- Battery making includes ordinary batteries. Solar and wind are found partly by searching report text, so some cases may be missed.
- States that run their own OSHA programs are largely missing, and deaths are not included.

## Files

| File | What it is |
|---|---|
| `index.html` | The interactive page |
| `data.json` | Grouped counts, map positions and matches, built by `build_data.py` |
| `build_data.py` | Rebuilds the data and prints the main results |

The original file is not included because of its size (58 MB).

## Sources and credits

**Injury data:** [OSHA Severe Injury Reports](https://www.osha.gov/severe-injury-reports), US Department of Labor, covering January 2015 to January 2026.

OSHA did not review or endorse this page. The cause and sector groups are this project's own.

- By Fahim Ahmed. The analysis and page were built with Claude, by Anthropic.
