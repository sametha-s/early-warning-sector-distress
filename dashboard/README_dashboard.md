# Manufacturing Sector Early-Warning Dashboard

**Malaysia Data Innovation Talent Datathon 2026: Global Challenge** | Team Byte Me

An early-warning dashboard that shows which Malaysian manufacturing sectors are at risk of **distress** in the next six months, and how far the warnings can be trusted.

- **Distress** = a sector's output has been below the same month a year earlier for three consecutive months.
- **Model** = XGBoost trained on DOSM's Industrial Production Index (IPI) by division (2 digit), 24 manufacturing sectors, January 2015 to September 2026.
- **Output** = a risk score for each sector, grouped into High, Watch and Low alert levels.

The dashboard is a **screening tool**: it suggests where to look first. It does not forecast that any sector will fail.

---
## Software Name
This dashboard was produced using Python 3.15 Streamlit. 

### Hosted version 
[Link To Dashboard:](https://early-warning-sector-distress.streamlit.app/watch_list/)\
https://early-warning-sector-distress.streamlit.app/watch_list
---

## Using the dashboard

Use the sidebar to switch between pages.

| Page | What it shows | How to use it |
|---|---|---|
| **Watch list** | Counts of High, Watch and Low sectors, new High sectors since last month, a ranked table of all 24 sectors and a bar chart of the top ten | Start here. Sectors at the top need the most attention |
| **Risk heatmap** | Predicted risk for every sector and month | Spot sectors that stay elevated over time |
| **Data lookup by sector** | The data behind each sector's score | Pick a sector to check what is driving its score |
| **Model Reliability** | Backtest results (model vs a distress persists baseline vs random warnings) and a table showing how the alert level trades warnings against cases caught. | Read this before relying on the watch list. Use the alert-level table to see what a lower or higher level would cost. |


### Reading the watch list

| Tier | Risk score | Suggested use |
|---|---|---|
| **High** | 0.12 or above | Prioritise for support |
| **Watch** | 0.10 to below 0.12 | Monitor closely |
| **Low** | Below 0.10 | Routine monitoring |

- **Risk** is the model's score for distress six months after the latest data month (for example, data to September 2026 gives risk of distress by March 2027).
- **Change vs last month** compares this month's score with last month's.
- **New High** and **Dropped out of High** count sectors that changed tier since the previous month.
- **YoY growth** is the sector's latest year-on-year output change, and **6-month average YoY** is its recent trend.

### How to interpret the scores
- Scores rank sectors. They are **not calibrated probabilities**: a score of 0.20 does not mean a 20% chance.
- In the backtest (April 2023 to March 2026, 864 sector-months, 75 distress cases), about **one in five** warnings at the 0.12 level was followed by distress, compared with 8.7% by chance. About four in five warnings were false alarms, and about half of the real cases were caught.
- A High sector is one to **look at first**, not one that will certainly fall into distress.

---

## Data and credits

- **Data:** Department of Statistics Malaysia (DOSM), *Industrial Production Index by Division (2 digit)*, via OpenDOSM. Check the dataset page for the current licence and terms.
- **Method summary:** distress is year-on-year output below the prior-year level for three consecutive months; the target is distress six months ahead; models were compared with walk-forward validation (three folds, six-month gap); the final model is XGBoost with all months retained. See the report for full details.

## Limitations

- Sector-level output data only, so cost, demand and financing pressures are not captured.
- Distress is a proxy for closures and job losses, not a measure of them.
- The backtest has only 75 distress cases, so results are indicative, not conclusive.
- The alert levels were chosen after viewing the backtest results.
- The dashboard does not estimate jobs, wages or the benefit of earlier support.
- Refreshing the data is manual.

