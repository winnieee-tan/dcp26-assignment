# Daily Expenses Tracker

**Student:** Winnie Tan  
**Institution:** Technological University Dublin (TU Dublin)  
**Course:** BSc in Data Science and Artificial Intelligence  
**Module:** DATA2005 – Data Centric Programming  
**Lecturer:** Dr Bryan Duggan

---

## 1. Project Description

For this project, I decided to track my daily expenses as an international student living in Dublin.

Moving to another country comes with different costs, such as accommodation, groceries, transport, study materials and personal expenses. I wanted to understand where most of my money goes and which expenses have the biggest impact on my budget.

I collected my own spending records between 31 August 2026 and 31 October 2026. I then used Python, SQLite, Pandas and Matplotlib to store, analyse and display the data.

My main questions for this project are:

1. What is my total spending during the recorded period?
2. Which expense category do I spend the most money on?
3. How many expense records did I collect?
4. What is my average spending per transaction?

---

## 2. CSV File and Data Dictionary

My dataset is stored in `dcp26.csv`. It contains **52 records and 8 columns**.

| Column | Data Type | Description |
|---|---|---|
| `Date` | Date | The date when the expense happened |
| `Item` | String | The name or description of the purchase |
| `Category` | String | The category of the expense, such as groceries, transport or entertainment |
| `Amount` | Float | The amount paid in euros (€) |
| `Payment_Method` | String | The payment method used, such as Wise, AIB Bank or Revolut |
| `Essential` | String (Y/N) | Shows whether I considered the expense essential or non-essential |
| `Location` | String | The shop, business or location where the expense happened |
| `Day_Type` | String | Shows whether the expense happened on a weekday or weekend |

I used the same categories and recording method throughout the project to keep the data consistent.

---

## 3. Data Collection

I collected the data from my own spending while living in Dublin.

I used my personal transaction records to check the amounts and payment methods. I also
