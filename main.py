
# Streamlit - Added to create dashboard
# Plotly - Added to assist with making graphs and charts easier to add, control and change
# Pandas - Added for data analysis + changing
# Numpy - Easier math & graphing
# Copy - Enabled me to copy graphs so I didnt need to repeat code

import streamlit as sl
import plotly.express as px
import pandas as pd
import numpy as np
import copy



# Import pages from files for code readability enhancement
from pages.past import page_info as pipa
from pages.future import page_info as pifu
from pages.present import page_info as pipr
from pages.ethics import page_info as pie
from pages.references import page_info as pir

from config import mem1, phones
from graphs import (
    overview_graph_table,
    phone_graphing,
    rolling_3ma_drawing,
    making_price_projection,
    ssd_graphing,
)

phone_price_graph = phone_graphing(phones)
_3ma_future_graph = rolling_3ma_drawing()
projection_future_graph, slope, r2 = making_price_projection()
p2_ssd_graph, nand_filter = ssd_graphing()



# Configuring the page

sl.set_page_config(page_title="Memory Prices")
sl.title("Memory Price History (Dashboard)")
sl.markdown("""
The price of a lot of computer-related components have surged significantly throughout the last few years.
This dashboard shows a preview of the price history (and change) of memory, sourced from a number of reliable sources.
""")




# Creates the tabs
tab_overview, tab_q1, tab_q2, tab_q3, tab_ethics, tab_references = sl.tabs([
    "Overview",
    "The past",
    "The present",
    "The future",
    "Ethics and legality",
    "References"
])


# References tabs and builds inside of them

with tab_overview:
    sl.header("Overview")
    sl.markdown("""Scenario:
Memory prices are possibly the most imortant part of the modern technology world, in recent times, modules have become so expensive, even small businesses are struggling to keep up with the larger "tech-giants".
In the past, memory has been expensive, however, the price has not been as high as it is now for a long time.
This project aims to explore the past trends of memory prices, the current state and project a possible future price of memory.
While the prediction may not be perfect, the primary goal of the project is to ensure everyone has an understanding of the current prices of memory, understand its volitility, importance and gain a general understanding of its possible future.

## Objectives
This will be done by exploring the following questions:
- How drastically have memory prices surged in the past? If there were surges, how long did they last?
- Is the memory shortage and price increase affecting other types of storage or computer components, if so, which types and to what extent?
- Based on historical data, is there any pattern or indication of how long the average price inflation was, and does any data indicate an end to the current price hikes?

## Functional Requirements
- Clean Data - Data must be cleaned, filtered and readable.
- Graph Interactivity - The graphs must be interactable to ensure accuracy and ease of use.
- Toggles - Including toggling, users can see both raw and cleaned data, ensuring the data is presentable for any neccessary use.
- Accurate, factual and reliable data/references - There must be a references list to ensure accurate data and transparency.

## Non-Functional Requirements
- Acessibility - The dashboard must fully utilise Streamlits accessibility features, such as screen readers, keyboard navigation and more.
- Performance - The dashboard must remain fast, such as pre-loading data and graphs.
- Reproducability - The dashboard will remain open-source with all data and code provided.
- Legal and ethical compliance - The dashboard, data and code must remain within legal and ethical boundaries (by UK law).

## Criteria
The objectives will be accomplished by analysing, cleaning and projecting data. So, how will each objective be accomplished?
- How drastically have memory prices surged in the past? If there were surges, how long did they last?
1. Analyse historical data, clean the data and graph it out.
2. Elaborate on past trends, surges or declines, as well as their duration.

- Is the memory shortage and price increase affecting other types of storage or computer components, if so, which types and to what extent?
1. Analyse historical data, clean the data and graph it out.
2. Elaborate on different types of components and their similarity or relation to memory.
3. Elaborate on the effects of the memory shortage using data-backed evidence (graphs and references).
4. Show and explain who, what and how the shortage is affecting, such as students, businesses and schools.

- Based on historical data, is there any pattern or indication of how long the average price inflation was, and does any data indicate an end to the current price hikes?
1. Elaborate on the current situation of memory and anything that may be helping to improve its prices.
2. Show third party estimates.
3. Analyse recent-past data, clean it and graph it.
4. Project a future possible price of memory using the analysed data using a linear regression model.
5. Conclude the findings.

""", unsafe_allow_html=True)
    
    original_memory_graph, _ = overview_graph_table()

@sl.dialog("Why is rising costs an issue, and who for?")
def evidence_of_interest():
    sl.markdown("#### Rising costs affects everyday users, businesses and the economy in general.")
    sl.write("Why is rising costs an issue:")
    sl.markdown("""
    - **[Android Authority Report](https://www.androidauthority.com/idc-report-smartphone-pc-shipments-2027-ram-crisis-3742430/)** — Android Authority reports on the possible 30% phone price increase
    - **[JP Morgan Global Research](https://www.jpmorgan.com/insights/global-research/artificial-intelligence/dram-memory-shortage-from-ai)** — JP Morgan Global Research explores the effects of memory price increases.
    """)




############################################################################################################################################
###                                                                                                                                      ###
###                                                                Pages                                                                 ###
###                                                                                                                                      ###
############################################################################################################################################



# Past
with tab_q1:
    pipa(tab_q1, sl, original_memory_graph)






















































############################################################################################################################################
###                                                                                                                                      ###
###                                                             Present                                                                  ###
###                                                                                                                                      ###
############################################################################################################################################



with tab_q2:
    pipr(sl, p2_ssd_graph, phone_price_graph, nand_filter)
    

with tab_q3:
    pifu(sl, _3ma_future_graph, projection_future_graph, slope, r2)


with tab_ethics:
    pie()


with tab_references:
    pir()

