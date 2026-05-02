# 🌍 International Debt Analysis

## 📌 About the Project

This project focuses on analyzing international debt data using Python, SQL, and a simple dashboard. The idea was to understand how debt is distributed across countries and how it has changed over time.

I worked with World Bank debt data and went through the full process — from cleaning raw data to building visualizations and running SQL queries.

---

## 🛠 Tools & Technologies Used

* Python (Pandas, Matplotlib)
* MySQL (for SQL queries)
* Streamlit (for dashboard)
* Jupyter / VS Code

---

## 📊 What I Did

* Cleaned and transformed a large dataset (~1M+ rows)
* Converted data from wide format to long format
* Removed unnecessary data and kept only relevant debt indicators
* Performed exploratory data analysis (EDA)
* Built SQL queries to extract insights
* Created a simple interactive dashboard using Streamlit

---

## 🔍 Key Insights

* China has the highest total external debt among all countries
* Countries like India, Brazil, and Mexico also contribute significantly
* Smaller island nations have very low total debt
* Global debt has generally increased over the years
* Long-term and public sector debt form a major portion of total debt

---

## 📈 Dashboard Features

* Top 10 countries by debt
* Bottom 10 countries by debt
* Global debt trend over time
* Country-wise trend using dropdown filter

---

## 🚀 How to Run the Project

### 1. Install dependencies

```bash
pip install pandas matplotlib streamlit
```

### 2. Run the dashboard

```bash
cd dashboard
streamlit run app.py
```

---

## 📂 Dataset

World Bank - International Debt Statistics

---

## Dataset Note

The cleaned dataset is not included due to GitHub file size limits.

To generate it, run:
python scripts/data_cleaning.py

---

## 💭 Final Thoughts

This project helped me understand how to handle large datasets, write SQL queries, and build something end-to-end instead of just doing isolated tasks.

It also gave me a better idea of how real-world data is messy and needs proper cleaning before analysis.

---
