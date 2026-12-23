import mysql.connector


# 1. DATABASE CONNECTION
def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Password",
        database="expense_tracker"
    )
    return conn


# 2. ADD EXPENSE
def add_expense():

    conn = get_connection()
    cursor = conn.cursor()

    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    description = input("Enter description: ")
    date = input("Enter date (YYYY-MM-DD): ")

    query = """
    INSERT INTO expenses
    (amount, category, description, expense_date)
    VALUES (%s, %s, %s, %s)
    """

    values = (amount, category, description, date)

    cursor.execute(query, values)

    conn.commit()

    print("Expense added successfully!")

    cursor.close()
    conn.close()


# 3. VIEW EXPENSES
def view_expenses():

    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT * FROM expenses"

    cursor.execute(query)

    records = cursor.fetchall()

    print("\n------ ALL EXPENSES ------")

    for row in records:
        print(row)

    cursor.close()
    conn.close()


# 4. UPDATE EXPENSE
def update_expense():

    conn = get_connection()
    cursor = conn.cursor()

    expense_id = int(input("Enter expense ID to update: "))
    new_amount = float(input("Enter new amount: "))

    query = """
    UPDATE expenses
    SET amount = %s
    WHERE id = %s
    """

    values = (new_amount, expense_id)

    cursor.execute(query, values)

    conn.commit()

    if cursor.rowcount > 0:
        print("Expense updated successfully!")
    else:
        print("Expense ID not found!")

    cursor.close()
    conn.close()


# 5. DELETE EXPENSE
def delete_expense():

    conn = get_connection()
    cursor = conn.cursor()

    expense_id = int(input("Enter expense ID to delete: "))

    query = "DELETE FROM expenses WHERE id = %s"

    cursor.execute(query, (expense_id,))

    conn.commit()

    if cursor.rowcount > 0:
        print("Expense deleted successfully!")
    else:
        print("Expense ID not found!")

    cursor.close()
    conn.close()


# 6. TOTAL SPENDING
def total_spending():

    conn = get_connection()
    cursor = conn.cursor()

    query = "SELECT SUM(amount) FROM expenses"

    cursor.execute(query)

    total = cursor.fetchone()[0]

    if total is None:
        total = 0

    print("\nTotal Spending: ₹", total)

    cursor.close()
    conn.close()


# 7. CATEGORY-WISE SPENDING
def category_wise_spending():

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT category, SUM(amount)
    FROM expenses
    GROUP BY category
    """

    cursor.execute(query)

    records = cursor.fetchall()

    print("\n--- CATEGORY-WISE SPENDING ---")

    for row in records:
        print(row[0], ":", row[1])

    cursor.close()
    conn.close()



# 8. MAIN MENU
def main():

    while True:

        print("\n===== PERSONAL EXPENSE TRACKER =====")

        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Total Spending")
        print("6. Category-wise Spending")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            update_expense()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            total_spending()

        elif choice == "6":
            category_wise_spending()

        elif choice == "7":
            print("Thank you for using Personal Expense Tracker!")
            break

        else:
            print("Invalid choice! Try again.")


# 9. PROGRAM EXECUTION
if __name__ == "__main__":
    main()
