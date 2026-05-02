import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
@st.cache_data
def load_data():
    df = pd.read_csv("../data/cleaned_data.csv")
    country_meta = pd.read_csv("../data/IDS_CountryMetaData.csv", encoding='latin1')
    return df, country_meta
# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Debt Analysis", layout="wide")

# -------------------------------
# TITLE
# -------------------------------
st.title("🌍 International Debt Analysis Dashboard")

# -------------------------------
# LOAD DATA
# -------------------------------
# Load (cached)
df, country_meta = load_data()

# Clean
country_meta.columns = country_meta.columns.str.strip()
country_meta["Code"] = country_meta["Code"].str.strip().str.upper()

df.columns = df.columns.str.strip()
df["Country Code"] = df["Country Code"].str.strip().str.upper()
# -------------------------------
# CLEAN DATA
# -------------------------------
df.columns = df.columns.str.strip()
df["Country Code"] = df["Country Code"].str.strip().str.upper()

# Keep only real countries
real_countries = country_meta[country_meta["Region"].notna()]["Code"]
df = df[df["Country Code"].isin(real_countries)]

# Filter only debt-related data (IMPORTANT)
df_debt = df[df["Series Name"].str.contains("debt", case=False, na=False)]

# -------------------------------
# SIDEBAR
# -------------------------------
countries = sorted(df["Country Name"].unique())
selected_country = st.sidebar.selectbox("Select Country", countries)

df_country = df[df["Country Name"] == selected_country]
df_country_debt = df_country[
    df_country["Series Name"].str.contains("debt", case=False, na=False)
]

# -------------------------------
# TOP 10 COUNTRIES
# -------------------------------
with st.container():
    st.subheader("Top 10 Countries by Debt")

    top10 = (
        df_debt.groupby("Country Name")["Debt"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    fig1, ax1 = plt.subplots(figsize=(10, 5))
    top10.plot(kind="bar", ax=ax1)

    ax1.set_title("Top 10 Countries by Debt")
    ax1.set_xlabel("Country")
    ax1.set_ylabel("Total Debt")
    ax1.tick_params(axis='x', rotation=45)
    ax1.yaxis.set_major_formatter(ticker.StrMethodFormatter('{x:,.0f}'))

    st.pyplot(fig1)

    st.divider()

# -------------------------------
# BOTTOM 10 COUNTRIES
# -------------------------------
with st.container():
    st.subheader("Bottom 10 Countries by Debt")

    bottom10 = (
        df_debt.groupby("Country Name")["Debt"]
        .sum()
        .sort_values()
        .head(10)
        .sort_values(ascending = False)
    )

    fig2, ax2 = plt.subplots(figsize=(10, 5))
    bottom10.plot(kind="bar", ax=ax2)

    ax2.set_title("Bottom 10 Countries by Debt")
    ax2.set_xlabel("Country")
    ax2.set_ylabel("Total Debt")
    ax2.tick_params(axis='x', rotation=45)

    ax2.yaxis.set_major_formatter(ticker.StrMethodFormatter('{x:,.0f}'))

    st.pyplot(fig2)

    st.divider()

# -------------------------------
# GLOBAL DEBT TREND
# -------------------------------
with st.container():
    st.subheader("Global Debt Trend Over Years")

    yearly = df_debt.groupby("Year")["Debt"].sum()

    fig3, ax3 = plt.subplots(figsize=(10, 5))
    yearly.plot(kind="line", ax=ax3)

    ax3.set_title("Global Debt Trend")
    ax3.set_xlabel("Year")
    ax3.set_ylabel("Total Debt")
    ax3.yaxis.set_major_formatter(ticker.StrMethodFormatter('{x:,.0f}'))

    st.pyplot(fig3)

    st.divider()

# -------------------------------
# COUNTRY TREND
# -------------------------------
with st.container():
    st.subheader(f"{selected_country} Debt Trend")

    country_trend = df_country_debt.groupby("Year")["Debt"].sum()

    fig4, ax4 = plt.subplots(figsize=(10, 5))
    country_trend.plot(kind="line", ax=ax4)

    ax4.set_title(f"{selected_country} Debt Trend")
    ax4.set_xlabel("Year")
    ax4.set_ylabel("Total Debt")

    ax4.yaxis.set_major_formatter(ticker.StrMethodFormatter('{x:,.0f}'))

    st.pyplot(fig4)