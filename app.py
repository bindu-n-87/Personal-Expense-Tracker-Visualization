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
    "Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

payment_filter = st.sidebar.multiselect(
    "Payment Method",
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

col1, col2, col3 = st.columns(3)

col1.metric("Total Spending", f"₹ {total_spending}")
col2.metric("Average Spend", f"₹ {round(avg_spending,2)}")
col3.metric("Transactions", len(filtered_df))

st.markdown("---")

# =============================
# SMALL CHARTS SECTION (NEW LAYOUT)
# =============================

col1, col2 = st.columns(2)

# -----------------------------
# CATEGORY CHART (SMALL)
# -----------------------------
with col1:
    st.subheader("📊 Category Spending")

    category_data = filtered_df.groupby("Category")["Amount"].sum()

    fig1, ax1 = plt.subplots(figsize=(4, 3))  # SMALL SIZE
    category_data.plot(kind="bar", ax=ax1)
    ax1.set_xlabel("")
    ax1.set_ylabel("Amount")
    plt.xticks(rotation=45)
    st.pyplot(fig1)

# -----------------------------
# PAYMENT CHART (SMALL)
# -----------------------------
with col2:
    st.subheader("💳 Payment Methods")

    payment_data = filtered_df.groupby("Payment_Method")["Amount"].sum()

    fig2, ax2 = plt.subplots(figsize=(4, 3))  # SMALL SIZE
    payment_data.plot(kind="pie", autopct="%1.1f%%", ax=ax2)
    ax2.set_ylabel("")
    st.pyplot(fig2)

st.markdown("---")

# =============================
# SECOND ROW CHARTS
# =============================

col3, col4 = st.columns(2)

# -----------------------------
# MONTHLY TREND
# -----------------------------
with col3:
    st.subheader("📈 Monthly Trend")

    monthly_data = filtered_df.groupby("Month")["Amount"].sum()

    fig3, ax3 = plt.subplots(figsize=(4, 3))
    monthly_data.plot(kind="line", marker="o", ax=ax3)
    ax3.set_xlabel("Month")
    ax3.set_ylabel("Amount")
    st.pyplot(fig3)

# -----------------------------
# DAILY TREND
# -----------------------------
with col4:
    st.subheader("📉 Daily Trend")

    daily_data = filtered_df.groupby(filtered_df["Date"].dt.day)["Amount"].sum()

    fig4, ax4 = plt.subplots(figsize=(4, 3))
    daily_data.plot(kind="line", ax=ax4)
    ax4.set_xlabel("Day")
    ax4.set_ylabel("Amount")
    st.pyplot(fig4)

st.markdown("---")

# =============================
# DATA TABLE
# =============================
st.subheader("📄 Transactions")
st.dataframe(filtered_df)