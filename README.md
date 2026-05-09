# Personal Expense Tracker with Data Visualization

A Python-based end-to-end data analytics project that tracks, analyzes, and visualizes personal expenses using synthetic financial data. This project demonstrates a complete data pipeline from data generation to interactive dashboard creation.

---

## Project Overview

The **Personal Expense Tracker** simulates real-world financial transaction data and transforms it into meaningful insights using data analysis and visualization techniques.

It helps users understand:
- Where money is being spent
- Monthly spending patterns
- Category-wise expense distribution
- Payment method behavior

This project replicates how real fintech analytics systems work internally.

---

## Problem Statement

Most individuals do not track their daily expenses effectively, leading to:
- Poor budgeting habits
- Overspending
- Lack of financial awareness

This project solves this by:
- Simulating expense data
- Analyzing spending patterns
- Visualizing financial behavior
- Generating automated reports

---

## Features

- Synthetic expense data generation
- Data cleaning and preprocessing
- Category-wise expense analysis
- Monthly spending trend analysis
- Payment method analysis
- Automated financial report generation
- Interactive Streamlit dashboard
- Visual insights using charts

---

## Tech Stack

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

---

## Project Structure
Personal-Expense-Tracker-Visualization/
│
├── data/ # Dataset (CSV files)
├── src/ # Core Python scripts
│ ├── generate_data.py
│ ├── analysis.py
│ ├── visualization.py
│ ├── report_generator.py
│
├── outputs/ # Generated reports
├── images/ # Charts and UI screenshots
├── app.py # Streamlit dashboard
├── main.py # Pipeline controller
├── requirements.txt
├── .gitignore
└── README.md

---

## Installation & Setup

### Clone the repository
git clone <your-repo-link>
cd Personal-Expense-Tracker-Visualization

---

### Create virtual environment
python -m venv venv

Activate environment:

**Windows:**
venv\Scripts\activate
**Mac/Linux:**
source venv/bin/activate


---

### Install dependencies
python main.py

---

### Run interactive dashboard
streamlit run app.py

---

## Key Insights Generated

- Highest spending category
- Monthly spending trends
- Payment method distribution
- Daily expense behavior
- Total and average spending metrics

---

## Sample Outputs

- Category-wise bar chart
- Monthly trend line chart
- Payment method pie chart
- Daily spending trend
- Financial summary report (CSV + TXT)

---

## Learning Outcomes

This project demonstrates:

- Data generation and simulation
- Data cleaning and preprocessing
- Exploratory data analysis (EDA)
- Data visualization techniques
- Financial analytics logic
- Dashboard development using Streamlit
- End-to-end Python project structure

---

## Use Cases

- Personal finance tracking system
- Financial analytics dashboard prototype
- Data analyst portfolio project
- Python automation project

---

## Author

Bindu P

---

## Future Improvements

- Add login system
- Real database integration (SQLite / PostgreSQL)
- Budget alerts system
- AI-based spending predictions
- Cloud deployment (Streamlit Cloud / Render)

---

## Note

This project uses **synthetic data only** and does not connect to real banking systems.

---

## Project Status

- Data Pipeline Complete  
- Analytics Engine Complete  
- Visualization Complete  
- Reporting System Complete  
--Dashboard UI Complete  
