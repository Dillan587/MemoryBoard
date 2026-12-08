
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



# Referencing the datasets
mem1 = pd.read_csv("Datasets/memory-1.csv")
# the phones dataset has a lot of columns, so im just getting the ones i need
phones = pd.read_csv(
    "Datasets/phones-1.csv",
    usecols=["Name", "Price", "Released", "General_Device", "Memory_RAM"],
)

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



dram_2026 = pre_fig_clean[(pre_fig_clean["category"] == "DRAM") & (pre_fig_clean["date"] >= "2026-01-01")].copy()
dram_2026["3 month average"] = dram_2026["value"].rolling(3).mean()


# gets prices 2022 - 2026
dram_recent = pre_fig_clean[(pre_fig_clean["category"] == "DRAM") & (pre_fig_clean["date"] >= "2022-01-01")].copy()

# Makes a trend line
x = np.arange(len(dram_recent))
slope, intercept = np.polyfit(x, dram_recent["value"], 1)
r2 = np.corrcoef(x, dram_recent["value"])[0, 1] ** 2

# Gets the months in the next 24 months (start of it)
dates_till_2028 = pd.date_range(start=dram_recent["date"].max(), periods=25, freq="MS")
#Continues the trend using a line to each month
future_x = np.arange(len(dram_recent) - 1, len(dram_recent) - 1 + len(dates_till_2028))
# Puts the lines together for prices on graph
prices_till_2028 = slope * future_x + intercept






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
    x1="2026-05-01",
    fillcolor="red",
    opacity=0.2,
    line_width=1,
    annotation_text="SSD Surge (+200%)",
    annotation_position="top left",
)

fig_ssd.update_xaxes(range=["2017-01-01", "2026-12-01"])

# Added to emphasise the price increase, before this, plotly made it look like a smaller increase since the axis wasnt scaled to be comparative 
fig_ssd.update_yaxes(range=[0, 0.14])




fig_phones = px.line(
    phones_yearly,
    x="year",
    y="price_usd",
    markers=True,
    title="Median Smartphone Price",
    labels={"year": "Release Year", "price_usd": "Median Price (converted to USD)"},
)



# q3
fig_2026 = px.line(
    dram_2026,
    x="date",
    y=["value", "3 month average"],
    markers=True,
    title="DRAM price per GB (2026)",
    labels={"value": "Price (USD/GB)", "date": "Date", "variable": "Line"},
)
fig_2026.update_yaxes(title_text="Price (USD/GB)")

# Show general average
avg_2026 = dram_2026["value"].mean()

fig_2026.add_hline(
    y=avg_2026,
    line_dash="dash",
    line_color="orange",
    annotation_text=f"2026 avg: ${avg_2026:.2f}/GB",
)



fig_project = px.line(
    dram_recent, x="date", y="value",
    title="DRAM Price (2022 - 2026) to 2028",
    labels={"date": "Date", "value": "Price (USD/GB)"},
)

# use scatter for prediction so its obvious its the projection
fig_project.add_scatter(
    x=dates_till_2028, y=prices_till_2028,
    mode="lines", name="Expected: ",
    line=dict(dash="dash", color="orange"),
)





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
    
    graph_table_memory_prices_container()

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
        sl.text("""While data from that long ago may be scarce, reliable data shows us that from the very beginning (1957 - 1965), memory prices were beyond the $400,000,000,000 per 1 Gigabyte mark.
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
However, from 2023 to 2026, the price began to increase massively. From September 2023 (at a cost of ${low_price:.3f} per GB) to May 2026 (at a cost of ${rising_price:.3f} per GB), this shows a {percent_it_increased_by:.1f}% increase in price.<br>
While this may be seen as a typical price increase, or simply that there may have been a surplus of SSDs in 2023 (due to the fact it SSDs had a record level low price), the data shows the consistency of the price increase.<br>
The price prior had never rose by such a large amount while retaining that incline for such a long period of time.
""", unsafe_allow_html=True)
        
        sl.plotly_chart(fig_ssd, use_container_width=True, key="q2_ssd")


    elif sl.session_state.q2 == 1:
        sl.markdown("## Other computer components")
        sl.text("""""")
        sl.markdown("""From this graph, the data shows us that phones had a declining median price from 2017 to 2019, and then a massive incline in price from 2020 to 2026.<br>
The gradual incline to approximately 2021 wasn't random, nor was it due to the shortage of ram. In 2019-2021, ram wasn't in a massive shortage due to the fact Artificial intelligence was still gaining traction.<br>
[Covid-19](https://counterpointresearch.com/en/insights/global-smartphone-shipments-plummet-300mn) was the biggest reason for the price hike from $137 (2019) to $201 (2021), as the [pandemic caused a huge delay in the supply chain, less factory workers, less delivery opportunities and a higher phone demand.](https://www.latentview.com/business-analytics/how-covid-19-is-affecting-the-smartphone-industry/)<br>
Unfortunately, the price of phones continued to only rise after this, this time, due to the shortage of RAM, while the pandemic settled down, phone production returned to a semi-normal state, but the increase in data centers and need for AI from businesses caused a huge influx of ram purchasing.<br>
from 2021 to 2026, the price went from $202 to $325.<br>
This shows that phones were a prime example of other components/devices being affected by the RAM shortage.""", unsafe_allow_html=True)
        sl.plotly_chart(fig_phones, use_container_width=True, key="q2_phones")

        sl.markdown("""Phones were not the only component affected by the RAM shortage. Other components, such as graphics cards, laptops, and many more devices that rely on ram were affected in similar ways, for the same reasons.""")


    elif sl.session_state.q2 == 2:
        sl.markdown("## The conclusion")
        sl.markdown("""The RAM shortage, since inception has only benefited manufacturers of RAM. The shortage was caused by a demand for ram, [from companies that deal with AI](https://pcpartsuk.co.uk/blog/why-is-ram-so-expensive-right-now-2026-memory-shortage-explained.html).<br>
Regular consumers and startup/small businesses have been most affected by the shortage, and are stuck with abhorrent prices for RAM.<br><br>
The shortage of ram affecting not only ram but other devices is even more detrimental to the average consumer.
- [Students, unable to purchase laptops for school](https://www.pcmag.com/explainers/macbooks-latest-victim-memory-shortage-why-laptop-prices-rising-ram-crunch)
- [Schools unable to purchase laptops/desktops for students](https://www.theatlantic.com/technology/2026/10/chromebook-schools-memory-shortage/689015/)
- [Businesses unable to enhance their technology to keep up with competitors](https://wisetechysolutions.com/blog/memory-shortage-2025-small-business-guide)
- [Gamers unable to purchase computers](https://www.msi.com/blog/memory-shortage-2025-2026-causes-impact-and-how-to-build-a-PC)
- [Average people unable to purchase phones, laptops or any other device that they rely on daily](https://www.androidauthority.com/idc-report-smartphone-pc-shipments-2027-ram-crisis-3742430/)
""", unsafe_allow_html=True)

        sl.markdown("""The RAM shortage has been detrimental to many. RAM manufacturers prioritising AI companies, while making sense from a business standpoint, has caused massive issues for many other fields of study and the average consumer.<br>
It was announced in Q4 2025 that [Micron was shutting down Crucial](https://investors.micron.com/news/press-release/2025/Micron-Announces-Exit-from-Crucial-Consumer-Business-12-03-2025/default.aspx), their consumer brand for RAM. This was done to prioritise AI companies, leaving consumers with both less options for RAM, and less total production of RAM.
""", unsafe_allow_html=True)
    



############################################################################################################################################
###                                                                                                                                      ###
###                                                              Future                                                                  ###
###                                                                                                                                      ###
############################################################################################################################################


with tab_q3:
    sl.header("The future")
    if "q3" not in sl.session_state:
        sl.session_state.q3 = 0
    pages = 3
    ssq3 = sl.session_state.q3

    back, current, next_ = sl.columns([1, 1, 1])

    with back:
        if sl.button("← Back", disabled=(sl.session_state.q3 == 0), key="q3_back"):
            sl.session_state.q3 -= 1
            sl.rerun()

    with current:
        sl.caption(f"Page {sl.session_state.q3 + 1} of {pages}")

    with next_:
        if sl.button("Next →", disabled=(sl.session_state.q3 == pages - 1), key="q3_next"):
            sl.session_state.q3 += 1
            sl.rerun()

    with sl.container(border=True):
        sl.write('**"Based on historical data, is there any pattern or indication of how long the average price inflation was, and does any data indicate an end to the current price hikes?"**')

    if sl.session_state.q3 == 0:
        sl.markdown("## Expectations for the future")
        sl.markdown("""What does the future look like in a world of rising RAM prices and innevitable AI expansions?<br>
In march 2026, Google published a blog detailing new algorithms that allow for massively reduced RAM usage while maintaining performance. [TurboQuant](https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/) is one of the biggest wins that consumers have had in years.<br>
While this may be a small adjustment though, it shows that companies know of the issues that consumers are facing, and are working towards a world where RAM won't be as big of a problem. Optimisation like this is continuing daily, another example being the [Jetson Orin Nano](https://www.jetson-ai-lab.com/tutorials/ram-optimization/), which reduces the unnessasary features of a desktop such as the desktop GUI, in place for more RAM potential.<br>
<br>
There are many estimates of when the RAM shortage will end:
- [Tom's Hardware](https://www.tomshardware.com/pc-components/dram/memory-shortage-could-ease-years-earlier-than-ram-makers-claim-trendforce-says-ram-pricing-will-stabilize-in-2027-and-drop-in-2028) - 2027-2028
- [Windows Latest](https://www.windowslatest.com/2026/11/30/ram-prices-could-be-cut-in-half-in-2028-and-even-hit-pre-ai-pricing-analysts-say-but-micron-and-sk-hynix-warn-the-shortage-isnt-ending/) - 2028+
- [SK Hynix (through TechRadar)](https://www.techradar.com/computing/memory/supply-shortage-to-persist-through-2030-memory-crisis-could-last-until-2030-warns-sk-hynix-and-it-predicts-robots-are-coming-to-eat-your-ram-after-that) - 2030+
<br>
All detailing points such as new factories being built, the introduction of Chinese manufacturers, optimised ram production, and much more.<br>
However, the TechRadar article also details points that SK Hynix pointed out, that insist that the shortage may persist after 2030 due to other factors such as the increase in robotics.

""", unsafe_allow_html=True)

    if sl.session_state.q3 == 1:
        sl.markdown("## Data-backed evidence of the future")
        sl.markdown("""The data from the Stanford graph shows a visual fluctuation of the RAM pricing in 2026, this is due to the fact that the data is collecting the cheapest data it sees.<br>
Adjusting it to an average price looks like this:<br>

        """, unsafe_allow_html=True)
        sl.plotly_chart(fig_2026, use_container_width=True, key="q3_dram")
        sl.markdown("""This graph, while looking moderately optimistic due to the constant dropping and rising in price, isn't showing that ram prices are flatlining, but quite the opposite.<br>
During 2026, the data shows us that DDR3 sticks were being sold out, causing a [rise in DDR3](https://tech.yahoo.com/computing/articles/2026-ddr3-ram-over-decade-175922902.html) too, as consumers are unable to buy DDR5 and DDR4 due to lack of production, the older DDR3 sticks are being bought up, causing what looks like a general RAM fluctution.<br>
So, what is the data showing us? The data shows that ram prices are still rising, and will continue to rise. 
        
        """, unsafe_allow_html=True)
        sl.plotly_chart(fig_project, use_container_width=True, key="q3_projection")
        sl.markdown("""So, why does the line fluctuate before the prediction but after NOV 2025? will the data continue fluctuating through 2028? is the prediction accurate?<br>
The prediction is merely that, a prediction, there can be any number of predictions, as shown in the expectation for the future section, does that mean this prediction is wrong? Not necessarily.<br>
The prediction continues the trend from the data collected over a long period of time, so while it may not be perfect, it may be the most accurate prediction as of now.<br>
The data after november 2025 fluctuated due to, as aforementioned, the selling of DDR3 sticks, but also due to the also aforementioned Google TurboQuant, and a number of other AI advancements. Any number of factors can affect any estimate anybody makes, more optimisations may make the price decrease, while a whole company filing bankruptcy may also improve RAM prices, an AI breakthrough or massive investment may cause a massive increase in ram prices.<br>
While nobody can predict the future, nor what will happen tomorrow, let alone throughout the next 2 years, the data shows us that RAM prices, will continue to increase in price at a steady pace unless change is made.<br>

        
        """, unsafe_allow_html=True)
        ts, mf = sl.columns(2)
        ts.metric("Trend Slope", f"+${slope:.3f}/GB per month")
        mf.metric("Model Fit (R²)", f"{r2:.2f} ({r2*100:.1f}%)")
        sl.markdown(f"""The prediction shown in the graph, while not perfect, shows about 23.5% of the variance from the data, this isn't great, but is good enough for a prediction due to the fact that the current volatility of RAM makes most data fluctuate (as shown in the graph).<br>
The trend slope shows us that, every month, while possibly still fluctuating, the ram price is expected to rise by ${slope:.3f} per GB, following the trend of previous data.
        
        """, unsafe_allow_html=True)


    if sl.session_state.q3 == 2:
        sl.markdown("## The conclusion")
        sl.markdown("""In conclusion,<br>
The data shows us that RAM prices are expected to continue rising, the end to it? Nobody can quite tell. RAM price data, while important, cannot predict uncertainty such as breakthroughs, optimisations or any other unforeseen events.<br>
What the data did show, is the probable baseline that ram prices may rise to, as well as its corresponding monthly increase.<br><br>
There are many estimates of when the shortage will end, most seemingly being between 2027 to 2030, optimistic estimates hoping that the shortage will gradually ease in 2027, while the inverse estimating the shortage may not even end through 2030 due to other impacts that may not be just artificial intelligence.

        
        """, unsafe_allow_html=True)

with tab_ethics:
    sl.header("Legal, ethical and equality")
    sl.text("This section will cover the legal, ethical and equality parts of this project. It convers all aspects of the project itself, the topic of the project and the data used in the project.")
    sl.markdown("## Data")
    sl.markdown("""Initially, 2 datasets were going to be used to check the prices of memory. However, one of them scraped data from [PC Part Picker](https://pcpartpicker.com/), which is against their [terms of service](https://pcpartpicker.com/terms-of-service/).<br>
That dataset was subsequently removed and not used. The dataset that was used (for memory) was sourced from [Stanford University](https://dam.stanford.edu/memory-prices.html)<br>
The use of the Stanford dataset is completely legal, ethical and in line with the [Copyright, Designs and Patents Act 1988, Section 29 and 29A legislation](https://www.legislation.gov.uk/ukpga/1988/48/section/29A).
    """, unsafe_allow_html=True)
    with sl.expander("Standford"):
        sl.subheader("Terms of use")
        sl.markdown(f"""```
In consideration for your agreement to the terms and conditions contained here, 
Stanford grants you a personal, non-exclusive, non-transferable license to access and use the Sites. 
User may download material from the Sites only for User’s own personal, non-commercial use. User may not otherwise copy, reproduce, retransmit, distribute, publish, commercially exploit or otherwise transfer any material. 
The burden of determining that use of any information, software or any other content on the Site is permissible rests with User.
```
Quoted from [Stanford University Terms of Service](https://www.stanford.edu/terms) - "Permission to Use Materials"
        """)
        sl.subheader("Data Source Legality")
        sl.markdown(f"""
Stanford University lists their sources, reliability and tracking details on their website. All quoted below.
```
Deep history (1957–2024): the McCallum memory-price dataset (jcmit.net, via the Internet Archive). Mid-2024 onward: the cheapest new consumer DIMM each month from Keepa (Amazon retail price history), refreshed monthly.
```
```
2016 onward: the cheapest consumer NVMe SSD each month from Keepa (Amazon retail price history), refreshed monthly; SATA and enterprise/datacenter drives are excluded, and per-drive posting glitches are filtered (see caveats). 2010–2016: four approximate pre-NVMe anchor points (no McCallum-equivalent flash dataset exists).
```
```
1956–2024: the McCallum disk-price dataset (jcmit.net, via the Internet Archive; floppy entries and one RAID-array system, priced 4–6× above single drives of the same months, excluded). After mid-2024: the cheapest new consumer drive sold by Amazon itself each month, from Keepa — Seagate BarraCuda/IronWolf/SkyHawk, WD Blue/Red/Purple and Toshiba P300/N300/X300 only. Renewed, recertified, refurbished, used and server-pull listings, enterprise drives, relabelled ex-enterprise drives and multi-packs are excluded (see caveats).
```
```
Epoch AI (CC-BY): a modeled estimate, production-volume-weighted across the four largest accelerator designers (Nvidia, AMD, Google, Amazon); aggregate only, no per-company split.
```
```
Industry-analyst estimates — TrendForce and SemiAnalysis (HBM has no public spot market); bandwidth from JEDEC/Rambus. Observed periods only; no forward projections.
```
""")

    with sl.expander("Phone Dataset"):#
        sl.subheader("Data collection sourcing")
        sl.markdown(f"""The phone dataset was sourced from [Kaggle](https://www.kaggle.com/datasets/utsh0dey/global-mobile-phone-specifications-and-prices)
The dataset was sourced and collected using the methods quoted below
```
This dataset was compiled by aggregating publicly available information from major global e-commerce platforms, retail websites, and mobile specification databases. 
The data represents a comprehensive snapshot of commercial mobile device specifications and pricing as publicly listed online in August 2026.
```
```
The data was programmatically extracted using a custom, multi-threaded Python architecture leveraging BeautifulSoup4 and the Requests library. 
Following extraction, the raw HTML tables were heavily sanitized to remove irregular Unicode line terminators and invisible characters. 
Nested and irregular specifications were structurally flattened into a unified schema to guarantee tabular integrity and prevent data overlap before being exported to CSV.
```
""")
        sl.subheader("Licensing and terms of use")
        sl.markdown("""The dataset is licensed under the [MIT License](https://www.mit.edu/~amini/LICENSE.md)
```
# Released under MIT License

Copyright (c) 2013 Mark Otto.

Copyright (c) 2017 Andrew Fong.

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
```
While the dataset is licensed under the MIT license, the dataset shows that the data was collected from [mobiledokan](https://www.mobiledokan.co/).<br>
Mobiledokan has no clear rules of data scraping, leaving the datasets ethical and legal method of collection in question. Following this discovery, I ensured no personal data was amongst the data, and decided to use the dataset, verifying its accuracy through personally checking accuracy with the linked site, as well as other sources such as [GSMArena](https://www.gsmarena.com/) and [Counterpoint Research](https://www.counterpointresearch.com/).<br>
""", unsafe_allow_html=True)
    
    with sl.expander("Memory Equality"):
        sl.subheader("Memory Pricing Equality")
        sl.markdown("""The pricing of memory has shown to become exponentially more expensive as time goes on, the data shows this and that it will continue to rise.<br>
The present tab shows articles that detail the inequality of this shortage. Students, gamers, smaller companies, startups, schools and even the average personal, all struggling or unable to purchase devices due to the price, while AI companies, and bigger companies getting preferential treatment, shown through Micron shutting down Cruicial.<br>
The inequality stems from the RAM price increase, but its not just the price increases that make this entire situation unfair, but the manufacturing companies prioritising AI companies, while everyone else is left struggling to find any relatively acceptable deal.<br>
""", unsafe_allow_html=True)


    with sl.expander("Uk Legality"):
        sl.subheader("GDPR and Data Protection")
        sl.markdown("""The [Data Protection Legislation](https://www.gov.uk/data-protection), and [General Data Protection Regulation](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/) was followed in line with its requirements:
```
Anyone responsible for using personal data must make sure the information is:

used fairly, lawfully and transparently
used for specified, explicit purposes
used in a way that is adequate, relevant and limited to only what is necessary
accurate and, where necessary, kept up to date
kept for no longer than is necessary
handled in a way that ensures appropriate security, including protection against unlawful or unauthorised processing, access, loss, destruction or damage
```
and 
```
Your rights
Under the legislation, you have rights in relation to your personal data, with some exceptions. These include the right to:

be informed about how your data is being used
access personal data
have incorrect data updated
have data erased
stop or restrict the processing of your data
data portability (allowing you to get and reuse your data for different services)
object to how your data is processed in certain circumstances
You also have rights when an organisation is using your personal data for:

automated decision-making processes (without human involvement)
profiling, for example to predict your behaviour or interests
```
The lack of personal data used means that this legislation was not applicable. The datasets used consisted of public information in regards to technology and market trends rather than personal information.

        """, unsafe_allow_html=True)

        
    with sl.expander("Equality, diversity, representation and bias"):
        sl.subheader("Datasets")
        sl.markdown("""**Differing Sources**<br>
Both datasets used were sourced from differing locations around the world.<br>
**Stanford Dataset** - Sourced from mostly the United States of America<br>
**Kaggle Dataset** - Sourced from a Bangladeshi phone website<br><br>

Due to the datasets using differing currencies, I chose to convert the Kaggle dataset to USD, this is because of a few reasons, such as:<br>
1. The Stanford dataset was already in USD<br>
2. USD is the most prevalent currency in the world, often used as the standard for international trade<br>
3. USD remains less volatile than others<br>
As such, the conversion was done using the to-date rate.<br>


**United States Bias**
The memory dataset was sourced using the cheapest consumer memory on the US [Amazon](https://www.amazon.com/) site.<br>
This creates a bias as the data does not represent the global market. Countries and regions such as the UK have VAT, import taxes and other factors that could change the price of the memory.<br>
This however does not mean the data was inaccurate, the data used was used in a way to show trends, predict and simply explain with, therefore, the real-world prices per location are not important to this project.<br>


**Website Accessiblity**
The website was created using [Streamlit](https://streamlit.io/), which is a great free and open source framework, providing lots of accessibility features, such as screen reader support.<br>
Additionally, the website provided options along with its memory graph, allowing users to see the data using either a table or graph format.
Bold, legible text & simple design was used to ensure that the users with visual impairments could also read the text.
        """, unsafe_allow_html=True)


with tab_references:
    sl.header("References")
    sl.markdown("""This page contains all of the references, media, information and data used in this project.
While it does include all data mentioned, and any evidence of any claim made, I have also included sources of information around the project itself such as tools I used to create the website, as well as datasets, other articles similar to this project (i.e. other articles about shortage timeline expectations) and much more.
The references use APA 7th edition, and were compiled using [MyBib](https://www.mybib.com/).
    
""", unsafe_allow_html=True)
    sl.subheader("Datasets")
    sl.markdown("""```
Dey, U. (2026, August 23). Global mobile phone specifications & prices. Kaggledatasets. https://www.kaggle.com/datasets/utsh0dey/global-mobile-phone-specifications-and-prices
Shim, D. (2024). Memory prices. Stanford DAM. https://dam.stanford.edu/memory-prices.html
```    """, unsafe_allow_html=True)
    sl.subheader("Evidence-based articles")
    sl.markdown("""**Memory itself**
```
Hunt, C. (2026, June 17). It’s 2026, DDR3 RAM is over a decade old, and the prices are still bizarrely high. Yahoo Tech. https://www.windowscentral.com/hardware/windows-11-ddr3-ram-prices-2026
J.P. Morgan. (2026). The AI-Driven memory shortage: DRAM prices, inflation and market risks. J.P. Morgan. Jpmorgan.Com. https://www.jpmorgan.com/insights/global-research/artificial-intelligence/dram-memory-shortage-from-ai
Micron. (2025, December 3). Micron announces exit from crucial consumer business. Micron. https://investors.micron.com/news/press-release/2025/Micron-Announces-Exit-from-Crucial-Consumer-Business-12-03-2025/default.aspx
PcPartsUK Technical Team. (2026, August 17). Why is RAM so expensive right now? The 2026 memory shortage explained. English. https://pcpartsuk.co.uk/blog/why-is-ram-so-expensive-right-now-2026-memory-shortage-explained.html
Wisetechy Solutions. (2025, December 20). The memory shortage in 2026: Why RAM prices keep rising and what your business should do. Wisetechy Solutions. https://wisetechysolutions.com/blog/memory-shortage-2025-small-business-guide
```

**Memory Optimisation**
```
Chitoku YATO. (n.d.). RAM optimization. Jetson AI Lab. Retrieved December 7, 2026, from https://www.jetson-ai-lab.com/tutorials/ram-optimization/
Zandieh, A. (2026). TurboQuant: Redefining AI efficiency with extreme compression. Research.Google. https://research.google/blog/turboquant-redefining-ai-efficiency-with-extreme-compression/
```


**External/Third-party Shortage Expectations**
```
Allan, D. (2026, October 28). “Supply shortage to persist through 2030.” memory crisis could last until 2030 warns SK hynix — And it predicts robots are coming to eat your RAM after that. TechRadar. https://www.techradar.com/computing/memory/supply-shortage-to-persist-through-2030-memory-crisis-could-last-until-2030-warns-sk-hynix-and-it-predicts-robots-are-coming-to-eat-your-ram-after-that
B, A. M. (2026, November 30). RAM prices could be cut in half in 2028 and even hit “pre-AI pricing,” analysts say, but Micron and SK Hynix warn the shortage isn’t ending. Windows Latest. https://www.windowslatest.com/2026/11/30/ram-prices-could-be-cut-in-half-in-2028-and-even-hit-pre-ai-pricing-analysts-say-but-micron-and-sk-hynix-warn-the-shortage-isnt-ending/
Morales, J. (2026, November 28). Memory shortage could ease years earlier than RAM makers claim — TrendForce says RAM pricing will stabilize in 2027 and drop in 2028. Tom’s Hardware. https://www.tomshardware.com/pc-components/dram/memory-shortage-could-ease-years-earlier-than-ram-makers-claim-trendforce-says-ram-pricing-will-stabilize-in-2027-and-drop-in-2028
```



**Phone and Laptop references & information sources**
```
Akshay Gangwar. (2026, December 3). New report says your next phone could be up to 30% more expensive in 2027. Android Authority. https://www.androidauthority.com/idc-report-smartphone-pc-shipments-2027-ram-crisis-3742430/
Counterpoint Research. (2020, May). Global smartphone shipments plummet below 300Mn. Counterpoint Research. https://counterpointresearch.com/en/insights/global-smartphone-shipments-plummet-300mn
Feng, V. (2026, October 15). The memory shortage comes for schools. theatlantic. The Atlantic. https://www.theatlantic.com/technology/2026/10/chromebook-schools-memory-shortage/689015/
Gerken, T. (2026, January 2). Why everything from your phone to your PC may get pricier in 2026. BBC News. https://www.bbc.co.uk/news/articles/c1dzdndzlxqo
Gibbs, S. (2026, May 6). ‘RAMageddon’: Is the era of cheap phones and laptops over? The Guardian. https://www.theguardian.com/business/2026/may/06/ramageddon-cheap-phones-laptops-macbooks-ps5s-ai-chips
Team LatentView. (2021, February 8). How COVID-19 is affecting the smartphone industry. LatentView Analytics. https://www.latentview.com/business-analytics/how-covid-19-is-affecting-the-smartphone-industry/
Westover, B. (2026, June 26). MacBooks are the latest victim of the memory shortage. Here’s why laptop prices keep rising. PCMag. Pcmag. https://www.pcmag.com/explainers/macbooks-latest-victim-memory-shortage-why-laptop-prices-rising-ram-crunch
```




**Other Devices & Components**
```
fb02lenco. (2026, October 29). DRAM less SSD vs DRAM SSD_ what HMB changes and when it fits. Digieraglobal. https://www.digieraglobal.com/blogs/news/dram-less-ssd
Tyson, M. R. (2025). Memory shortage 2025–2026: Causes, impact, and how to build a PC. MSI. Msi.Com. https://www.msi.com/blog/memory-shortage-2025-2026-causes-impact-and-how-to-build-a-PC
```



**Documentation & Educative articles**
```
Cuemath. (n.d.). Y = MX + b - what is meaning of y = MX + b, how to find slope and Y-intercept. Cuemath. Retrieved December 7, 2026, from https://www.cuemath.com/geometry/y-mx-b/
Europa. (2023). Trend lines. Europa.Eu. https://data.europa.eu/apps/data-visualisation-guide/trend-lines
Kosourova, E. (2025, May 14). R-squared explained: How well does your regression model fit? DataCamp. Datacamp.Com. https://www.datacamp.com/tutorial/r-squared
Mester, T. (2020, February 20). Linear regression in python using numpy + polyfit (with code base). Data36. https://data36.com/linear-regression-in-python-numpy-polyfit/
Numpy. (2024). NumPy. Numpy.Org. https://numpy.org/
Streamlit. (2024). Fundamental concepts - streamlit docs. Streamlit.Io. https://docs.streamlit.io/get-started/fundamentals
``` 
    """, unsafe_allow_html=True)

    sl.subheader("Artificial Intelligence")
    sl.markdown("""I used Generative AI to: 
- Autocomplete lines of code such as basic human text or repetetive lines of code
- Brainstorm ideas such as topics I might be able to add
- Proof-read the project to ensure accuracy and assignment-based viability
- Help me finding websites and sources of information for topics I wrote about
- Understand errors code may give

All work completed is my own.<br>
No code was copy and pasted from any AI tool (with the exception of Regular Expressions), any "code" generated was repetetive code that I had already written, or given in a guided way with full explaination, and written by me, using the appropriate documentation such as Streamlit Docs.<br>
Artificial intelligence was also used to assist with Regular Expressions as they are a complex topic which Google often fails to perfectly assist. Example:
`r"((?:19|20)\d{2})"`<br>
The autocomplete tool was Visual Studio Code's default AI tool, Github Copilot. The chatbot was not used once throughout the project, and I did not accept any answers for a majority of the time. Examples where I allowed autocomplete to assist would look like the following:<br>
```
sl.subheader("Best catfood")
sl.markdown('''Text
More Text
Even More Text
''')


sl.subheader("Why cats are great")
sl.markdown('''Different text
More Different Text
Even More Different Text
''')
```
In situations like this, the code is simply repeating, as such, I click the `Tab` key to autocomplete the next `sl.subheader` or `sl.markdown` line.

""", unsafe_allow_html=True)

