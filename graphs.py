import pandas as pd
import numpy as np
import plotly.express as px
import streamlit as sl

from config import mem1, phones, dont_use


############################################################################################################################################
###                                                                                                                                      ###
###                                                             Setup For Graphs                                                         ###
###                                                                                                                                      ###
############################################################################################################################################


# Had to be added since HBM had a different metric than the others (HBM showed percent share rather than usd per gb), which made the graph look like it had a squiggly line.
mem1_prices = mem1[mem1["metric"] == "usd_per_gb"].copy()

# Not using DDR3-5 as theyre newer, while the remaining series' leads on from 1960 which gives a better representation of older and newer prices, instead of a squiggly line.
other_memory_filter_out = mem1_prices[~mem1_prices["series"].isin(dont_use)].copy()


# Sorts by date (default)
other_memory_filter_out["date"] = pd.to_datetime(other_memory_filter_out["date"])
other_memory_filter_out = other_memory_filter_out.sort_values("date")







# had to separate the graph building so they can be cached
@sl.cache_data
def build_overview_graphs():
    original_memory_graph = px.line(
        other_memory_filter_out,
        x="date",
        y="value",
        color="category",
        log_y=True,
        title="Historical Memory Prices (Cleaned)",
        labels={"value": "Price (USD/GB)", "date": "Date"},
    )
    original_memory_graph_raw = px.line(
        mem1,
        x="date",
        y="value",
        color="category",
        log_y=True,
        title="Historical Memory Prices (Raw)",
        labels={"value": "Value (All series)", "date": "Date"},
    )
    return original_memory_graph, original_memory_graph_raw


def overview_graph_table():
    original_memory_graph, original_memory_graph_raw = build_overview_graphs()

    col1, col2 = sl.columns([1, 1])
    
    with col1:
        preview = sl.segmented_control("Type of preview", ["Graph", "Table"], default="Graph")

    with col2:
        if preview == "Graph":
            data_type = sl.segmented_control("Data", ["Cleaned", "Raw"], default="Cleaned")

    if preview == "Graph":
        if data_type == "Cleaned":
            sl.plotly_chart(original_memory_graph, use_container_width=True)
        else:
            sl.plotly_chart(original_memory_graph_raw, use_container_width=True)
    else:
        sl.dataframe(other_memory_filter_out, use_container_width=True)


    return original_memory_graph, original_memory_graph_raw








@sl.cache_data
def phone_graphing(phones):
    phones = phones[phones["General_Device"] == "Smartphones"].copy()

    # Convert YEAR MONTH to YEAR - USED AI FOR REGEX
    phones["year"] = pd.to_numeric(
        phones["Released"].astype(str).str.extract(r"((?:19|20)\d{2})")[0],
        errors="coerce",
    )

    # Convert price from BDT to USD (approximate) - USED AI FOR REGEX
    phones["price_bdt"] = (
        phones["Price"].astype(str)
        .str.extract(r"([\d,]+)")[0]
        .str.replace(",", "", regex=False)
    )
    phones["price_bdt"] = pd.to_numeric(phones["price_bdt"], errors="coerce")
    phones["price_usd"] = phones["price_bdt"] / 124 # Conversion rate as of 04/12/2026

    # Ignore values that arent a real price 
    phones_clean = phones.dropna(subset=["year", "price_usd"])
    phones_clean = phones_clean[(phones_clean["year"] >= 2016) & (phones_clean["year"] <= 2026)]

    # Uses median price so luxury or unorthadox/lesser known or even cheaper phones dont mess up the data/graph
    phones_yearly = phones_clean.groupby("year", as_index=False)["price_usd"].median()

    phone_price_graph = px.line(
        phones_yearly,
        x="year",
        y="price_usd",
        markers=True,
        title="Median Smartphone Price",
        labels={"year": "Release Year", "price_usd": "Median Price (converted to USD)"},
    )

    return phone_price_graph







@sl.cache_data
def rolling_3ma_drawing():
    dram_2026 = other_memory_filter_out[(other_memory_filter_out["category"] == "DRAM") & (other_memory_filter_out["date"] >= "2026-01-01")].copy()
    dram_2026["3 month average"] = dram_2026["value"].rolling(3).mean()
    _3ma_future_graph = px.line(
        dram_2026,
        x="date",
        y=["value", "3 month average"],
        markers=True,
        title="DRAM price per GB (2026)",
        labels={"value": "Price (USD/GB)", "date": "Date", "variable": "Line"},
    )
    _3ma_future_graph.update_yaxes(title_text="Price (USD/GB)")

    # Show general average
    average_3ma_price = dram_2026["value"].mean()

    _3ma_future_graph.add_hline(
        y=average_3ma_price,
        line_dash="dash",
        line_color="orange",
        annotation_text=f"2026 avg: ${average_3ma_price:.2f}/GB",
    )

    return _3ma_future_graph






@sl.cache_data
def making_price_projection():
    projection_timeline = other_memory_filter_out[(other_memory_filter_out["category"] == "DRAM") & (other_memory_filter_out["date"] >= "2022-01-01")].copy()

    # Makes a trend line
    x = np.arange(len(projection_timeline))
    slope, intercept = np.polyfit(x, projection_timeline["value"], 1)
    r2 = np.corrcoef(x, projection_timeline["value"])[0, 1] ** 2

    # Gets the months in the next 24 months (start of it)
    dates_till_2028 = pd.date_range(start=projection_timeline["date"].max(), periods=25, freq="MS")
    #Continues the trend using a line to each month
    future_x = np.arange(len(projection_timeline) - 1, len(projection_timeline) - 1 + len(dates_till_2028))
    # Puts the lines together for prices on graph
    prices_till_2028 = slope * future_x + intercept


    projection_future_graph = px.line(
        projection_timeline, x="date", y="value",
        title="DRAM Price (2022 - 2026) to 2028",
        labels={"date": "Date", "value": "Price (USD/GB)"},
    )

    # use scatter for prediction so its obvious its the projection
    projection_future_graph.add_scatter(
        x=dates_till_2028, y=prices_till_2028,
        mode="lines", name="Expected: ",
        line=dict(dash="dash", color="orange"),
    )

    return projection_future_graph, slope, r2


@sl.cache_data
def ssd_graphing():
    nand_filter = other_memory_filter_out[other_memory_filter_out["category"] == "NAND"]

    p2_ssd_graph = px.line(
        nand_filter,
        x="date",
        y="value",
        title="NAND (SSD) Price per GB — 2023 - 2026",
        labels={"value": "Price (USD/GB)", "date": "Date"},
    )

    p2_ssd_graph.add_vrect(
        x0="2023-09-01",
        x1="2026-05-01",
        fillcolor="red",
        opacity=0.2,
        line_width=1,
        annotation_text="SSD Surge (+200%)",
        annotation_position="top left",
    )

    p2_ssd_graph.update_xaxes(range=["2017-01-01", "2026-12-01"])

    # Added to emphasise the price increase, before this, plotly made it look like a smaller increase since the axis wasnt scaled to be comparative 
    p2_ssd_graph.update_yaxes(range=[0, 0.14])

    return p2_ssd_graph, nand_filter