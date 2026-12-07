from datetime import datetime
today = datetime.today()
dob = input("Enter your date of birth (DD-MM-YYYY): ")
try:
    birth_date = datetime.strptime(dob, "%d-%m-%Y")
    if birth_date > today:
        print("Data of birth cannot be in the future!")
    else:
        years = today.year - birth_date.year
        months = today.month - birth_date.month
        days = today.day - birth_date.day
        if days < 0:
            months -= 1
            if today.month == 1:
                previous_month = 12
                previous_year = today.year - 1
            else:
                previous_month = today.month - 1
                previous_year = today.year
            days_in_month = (
                datetime(today.year, today.month, 1) -
                datetime(previous_year, previous_month, 1)
            ).days
            days += days_in_month
        if months < 0:
            years -= 1
            months += 12
        print("\n---- AGE CALCULATOR----")
        print("Years :", years)
        print("Months :", months)
        print("Days :", days)
except ValueError:
    print("Invalid date! Please enter a valid date in DD-MM-YYYY format.")
        