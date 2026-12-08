import pandas as pd




# Reading the datasets
mem1 = pd.read_csv("Datasets/memory-1.csv")

phones = pd.read_csv(
    "Datasets/phones-1.csv",
    usecols=["Name", "Price", "Released", "General_Device", "Memory_RAM"],
)


dont_use = ["DDR3 (Keepa)", "DDR4 (Keepa)", "DDR5 (Keepa)"]