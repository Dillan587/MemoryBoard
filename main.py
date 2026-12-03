"""
Streamlit - Added to create dashboard
Plotly - Added to assist with making graphs and charts easier to add, control and change
Pandas - Added for data analysis + changing
"""
import streamlit as sl
import plotly.express as px
import pandas as pd


# Referencing the datasets
mem1 = pd.read_csv("Datasets/memory-1.csv")
mem2 = pd.read_csv("Datasets/memory-2.csv")

# Page config
sl.set_page_config(page_title="Memory Prices")

# Page title/top
sl.title("Memory Price History (Dashboard)")
sl.markdown("""
The price of a lot of computer-related components has risen significantly throughout the last few years.
This dashboard shows a preview of the price history (and change) of memory, sourced from a number of reliable sources.
""")

### Filtering / Sorting
########################
# Had to be added since HBM had a different metric than the others (HBM showed percent share rather than usd per gb), which made the graph look like it had a squiggly line.
mem1_prices = mem1[mem1["metric"] == "usd_per_gb"].copy()

# Not using DDR3-5 as theyre newer, while the remaining series' leads on from 1960 which gives a better representation of older and newer prices, instead of a squiggly line.
dont_use = ["DDR3 (Keepa)", "DDR4 (Keepa)", "DDR5 (Keepa)"]
pre_fig_clean = mem1_prices[~mem1_prices["series"].isin(dont_use)].copy()


#Sorts by date (default)
pre_fig_clean["date"] = pd.to_datetime(pre_fig_clean["date"])
pre_fig_clean = pre_fig_clean.sort_values("date")




tab_overview, tab_q1, tab_q2, tab_q3, tab_ethics = sl.tabs([
    "OV",
    "q1",
    "q2",
    "q3",
    "lee",
])




#### Gr
# Clean graph
fig = px.line(
    pre_fig_clean,
    x="date",
    y="value",
    color="category",
    log_y=True,
    title="Historical Memory Prices (Cleaned)",
    labels={"value": "Price (USD/GB)", "date": "Date"},
)

# Raw graph
fig_raw = px.line(
    mem1,
    x="date",
    y="value",
    color="category",
    log_y=True,
    title="Historical Memory Prices (Raw)",
    labels={"value": "Value (All series)", "date": "Date"},
)





col1, col2 = sl.columns([1, 1])

with col1:
    preview = sl.segmented_control("Type of preview", ["Graph", "Table"], default="Graph")

with col2:
    if preview == "Graph":
        data_type = sl.segmented_control("Data", ["Cleaned", "Raw"], default="Cleaned")

if preview == "Graph":
    if data_type == "Cleaned":
        sl.plotly_chart(fig, use_container_width=True)
    else:
        sl.plotly_chart(fig_raw, use_container_width=True)
else:
    sl.dataframe(pre_fig_clean, use_container_width=True)




# if table_to_fig:
#     sl.dataframe(mem1_prices, use_container_width=True)
# else:
#     sl.plotly_chart(fig, use_container_width=True)