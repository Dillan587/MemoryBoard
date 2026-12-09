def page_info(sl, _3ma_future_graph, projection_future_graph, slope, r2):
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
        sl.plotly_chart(_3ma_future_graph, use_container_width=True, key="q3_dram")
        sl.caption(
                ":material/info: Data cleaning",
                help="- Continued from Overview graph\n- Filtered to only use DRAM from 2026 and beyond\n- Added a 3 month rolling average to smoothen ddr3 data",
            )
        sl.markdown("""This graph, while looking moderately optimistic due to the constant dropping and rising in price, isn't showing that ram prices are flatlining, but quite the opposite.<br>
During 2026, the data shows us that DDR3 sticks were being sold out, causing a [rise in DDR3](https://tech.yahoo.com/computing/articles/2026-ddr3-ram-over-decade-175922902.html) too, as consumers are unable to buy DDR5 and DDR4 due to lack of production, the older DDR3 sticks are being bought up, causing what looks like a general RAM fluctution.<br>
So, what is the data showing us? The data shows that ram prices are still rising, and will continue to rise. 
        
        """, unsafe_allow_html=True)
        sl.plotly_chart(projection_future_graph, use_container_width=True, key="q3_projection")
        sl.caption(
                        ":material/info: Data cleaning",
                        help="- Continued from Overview graph\n- Filtered to only use DRAM from 2022 and beyond (since using anything before might not represent the current market)\n- Indexed rows to fit linear regression (using 24 months, into late 2028, calculated R² and slope to predict future values)",
                    )
        sl.markdown("""So, why does the line fluctuate before the prediction but after NOV 2025? will the data continue fluctuating through 2028? is the prediction accurate?<br>
The prediction is merely that, a prediction, there can be any number of predictions, as shown in the expectation for the future section, does that mean this prediction is wrong? Not necessarily.<br>
The prediction continues the trend from the data collected over a long period of time, so while it may not be perfect, it may be the most accurate prediction as of now.<br>
The data after november 2025 fluctuated due to, as aforementioned, the selling of DDR3 sticks, but also due to the also aforementioned Google TurboQuant, and a number of other AI advancements. Any number of factors can affect any estimate anybody makes, more optimisations may make the price decrease, while a whole company filing bankruptcy may also improve RAM prices, an AI breakthrough or massive investment may cause a massive increase in ram prices.<br>
While nobody can predict the future, nor what will happen tomorrow, let alone throughout the next 2 years, the data shows us that RAM prices, will continue to increase in price at a steady pace unless change is made.<br>
Linear regression was the model I used for this prediction. Compared to other models such as polynomial regression or exponential regression, linear regression would be the best (tame) fit for the data,<br>
Linear regression is a simple model and shows a general trend using the price history, polynomial is much more complex, and would most likely become too unrealistic.<br>
Exponential regression might become too extreme due to the recent surges, the constant spikes and dips in the data might cause an overfit, while linear regression is simply meant as a steady baseline.

        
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