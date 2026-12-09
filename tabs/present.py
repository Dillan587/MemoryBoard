def page_info(sl, ssd_present_graph, phone_present_graph, nand_filter):

    low_price = nand_filter.loc[nand_filter["date"] == "2023-09-01", "value"].iloc[0]
    rising_price = nand_filter.loc[nand_filter["date"] == "2026-05-01", "value"].iloc[0]
    percent_it_increased_by = ((rising_price - low_price) / low_price) * 100
    sl.header("The present")
    if "q2" not in sl.session_state:
        sl.session_state.q2 = 0

    pages = 3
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
        
        sl.plotly_chart(ssd_present_graph, use_container_width=True, key="q2_ssd")
        sl.caption(
                ":material/info: Data cleaning",
                help="- Same as Overview graph\n- Filtered to only see SSD rows\n- Axis scaling so it doesn't seem so insignificant\n- Calculated exact values from the data for perfect accuracy",
            )


    elif sl.session_state.q2 == 1:
        sl.markdown("## Other computer components")
        sl.text("""""")
        sl.markdown("""From this graph, the data shows us that phones had a declining median price from 2017 to 2019, and then a massive incline in price from 2020 to 2026.<br>
The gradual incline to approximately 2021 wasn't random, nor was it due to the shortage of ram. In 2019-2021, ram wasn't in a massive shortage due to the fact Artificial intelligence was still gaining traction.<br>
[Covid-19](https://counterpointresearch.com/en/insights/global-smartphone-shipments-plummet-300mn) was the biggest reason for the price hike from $137 (2019) to $201 (2021), as the [pandemic caused a huge delay in the supply chain, less factory workers, less delivery opportunities and a higher phone demand.](https://www.latentview.com/business-analytics/how-covid-19-is-affecting-the-smartphone-industry/)<br>
Unfortunately, the price of phones continued to only rise after this, this time, due to the shortage of RAM, while the pandemic settled down, phone production returned to a semi-normal state, but the increase in data centers and need for AI from businesses caused a huge influx of ram purchasing.<br>
from 2021 to 2026, the price went from $202 to $325.<br>
This shows that phones were a prime example of other components/devices being affected by the RAM shortage.""", unsafe_allow_html=True)
        sl.plotly_chart(phone_present_graph, use_container_width=True, key="q2_phones")
        sl.caption(
                ":material/info: Data cleaning",
                help="- Used usecols to select the required columns (instead of all 168)\n- Filtered out devices that arent phones\n- Extracted years using regex to avoid static extraction issues\n- Extracted price and converted to USD\n- Ignored missing values and less useful years\n- Calculated the median price per year so super expensive phones such as foldables didnt affect the budget phones (for example)\n\nNOTE: The prices may seem low, this is due to factors such as budget phones & a conversion of currency occuring, this doesn't affect anything. The graph and data is to show a general trend and general price increase/decrease, not to scientifically work with exact values.",
            )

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