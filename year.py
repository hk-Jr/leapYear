
n = int(input("Enter the number of years you will enter: "))

for i in range(n):
    year = int(input("Enter a year: "))

    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        print(f"The year {year} is a leap year.")
    else:
        print(f"The year {year} is not a leap year.")
