import streamlit as sl



def page_info():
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





    with sl.expander("Phone Dataset"):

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