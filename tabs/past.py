
import copy


def page_info(tab_q1, sl, fig):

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