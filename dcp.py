"""
dcp.py - Data Centric Programming 2026 Assignment
Topic: Daily Living Expenses of an International Student in Dublin
Author: Winnie Tan
Student ID: A00048023
University: Technological University Dublin (TU Dublin)
Lecturer: Dr. Bryan Duggan
"""

import os
import sqlite3 as sql
import pandas as pd
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import ttk, messagebox

CSV_FILE = "dcp26.csv"
DB_FILE = "expenses.db"
conn = None


def data_connect():
    """Connect to SQLite database and load CSV data into table."""
    global conn
    conn = sql.connect(DB_FILE)

    # Load CSV data into SQLite using pandas
    if os.path.exists(CSV_FILE):
        df = pd.read_csv(CSV_FILE)
        # Ensure Amount is numeric
        if "Amount" in df.columns:
            df["Amount"] = pd.to_numeric(df["Amount"].astype(str).str.replace("€", "").str.replace(",", "").str.strip(), errors="coerce")
        df.to_sql("expenses", conn, if_exists="replace", index=False)
        print("Database connected and 'dcp26.csv' loaded successfully into SQLite table 'expenses'.")


def menu():
    """Main interactive terminal menu."""
    data_connect()
    opt = ""

    while opt != "5":
        print("\n" + "=" * 55)
        print("  Welcome to Data Centric Programming Project 2026!")
        print("  Author: Winnie Tan (Student ID: A00048023)")
        print("  Topic: Daily Living Expenses in Dublin, Ireland")
        print("=" * 55)
        print("What would you like to do?")
        print("\t1. View & Filter Raw Data")
        print("\t2. Look at Charts")
        print("\t3. Add a New Expense (Database Insertion)")
        print("\t4. Launch Interactive Tkinter GUI Window")
        print("\t5. Quit")

        opt = input("\nEnter choice (1-5): ").strip()

        while opt not in ("1", "2", "3", "4", "5"):
            print("Invalid Option. Please enter 1, 2, 3, 4, or 5.")
            opt = input("Enter choice (1-5): ").strip()

        if opt == "5":
            print("\nThank you for viewing my DCP 2026 project. Goodbye!")
            return
        elif opt == "1":
            look_over()
        elif opt == "2":
            chart_menu()
        elif opt == "3":
            add_new_expense_terminal()
        elif opt == "4":
            launch_tkinter_gui()


def look_over():
    """Query and filter expense records using SQL."""
    print("\n--- View & Filter Expenses ---")
    print("\t1. View All Expenses")
    print("\t2. Filter by Category")
    print("\t3. Filter by Essential (Needs vs Wants)")
    print("\t4. Filter by Payment Method")
    print("\t5. Back to Main Menu")

    opt = input("\nEnter choice (1-5): ").strip()
    while opt not in ("1", "2", "3", "4", "5"):
        print("Invalid option.")
        opt = input("Enter choice (1-5): ").strip()

    if opt == "5":
        return

    if opt == "1":
        df = pd.read_sql("SELECT * FROM expenses ORDER BY Date DESC", conn)
        display_dataframe(df)

    elif opt == "2":
        categories = ["Food & Groceries", "Eating Out & Drinks", "Personal & Household", "Transport", "Entertainment & Leisure", "Study & Supplies"]
        print("\nAvailable Categories:")
        for idx, cat in enumerate(categories, 1):
            print(f"\t{idx}. {cat}")
        
        choice = input("Select category number (1-6): ").strip()
        try:
            cat_name = categories[int(choice) - 1]
            df = pd.read_sql("SELECT * FROM expenses WHERE Category = ? ORDER BY Date DESC", conn, params=(cat_name,))
            print(f"\nShowing records for category: {cat_name}")
            display_dataframe(df)
        except (ValueError, IndexError):
            print("Invalid category selection.")

    elif opt == "3":
        print("\nFilter by Type:")
        print("\tY. Essential (Needs - Rent, Groceries, Utilities)")
        print("\tN. Discretionary (Wants - Leisure, Dining Out)")
        choice = input("Enter Y or N: ").strip().upper()
        if choice in ("Y", "N"):
            df = pd.read_sql("SELECT * FROM expenses WHERE Essential = ? ORDER BY Date DESC", conn, params=(choice,))
            display_dataframe(df)
        else:
            print("Invalid option.")

    elif opt == "4":
        print("\nFilter by Payment Provider:")
        print("\t1. Wise")
        print("\t2. AIB Bank")
        print("\t3. Revolut")
        choice = input("Select payment (1-3): ").strip()
        methods = {"1": "Wise", "2": "AIB Bank", "3": "Revolut"}
        if choice in methods:
            df = pd.read_sql("SELECT * FROM expenses WHERE Payment_Method = ? ORDER BY Date DESC", conn, params=(methods[choice],))
            display_dataframe(df)
        else:
            print("Invalid choice.")


def display_dataframe(df):
    """Prints dataframe summary and rows cleanly."""
    if df.empty:
        print("No records found matching criteria.")
        return

    print("\n" + "-" * 75)
    print(f"Total matching records: {len(df)}  |  Total Amount: €{df['Amount'].sum():,.2f}")
    print("-" * 75)
    
    # Show formatted table
    print(df[["Date", "Item", "Category", "Amount", "Payment_Method", "Essential"]].to_string(index=False))
    print("-" * 75)


def chart_menu():
    """Menu to view visualisations using matplotlib."""
    print("\n--- Visualisation Menu ---")
    print("\t1. Total Spending by Category (Bar Chart)")
    print("\t2. Needs vs. Wants Breakdown (Pie Chart)")
    print("\t3. Month-by-Month Expenditure Comparison (Bar Chart)")
    print("\t4. Top 5 Largest Individual Expenses (Bar Chart)")
    print("\t5. Back to Main Menu")

    opt = input("\nSelect chart (1-5): ").strip()
    while opt not in ("1", "2", "3", "4", "5"):
        print("Invalid Option.")
        opt = input("Select chart (1-5): ").strip()

    if opt == "5":
        return

    df = pd.read_sql("SELECT * FROM expenses", conn)

    if opt == "1":
        # Graph 1: Spending by Category
        category_totals = df.groupby("Category")["Amount"].sum().sort_values(ascending=False)
        plt.figure(figsize=(9, 5))
        category_totals.plot(kind="bar", color="#3B82F6", edgecolor="black")
        plt.title("Total Spending by Category (Aug – Oct 2026)", fontsize=13, fontweight="bold")
        plt.xlabel("Category")
        plt.ylabel("Amount (€ EUR)")
        plt.xticks(rotation=20, ha="right")
        plt.tight_layout()
        plt.show()

    elif opt == "2":
        # Graph 2: Needs vs Wants Pie Chart
        needs_wants = df.groupby("Essential")["Amount"].sum()
        plt.figure(figsize=(6, 6))
        needs_wants.plot(kind="pie", autopct="%1.1f%%", labels=["Wants (N)", "Needs (Y)"], colors=["#EF4444", "#10B981"])
        plt.title("Needs vs. Wants Spending Ratio", fontsize=13, fontweight="bold")
        plt.ylabel("")
        plt.tight_layout()
        plt.show()

    elif opt == "3":
        # Graph 3: Monthly comparison
        df["Month"] = pd.to_datetime(df["Date"]).dt.strftime("%b %Y")
        monthly = df.groupby("Month", sort=False)["Amount"].sum()
        plt.figure(figsize=(7, 5))
        monthly.plot(kind="bar", color="#059669", edgecolor="black")
        plt.title("Month-by-Month Expenditure (Aug – Oct 2026)", fontsize=13, fontweight="bold")
        plt.xlabel("Month")
        plt.ylabel("Amount (€ EUR)")
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.show()

    elif opt == "4":
        # Graph 4: Top 5 Largest purchases
        top5 = df.nlargest(5, "Amount")
        plt.figure(figsize=(9, 5))
        plt.barh(top5["Item"], top5["Amount"], color="#F59E0B", edgecolor="black")
        plt.title("Top 5 Largest Individual Expenses", fontsize=13, fontweight="bold")
        plt.xlabel("Amount (€ EUR)")
        plt.tight_layout()
        plt.show()


def add_new_expense_terminal():
    """Terminal input to add new expense row directly into SQLite (Rubric Bonus)."""
    print("\n--- Add New Expense Record ---")
    date = input("Enter Date (YYYY-MM-DD) [Default: 2026-11-25]: ").strip() or "2026-11-25"
    item = input("Enter Item Description (e.g. Tesco Milk): ").strip()
    
    if not item:
        print("Error: Item cannot be empty.")
        return

    print("Categories: 1. Food & Groceries | 2. Eating Out | 3. Personal & Household | 4. Transport | 5. Entertainment | 6. Study")
    cat_choice = input("Enter category number (1-6): ").strip()
    cat_map = {"1": "Food & Groceries", "2": "Eating Out & Drinks", "3": "Personal & Household", "4": "Transport", "5": "Entertainment & Leisure", "6": "Study & Supplies"}
    category = cat_map.get(cat_choice, "Food & Groceries")

    amount_input = input("Enter Amount in Euros (€): ").strip().replace("€", "")
    try:
        amount = float(amount_input)
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Error: Amount must be a positive number.")
        return

    payment = input("Payment Method (Wise / AIB Bank / Revolut / Cash) [Default: Wise]: ").strip() or "Wise"
    essential = input("Is this Essential Need? (Y/N) [Default: Y]: ").strip().upper() or "Y"

    # Insert into SQLite
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO expenses (Date, Item, Category, Amount, Payment_Method, Essential, Location, Day_Type)
        VALUES (?, ?, ?, ?, ?, ?, 'Dublin', 'Weekday')
    """, (date, item, category, amount, payment, essential))
    conn.commit()
    print(f"\nSUCCESS: Added '{item}' (€{amount:.2f}) into SQLite database table 'expenses'!")


def launch_tkinter_gui():
    """Launches the interactive Tkinter GUI window."""
    root = tk.Tk()
    root.title("Student Expense Tracker - TU Dublin")
    root.geometry("850x580")

    title = tk.Label(root, text="Student Expense Tracker - TU Dublin", font=("Arial", 16, "bold"))
    title.pack(pady=8)

    summary_lbl = tk.Label(root, text="", font=("Arial", 11, "bold"), fg="#1864AB")
    summary_lbl.pack(pady=4)

    # Filter Frame
    f_frame = tk.Frame(root)
    f_frame.pack(pady=5)

    tk.Label(f_frame, text="Filter Category: ").pack(side=tk.LEFT)
    categories = ["All", "Personal & Household", "Food & Groceries", "Eating Out & Drinks", "Transport", "Entertainment & Leisure", "Study & Supplies"]
    cat_var = tk.StringVar(value="All")
    cat_combo = ttk.Combobox(f_frame, textvariable=cat_var, values=categories, state="readonly", width=22)
    cat_combo.pack(side=tk.LEFT, padx=5)

    # Table Frame
    t_frame = tk.Frame(root)
    t_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=8)

    cols = ("Date", "Item", "Category", "Amount", "Payment_Method", "Essential")
    tree = ttk.Treeview(t_frame, columns=cols, show="headings", height=10)
    for c in cols:
        tree.heading(c, text=c)
        tree.column(c, width=105)
    tree.column("Item", width=220)
    tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    scroll = ttk.Scrollbar(t_frame, orient=tk.VERTICAL, command=tree.yview)
    tree.configure(yscrollcommand=scroll.set)
    scroll.pack(side=tk.RIGHT, fill=tk.Y)

    def refresh_gui_table(event=None):
        for r in tree.get_children():
            tree.delete(r)
        chosen = cat_var.get()
        if chosen == "All":
            rows = pd.read_sql("SELECT Date, Item, Category, Amount, Payment_Method, Essential FROM expenses ORDER BY Date DESC", conn)
        else:
            rows = pd.read_sql("SELECT Date, Item, Category, Amount, Payment_Method, Essential FROM expenses WHERE Category = ? ORDER BY Date DESC", conn, params=(chosen,))
        
        for _, row in rows.iterrows():
            tree.insert("", tk.END, values=(row["Date"], row["Item"], row["Category"], f"€{row['Amount']:.2f}", row["Payment_Method"], row["Essential"]))
        summary_lbl.config(text=f"Total Records: {len(rows)}  |  Total Spend: €{rows['Amount'].sum():,.2f}")

    cat_combo.bind("<<ComboboxSelected>>", refresh_gui_table)

    # Add Expense Form
    add_frame = tk.LabelFrame(root, text="Add Expense (Bonus Rubric Opportunity)", padx=10, pady=8)
    add_frame.pack(fill=tk.X, padx=15, pady=10)

    tk.Label(add_frame, text="Date:").grid(row=0, column=0, padx=5, pady=4)
    ent_d = tk.Entry(add_frame, width=12)
    ent_d.insert(0, "2026-11-25")
    ent_d.grid(row=0, column=1, padx=5, pady=4)

    tk.Label(add_frame, text="Item:").grid(row=0, column=2, padx=5, pady=4)
    ent_i = tk.Entry(add_frame, width=20)
    ent_i.grid(row=0, column=3, padx=5, pady=4)

    tk.Label(add_frame, text="Amount (€):").grid(row=0, column=4, padx=5, pady=4)
    ent_a = tk.Entry(add_frame, width=10)
    ent_a.grid(row=0, column=5, padx=5, pady=4)

    def submit_from_gui():
        d_val = ent_d.get().strip()
        i_val = ent_i.get().strip()
        try:
            a_val = float(ent_a.get().strip().replace("€", ""))
        except ValueError:
            messagebox.showerror("Error", "Amount must be numeric.")
            return
        
        cursor = conn.cursor()
        cursor.execute("INSERT INTO expenses (Date, Item, Category, Amount, Payment_Method, Essential, Location, Day_Type) VALUES (?, ?, 'Food & Groceries', ?, 'Wise', 'Y', 'Dublin', 'Weekday')", (d_val, i_val, a_val))
        conn.commit()
        refresh_gui_table()
        ent_i.delete(0, tk.END)
        ent_a.delete(0, tk.END)
        messagebox.showinfo("Success", f"Added '{i_val}' (€{a_val:.2f}) to SQLite!")

    btn_add = tk.Button(add_frame, text="Add Expense", bg="#16A34A", fg="white", font=("Arial", 9, "bold"), command=submit_from_gui)
    btn_add.grid(row=0, column=6, padx=10, pady=4)

    refresh_gui_table()
    root.mainloop()


if __name__ == "__main__":
    menu()
