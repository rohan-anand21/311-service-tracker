import pandas as pd
import numpy as np
import geopandas as gpd
import folium
from folium.plugins import HeatMap

# Load the CSV data
data_path = '../data/311/2023.csv'
df = pd.read_csv(data_path, parse_dates=['open_dt', 'closed_dt'], low_memory=False)

# Clean data 
df = df[df['closed_dt'].notna()]
df = df[df['open_dt'].notna()]

# Calculate closure time in days for each request
df['closure_time'] = (df['closed_dt'] - df['open_dt']).dt.days

# Identify the top 10 most common reasons for service requests
request_reasons = df['reason'].value_counts().head(10)

print(request_reasons)

# Filter dataframe for top 10 reasons
df = df[df['reason'].isin(request_reasons.index)]

# Calculate average closure time for each neighborhood
closure_times = df.groupby('neighborhood')['closure_time'].mean().reset_index()

# Load the GeoJSON data for Boston neighborhoods
geo_data = gpd.read_file('/Users/markmaci/Projects/CS506/ds-boston-311-tracker/fa23-team-b/data/geojson/Boston_Neighborhood_Boundaries_Approximated_by_2020_Census_Tracts.geojson')

# Merge geo_data with closure_times based on neighborhood
merged = geo_data.merge(closure_times, on='neighborhood')

# Create the folium map centered around Boston
m = folium.Map(location=[42.3601, -71.0589], zoom_start=12)

# Add a base map for context
folium.TileLayer('cartodb positron').add_to(m)

# Create a choropleth layer
folium.Choropleth(
    geo_data=merged.__geo_interface__,
    name='choropleth',
    data=closure_times,
    columns=['neighborhood', 'closure_time'],
    key_on='feature.properties.neighborhood',
    fill_color='YlGnBu',
    fill_opacity=0.7,
    line_opacity=0.2,
    legend_name='Average Closure Time (days)'
).add_to(m)

# Add layer controls
folium.LayerControl().add_to(m)

# Display the map
m.save("boston_choropleth.html")
