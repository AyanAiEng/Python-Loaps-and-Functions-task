from datetime import datetime; 

current_year = datetime.now().year
current_month  = datetime.now().month

print(current_year)
print(current_month)

try:
    birth_year = int(input("Enter your birth year: "))
    birth_month = int(input("Enter your birth month: "))
except:
    print("invalid input")


age = current_year - birth_year
month = current_month - birth_month

if month < 0:
    age  -= 1
    month += 12
# if age_months < 0:
#     age_years -= 1
#     age_months += 12

print(f"Your are {age} years and {month} months old")