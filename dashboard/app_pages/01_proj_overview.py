import streamlit as st

st.title("⚠️ Early-Warning System for Malaysian Manufacturing Sector Distress")


st.markdown("""
#### The problem
When a manufacturing sector's output keeps falling, firms in that sector face
lower sales, financial strain and, eventually, closures and job losses. Support
is most useful before that point. This dashboard gives an early warning of
which Malaysian manufacturing sectors are at risk of output distress
six months from now.

#### What this dashboard shows
- **Watch list:** sectors ranked by their estimated risk of distress.
- **Risk Heatmap:** A heatmap of the distress of risk of each sector from January 2015 - September 2026
- **Sector view:** A sector's recent output growth and distress history.
- **Model performance:** How well the warnings worked on past data.

#### Key definitions
- **Distress:** a sector's output index is lower than in the same month a
  year earlier (negative year-on-year growth) for three months in a row.
- **Risk:** the model's estimated probability that a sector will be in
  distress exactly six months after the selected month.
- **Watch list:** sectors whose risk is at or above the warning threshold of
  0.12 will be marked as HIGH risk.

#### Data
Monthly Industrial Production Index (IPI) for 24 manufacturing divisions
(MSIC codes 10-33), January 2015 - September 2026. Source: Department of Statistics Malaysia (OpenDOSM)

#### Limitations
- A warning is a risk estimate, not a certain outcome.
- At the chosen threshold, about 4 in 5 warnings were false alarms.
- The model uses only output history. It does not include prices, trade,
  policy or other causes of distress.
- Distress here means falling output, not business closures or job losses.
- Past performance may not hold in future conditions.
""")
