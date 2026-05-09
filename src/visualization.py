import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =============================
# 1. LOAD DATA
# =============================
df = pd.read_csv("data/expenses.csv")

df["Date"] = pd.to_datetime(df["Date"])
df["Month"] = df["Date"].dt.month
df["Day"] = df["Date"].dt.day

# =============================
# 2. CATEGORY-WISE SPENDING
# =============================
category_data = df.groupby("Category")["Amount"].sum().sort_values()

plt.figure()
category_data.plot(kind="bar")
plt.title("Category-wise Spending")
plt.xlabel("Category")
plt.ylabel("Amount")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/category_spending.png")
plt.show()

# =============================
# 3. MONTHLY SPENDING TREND
# =============================
monthly_data = df.groupby("Month")["Amount"].sum()

plt.figure()
monthly_data.plot(kind="line", marker="o")
plt.title("Monthly Spending Trend")
plt.xlabel("Month")
plt.ylabel("Amount")
plt.xticks(range(1, 13))
plt.grid()
plt.tight_layout()
plt.savefig("images/monthly_trend.png")
plt.show()

# =============================
# 4. PAYMENT METHOD DISTRIBUTION
# =============================
payment_data = df.groupby("Payment_Method")["Amount"].sum()

plt.figure()
payment_data.plot(kind="pie", autopct="%1.1f%%")
plt.title("Payment Method Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("images/payment_method.png")
plt.show()

# =============================
# 5. DAILY SPENDING TREND
# =============================
daily_data = df.groupby("Day")["Amount"].sum()

plt.figure()
daily_data.plot(kind="line")
plt.title("Daily Spending Trend")
plt.xlabel("Day")
plt.ylabel("Amount")
plt.grid()
plt.tight_layout()
plt.savefig("images/daily_trend.png")
plt.show()

print("\nAll visualizations generated successfully!")