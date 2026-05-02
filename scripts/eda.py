import pandas as pd
import matplotlib.pyplot as plt
# Load datasets
df = pd.read_csv("../data/cleaned_data.csv")
country_meta = pd.read_csv("../data/IDS_CountryMetaData.csv", encoding='latin1')

# 🔧 Clean column names (remove hidden spaces)
df.columns = df.columns.str.strip()
country_meta.columns = country_meta.columns.str.strip()

# 🔧 Clean country codes (very important)
df["Country Code"] = df["Country Code"].str.strip().str.upper()
country_meta["Code"] = country_meta["Code"].str.strip().str.upper()

# 🔍 Debug check (VERY IMPORTANT — don’t remove)
print("Sample DF codes:", df["Country Code"].unique()[:5])
print("Sample Meta codes:", country_meta["Code"].unique()[:5])

# Get real countries (Region not null)
real_countries = country_meta[country_meta["Region"].notna()]["Code"]

# 🔍 Check intersection count
common = set(df["Country Code"]).intersection(set(real_countries))
print("Matching country codes:", len(common))

# Filter dataset
df_filtered = df[df["Country Code"].isin(real_countries)]

# Final check
print("Filtered shape:", df_filtered.shape)

# Group and sort
country_debt = df_filtered.groupby("Country Name")["Debt"].sum().sort_values(ascending=False)

print("\nTop 10 Real Countries by Total Debt:\n")
print(country_debt.head(10))
# Get top and bottom 10
top10 = country_debt.head(10)
bottom10 = country_debt.tail(10)

print("\nBottom 10 Countries by Total Debt:\n")
print(bottom10)



# Filter only debt-related indicators
df_debt_only = df_filtered[
    df_filtered["Series Name"].str.contains("debt", case=False, na=False)
]

# Group by indicator
indicator_debt = df_debt_only.groupby("Series Name")["Debt"].sum().sort_values(ascending=False)

print("\nTop 10 Debt Indicators (Filtered):\n")
print(indicator_debt.head(10))
# Global debt trend over years
yearly_debt = df_debt_only.groupby("Year")["Debt"].sum().sort_index()

print("\nYear-wise Global Debt Trend:\n")
print(yearly_debt.head())

fig, axes = plt.subplots(3, 1, figsize=(14, 16))  # 3 rows

# Top 10
top10.plot(kind='bar', ax=axes[0])
axes[0].set_title("Top 10 Countries by Total Debt")
axes[0].set_xlabel("Country")
axes[0].set_ylabel("Total Debt")
axes[0].tick_params(axis='x', rotation=30)

# Bottom 10
bottom10.plot(kind='bar', ax=axes[1])
axes[1].set_title("Bottom 10 Countries by Total Debt")
axes[1].set_xlabel("Country")
axes[1].set_ylabel("Total Debt")
axes[1].tick_params(axis='x', rotation=30)

# Trend
yearly_debt.plot(kind='line', ax=axes[2])
axes[2].set_title("Global Debt Trend Over Years")
axes[2].set_xlabel("Year")
axes[2].set_ylabel("Total Debt")

plt.tight_layout()
plt.show()