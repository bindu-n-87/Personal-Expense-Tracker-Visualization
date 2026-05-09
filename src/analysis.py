import pandas as pd

# =============================
# 1. LOAD DATA
# =============================
df = pd.read_csv("data/expenses.csv")

print("\n===== RAW DATA PREVIEW =====")
print(df.head())

print("\n===== DATA INFO =====")
print(df.info())

# =============================
# 2. DATA CLEANING
# =============================
df["Date"] = pd.to_datetime(df["Date"])

# Feature Engineering
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Weekday"] = df["Date"].dt.day_name()

# Handle missing values
df = df.fillna("Unknown")

print("\n===== CLEANED DATA PREVIEW =====")
print(df.head())

# =============================
# 3. BASIC FINANCIAL METRICS
# =============================
total_transactions = len(df)
total_spending = df["Amount"].sum()
avg_spending = df["Amount"].mean()

print("\n===== BASIC METRICS =====")
print("Total Transactions:", total_transactions)
print("Total Spending:", total_spending)
print("Average Spending:", round(avg_spending, 2))

# =============================
# 4. CATEGORY-WISE ANALYSIS
# =============================
category_summary = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)

print("\n===== CATEGORY-WISE SPENDING =====")
print(category_summary)

top_category = category_summary.idxmax()
print("\nTop Spending Category:", top_category)

# =============================
# 5. MONTHLY ANALYSIS
# =============================
monthly_summary = df.groupby("Month")["Amount"].sum().sort_index()

print("\n===== MONTHLY SPENDING =====")
print(monthly_summary)

# =============================
# 6. PAYMENT METHOD ANALYSIS
# =============================
payment_summary = df.groupby("Payment_Method")["Amount"].sum()

print("\n===== PAYMENT METHOD ANALYSIS =====")
print(payment_summary)

# =============================
# 7. FINAL INSIGHTS (BUSINESS VIEW)
# =============================
print("\n===== FINANCIAL INSIGHTS REPORT =====")
print(f"Total Money Spent: {total_spending}")
print(f"Average Expense per Transaction: {round(avg_spending, 2)}")
print(f"Most Expensive Category: {top_category}")

# Optional: Most expensive month
top_month = monthly_summary.idxmax()
print(f"Highest Spending Month: {top_month}")