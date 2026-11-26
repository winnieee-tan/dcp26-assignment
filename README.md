Data Centric Programming 2026
Student: Winnie Tan
Institution: Technological University Dublin (TU Dublin)
Course: BSc in Data Science and Artificial Intelligence
Module: DATA2005 – Data Centric Programming
Lecturer: Dr Bryan Duggan

1. Project Description
For this project, I decided to track my daily expenses as an international student living in Dublin.

Moving to another country comes with different costs, such as accommodation, groceries, transport, study materials and other personal expenses. I wanted to understand where most of my money goes and which expenses have the biggest impact on my budget.

I collected my own spending records between 31 August 2026 and 31 October 2026. I then used Python, SQLite, pandas and Matplotlib to store, analyse and display the data.

My main questions for this project are:
1. Which category do I spend the most money on?
2. How much do I spend on essential and non-essential items?
3. Is there a difference between my weekday and weekend spending?
4. Which payment method do I use most often?

2. CSV File and Data Dictionary
My dataset is stored in dcp26.csv. It contains 52 records and 8 columns.
Column	Data Type	Description
Date	Date	The date when the expense happened.
Item	String	The name or description of the purchase.
Category	String	The category of the expense, such as groceries, transport or entertainment.
Amount	Float	The amount paid in euros (€).
Payment_Method	String	The payment method used, such as Wise, AIB Bank or Revolut.
Essential	String (Y/N)	Shows whether I considered the expense essential or non-essential.
Location	String	The shop, business or location where the expense happened.
Day_Type	String	Shows whether the expense happened on a weekday or weekend.I used the same categories and recording method throughout the project to keep the data consistent.

3. Data Collection
I collected the data from my own spending during my time living in Dublin.

I used my personal transaction records to check the amounts and payment methods. I also kept grocery receipts where available to help me check individual purchases. For transport expenses, I recorded my Leap Card top-ups.

Each row represents an expense that I recorded myself. I did not download a dataset or use AI-generated values.

I also included an Essential column because I wanted to compare necessary expenses with things I bought for personal interest or enjoyment.

The dataset covers a period of two months. However, I did not record a transaction on every single day, so some dates have no entries.
Data Collection Photos
Add your own photos here to show how you collected or recorded your spending.

## 4. Program Description

The program is written in one Python file: `daily_expenses_tracker.py`.

It uses:

- **Pandas** to read and display the CSV data.
- **SQLite** to store the expense records and run SQL queries.
- **Matplotlib** to create a bar chart.

When the program starts, it reads `dcp26.csv` and loads the records into the SQLite database.

The menu has six options:

1. View all expenses.
2. Search for expenses by category.
3. Show the total, number of records, average transaction amount and spending by category.
4. Show a bar chart of spending by category.
5. Add a new expense.
6. Quit the program.

## 5. How to Run the Program

Keep these two files in the same folder:

- `daily_expenses_tracker.py`
- `dcp26.csv`

Install the required libraries if they are not already installed:

```bash
pip install pandas matplotlib
```

Run the Python file in VS Code:

```bash
python daily_expenses_tracker.py
```

Choose an option by entering its number in the terminal.

## 6. SQL and Data Analysis

The project uses SQL to:

- Select all expense records.
- Search for expenses in a chosen category.
- Count the number of records.
- Calculate the total and average transaction amount.
- Group expenses by category and calculate the total for each category.

Pandas is used to read the CSV file and display the results. Matplotlib is used to create the category spending chart.

## 7. Findings

The total spending recorded in the dataset is **€5,509.94**.

The largest category is **Personal & Household**, with **€4,037.35**. This category includes three accommodation payments of €1,156 each. Together, these payments make up about **62.9%** of the total recorded spending.

The dataset also includes a laptop purchase of €791.10. These large payments affect the overall total, so the total should not be treated as a normal daily living cost.

I recorded expenses on 32 different dates. This means the dataset does not contain a transaction for every day in the period.

## 8. What I Learned

While working on this project, I practised reading a CSV file with pandas, saving data in SQLite, writing basic SQL queries and creating a chart with Matplotlib.

I also learned that large one-off payments can affect the results and that I need to explain the limits of my dataset when discussing the findings.

## 9. Limitations and Future Improvements

The dataset only contains expenses that I recorded. It does not include every day in the period, and some payments are much larger than normal daily purchases.

In the future, I could record expenses more regularly and add more filters, such as searching by date or payment method.

## 10. Credits

I used Python, Pandas, SQLite and Matplotlib for this project. The expense records are my own.
