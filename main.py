import streamlit as sl

# page config needs to be before any other streamlit reference so I put it straight after its import
sl.set_page_config(page_title="Memory Prices")
sl.title("Memory Price History (Dashboard)")
sl.markdown("""
The price of a lot of computer-related components have surged significantly throughout the last few years.
This dashboard shows a preview of the price history (and change) of memory, sourced from a number of reliable sources.
""")

# Import tabs from files for code readability enhancement
from tabs.past import page_info as pipa
from tabs.future import page_info as pifu
from tabs.present import page_info as pipr
from tabs.ethics import page_info as pie
from tabs.references import page_info as pir

from config import phones, scenario

from graphs import (
    overview_graph_table,
    phone_graphing,
    rolling_3ma_drawing,
    making_price_projection,
    ssd_graphing,
)


# references/funcs from other files
phone_price_graph = phone_graphing(phones)
_3ma_future_graph = rolling_3ma_drawing()
projection_future_graph, slope, r2 = making_price_projection()
p2_ssd_graph, nand_filter = ssd_graphing()



tab_overview, tab_q1, tab_q2, tab_q3, tab_ethics, tab_references = sl.tabs([
    "Overview",
    "The past",
    "The present",
    "The future",
    "Ethics and legality",
    "References"
])



with tab_overview:
    sl.header("Overview")
    sl.markdown(scenario, unsafe_allow_html=True)
    
    original_memory_graph, _ = overview_graph_table()
    sl.caption(
        ":material/info: Data cleaning",
        help="- Excluded overlapping series\n- Removed HBM's percent share in price column\n- Converted date to a datetime object and sorted using date (by default)",
    )




# pages/tabs
with tab_q1:
    pipa(tab_q1, sl, original_memory_graph)


with tab_q2:
    pipr(sl, p2_ssd_graph, phone_price_graph, nand_filter)
    

with tab_q3:
    pifu(sl, _3ma_future_graph, projection_future_graph, slope, r2)


with tab_ethics:
    pie()


with tab_references:
    pir()

