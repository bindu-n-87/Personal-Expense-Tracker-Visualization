import pandas as pd

# -----------------------------
# 1. LOAD DATA
# -----------------------------
df = pd.read_csv("data/expenses.csv")

print("\nRAW DATA PREVIEW")
print(df.head())

print("\nDATA INFO")
print(df.info())