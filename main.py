import pandas as pd
import matplotlib.pyplot as plt


# ==========================================
# 1. LOAD AND PREPARE THE DATA
# ==========================================

def load_expenses(file_path):
    """Load expense data from a CSV file."""

    try:
        data = pd.read_csv(r"C:\Users\ar4vi\OneDrive\Documents\Budget Expense Analysis\data\expenses_1000_rows.csv")

        # Convert date column from text to actual dates
        data["date"] = pd.to_datetime(data["date"])

        # Create a new month column
        data["month"] = data["date"].dt.to_period("M").astype(str)

        return data

    except FileNotFoundError:
        print("\nError: CSV file not found.")
        return None

    except Exception as error:
        print(f"\nSomething went wrong: {error}")
        return None


# ==========================================
# 2. TOTAL SPENDING
# ==========================================

def show_total_spending(data):
    total = data["amount"].sum()

    print("\n" + "=" * 45)
    print("TOTAL SPENDING")
    print("=" * 45)
    print(f"₹{total:,.2f}")


# ==========================================
# 3. MONTHLY SPENDING
# ==========================================

def show_monthly_spending(data):
    monthly_spending = (
        data.groupby("month")["amount"]
        .sum()
        .sort_index()
    )

    print("\n" + "=" * 45)
    print("MONTHLY SPENDING")
    print("=" * 45)

    for month, amount in monthly_spending.items():
        print(f"{month}: ₹{amount:,.2f}")


# ==========================================
# 4. SPENDING BY CATEGORY
# ==========================================

def show_category_spending(data):
    category_spending = (
        data.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    total = data["amount"].sum()

    print("\n" + "=" * 45)
    print("SPENDING BY CATEGORY")
    print("=" * 45)

    for category, amount in category_spending.items():
        percentage = (amount / total) * 100

        print(
            f"{category:<20}"
            f"₹{amount:>10,.2f}"
            f"   {percentage:>5.1f}%"
        )


# ==========================================
# 5. HIGHEST EXPENSE AREAS
# ==========================================

def show_highest_expenses(data):
    category_spending = (
        data.groupby("category")["amount"]
        .sum()
        .sort_values(ascending=False)
    )

    highest_transactions = data.nlargest(5, "amount")

    print("\n" + "=" * 45)
    print("HIGHEST EXPENSE AREAS")
    print("=" * 45)

    print("\nTop 3 spending categories:")

    for category, amount in category_spending.head(3).items():
        print(f"{category}: ₹{amount:,.2f}")

    print("\nTop 5 individual expenses:")

    for _, expense in highest_transactions.iterrows():
        print(
            f"{expense['date'].date()} | "
            f"{expense['category']} | "
            f"{expense['description']} | "
            f"₹{expense['amount']:,.2f}"
        )


# ==========================================
# 6. MONTH-TO-MONTH CHANGES
# ==========================================

def show_monthly_changes(data):
    monthly_spending = (
        data.groupby("month")["amount"]
        .sum()
        .sort_index()
    )

    monthly_changes = monthly_spending.pct_change() * 100

    print("\n" + "=" * 45)
    print("MONTH-TO-MONTH CHANGES")
    print("=" * 45)

    for month in monthly_spending.index:
        amount = monthly_spending[month]
        change = monthly_changes[month]

        if pd.isna(change):
            print(
                f"{month}: ₹{amount:,.2f} "
                f"(First month)"
            )

        elif change > 0:
            print(
                f"{month}: ₹{amount:,.2f} "
                f"↑ {change:.1f}%"
            )

        else:
            print(
                f"{month}: ₹{amount:,.2f} "
                f"↓ {abs(change):.1f}%"
            )


# ==========================================
# 7. BUDGET WARNINGS
# ==========================================

def check_budget(data):
    try:
        budget = float(
            input("\nEnter your monthly budget: ₹")
        )

        if budget <= 0:
            print("Budget must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    monthly_spending = (
        data.groupby("month")["amount"]
        .sum()
        .sort_index()
    )

    print("\n" + "=" * 45)
    print("BUDGET STATUS")
    print("=" * 45)

    for month, spending in monthly_spending.items():

        percentage_used = (spending / budget) * 100

        if spending > budget:
            exceeded = spending - budget

            print(
                f"🔴 {month}: Budget exceeded by "
                f"₹{exceeded:,.2f}"
            )

        elif percentage_used >= 80:
            print(
                f"🟡 {month}: Warning! "
                f"{percentage_used:.1f}% of budget used."
            )

        else:
            remaining = budget - spending

            print(
                f"🟢 {month}: Within budget. "
                f"₹{remaining:,.2f} remaining."
            )


# ==========================================
# 8. CREATE CHARTS
# ==========================================

def create_charts(data):

    # ---------- CATEGORY BAR CHART ----------

    category_spending = (
        data.groupby("category")["amount"]
        .sum()
        .sort_values()
    )

    plt.figure(figsize=(10, 6))

    category_spending.plot(kind="barh")

    plt.title("Spending by Category")
    plt.xlabel("Amount (₹)")
    plt.ylabel("Category")
    plt.tight_layout()

    plt.show()


    # ---------- MONTHLY TREND CHART ----------

    monthly_spending = (
        data.groupby("month")["amount"]
        .sum()
        .sort_index()
    )

    plt.figure(figsize=(12, 6))

    monthly_spending.plot(
        kind="line",
        marker="o"
    )

    plt.title("Monthly Spending Trend")
    plt.xlabel("Month")
    plt.ylabel("Amount (₹)")
    plt.xticks(rotation=45)
    plt.grid()
    plt.tight_layout()

    plt.show()


# ==========================================
# 9. DISPLAY MENU
# ==========================================

def display_menu():
    print("\n" + "=" * 50)
    print("       PERSONAL EXPENSE ANALYZER")
    print("=" * 50)

    print("1. View total spending")
    print("2. View monthly spending")
    print("3. View spending by category")
    print("4. View highest expense areas")
    print("5. View month-to-month changes")
    print("6. Check budget warnings")
    print("7. Generate charts")
    print("8. Exit")

    print("=" * 50)


# ==========================================
# 10. MAIN PROGRAM
# ==========================================

def main():

    expenses = load_expenses(
        "data/sample_expenses.csv"
    )

    if expenses is None:
        return

    print("\nExpense data loaded successfully!")

    while True:

        display_menu()

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            show_total_spending(expenses)

        elif choice == "2":
            show_monthly_spending(expenses)

        elif choice == "3":
            show_category_spending(expenses)

        elif choice == "4":
            show_highest_expenses(expenses)

        elif choice == "5":
            show_monthly_changes(expenses)

        elif choice == "6":
            check_budget(expenses)

        elif choice == "7":
            create_charts(expenses)

        elif choice == "8":
            print("\nGoodbye!")
            break

        else:
            print(
                "\nInvalid choice. "
                "Please enter a number from 1 to 8."
            )


# ==========================================
# START THE PROGRAM
# ==========================================

if __name__ == "__main__":
    main()