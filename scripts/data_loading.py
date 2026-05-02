import pandas as pd

# Load dataset
df = pd.read_csv("../data/IDS_ALLCountries_Data.csv", encoding='latin1')

# Convert wide to long format
df_melted = df.melt(
    id_vars=[
        'Country Name',
        'Country Code',
        'Counterpart-Area Name',
        'Counterpart-Area Code',
        'Series Name',
        'Series Code'
    ],
    var_name='Year',
    value_name='Debt'
)

# Remove rows where Debt is NaN
df_cleaned = df_melted.dropna(subset=['Debt']).copy()

# Convert data types
df_cleaned['Year'] = df_cleaned['Year'].astype(int)
df_cleaned['Debt'] = df_cleaned['Debt'].astype(float)

# Remove future years
df_cleaned = df_cleaned[df_cleaned['Year'] <= 2022]

# Keep only useful columns
df_cleaned = df_cleaned[
    ['Country Name', 'Country Code', 'Series Name', 'Series Code', 'Year', 'Debt']
]

# Save cleaned dataset
df_cleaned.to_csv("../data/cleaned_data.csv", index=False)

# Final checks
print("\nData Types:\n")
print(df_cleaned.dtypes)

print("\nFinal Shape:", df_cleaned.shape)

print("\nSample Data:\n")
print(df_cleaned.head())