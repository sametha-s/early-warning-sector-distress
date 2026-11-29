import streamlit as st

st.set_page_config(
    layout="wide"
)


# ----- Information Section
# Project Overview
# proj_overview = st.Page("app_pages/01_proj_overview.py", title = "Project Overview", icon = ":material/info_i:")


# ----- Warning System Section
watch_list = st.Page("app_pages/02_watch_list.py", title = "Watchlist", icon = ":material/warning:")
risk_heat = st.Page("app_pages/03_risk_heatmap.py", title = "Risk Heatmap", icon = ":material/map:")
sector_look = st.Page("app_pages/04_sector_lookup.py", title = "Data Lookup by Sector", icon = ":material/fact_check:")

# ----- Model Performance Section --------
model_perf = st.Page("app_pages/05_model_performance.py", title = " Model Reliability", icon = ":material/graph_8:")
# ----- Data Section 
ipi_dosm = st.Page(
    "https://open.dosm.gov.my/data-catalogue/ipi_2d",
    title="OpenDOSM: IPI (2 Digit)",
    icon=":material/open_in_new:"
)

msic_lookup = st.Page("https://open.dosm.gov.my/data-catalogue/msic", title = "OpenDOSM: MSIC Lookup", icon = ":material/open_in_new:")

# ----- Page
page = st.navigation(
  {
    #"Information": [proj_overview],
    "Warning System": [watch_list, risk_heat, sector_look],
    "Model Performance": [model_perf],
    "Data": [ipi_dosm, msic_lookup],
  }
)

page.run()