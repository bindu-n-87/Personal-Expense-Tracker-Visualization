import pandas as pd
from datetime import datetime

# =============================
# LOAD DATA
# =============================
df = pd.read_csv("data/expenses.csv")

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month

# =============================
# ANALYSIS
# =============================
category_summary = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
monthly_summary = df.groupby("Month")["Amount"].sum().sort_index()
payment_summary = df.groupby("Payment_Method")["Amount"].sum()

total_spending = df["Amount"].sum()
avg_spending = df["Amount"].mean()
top_category = category_summary.idxmax()
top_month = monthly_summary.idxmax()

# =============================
# CREATE REPORT DATAFRAME
# =============================
report_data = pd.DataFrame({
    "Metric": [
        "Total Spending",
        "Average Spending",
        "Top Category",
        "Top Month"
    ],
    "Value": [
        total_spending,
        avg_spending,
        top_category,
        top_month
    ]
})

# Save structured report
report_data.to_csv("outputs/financial_report.csv", index=False)

# =============================
# TEXT SUMMARY REPORT
# =============================
summary_text = f"""
PERSONAL EXPENSE TRACKER REPORT
Generated on: {datetime.now()}

=============================
FINANCIAL OVERVIEW
=============================
Total Spending: {total_spending}
Average Spending: {round(avg_spending, 2)}

=============================
KEY INSIGHTS
=============================
Top Spending Category: {top_category}
Highest Spending Month: {top_month}

=============================
CATEGORY BREAKDOWN
=============================
{category_summary.to_string()}

=============================
MONTHLY BREAKDOWN
=============================
{monthly_summary.to_string()}

=============================
PAYMENT METHOD BREAKDOWN
=============================
{payment_summary.to_string()}
"""

# Save text report
with open("outputs/financial_summary.txt", "w") as f:
    f.write(summary_text)

print("\nREPORT GENERATED SUCCESSFULLY")
print("Files saved in outputs/")