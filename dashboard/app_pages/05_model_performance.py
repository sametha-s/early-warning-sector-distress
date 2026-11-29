import streamlit as st
import pandas as pd

st.title("How reliable are the warnings?")
st.subheader("Backtest Results")
st.markdown("Ranks risk about twice as well as chance (Average Precision score of 0.18 vs 0.09). Tested on 3 periods from April 2023 to March 2026: " 
"864 sector-months, 75 distress cases. The model only used data available at the time.")

data = {
  "Model": [
    "Baseline (still in distress)",
    "XGBoost, cutoff 0.12",
    "Random Warnings (expected)"
  ],

  "Warnings": [103, 195, 75],
  "Caught (of 75)": [19, 38, "about 17"],
  "Precision": [0.18, 0.19, 0.09],
  "Recall": [0.25, 0.51, 0.23]
}

df = pd.DataFrame(data)

st.caption("Expected result if the same number of sector-months were flagged at random.")
st.table(df)

st.caption("At about 100 warnings, the model is only slightly ahead of the baseline. It's advantage is that it can flag sectors "
            "that aren't yet in distress.")

# ----------------------------
st.subheader("Choosing the alert level")

st.write("""
#### How many warnings are worth it?
A lower alert level catches more distressed sectors but also raises more false alarms.
""")

data_threshold = {
  "Alert Level": [
    0.20, 0.13, "0.12 (our choice)", 0.10
  ],
  "Warnings": [91, 181, 195, 233],
  "Distress cases caught": [
    21, 37, 38, 46
  ],
  "Precision": [0.23, 0.20, 0.19, 0.20],
  "Recall": [0.28, 0.49, 0.51, 0.61]
}
df_2 = pd.DataFrame(data_threshold)

st.table(df_2)

st.markdown("""
- *Why favour catching cases?* A missed sector gets no early support, while a false alarm only costs extra monitoring.
- *Why is High stricter than Watch?* Acting costs more than watching, so action goes to fewer, higher-risk sectors.
- *Why stop at 0.10?* Below it, the gains flatter: 0.08 adds 78 warnings for only 2 more cases.
""")