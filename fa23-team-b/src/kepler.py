# Required Imports
import pandas as pd
import numpy as np
from keplergl import KeplerGl

# Load Data
data_path = '../data/311/2023.csv'
df = pd.read_csv(data_path, parse_dates=['open_dt', 'closed_dt'], low_memory=False)
df = df[df['closed_dt'].notna()]
df = df[df['open_dt'].notna()]

# Identify Top 5 Service Request Reasons
top_5_reasons = df['reason'].value_counts().head(5).index.tolist()

# Function to calculate percentiles for closure rate
def calculate_percentiles(grouped_data):
    return grouped_data.transform(lambda x: pd.qcut(x.rank(method='first'), q=10, labels=False, duplicates='drop'))

# Iterate through each reason and calculate percentiles
maps = []
for reason in top_5_reasons:
    reason_df = df[df['reason'] == reason].copy()  # Create a copy to avoid SettingWithCopyWarning
    reason_df.loc[:, 'closure_time'] = (reason_df['closed_dt'] - reason_df['open_dt']).dt.days
    
    # Calculate average closure rate for each geographic boundary
    boundaries = ['neighborhood', 'city_council_district', 'neighborhood_services_district', 'location_zipcode']
    percentiles_data = {}
    for boundary in boundaries:
        grouped_data = reason_df.groupby(boundary)['closure_time'].mean().reset_index()  # Convert to DataFrame
        percentiles_data[boundary] = calculate_percentiles(grouped_data)
    
    # Create map using Kepler.gl
    map_ = KeplerGl(height=600)
    for boundary, data in percentiles_data.items():
        map_.add_data(data=data, name=boundary)
    maps.append(map_)

maps[0]  # Display the map for the first reason. You can index into maps[] to view other reasons.
