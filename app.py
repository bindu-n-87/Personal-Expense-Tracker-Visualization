import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =============================
# PAGE CONFIG
# =============================
st.set_page_config(page_title="Expense Tracker", layout="wide")

st.title("💰 Personal Expense Tracker Dashboard")

# =============================
# LOAD DATA
# =============================
df = pd.read_csv("data/expenses.csv")

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month

# =============================
# SIDEBAR FILTERS
# =============================
st.sidebar.header("Filters")

category_filter = st.sidebar.multiselect(
    "Select Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

payment_filter = st.sidebar.multiselect(
    "Select Payment Method",
    df["Payment_Method"].unique(),
    default=df["Payment_Method"].unique()
)

filtered_df = df[
    (df["Category"].isin(category_filter)) &
    (df["Payment_Method"].isin(payment_filter))
]

# =============================
# KPI SECTION
# =============================
total_spending = filtered_df["Amount"].sum()
avg_spending = filtered_df["Amount"].mean()

col1, col2 = st.columns(2)

col1.metric("Total Spending", f"₹ {total_spending}")
col2.metric("Average Spending", f"₹ {round(avg_spending,2)}")

# =============================
# CATEGORY CHART
# =============================
st.subheader("📊 Category-wise Spending")

category_data = filtered_df.groupby("Category")["Amount"].sum()

fig1, ax1 = plt.subplots()
category_data.plot(kind="bar", ax=ax1)
st.pyplot(fig1)

# =============================
# MONTHLY TREND
# =============================
st.subheader("📈 Monthly Spending Trend")

monthly_data = filtered_df.groupby("Month")["Amount"].sum()

fig2, ax2 = plt.subplots()
monthly_data.plot(kind="line", marker="o", ax=ax2)
st.pyplot(fig2)

# =============================
# RAW DATA
# =============================
st.subheader("📄 Transaction Data")
st.dataframe(filtered_df)