import sqlite3
from datetime import date

def connect():
    conn = sqlite3.connect("expenses.db")
    return conn

def create_table():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        date TEXT,
        category TEXT,
        description TEXT,
        amount REAL)''')
    conn.commit()
    conn.close()

def add_expense():
    today = str(date.today())
    category = input("Category (Food/Travel/Shopping/Other): ")
    description = input("Description: ")
    amount = input("Amount (Rs): ")
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO expenses (date, category, description, amount) VALUES (?, ?, ?, ?)",
                   (today, category, description, amount))
    conn.commit()
    conn.close()
    print("✅ Expense Added!")

def view_expenses():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()
    conn.close()
    if rows:
        print("\n--- All Expenses ---")
        for row in rows:
            print(f"ID:{row[0]} | Date:{row[1]} | Category:{row[2]} | {row[3]} | Rs.{row[4]}")
    else:
        print("No expenses found!")

def view_by_category():
    category = input("Enter Category (Food/Travel/Shopping/Other): ")
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM expenses WHERE category=?", (category,))
    rows = cursor.fetchall()
    conn.close()
    if rows:
        total = 0
        print(f"\n--- {category} Expenses ---")
        for row in rows:
            print(f"ID:{row[0]} | Date:{row[1]} | {row[3]} | Rs.{row[4]}")
            total += row[4]
        print(f"Total: Rs.{total}")
    else:
        print("No expenses in this category!")

def total_expenses():
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0]
    conn.close()
    if total:
        print(f"\n💰 Total Expenses: Rs.{total}")
    else:
        print("No expenses yet!")

def delete_expense():
    view_expenses()
    sid = input("\nEnter ID to delete: ")
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM expenses WHERE id=?", (sid,))
    conn.commit()
    conn.close()
    print("✅ Deleted!")

def main():
    create_table()
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View by Category")
        print("4. Total Expenses")
        print("5. Delete Expense")
        print("6. Exit")
        choice = input("Enter Choice: ")
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            view_by_category()
        elif choice == "4":
            total_expenses()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice!")

main()