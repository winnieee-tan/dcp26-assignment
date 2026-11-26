# Data Centric Programming 2026

**Student:** Winnie Tan  
**Institution:** Technological University Dublin (TU Dublin)  
**Course:** BSc in Data Science and Artificial Intelligence  
**Module:** DATA2005 – Data Centric Programming  
**Lecturer:** Dr Bryan Duggan

---

## 1. Project Description

For this project, I decided to track my daily expenses as an international student living in Dublin.

Moving to another country comes with different costs, such as accommodation, groceries, transport, study materials and other personal expenses. I wanted to understand where most of my money goes and which expenses have the biggest impact on my budget.

I collected my own spending records between **31 August 2026 and 31 October 2026**. I then used Python, SQLite, pandas and Matplotlib to store, analyse and display the data.

My main questions for this project are:

1. Which category do I spend the most money on?
2. How much do I spend on essential and non-essential items?
3. Is there a difference between my weekday and weekend spending?
4. Which payment method do I use most often?

---

## 2. CSV File and Data Dictionary

My dataset is stored in `dcp26.csv`. It contains **52 records and 8 columns**.

| Column | Data Type | Description |
|---|---|---|
| `Date` | Date | The date when the expense happened. |
| `Item` | String | The name or description of the purchase. |
| `Category` | String | The category of the expense, such as groceries, transport or entertainment. |
| `Amount` | Float | The amount paid in euros (€). |
| `Payment_Method` | String | The payment method used, such as Wise, AIB Bank or Revolut. |
| `Essential` | String (Y/N) | Shows whether I considered the expense essential or non-essential. |
| `Location` | String | The shop, business or location where the expense happened. |
| `Day_Type` | String | Shows whether the expense happened on a weekday or weekend. |

I used the same categories and recording method throughout the project to keep the data consistent.

---

## 3. Data Collection

I collected the data from my own spending during my time living in Dublin.

I used my personal transaction records to check the amounts and payment methods. I also kept grocery receipts where available to help me check individual purchases. For transport expenses, I recorded my Leap Card top-ups.

Each row represents an expense that I recorded myself. I did not download a dataset or use AI-generated values.

I also included an `Essential` column because I wanted to compare necessary expenses with things I bought for personal interest or enjoyment.

The dataset covers a period of two months. However, I did not record a transaction on every single day, so some dates have no entries.

### Data Collection Photos

Add your own photos here to show how you collected or recorded your spending.

---

## 4. Program Description

The program is written in one Python file called `daily_expenses_tracker.py`.

It uses four main tools:

- **SQLite:** Stores the expense records in a database called `expenses.db`.
- **Pandas:** Reads the database data and helps calculate totals, averages and comparisons.
- **Matplotlib:** Creates charts to make spending patterns easier to understand.
- **Tkinter:** Provides a simple graphical interface where users can view expenses, check a summary, create charts and add new expenses.

When the program starts, it reads the CSV file and loads the records into SQLite. It then runs some SQL queries, performs the analysis and creates the charts.

---

## 5. How to Run the Program

### Requirements

You need Python installed on your computer, together with pandas and matplotlib.

Install the libraries using:

```bash
pip install pandas matplotlib
```

### Files Needed

Make sure these files are in the same folder:

```text
Daily_Expenses_Tracker/
│
├── daily_expenses_tracker.py
└── dcp26.csv
```

The program will create the database and graphs folders when it runs.

### Run the Program

Open the project folder in Visual Studio Code and run:

```bash
python daily_expenses_tracker.py
```

### Main Features

The Tkinter window provides four main options:

1. **Show Expenses** – Displays the recorded expense data.
2. **Show Summary** – Displays the total spending and other basic statistics.
3. **Create Charts** – Generates the charts using Matplotlib.
4. **Add Expense** – Allows the user to enter a new expense into the SQLite database.

---

## 6. How the Code Works

### Loading the Data

I used `pandas.read_csv()` to read the CSV file. I then checked that the required columns were available and converted the date and amount columns into the correct data types.

I also removed rows with missing or invalid values before saving the data into SQLite.

### SQLite Database

I used SQLite to create a table called `expenses`.

The program uses SQL queries such as:

- `SELECT` to retrieve records.
- `GROUP BY` to group expenses by category or payment method.
- `SUM()` to calculate total spending.
- `AVG()` to calculate the average transaction amount.
- `COUNT()` to count transactions.
- `ORDER BY` to sort the results.

### Pandas Analysis

After loading the records from SQLite into a pandas DataFrame, I used functions such as:

- `groupby()` to group expenses into categories.
- `sum()` to calculate total spending.
- `mean()` to calculate averages.
- `sort_values()` to sort the results.

### Matplotlib Charts

I used Matplotlib to create five charts:

1. Total spending by category.
2. Essential vs non-essential spending.
3. Spending on dates with recorded transactions.
4. Spending by payment method.
5. Weekday vs weekend spending.

These charts are saved in the `graphs` folder.

---

## 7. Findings

After analysing my 52 records, I found a few interesting things about my spending.

### Total Spending

My total recorded spending was **€5,509.94**.

The category with the highest spending was Personal & Household, with **€4,037.35**. A large part of this came from my accommodation payments.

### Accommodation Costs

I recorded three accommodation payments of €1,156 each. Together, they cost **€3,468**, which is approximately **62.9% of my total recorded spending**.

This shows how much accommodation affects my budget as an international student.

### Essential vs Non-essential Spending

- Essential spending: **€4,295.39 (78%)**
- Non-essential spending: **€1,214.55 (22%)**

Most of my recorded spending was marked as essential. This includes costs such as accommodation, groceries and other necessary expenses. The classification is based on my own judgement.

### One-off Purchases

Another interesting result was my DELL XPS Laptop purchase, which cost **€791.10**.

This was a one-off study-related purchase. It increased my Study & Supplies total, so it is important to consider larger purchases when comparing everyday spending.

### What I Found

The main thing I learned is that my total spending does not come only from everyday purchases. Accommodation and other large payments have a big effect on the overall amount.

Looking at the categories separately helped me understand my spending better than looking at the total alone.

---

## 8. What I Learned

During this project, I improved my understanding of how different Python tools can work together.

I learned how to:

- Read and clean data using pandas.
- Create and store records in an SQLite database.
- Write SQL queries to retrieve and compare information.
- Use pandas to group data and calculate statistics.
- Create charts with Matplotlib.
- Build a simple graphical interface using Tkinter.

One challenge was making sure that the data was stored in the correct format before analysing it. I also had to learn how to connect the database, analysis and graphical interface together.

---

## 9. Reflection and Future Improvements

I enjoyed this project because it was based on something from my own daily life. Before collecting the data, I did not have a clear picture of how much different expenses contributed to my overall spending.

One limitation is that the dataset only covers two months and does not contain a transaction for every day. Therefore, the results may not represent my spending throughout the whole academic year.

If I had more time, I would continue collecting data for a longer period. I would also like to add a monthly budget feature so that I could compare my actual spending with a budget.

Overall, this project helped me understand how data collection, databases, data analysis and visualisation can be used to answer questions about everyday life.

---

## 10. Credits and Tools

- Python
- SQLite
- Pandas
- Matplotlib
- Tkinter
- Visual Studio Code

The expense values in the dataset were collected by me. Any external learning resources or AI assistance used during development should be acknowledged here in line with the module's AI-use rules.
