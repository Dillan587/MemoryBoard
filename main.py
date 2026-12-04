"""
Streamlit - Added to create dashboard
Plotly - Added to assist with making graphs and charts easier to add, control and change
Pandas - Added for data analysis + changing
"""
import streamlit as sl
import plotly.express as px
import pandas as pd
import copy



# Referencing the datasets
mem1 = pd.read_csv("Datasets/memory-1.csv")
mem2 = pd.read_csv("Datasets/memory-2.csv")

############################################################################################################################################
###                                                                                                                                      ###
###                                                    Configuring the page itself                                                       ###
###                                                                                                                                      ###
############################################################################################################################################

sl.set_page_config(page_title="Memory Prices")


sl.title("Memory Price History (Dashboard)")
sl.markdown("""
The price of a lot of computer-related components have surged significantly throughout the last few years.
This dashboard shows a preview of the price history (and change) of memory, sourced from a number of reliable sources.
""")






############################################################################################################################################
###                                                                                                                                      ###
###                              Getting, creating, formatting and cleaning the data fopr the graphs + tables                            ###
###                                                                                                                                      ###
############################################################################################################################################




# Had to be added since HBM had a different metric than the others (HBM showed percent share rather than usd per gb), which made the graph look like it had a squiggly line.
mem1_prices = mem1[mem1["metric"] == "usd_per_gb"].copy()

# Not using DDR3-5 as theyre newer, while the remaining series' leads on from 1960 which gives a better representation of older and newer prices, instead of a squiggly line.
dont_use = ["DDR3 (Keepa)", "DDR4 (Keepa)", "DDR5 (Keepa)"]
pre_fig_clean = mem1_prices[~mem1_prices["series"].isin(dont_use)].copy()


# Sorts by date (default)
pre_fig_clean["date"] = pd.to_datetime(pre_fig_clean["date"])
pre_fig_clean = pre_fig_clean.sort_values("date")





############################################################################################################################################
###                                                                                                                                      ###
###                                                      Drawing the graphs                                                              ###
###                                                                                                                                      ###
############################################################################################################################################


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




# Data for the ssd paragraph

nand_filter = pre_fig_clean[pre_fig_clean["category"] == "NAND"]

fig_ssd = px.line(
    nand_filter,
    x="date",
    y="value",
    title="NAND (SSD) Price per GB — 2023 - 2026",
    labels={"value": "Price (USD/GB)", "date": "Date"},
)

fig_ssd.add_vrect(
    x0="2023-09-01",
    x1="2026-10-01",
    fillcolor="red",
    opacity=0.2,
    line_width=1,
    annotation_text="SSD Surge (+200%)",
    annotation_position="top left",
)

fig_ssd.update_xaxes(range=["2017-01-01", "2026-12-01"])

# Added to emphasise the price increase, before this, plotly made it look like a smaller increase since the axis wasnt scaled to be comparative 
fig_ssd.update_yaxes(range=[0, 0.14])




# To reduce confusion when coding, I put this code into a function to keep the tab overview creation cleaner
def graph_table_memory_prices_container():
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







############################################################################################################################################
###                                                                                                                                      ###
###                Creating tabs (easier to manage, and simpler to make than whole new pages or a sidebar/navbar)                        ###
###                                                                                                                                      ###
############################################################################################################################################



# Creates the tabs
tab_overview, tab_q1, tab_q2, tab_q3, tab_ethics = sl.tabs([
    "Overview",
    "The past",
    "The present",
    "The future",
    "Ethics and legality",
])


# References tabs and builds inside of them

with tab_overview:
    sl.header("Overview")
    graph_table_memory_prices_container()

@sl.dialog("Why is rising costs an issue, and who for?")
def evidence_of_interest():
    sl.markdown("#### Rising costs affects everyday users, businesses and the economy in general.")
    sl.write("Why is rising costs an issue:")
    sl.markdown("""
    - **[Android Authority Report](https://www.androidauthority.com/idc-report-smartphone-pc-shipments-2027-ram-crisis-3742430/)** — Android Authority reports on the possible 30% phone price increase
    - **[JP Morgan Global Research](https://www.jpmorgan.com/insights/global-research/artificial-intelligence/dram-memory-shortage-from-ai)** — JP Morgan Global Research explores the effects of memory price increases.
    """)



#if sl.button("Why is this topic important? →", type="secondary"):
#    evidence_of_interest()



############################################################################################################################################
###                                                                                                                                      ###
###                                                                PAST                                                                  ###
###                                                                                                                                      ###
############################################################################################################################################
with tab_q1:
    sl.header("The past")


    if "q1" not in sl.session_state:
        sl.session_state.q1 = 0

    pages = 3
    ssq1 = sl.session_state.q1




    back, current, next_ = sl.columns([1, 1, 1])

    with back:
        if sl.button("← Back", disabled=(sl.session_state.q1 == 0)):
            sl.session_state.q1 -= 1
            sl.rerun()

    with current:
        sl.caption(f"Page {sl.session_state.q1 + 1} of {pages}")

    with next_:
        if sl.button("Next →", disabled=(sl.session_state.q1 == pages - 1)):
            sl.session_state.q1 += 1
            sl.rerun()

    with sl.container(border=True):
        sl.write('**"How drastically have memory prices surged in the past? If there were surges, how long did they last?"**')


    # content
    if sl.session_state.q1 == 0:
        sl.markdown("## The start")
        sl.text("""While data from that long ago may be scarce, reliable data shows us that from the very beginning (1957 - 1965), memory prices were beyond the $1,000,000,000,000 per 1 Gigabyte mark.
Back then, the price of memory was reasonable as the technology was new, the market was small, and there was essentially no machine powerful enough to leverage such large amounts of memory.""")

        fig_data_for_q1 = copy.deepcopy(fig)
        fig_data_for_q1.add_vrect(
            x0="1957-01-01",
            x1="1965-12-31",
            fillcolor="green",
            opacity=0.25,
            line_width=1,
            annotation_text="1957 - 1965",
            annotation_position="top right",
        )
        fig_data_for_q1.update_xaxes(range=["1955-01-01", "1975-01-01"])

        sl.plotly_chart(fig_data_for_q1, use_container_width=True, key="q1_data")

        sl.text("""This graph shows the price of both DRAM and HDD memory between 1957 to 1965, which, while looking mostly stagnant, shows a small decrease in price overtime, which is expected due to the expansion of technology.
        """)


    elif sl.session_state.q1 == 1:
        sl.markdown("## The lifetime")
        sl.text("""From 1957 to 2012, DRAM prices have been on a decline in price. Advancing technology provides a higher need for it, and furthermore enhances the ability to produce it.
While there were slight surges in price, such as in 1975, 1988, and 2004, these surges were mostly all short lived, and returned back to a price decline after a year, and sometimes even a few months.
This trend remains consistent for other types of memory, such as HDD, albeit having a much lower price in general.""")


    elif sl.session_state.q1 == 2:
        sl.markdown("## The conclusion")
        sl.text("""Memory has always been on a decline, apart from a few, short price surges.
The data shows us that memory prices tend to remain resilient to such events and tend to return back to declining in price after a short period of time.""")



############################################################################################################################################
###                                                                                                                                      ###
###                                                             Present                                                                  ###
###                                                                                                                                      ###
############################################################################################################################################


low_price = nand_filter.loc[nand_filter["date"] == "2023-09-01", "value"].iloc[0]
rising_price = nand_filter.loc[nand_filter["date"] == "2026-05-01", "value"].iloc[0]
percent_it_increased_by = ((rising_price - low_price) / low_price) * 100


with tab_q2:
    sl.header("The present")

    if "q2" not in sl.session_state:
        sl.session_state.q2 = 0

    pages = 3
    ssq2 = sl.session_state.q2

    back, current, next_ = sl.columns([1, 1, 1])

    with back:
        if sl.button("← Back", disabled=(sl.session_state.q2 == 0), key="q2_back"):
            sl.session_state.q2 -= 1
            sl.rerun()

    with current:
        sl.caption(f"Page {sl.session_state.q2 + 1} of {pages}")

    with next_:
        if sl.button("Next →", disabled=(sl.session_state.q2 == pages - 1), key="q2_next"):
            sl.session_state.q2 += 1
            sl.rerun()

    with sl.container(border=True):
        sl.write('**"Is the memory shortage and price increase affecting other types of storage or computer components, if so, which types and to what extent?"**')

    if sl.session_state.q2 == 0:
        sl.markdown("## Other types of storage")
        sl.markdown(f"""**Hard Disk Drives (HDDs)** - HDDs are typically never very similar to DRAM/RAM, as they're a completely different type of storage, a shortage of ram-related components may not affect HDDs as much. <br>
However, that being the case, HDDs are also rising slightly in price due to the influx of businesses needing more storage, such as for AI.

**Solid State Drives (SSDs)** - SSDs on the other hand are much more similar to RAM (when compared to HDDs), due to the fact they both use silicon wafers, and are often produced by the same manufacturers as RAM (such as SK Hynix, Samsung and Micron).<br>
Not only that, but SSDs tend to come accompanied with DRAM inside of them, used for caching data locations to improve performance, while small, a DRAM shortage will also impact SSDs in this way too.<br>
The data gathered by [Stanford University](https://dam.stanford.edu/memory-prices.html), shows us that from 2010 to 2023, SSD prices were declining almost entirely with miniscule surges in price. 
<br><br><br>
However, from 2023 to 2026, the price began to increase massively. From September 2023 (at a cost of ${low_price:.3f} per GB) to October 2026 (at a cost of ${rising_price:.3f} per GB), this shows a {percent_it_increased_by:.1f}% increase in price.<br>
While this may be seen as a typical price increase, or simply that there may have been a surplus of SSDs in 2023 (due to the fact it SSDs had a record level low price), the data shows the consistency of the price increase.<br>
The price prior had never rose by such a large amount while retaining that incline for such a long period of time.
""", unsafe_allow_html=True)
        
        sl.plotly_chart(fig_ssd, use_container_width=True, key="q2_ssd")


    elif sl.session_state.q2 == 1:
        sl.markdown("## The lifetime")
        sl.text(""" aa""")


    elif sl.session_state.q2 == 2:
        sl.markdown("## The conclusion")
        sl.text(""" """)
    



############################################################################################################################################
###                                                                                                                                      ###
###                                                              Future                                                                  ###
###                                                                                                                                      ###
############################################################################################################################################


with tab_q3:
    sl.header("The future")


with tab_ethics:
    sl.header("Legal, ethical and equality")

