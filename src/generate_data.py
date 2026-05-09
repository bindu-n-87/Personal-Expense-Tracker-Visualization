import pandas as pd
import numpy as np

# -----------------------------
# CONFIGURATION
# -----------------------------
np.random.seed(42)
num_records = 200

# -----------------------------
# DATA GENERATION
# -----------------------------
dates = pd.date_range(start="2025-01-01", periods=num_records)

categories = ["Food", "Travel", "Rent", "Shopping", "Bills", "Entertainment", "Health"]
payment_methods = ["Cash", "UPI", "Card", "NetBanking"]

data = {
    "Date": dates,
    "Category": np.random.choice(categories, num_records),
    "Amount": np.random.randint(50, 5000, num_records),
    "Payment_Method": np.random.choice(payment_methods, num_records),
    "Description": np.random.choice(
        ["Breakfast", "Lunch", "Dinner", "Shopping", "Movie", "Medicine", "Rent payment"],
        num_records
    )
}

df = pd.DataFrame(data)

# -----------------------------
# SAVE CSV
# -----------------------------
df.to_csv("data/expenses.csv", index=False)

print("Dataset created successfully!")
print(df.head())