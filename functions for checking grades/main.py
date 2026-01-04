# 🔸 Task:
# Write a function called check_grade(score) that:

# Returns "Excellent" if the score is 90 or above

# Returns "Good" if it's between 70 and 89

# Returns "Average" if it's between 50 and 69

# Returns "Fail" if it's below 50

marks = [95, 83, 47, 70, 100]

def check_grade(score):
    if score >=90:
        print("Excellent")
    elif score >= 70:
        print("Good")
    elif score >= 50:
        print("Average")
    else:
        print("Fail")

for m in marks:
    result = check_grade(m)
    print(result)
# st1 = check_grade(marks)
# print(st1)