
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

print("====== RENT CALCULATOR ======")

# Get number of flatmates
try:
    members = int(input("Enter number of flatmates: "))

    if members <= 0:
        print("Number of flatmates must be greater than zero!")

    else:
        # Get flatmate names
        flatmates = []

        for i in range(members):
            name = input(f"Enter flatmate {i + 1} name: ").strip()

            while name == "":
                print("Name cannot be empty!")
                name = input(f"Enter flatmate {i + 1} name: ").strip()

            flatmates.append(name)

        # Function to get valid expenses
        def get_expense(message):
            while True:
                try:
                    amount = Decimal(input(message))

                    if not amount.is_finite():
                        print("Please enter a valid amount!")
                    elif amount < 0:
                        print("Expenses cannot be negative!")
                    else:
                        return amount

                except InvalidOperation:
                    print("Please enter a valid number!")

        # Get monthly expenses
        rent = get_expense("Enter monthly house rent: ")
        electricity = get_expense("Enter electricity bill: ")
        water = get_expense("Enter water bill: ")
        internet = get_expense("Enter internet bill: ")
        extra = get_expense("Enter additional shared expenses: ")

        # Calculate total expenses
        total_expenses = rent + electricity + water + internet + extra

        # Calculate individual share in paise
        total_paise = int(
            (total_expenses * 100).quantize(
                Decimal("1"), rounding=ROUND_HALF_UP
            )
        )

        base_share, remainder = divmod(total_paise, members)

        # Calculate each person's payment
        payments = []

        for i, name in enumerate(flatmates):
            amount = base_share + (1 if i < remainder else 0)
            payments.append(Decimal(amount) / 100)

        # Display monthly expense summary
        print("\n====== MONTHLY EXPENSE SUMMARY ======")

        print(f"House Rent      : Rs. {rent:.2f}")
        print(f"Electricity     : Rs. {electricity:.2f}")
        print(f"Water           : Rs. {water:.2f}")
        print(f"Internet        : Rs. {internet:.2f}")
        print(f"Other Expenses  : Rs. {extra:.2f}")

        print("-------------------------------------")
        print(f"Total Expenses  : Rs. {total_expenses:.2f}")
        print(f"Number of Members: {members}")

        # Display individual payments
        print("\n====== INDIVIDUAL PAYMENT DETAILS ======")

        for name, payment in zip(flatmates, payments):
            print(f"{name} needs to pay: Rs. {payment:.2f}")

        # Export summary to text file
        with open("rent_summary.txt", "w") as file:

            file.write("====== MONTHLY RENT SUMMARY ======\n")

            file.write(f"House Rent: Rs. {rent:.2f}\n")
            file.write(f"Electricity: Rs. {electricity:.2f}\n")
            file.write(f"Water: Rs. {water:.2f}\n")
            file.write(f"Internet: Rs. {internet:.2f}\n")
            file.write(f"Other Expenses: Rs. {extra:.2f}\n")

            file.write("----------------------------------\n")
            file.write(f"Total Expenses: Rs. {total_expenses:.2f}\n")
            file.write(f"Number of Members: {members}\n")

            file.write("\n====== INDIVIDUAL PAYMENTS ======\n")

            for name, payment in zip(flatmates, payments):
                file.write(f"{name}: Rs. {payment:.2f}\n")

        print("\nSummary exported successfully to rent_summary.txt")

except ValueError:
    print("Invalid input! Please enter a valid whole number for members.")
