import pandas as pd
import streamlit as sl




@sl.cache_data
def datasets_caching():
    mem1 = pd.read_csv("Datasets/memory-1.csv")

    phones = pd.read_csv(
        "Datasets/phones-1.csv",
        usecols=["Name", "Price", "Released", "General_Device", "Memory_RAM"],
    )
    return mem1, phones

mem1, phones = datasets_caching()

dont_use = ["DDR3 (Keepa)", "DDR4 (Keepa)", "DDR5 (Keepa)"]















scenario = """Scenario:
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

"""