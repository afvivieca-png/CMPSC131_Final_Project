
from datetime import datetime

MONTHS = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]


class Transaction:
    """Represents a single financial transaction."""

    def __init__(self, date, description, category, amount):
        self.date = date
        self.description = description
        self.category = category
        self.amount = float(amount)

    def to_line(self):
        """Return the transaction as a comma-separated line."""
        return f"{self.date},{self.description},{self.category},{self.amount:.2f}"

    def __str__(self):
        """Return a readable transaction summary."""
        return (
            f"{self.date:<12}"
            f"{self.description:<25}"
            f"{self.category:<18}"
            f"${self.amount:>10.2f}"
        )


class BudgetTracker:
    """Holds transactions and budget limits and performs analysis."""

    def __init__(self):
        self.transactions = []
        self.budget_limits = {}

    #Loading data 

    def load_from_file(self, filename):
        """Load transactions from a comma-separated file."""

        try:
            with open(filename, "r") as file:

                loaded_count = 0

                for line in file:
                    parts = line.strip().split(",")

                    if len(parts) == 4:
                        try:
                            transaction = Transaction(
                                parts[0].strip(),
                                parts[1].strip(),
                                parts[2].strip(),
                                float(parts[3].strip())
                            )

                            self.transactions.append(transaction)
                            loaded_count += 1

                        except ValueError:
                            print("Skipping a line with an invalid amount.")

            print(f"{loaded_count} transactions loaded successfully!")

        except FileNotFoundError:
            print("File not found.")

    def add_transaction(self, date, description, category, amount):
        """Create and store a new transaction."""

        transaction = Transaction(
            date, description, category, amount
        )

        self.transactions.append(transaction)

    def view_transactions(self):
        """Display all transactions."""

        if len(self.transactions) == 0:
            print("No transactions found.")

        else:
            print(
                f"{'Date':<12}"
                f"{'Description':<25}"
                f"{'Category':<18}"
                f"{'Amount':>11}"
            )

            for transaction in self.transactions:
                print(transaction)

    #Category summary

    def category_totals(self):
        """Return a dictionary of category totals."""

        totals = {}

        for transaction in self.transactions:
            category = transaction.category

            totals[category] = (
                totals.get(category, 0) + transaction.amount
            )

        return totals

    def set_budget_limit(self, category, limit):
        """Set or update a monthly budget limit."""

        self.budget_limits[category] = float(limit)

    def print_category_summary(self):
        """Print category totals and identify categories over budget."""

        totals = self.category_totals()

        if len(totals) == 0:
            print("No transactions available.")
            return

        print("\n===== CATEGORY SUMMARY =====")

        for category in sorted(totals):
            total = totals[category]

            print(f"{category}: ${total:.2f}")

            if category in self.budget_limits:

                # Expenses are negative, so compare their
                # absolute amount with the budget limit.
                spent = abs(total) if total < 0 else 0

                limit = self.budget_limits[category]

                if spent > limit:
                    print(f"  *** OVER BUDGET! Limit: ${limit:.2f} ***")
                else:
                    print(f"  Within budget. Limit: ${limit:.2f}")

    #Monthly matrix

    def build_monthly_matrix(self):
        """
        Build a matrix with sorted categories as rows
        and the 12 months as columns.
        """

        categories = sorted(set(
            transaction.category
            for transaction in self.transactions
        ))

        monthly_matrix = []

        for category in categories:
            monthly_matrix.append([0] * 12)

        for transaction in self.transactions:

            month_index = int(transaction.date[:2]) - 1

            category_index = categories.index(
                transaction.category
            )

            monthly_matrix[category_index][month_index] += (
                transaction.amount
            )

        return categories, monthly_matrix

    def print_monthly_matrix(self):
        """Print the monthly matrix as an aligned table."""

        categories, monthly_matrix = self.build_monthly_matrix()

        if len(categories) == 0:
            print("No transactions available.")
            return

        print("\n===== MONTHLY TRANSACTION MATRIX =====")

        print(f"{'Category':<18}", end="")

        for month in MONTHS:
            print(f"{month:>10}", end="")

        print()

        for i in range(len(categories)):

            print(f"{categories[i]:<18}", end="")

            for amount in monthly_matrix[i]:
                print(f"{amount:>10.2f}", end="")

            print()

    #Two-pointer refund matching

    def find_refund_matches(self):
        """
        Sort a copy of transactions by amount and use
        two pointers to find amounts that add to zero.
        """

        sorted_transactions = sorted(
            self.transactions,
            key=lambda transaction: transaction.amount
        )

        left = 0
        right = len(sorted_transactions) - 1

        matches = []

        while left < right:

            total = (
                sorted_transactions[left].amount
                + sorted_transactions[right].amount
            )

            if abs(total) < 0.01:

                matches.append((
                    sorted_transactions[left],
                    sorted_transactions[right]
                ))

                left += 1
                right -= 1

            elif total < 0:
                left += 1

            else:
                right -= 1

        return matches

    #Recursive binary search by date

    def find_transactions_by_date(self, target_date):
        """
        Sort a copy by date and use recursive binary search
        to locate all transactions on the target date.
        """

        sorted_transactions = sorted(
            self.transactions,
            key=lambda transaction: datetime.strptime(
                transaction.date, "%m/%d/%Y"
            )
        )

        target = datetime.strptime(
            target_date, "%m/%d/%Y"
        )

        def binary_search(low, high):

            if low > high:
                return -1

            middle = (low + high) // 2

            current_date = datetime.strptime(
                sorted_transactions[middle].date,
                "%m/%d/%Y"
            )

            if current_date == target:
                return middle

            elif current_date < target:
                return binary_search(middle + 1, high)

            else:
                return binary_search(low, middle - 1)

        index = binary_search(
            0, len(sorted_transactions) - 1
        )

        if index == -1:
            return []

        results = [sorted_transactions[index]]

        # Find any additional transactions on the same date.
        i = index - 1

        while i >= 0 and datetime.strptime(
            sorted_transactions[i].date, "%m/%d/%Y"
        ) == target:

            results.append(sorted_transactions[i])
            i -= 1

        i = index + 1

        while i < len(sorted_transactions) and datetime.strptime(
            sorted_transactions[i].date, "%m/%d/%Y"
        ) == target:

            results.append(sorted_transactions[i])
            i += 1

        return results

    #Export / save / load

    def export_report(self, filename):
        """Write the category summary and monthly matrix to a file."""

        categories, monthly_matrix = self.build_monthly_matrix()
        totals = self.category_totals()

        try:
            with open(filename, "w") as file:

                file.write("===== FINTRACK REPORT =====\n\n")

                file.write("CATEGORY SUMMARY\n")

                for category in sorted(totals):
                    file.write(
                        f"{category}: ${totals[category]:.2f}\n"
                    )

                    if category in self.budget_limits:
                        spent = (
                            abs(totals[category])
                            if totals[category] < 0 else 0
                        )

                        limit = self.budget_limits[category]

                        if spent > limit:
                            file.write("  OVER BUDGET\n")
                        else:
                            file.write("  Within budget\n")

                file.write("\nMONTHLY MATRIX\n")

                file.write(f"{'Category':<18}")

                for month in MONTHS:
                    file.write(f"{month:>10}")

                file.write("\n")

                for i in range(len(categories)):

                    file.write(f"{categories[i]:<18}")

                    for amount in monthly_matrix[i]:
                        file.write(f"{amount:>10.2f}")

                    file.write("\n")

            print("Report exported successfully!")

        except OSError:
            print("Could not export report.")

    def save_session(self, filename):
        """Save transactions and budget limits to a file."""

        try:
            with open(filename, "w") as file:

                file.write("TRANSACTIONS\n")

                for transaction in self.transactions:
                    file.write(transaction.to_line() + "\n")

                file.write("BUDGETS\n")

                for category in self.budget_limits:
                    file.write(
                        f"{category},{self.budget_limits[category]:.2f}\n"
                    )

            print("Session saved successfully!")

        except OSError:
            print("Could not save session.")

    def load_session(self, filename):
        """Load transactions and budgets from a saved session."""

        try:
            with open(filename, "r") as file:

                section = ""

                self.transactions = []
                self.budget_limits = {}

                for line in file:

                    line = line.strip()

                    if line == "TRANSACTIONS":
                        section = "transactions"

                    elif line == "BUDGETS":
                        section = "budgets"

                    elif section == "transactions" and line:

                        parts = line.split(",")

                        if len(parts) == 4:
                            transaction = Transaction(
                                parts[0].strip(),
                                parts[1].strip(),
                                parts[2].strip(),
                                float(parts[3].strip())
                            )

                            self.transactions.append(transaction)

                    elif section == "budgets" and line:

                        parts = line.split(",")

                        if len(parts) == 2:
                            self.budget_limits[parts[0].strip()] = (
                                float(parts[1].strip())
                            )

            print("Session loaded successfully!")

        except FileNotFoundError:
            print("No saved session found.")

        except ValueError:
            print("The saved session contains invalid data.")


#Amount validation

def get_valid_amount(prompt):
    """Keep asking until the user enters a valid number."""

    while True:

        try:
            amount = float(input(prompt))
            return amount

        except ValueError:
            print("Please enter a valid number.")


#Main menu

def cq():
    """Display the FinTrack menu."""

    print("\n===== FINTRACK MENU =====")
    print("1. Load transactions from file")
    print("2. View all transactions")
    print("3. Add a new transaction")
    print("4. Category summary")
    print("5. Monthly spending matrix")
    print("6. Set a budget limit")
    print("7. Find refund/purchase matches")
    print("8. Search for a transaction by date")
    print("9. Export report to file")
    print("10. Save session")
    print("11. Load session")
    print("12. Quit")


def main():
    """Run the FinTrack application."""

    tracker = BudgetTracker()

    while True:

        cq()

        choice = input("Choose an option: ").strip()

        if choice == "1":

            filename = input("Enter transaction filename: ")
            tracker.load_from_file(filename)

        elif choice == "2":

            tracker.view_transactions()

        elif choice == "3":

            date = input("Enter date (MM/DD/YYYY): ")

            try:
                datetime.strptime(date, "%m/%d/%Y")

                description = input("Enter description: ")
                category = input("Enter category: ")

                amount = get_valid_amount("Enter amount: ")

                tracker.add_transaction(
                    date, description, category, amount
                )

                print("Transaction added successfully!")

            except ValueError:
                print("Invalid date. Please use MM/DD/YYYY.")

        elif choice == "4":

            tracker.print_category_summary()

        elif choice == "5":

            tracker.print_monthly_matrix()

        elif choice == "6":

            category = input("Enter category: ")
            limit = get_valid_amount("Enter monthly budget limit: ")

            tracker.set_budget_limit(category, limit)

            print("Budget limit saved!")

        elif choice == "7":

            matches = tracker.find_refund_matches()

            if len(matches) == 0:
                print("No refund/purchase matches found.")

            else:
                print("\n===== REFUND MATCHES =====")

                for purchase, refund in matches:
                    print(purchase)
                    print(refund)
                    print()

        elif choice == "8":

            target_date = input("Enter date (MM/DD/YYYY): ")

            try:
                datetime.strptime(target_date, "%m/%d/%Y")

                results = tracker.find_transactions_by_date(
                    target_date
                )

                if len(results) == 0:
                    print("No transactions found on that date.")

                else:
                    print("\n===== SEARCH RESULTS =====")

                    for transaction in results:
                        print(transaction)

            except ValueError:
                print("Invalid date. Please use MM/DD/YYYY.")

        elif choice == "9":

            filename = input("Enter report filename: ")
            tracker.export_report(filename)

        elif choice == "10":

            filename = input("Enter session filename: ")
            tracker.save_session(filename)

        elif choice == "11":

            filename = input("Enter session filename: ")
            tracker.load_session(filename)

        elif choice == "12":

            print("Goodbye!")
            break

        else:

            print("Invalid choice. Please select 1-12.")


if __name__ == "__main__":
    main()
