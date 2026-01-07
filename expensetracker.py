class ExpenseTracker:
    def __init__(self, monthly_budget):
        self.monthly_budget = monthly_budget
        self.total_expense = 0

    def add_expense(self, amount):
        self.total_expense += amount
        return self.check_warning()

    def check_warning(self):
        percentage = (self.total_expense / self.monthly_budget) * 100

        if percentage >= 100:
            return "Alert: Budget exceeded!"
        elif percentage >= 80:
            return "Warning: You’ve spent 80% of your monthly budget."
        else:
            return "Expenses are within budget."


if __name__ == "__main__":
    tracker = ExpenseTracker(10000)

    while True:
        try:
            amount = float(input("Enter expense amount (0 to exit): "))
            if amount == 0:
                break
            message = tracker.add_expense(amount)
            print(message)
        except ValueError:
            print("Please enter a valid number.")
