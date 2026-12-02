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


# Had to be added since HBM had a different metric than the others (HBM showed percent share rather than usd per gb), which made the graph look like it had a squiggly line.
mem1_prices = mem1[mem1["metric"] == "usd_per_gb"].copy()


# Creates graph
fig = px.line(
    mem1_prices,
    x="date",
    y="value",
    color="category",
    log_y=True,
    title="Historical Memory Prices",
    labels={"value": "Price GB/USD", "date": "Date"}
)


table_to_fig = sl.toggle("Switch Preview")

if table_to_fig:
    sl.dataframe(mem1_prices, use_container_width=True)
else:
    sl.plotly_chart(fig, use_container_width=True)