import os

print("\n==============================")
print(" PERSONAL EXPENSE TRACKER ")
print("==============================\n")

# -----------------------------
# 1. RUN ANALYSIS
# -----------------------------
print("Running Analysis Module...")
os.system("python src/analysis.py")

# -----------------------------
# 2. RUN VISUALIZATION
# -----------------------------
print("\nRunning Visualization Module...")
os.system("python src/visualization.py")

# -----------------------------
# 3. RUN REPORT GENERATION
# -----------------------------
print("\nGenerating Reports...")
os.system("python src/report_generator.py")

print("\n==============================")
print(" PROJECT EXECUTION COMPLETED ")
print("==============================\n")