# Student Expense Analysis — Data Centric Programming 2026

**Student:** Winnie Tan  
**Student ID:** A00048023  
**Institution:** Technological University Dublin (TU Dublin)  
**Course:** BSc in Data Science & Artificial Intelligence (Year 2)  
**Module:** DATA2005 Data Centric Programming  
**Lecturer:** Dr. Bryan Duggan  

---

## Project Overview
Moving to Dublin from Malaysia to pursue higher education presented an immediate personal challenge: managing living expenses in an unfamiliar, high-cost economic environment. 

This project explores my real financial transactions over a two-month span (31 August 2026 to 31 October 2026). By recording each transaction, storing the structured records in an embedded SQLite database, performing data transformations with pandas, and visualizing key patterns with matplotlib, the project determines my actual day-to-day living costs versus fixed relocation overheads.

---

## Dataset Schema (`dcp26.csv`)
The dataset consists of **52 authentic records** collected without synthetic or automated generation.

| Column | Format | Purpose & Description |
| :--- | :--- | :--- |
| `Date` | String (`YYYY-MM-DD`) | Date when the purchase occurred, used for chronological sorting and monthly grouping. |
| `Item` | String | Description of the good or service purchased (e.g. Tesco groceries, rent installment). |
| `Category` | String | Standard classification: Food & Groceries, Eating Out, Personal & Household, Transport, Entertainment, Study. |
| `Amount` | Numeric (`Float`) | Total transaction value expressed in Euros (€ EUR). |
| `Payment_Method` | String | Payment channel utilized: Wise, AIB Bank, or Revolut. |
| `Essential` | String (`Y` / `N`) | Flags whether a purchase was an essential survival need (`Y`) or discretionary want (`N`). |
| `Location` | String | Commercial merchant or geographic area (e.g. Beckett House, Lidl, Dublin City). |
| `Day_Type` | String | Distinguishes `Weekday` transactions from `Weekend` transactions. |

---

## Empirical Data Collection
Every row in `dcp26.csv` corresponds to a genuine, personal financial event logged daily throughout autumn 2026:
1. **Multi-Currency & Local Banking**: Active records were retrieved from my personal Wise account (used for foreign currency conversion and tap-to-pay), AIB Bank (used for primary domestic transfers such as accommodation rent), and Revolut (used for student coffee purchases and shared dining).
2. **Merchant Paper Receipts**: Grocery receipts from Tesco Superstore on Parnell Street and Lidl were retained to confirm line items and exact prices.
3. **Transport Validation**: TFI Leap Card top-ups were documented to track public transit commuting.

---

## Program Architecture
The software application is contained within `dcp.py` and connects four core layers:
* **Storage (`sqlite3`)**: Reads the raw CSV file on launch and establishes a clean relational database table named `expenses`.
* **Data Handling (`pandas`)**: Executes SQL queries directly into DataFrames for fast grouping, statistical calculations, and filtering.
* **Visualization (`matplotlib`)**: Plots category bars, essential ratio pies, and month-by-month trends.
* **User Interface**: Features both a clean console menu and a Tkinter desktop GUI enabling users to review data, view plots, and insert new records into SQLite.

---

## How to Run the Program

### Requirements
Install the necessary Python dependencies:
```bash
pip install pandas matplotlib
```

### Execution
Run the script using Python:
```bash
python dcp.py
```

### Main Menu Interface
Upon launching `dcp.py`, an interactive menu appears in the terminal:
```text
=======================================================
  Welcome to Data Centric Programming Project 2026!
  Author: Winnie Tan (Student ID: A00048023)
  Topic: Daily Living Expenses in Dublin, Ireland
=======================================================
What would you like to do?
	1. View & Filter Raw Data
	2. Look at Charts
	3. Add a New Expense (Database Insertion)
	4. Launch Interactive Tkinter GUI Window
	5. Quit
```

---

## Core Findings & Analysis
* **Dominance of Housing Costs**: Student accommodation at Beckett House (€1,156.00 per month) represented over 60% of total outlay across the semester.
* **Baseline Daily Living Cost**: After removing large fixed payments (accommodation and the university laptop purchase), the true variable daily living expenditure averaged **€32.93 per day**.
* **Essential vs. Discretionary Split**: **78%** of expenditure was allocated to essential living necessities (shelter, sustenance, immigration registration, and mobile communication), while **22%** went toward discretionary social activities.

---

## Academic Reflection
* **Key Challenges**: Converting inconsistent currency strings containing symbols and commas into clean numeric floats for database ingestion.
* **Skills Developed**: Writing parameterized SQL queries to prevent syntax errors, manipulating pandas DataFrames, and structuring user interfaces with input validation.
* **Future Work**: Incorporating automated monthly budget alert thresholds and integrating live foreign exchange rate tracking between Malaysian Ringgit (MYR) and Euro (EUR).

---

## TU Dublin Category 2 AI Compliance Declaration
This coursework was completed under **TU Dublin Category 2 Guidelines (AI-Assisted Idea Generation and Structuring)**:
* **Zero AI-Generated Data**: All 52 data records are authentic human-made transactions observed and recorded by Winnie Tan.
* **Scope of AI Assistance**: Generative AI was used exclusively for brainstorming research questions and organizing documentation headings.
* **Human Ownership**: All financial classifications, data cleaning, analysis findings, and reflections represent the author's own original work.
