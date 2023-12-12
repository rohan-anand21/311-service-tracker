import pandas as pd
import matplotlib.pyplot as plt

# Load the data from CSV files
filenames = ['1.csv', '2.csv', '3.csv', '4.csv', '5.csv', '6.csv', '7.csv', '8.csv', '9.csv']
dfs = [pd.read_csv(filename, on_bad_lines='warn', low_memory=False) for filename in filenames]
df = pd.concat(dfs, ignore_index=True)

df['open_dt'] = pd.to_datetime(df['open_dt'], errors='coerce')
df['closed_dt'] = pd.to_datetime(df['closed_dt'], errors='coerce')
df['Resolution Time'] = (df['closed_dt'] - df['open_dt']).dt.total_seconds() / 3600

df = df[df['Resolution Time'] >= 0].dropna(subset=['Resolution Time'])

avg_resolution_time_by_queue = df.groupby('queue')['Resolution Time'].mean().sort_values(ascending=False)

plt.figure(figsize=(14, 8))
avg_resolution_time_by_queue.head(20).plot(kind='bar', color='skyblue')
plt.title('Top 20 Queues by Average Resolution Time')
plt.ylabel('Average Resolution Time (hours)')
plt.xlabel('Queue')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()  
plt.show()

# Average resolution time by queue and neighborhood
avg_resolution_time_by_queue_neighborhood = df.groupby(['queue', 'neighborhood'])['Resolution Time'].mean().sort_values(ascending=False)

# Plot for average resolution time by queue and neighborhood
plt.figure(figsize=(14, 8))
avg_resolution_time_by_queue_neighborhood.head(20).plot(kind='bar', color='coral')
plt.title('Top 20 Queue and Neighborhood Combinations by Average Resolution Time')
plt.ylabel('Average Resolution Time (hours)')
plt.xlabel('Queue and Neighborhood')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
