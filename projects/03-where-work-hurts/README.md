# Project 03: Where Work Hurts

An interactive human body showing 107,683 severe work injuries reported to federal OSHA, from January 2015 to January 2026: what gets hurt, what causes it and in which industries.

Data source: OSHA Severe Injury Reports.

**Live page:** https://fahimahmed-001.github.io/Personal-Portfolio/projects/03-where-work-hurts/

## Start here

### Use the page

Nothing to install. Open the live page in any modern browser, then:

1. Guess which part of the body work injures most, or press **Skip to the map**.
2. Point at or tap any part, front or back, to see its causes and industries.
3. Choose a **Cause** to see which parts it injures.
4. Add an **Industry**, or switch between **Amputations** and **Hospital stays**.
5. Press **Next case** to read real reports for the selected part.

### Run it on your computer

```bash
git clone https://github.com/fahimahmed-001/Personal-Portfolio.git
cd Personal-Portfolio/projects/03-where-work-hurts
python -m http.server 8000    # then open http://localhost:8000
```

Opening `index.html` by double-clicking won't work, because browsers block it from loading the data file.

To rebuild the data, download the full data set from [OSHA](https://www.osha.gov/severe-injury-reports), unzip it, then:

```bash
pip install pandas
python build_data.py path/to/January2015toJanuary2026.csv    # rebuilds data.json and prints the main numbers below
```

![Front and back of a human body shaded by share of injuries, with the hands darkest](preview.png)

## What you can do

- **Guess first:** see how your guess ranks among 14 body parts
- **Explore by part:** causes, industries, exact spot and yearly counts
- **Explore by cause:** pick machinery, falls, heat or another cause and the body recolors
- **Compare:** see how an industry or cause differs from the overall pattern
- **Read real cases:** 70 reports with the employer, place and exact date left out

## What the data shows

- **Nearly one in three reports is a hand or finger injury.** That is 34,386 reports (32%), and 78% of them involved an amputation.
- **Running machinery is mostly a hand hazard.** 84% of its reports are to hands and fingers.
- **Causes leave different marks.** Same-level falls most often injure hips and pelvis (25%), and overexertion most often injures the back (37%).
- **Wood, paper and furniture making stands out.** 58% of its reports are hand and finger injuries, the highest share of any industry group here.

## Limits

- These are counts of reports, not injury rates. Large industries rank high partly because they employ more people.
- States that run their own OSHA programs, such as California, are largely missing, and deaths are not included.
- Employers must report only amputations, in-patient hospital admissions and eye loss, so injuries such as most back strains rarely appear.
- OSHA changed its injury codes in 2024. Old and new codes are merged here into shared groups, so changes from 2023 to 2024 may not be real.
- About 17% of reports cover several body parts or don't record one, so they are shown beside the figure.
- The 70 cases were hand-picked to show common causes. They are not a representative sample.

## Files

| File | What it is |
|---|---|
| `index.html` | The interactive page |
| `data.json` | Grouped counts and the 70 cases, built by `build_data.py` |
| `build_data.py` | Rebuilds the data and prints the main numbers |
| `build_body.py` | Draws the front and back figures |

The original file is not included because of its size (58 MB).

## Sources and credits

**Injury data:** [OSHA Severe Injury Reports](https://www.osha.gov/severe-injury-reports), US Department of Labor, covering January 2015 to January 2026.

OSHA did not review or endorse this page. The grouping of body parts, causes and industries is this project's own.

- By Fahim Ahmed. The analysis and page were built with Claude, by Anthropic.
