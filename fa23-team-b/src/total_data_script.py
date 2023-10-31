import numpy as np
import pandas as pd

# List of file names
file_names = ['../data/2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018.csv', '../data/2019, 2020, 2021, 2022, 2023.csv']

# Read the data from the CSV files into a list of DataFrames to be combined and filter the first row of all of the files except the first one
data_list = []

for file in file_names:
    data = pd.read_csv(file,low_memory=False)
    data_list.append(data)

# Concatenate the DataFrames
data_total = pd.concat(data_list, ignore_index=True)

# Save the concatenated data to a new CSV file
data_total.to_csv('../data/all_years.csv', index=False)
