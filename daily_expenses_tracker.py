# Daily Expenses Tracker
# Data Centric Programming 2026
# This program uses my own daily expense records.

import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# CSV file 
CSV_FILE = "dcp26.csv"

# Database file.
DATABASE_FILE = "expenses.db"


# Read the CSV file and save the records in the database.
def load_data():
    # Read the CSV file using pandas.
    data = pd.read_csv(CSV_FILE)

    # Connect to the SQLite database.
    conn = sqlite3.connect(DATABASE_FILE)

    # Save the CSV data into a database table.
    # Replace the old table each time so records are not repeated.
    data.to_sql("expenses", conn, if_exists="replace", index=False)

    # Close the database connection.
    conn.close()

    print("Data loaded successfully.")


# Show all expense records.
def view_data():
    # Connect to the database.
    conn = sqlite3.connect(DATABASE_FILE)

    # Get every row from the expenses table.
    data = pd.read_sql_query("SELECT * FROM expenses", conn)

    # Close the connection.
    conn.close()

    # Print the data in the terminal.
    print(data.to_string(index=False)) # Omit dataframe's row index when printing to the terminal 


# Search for expenses using a category.
def search_category():
    # Ask the user which category they want to see.
    category = input("Enter a category: ")

    # Connect to the database.
    conn = sqlite3.connect(DATABASE_FILE)

    # ? is used so the user's input is safely added to the query.
    data = pd.read_sql_query(
        "SELECT * FROM expenses WHERE Category = ?",
        conn,
        params=(category,) #setting a params to the tuple
    )

    # Close the connection.
    conn.close()

    # Check whether any records were found.
    if data.empty:
        print("No expenses found in this category.")
    else:
        print(data.to_string(index=False)) # Omit dataframe's row index when printing to the terminal 


# Show some basic information about the expenses.
def show_summary():
    # Connect to the database.
    conn = sqlite3.connect(DATABASE_FILE)

    # Calculate the total amount and number of records using SQL.
    result = conn.execute(
        "SELECT COUNT(*), SUM(Amount), AVG(Amount) FROM expenses"
    ).fetchone() # Retrieves the next row and displays as tuple

    # Get the total spending for each category.
    categories = pd.read_sql_query(
        "SELECT Category, SUM(Amount) AS Total "
        "FROM expenses GROUP BY Category ORDER BY Total DESC",
        conn
    )

    # Close the connection.
    conn.close()

    # Print the results.
    print("\nNumber of records:", result[0])
    print("Total spending: €{:.2f}".format(result[1]))
    print("Average transaction: €{:.2f}".format(result[2]))

    print("\nSpending by category:")
    print(categories.to_string(index=False)) # Omit dataframe's row index when printing to the terminal 


# Create a bar chart showing spending in each category.
def show_category_chart():
    # Connect to the database.
    conn = sqlite3.connect(DATABASE_FILE)

    # Get the total spending for each category.
    data = pd.read_sql_query(
        "SELECT Category, SUM(Amount) AS Total "
        "FROM expenses GROUP BY Category ORDER BY Total",
        conn
    )

    # Close the connection.
    conn.close()

    # Draw the bar chart.
    plt.bar(data["Category"], data["Total"])

    # Add a title and labels.
    plt.title("Total Spending by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (€)")

    # Rotate the category names so they are easier to read.
    plt.xticks(rotation=45, ha="right") # Set the current tick locations

    # Adjust the layout and display the chart.
    plt.tight_layout()
    plt.show()


# Create a pie chart comparing essential and non-essential spending.
def show_essential_chart():
    # Connect to the database.
    conn = sqlite3.connect(DATABASE_FILE)

    # Get the total spending for each essential type.
    data = pd.read_sql_query(
        "SELECT Essential, SUM(Amount) AS Total "
        "FROM expenses GROUP BY Essential",
        conn
    )

    # Close the connection.
    conn.close()

    # Draw the pie chart.
    plt.pie(
        data["Total"], # Provides the numerical values for the pie chart
        labels=data["Essential"], # Displays the category names beside each slice of the pie chart.
        autopct="%1.1f%%", # Displays the percentage on each slice.
        startangle=90 # Rotates the pie chart so that the first slice starts at 90 degrees
    )

    # Add a title and display the chart.
    plt.title("Essential vs Non-Essential Spending")
    plt.tight_layout()
    plt.show()


# Create a bar chart showing spending by payment method.
def show_payment_chart():
    conn = sqlite3.connect(DATABASE_FILE)

    # Calculate the total spending for each payment method.
    data = pd.read_sql_query(
        "SELECT Payment_Method, SUM(Amount) AS Total "
        "FROM expenses GROUP BY Payment_Method ORDER BY Total",
        conn
    )

    conn.close()

    # Draw the bar chart.
    plt.bar(data["Payment_Method"], data["Total"])

    plt.title("Total Spending by Payment Method")
    plt.xlabel("Payment Method")
    plt.ylabel("Amount (€)")

    plt.tight_layout()
    plt.show()


# Add one new expense to the database.
def add_expense():
    # Ask the user to enter the details.
    date = input("Date (YYYY-MM-DD): ")
    item = input("Item: ")
    category = input("Category: ")
    amount = input("Amount: ")
    payment = input("Payment method: ")
    essential = input("Essential? (Y/N): ")
    location = input("Location: ")
    day_type = input("Day type (Weekday/Weekend): ")

    # Check that the amount is a number.
    try:
        amount = float(amount)
    except ValueError:
        print("Please enter the amount as a number.")
        return

    # Do not allow a negative amount.
    if amount < 0:
        print("The amount cannot be negative.")
        return

    # Connect to the database.
    conn = sqlite3.connect(DATABASE_FILE)

    # Add the new expense as a row in the table.
    conn.execute(
        "INSERT INTO expenses "
        "(Date, Item, Category, Amount, Payment_Method, Essential, Location, Day_Type) " # SQL
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (date, item, category, amount, payment, essential, location, day_type) # Python
    )

    # Save the change and close the connection.
    conn.commit()
    conn.close()

    print("Expense added successfully.")


# Show the menu and let the user choose what to do.
def menu():
    # Load the CSV data before showing the menu.
    load_data()

    choice = ""

    # Keep showing the menu until the user chooses 8.
    while choice != "8":
        print("\nDAILY EXPENSES TRACKER")
        print("1. View all expenses")
        print("2. Search by category")
        print("3. Show summary")
        print("4. Spending by category chart")
        print("5. Essential vs Non-Essential chart")
        print("6. Spending by payment method chart")
        print("7. Add an expense")
        print("8. Quit")

        # Get the user's choice.
        choice = input("Choose an option: ")

        # Run the function for the selected option.
        if choice == "1":
            view_data()
        elif choice == "2":
            search_category()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            show_category_chart()
        elif choice == "5":
            show_essential_chart()
        elif choice == "6":
            show_payment_chart()
        elif choice == "7":
            add_expense()
        elif choice == "8":
            print("Goodbye.")
        else:
            print("Invalid option. Please choose from 1 to 8.")


# Start the program when executed.
if __name__ == "__main__":
    menu()
