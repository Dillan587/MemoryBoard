import streamlit as sl




def page_info():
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