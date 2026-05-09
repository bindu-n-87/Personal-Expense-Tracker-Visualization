import pandas as pd

# -----------------------------
# 1. LOAD DATA
# -----------------------------
df = pd.read_csv("data/expenses.csv")

print("\nRAW DATA PREVIEW")
print(df.head())

print("\nDATA INFO")
print(df.info())

# -----------------------------
# 2. DATA CLEANING
# -----------------------------

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Create new useful columns
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day
df["Weekday"] = df["Date"].dt.day_name()

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Fill missing values (safety step)
df = df.fillna("Unknown")

print("\nCLEANED DATA PREVIEW")
print(df.head())

# -----------------------------
# 3. BASIC CHECKS
# -----------------------------

print("\nTOTAL TRANSACTIONS:", len(df))
print("TOTAL SPENDING:", df["Amount"].sum())
print("AVERAGE SPENDING:", df["Amount"].mean())

# -----------------------------
# 4. CATEGORY-WISE ANALYSIS
# -----------------------------

category_summary = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)

print("\nCATEGORY-WISE SPENDING")
print(category_summary)

top_category = category_summary.idxmax()
print("\nTOP SPENDING CATEGORY:", top_category)

# -----------------------------
# 5. MONTHLY ANALYSIS
# -----------------------------

monthly_summary = df.groupby("Month")["Amount"].sum()

print("\nMONTHLY SPENDING")
print(monthly_summary)

# -----------------------------
# 6. KEY INSIGHTS
# -----------------------------

total_spending = df["Amount"].sum()
avg_spending = df["Amount"].mean()

print("\n===== FINANCIAL SUMMARY =====")
print("Total Spending:", total_spending)
print("Average Spending:", round(avg_spending, 2))
print("Most Expensive Category:", top_category)