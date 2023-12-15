import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the CSV files
file_311 = '13.csv'
file_additional_311 = '12.csv'
file_social_vulnerability = 'Climate_Ready_Boston_Social_Vulnerability.csv'

# Reading the 311 calls files
df_311 = pd.read_csv(file_311)
df_additional_311 = pd.read_csv(file_additional_311)

# Combine the two 311 dataframes
df_combined_311 = pd.concat([df_311, df_additional_311])

# Aggregate the number of calls per neighborhood for the combined data
df_combined_311_calls = df_combined_311['neighborhood'].value_counts().reset_index()
df_combined_311_calls.columns = ['Neighborhood', 'Number_of_311_Calls']

# Reading the social vulnerability file
df_social_vulnerability = pd.read_csv(file_social_vulnerability)

# Aggregate the number of socially vulnerable groups per neighborhood
df_social_vulnerability_grouped = df_social_vulnerability.groupby('Name')['TotDis'].sum().reset_index()
df_social_vulnerability_grouped.columns = ['Neighborhood', 'Number_of_Socially_Vulnerable']

# Merge the combined 311 data with the social vulnerability data
merged_df_combined = pd.merge(df_social_vulnerability_grouped, df_combined_311_calls, on='Neighborhood', how='inner')

# Finding the neighborhoods with the highest number of socially vulnerable groups and highest number of 311 calls
neighborhood_highest_social_vulnerability = merged_df_combined.loc[merged_df_combined['Number_of_Socially_Vulnerable'].idxmax()]
neighborhood_highest_311_calls = merged_df_combined.loc[merged_df_combined['Number_of_311_Calls'].idxmax()]

# Selecting the relevant data for the two neighborhoods
data_for_visualization = merged_df_combined[merged_df_combined['Neighborhood'].isin(
    [neighborhood_highest_social_vulnerability['Neighborhood'], 
     neighborhood_highest_311_calls['Neighborhood']])]

# Creating a bar chart
fig, ax = plt.subplots(figsize=(12, 8))

# Data for plotting
neighborhoods = data_for_visualization['Neighborhood']
social_vulnerability = data_for_visualization['Number_of_Socially_Vulnerable']
calls_311 = data_for_visualization['Number_of_311_Calls']

# Creating bars
bar_width = 0.35
index = pd.Series(range(len(neighborhoods)))

bar1 = ax.bar(index, social_vulnerability, bar_width, label='Socially Vulnerable Groups')
bar2 = ax.bar(index + bar_width, calls_311, bar_width, label='311 Calls')

# Adding labels and title
ax.set_xlabel('Neighborhoods')
ax.set_ylabel('Counts')
ax.set_title('Comparison of Social Vulnerability and 311 Calls in Two Neighborhoods')
ax.set_xticks(index + bar_width / 2)
ax.set_xticklabels(neighborhoods)
ax.legend()

# Displaying the plot
plt.show()
