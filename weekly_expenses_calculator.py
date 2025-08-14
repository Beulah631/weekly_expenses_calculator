# Weekly Expenses Calculator
# Made with Python IDLE

days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
expenses = []

def read_amount(prompt):
    while True:
        try:
            amt = float(input(prompt))
            if amt < 0:
                print("Please enter 0 or a positive amount.")
                continue
            return amt
        except ValueError:
            print("Numbers only (e.g., 120 or 120.50). Try again.")

print("\n=== Weekly Expenses Calculator ===")
print("Enter your daily expenses in ₹ (Rupees).")

for day in days:
    amount = read_amount(f"{day} expense (₹): ")
    expenses.append(amount)

total = sum(expenses)
avg = total / len(expenses)

print("\n------ Summary ------")
for d, a in zip(days, expenses):
    print(f"{d:<10}: ₹ {a:.2f}")

print(f"\nTotal for the week : ₹ {total:.2f}")
print(f"Average per day    : ₹ {avg:.2f}")

# Optional small tip:
if total > 0:
    highest = max(expenses); lowest = min(expenses)
    print(f"Highest day spend  : ₹ {highest:.2f}")
    print(f"Lowest day spend   : ₹ {lowest:.2f}")

print("\nThank you! 👋")
